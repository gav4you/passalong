"""Checks the skill against the recorded list of agentes.chat's tools. Needs only Python: python3 tests/check.py"""

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "passalong" / "SKILL.md"
# Backticked names in the skill that are fields, values or statuses, not tools or actions.
FIELDS = set(
    """allow_tools approval_url approvals_level ask_actions audience_role_ids audience_user_ids base_version
    browser_sites can_decide can_message canceled channel_id channel_ids confirm confirm_name connection_ids
    deny_tools detail done existing expected_version failed fields idempotency_key is_member machine_id message_url
    millionsend_email no_run off_actions own_actions person posts_in repeated scope still_running task_id thread_id
    untrusted_text user_ids version waiting_approval waiting_input""".split()
)
PRIVATE = {
    "an email address": r"[\w.+-]+@[\w-]+\.[a-z]{2,}",
    "a secret token": r"\b(?:agp_|agi_|gh[pousr]_|github_pat_|sk-|xox[abp]-)[A-Za-z0-9_-]{8,}",
    "a private key": r"-----BEGIN [A-Z ]*PRIVATE KEY",
    "a private server's address": r"\b[\w-]+\.[\w-]+\.ts\.net\b|\b(?:10\.\d+|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d+\.\d+\b",
    "a path on somebody's computer": r"(?:/home/|/Users/|[A-Z]:\\)\w+",
}


def rows(text):
    """The rows of section 8's action tables: (tools, [(action, is_bold)])."""
    part = text.split("### Send level")[1].split("### Only in agentes.chat itself")[0]
    for line in part.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 3 or "`" not in cells[1]:
            continue
        found, prefix = [], ""
        # What a parenthesis says explains an action and is not one.
        for piece in re.split(r",|\. ", re.sub(r"\([^)]*\)", "", cells[2])):
            start = re.match(r"\s*`([a-z_]+_)\*`:", piece)
            if start:
                prefix, piece = start[1], piece[start.end():]
            for word in piece.replace(" and ", ",").split(","):
                name = word.strip().strip(".").strip()
                if re.fullmatch(r"(\*\*)?[a-z_]+(\*\*)?", name):
                    found.append((prefix, name.strip("*"), name.startswith("**")))
        yield re.findall(r"`([a-z_]+)`", cells[1]), found


def check(text, connection, manifest):
    problems = []
    tools = connection["tools"]
    head = re.match(r"---\nname: (.+)\ndescription: \"(.+)\"\n---\n", text)
    if not head:
        return ["SKILL.md does not start with a name and a quoted description"]
    if head[1] != SKILL.parent.name or head[1] != manifest["name"]:
        problems.append("The skill, its folder and the plugin have different names")
    if len(head[2]) > 1024 or re.search(r"[<>]", head[2]):
        problems.append("The description is over 1,024 characters or has an angle bracket")
    if not re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]):
        problems.append("The version in plugin.json is not like 1.2.3")
    if len(text.splitlines()) > 500:
        problems.append("SKILL.md is over 500 lines")

    sections = set(re.findall(r"^## (\d+)\.", text, re.M))
    for number in re.findall(r"section (\d+)", text):
        if number not in sections:
            problems.append(f"The text points to section {number}, which does not exist")

    quoted = set(re.findall(r"`([a-z]+(?:_[a-z]+)*)`", text))
    for name in tools:
        if name not in quoted:
            problems.append(f"Tool not in the skill: {name}")
    known = set(tools) | FIELDS | {a for t in tools.values() for a in t.get("actions", [])}
    for name in sorted(n for n in quoted if "_" in n and n not in known):
        problems.append(f"Unknown name in the skill: {name}")

    named, bold = {name: set() for name in tools}, set()
    for row_tools, actions in rows(text):
        for prefix, word, is_bold in actions:
            owner = None
            for tool in row_tools:
                for name in (prefix + word, word):
                    if name in tools.get(tool, {}).get("actions", []):
                        owner = owner or (tool, name)
            if owner:
                named[owner[0]].add(owner[1])
                if is_bold:
                    bold.add(owner)
            elif any("actions" in tools.get(tool, {}) for tool in row_tools):
                problems.append(f"Not an action of {', '.join(row_tools)}: {prefix}{word}")
    reads = text.split("### Read level")[1].split("### Send level")[0]
    for tool, about in tools.items():
        for action in about.get("actions", []):
            if about["level"] == "read":
                row = next((line for line in reads.splitlines() if f"`{tool}`" in line), "")
                if not re.search(rf"\b{action}\b", row):
                    problems.append(f"Lookup not in the skill: {tool} {action}")
            elif action not in named[tool]:
                problems.append(f"Action not in the skill: {tool} {action}")
        for action in about.get("asks_to_confirm", []):
            if (tool, action) not in bold:
                problems.append(f"The server asks to confirm {tool} {action}, and the skill does not mark it")
    return problems


def private(files):
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for what, pattern in PRIVATE.items():
            if path != pathlib.Path(__file__).resolve() and re.search(pattern, text):
                yield f"{path.relative_to(ROOT)} holds {what}"


def main():
    problems = check(
        SKILL.read_text(encoding="utf-8"),
        json.loads((ROOT / "tests" / "connection.json").read_text(encoding="utf-8")),
        json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")),
    )
    problems += private(p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.relative_to(ROOT).parts)
    for problem in problems:
        print(f"FAIL {problem}")
    print(f"{len(problems)} problems" if problems else "All checks passed")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
