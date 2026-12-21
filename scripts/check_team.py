#!/usr/bin/env python3
"""Consistency checks for the agent team (team/) and its guidelines (guidelines/).

Run from anywhere: python3 scripts/check_team.py [--base REF]

Checks:
1. Every relative Markdown link in team/, guidelines/, README.md, and AGENTS.md resolves.
2. Every role file has the required fields and sections, and each role's "Reports to"
   matches its manager's "Direct reports".
3. team/ and guidelines/ name no model, vendor, or agent tool.
4. Every link into the skills archive (viseshrp/ai-skills-archive) in prompts/,
   team/, guidelines/, README.md, and AGENTS.md names a path that exists on
   the archive's main branch. Skip with --offline. Set GITHUB_TOKEN to avoid
   the unauthenticated API rate limit.
5. Against --base (default origin/main), counting uncommitted changes too:
   - nothing under sources/ changed;
   - every changed phase prompt has a changed guideline that copies from it,
     unless a commit message in the range carries a
     "Guidelines-Unaffected: <reason>" line.

Keep PROMPT_GUIDELINES in step with the synchronization table in AGENTS.md.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Which guidelines copy rules from which phase prompt, by prompt number.
# skills-and-sources.md and writing.md copy from every prompt.
EVERY = ["skills-and-sources.md", "writing.md"]
PROMPT_GUIDELINES = {
    "01": ["handoffs.md", "planning.md", "engineering.md", "ui.md", "documentation.md", "platform-and-release.md"],
    "02": ["handoffs.md", "planning.md"],
    "03": ["handoffs.md", "planning.md"],
    "04": ["handoffs.md", "code-review.md", "ui.md", "security.md"],
    "05": ["handoffs.md", "code-review.md"],
    "06": ["handoffs.md", "code-review.md"],
    "07": ["handoffs.md"],
    "08": ["handoffs.md", "engineering.md"],
    "09": ["handoffs.md", "testing.md"],
    "10": ["handoffs.md", "testing.md"],
    "11": ["handoffs.md"],
    "12": ["handoffs.md", "ui.md"],
    "13": ["handoffs.md", "security.md"],
}

ROLE_FIELDS = ["Reports to", "Direct reports"]
ROLE_SECTIONS = ["Mission", "Before you start", "Responsibilities",
                 "Inputs", "Outputs", "Decision rights and limits", "Escalation", "Skills"]

# Word-boundary matches; "gpt-taste" is an archived skill name, not a vendor reference.
VENDOR = re.compile(r"\b(claude|anthropic|chatgpt|openai|codex|copilot|cursor|gemini|llama|mistral)\b|\bgpt\b(?!-taste)", re.I)

errors = []


def fail(msg):
    errors.append(msg)


def md_files():
    files = glob.glob(os.path.join(ROOT, "team", "**", "*.md"), recursive=True)
    files += glob.glob(os.path.join(ROOT, "guidelines", "*.md"))
    return files


def check_links():
    for f in md_files() + [os.path.join(ROOT, "README.md"), os.path.join(ROOT, "AGENTS.md")]:
        text = open(f, encoding="utf-8").read()
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in re.finditer(r"\]\(([^)\s#]+)(#[^)]*)?\)", text):
            target = m.group(1)
            if re.match(r"[a-z]+:", target):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), target))):
                fail(f"broken link in {os.path.relpath(f, ROOT)}: {target}")


def section(text, name):
    m = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
    return m.group(1).strip() if m else None


def field(text, name):
    m = re.search(rf"^\*\*{re.escape(name)}:\*\* *(.*)$", text, flags=re.M)
    return m.group(1).strip() if m else None


def check_roles():
    roles = {}
    for f in glob.glob(os.path.join(ROOT, "team", "**", "*.md"), recursive=True):
        rel = os.path.relpath(f, ROOT)
        if os.path.basename(f) == "README.md" or rel.startswith(os.path.join("team", "templates")):
            continue
        text = open(f, encoding="utf-8").read()
        title = text.splitlines()[0].lstrip("# ").strip()
        for name in ROLE_FIELDS:
            if field(text, name) is None:
                fail(f"{rel}: missing '**{name}:**' line")
        for name in ROLE_SECTIONS:
            if section(text, name) is None:
                fail(f"{rel}: missing section '## {name}'")
        direct = field(text, "Direct reports") or ""
        reports = [] if direct.lower().rstrip(".") in ("", "none") else [d.strip() for d in direct.split(";")]
        roles[title] = (rel, (field(text, "Reports to") or "").rstrip("."), reports)
    for title, (rel, manager, _) in roles.items():
        if manager.startswith("Director"):
            continue
        if manager not in roles:
            fail(f"{rel}: 'Reports to' names no known role: {manager!r}")
        elif title not in roles[manager][2]:
            fail(f"{rel}: reports to {manager}, whose 'Direct reports' does not list it")
    for title, (rel, _, reports) in roles.items():
        for r in reports:
            if r not in roles:
                fail(f"{rel}: direct report {r!r} has no role file")
            elif roles[r][1] != title:
                fail(f"{rel}: lists {r} as a direct report, but {roles[r][0]} reports to {roles[r][1]!r}")


def check_vendors():
    for f in md_files():
        for i, line in enumerate(open(f, encoding="utf-8"), 1):
            if VENDOR.search(line):
                fail(f"vendor or model name in {os.path.relpath(f, ROOT)}:{i}")


ARCHIVE = "viseshrp/ai-skills-archive"
ARCHIVE_LINK = re.compile(r"https://github\.com/" + re.escape(ARCHIVE) + r"/(?:blob|tree)/main/([^)\s>`\"'#]+)")


def check_archive_links():
    files = glob.glob(os.path.join(ROOT, "prompts", "*.md")) + md_files()
    files += [os.path.join(ROOT, "README.md"), os.path.join(ROOT, "AGENTS.md")]
    links = {}
    for f in files:
        for m in ARCHIVE_LINK.finditer(open(f, encoding="utf-8").read()):
            links.setdefault(m.group(1).rstrip("/.,"), os.path.relpath(f, ROOT))
    request = urllib.request.Request(
        f"https://api.github.com/repos/{ARCHIVE}/git/trees/main?recursive=1",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "check-team"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            tree = json.load(response)
    except Exception as exc:  # network or API failure is an error, not a silent skip
        fail(f"could not read the {ARCHIVE} tree to check archive links: {exc}")
        return
    if tree.get("truncated"):
        fail(f"the {ARCHIVE} tree listing is truncated; archive links were not fully checked")
    paths = {entry["path"] for entry in tree.get("tree", [])}
    for path, where in sorted(links.items()):
        if path not in paths:
            fail(f"archive link to a missing path in {where}: {path}")
    print(f"checked {len(links)} archive paths")


def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True)


def check_sync(base):
    if git("rev-parse", "--verify", "--quiet", base).returncode != 0:
        print(f"note: base {base!r} not found; skipping change checks")
        return
    changed = set(git("diff", "--name-only", f"{base}...HEAD").stdout.split())
    changed |= set(git("diff", "--name-only", "HEAD").stdout.split())
    changed |= set(git("ls-files", "--others", "--exclude-standard").stdout.split())
    for path in sorted(changed):
        if path.startswith("sources/"):
            fail(f"sources/ is immutable, but {path} changed")
    log = git("log", "--format=%B", f"{base}..HEAD").stdout
    waived = re.search(r"^Guidelines-Unaffected: \S", log, flags=re.M)
    changed_guidelines = {os.path.basename(p) for p in changed if p.startswith("guidelines/")}
    for path in sorted(changed):
        m = re.match(r"prompts/(\d\d)_", path)
        if not m:
            continue
        expected = PROMPT_GUIDELINES.get(m.group(1), []) + EVERY
        if not changed_guidelines & set(expected) and not waived:
            fail(f"{path} changed, but none of the guidelines that copy from it did "
                 f"({', '.join(sorted(set(expected)))}). Update the copy, or add a "
                 f"'Guidelines-Unaffected: <reason>' line to a commit message.")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default="origin/main", help="git ref to compare against")
    parser.add_argument("--offline", action="store_true", help="skip the archive link check")
    args = parser.parse_args()
    check_links()
    check_roles()
    check_vendors()
    if not args.offline:
        check_archive_links()
    check_sync(args.base)
    for e in errors:
        print(f"error: {e}")
    print(f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
