"""Compares tests/connection.json with agentes.chat's public code today, and opens the links the skill gives people.
It reads that code as text and never runs it. A difference means the skill needs an update: python3 tests/drift.py"""

import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/agentes-chat/agentes-chat/HEAD/packages/engine/src/apps/"
FILES = """admin-tools agent-tools approval-tools areas channel-tools computer-tools connector-tools first-agents-tool
    inbox-tools knowledge-tools manage-tools routine-tools tools wiki-tools work-tools""".split()
LEVELS = {"read": "read", "write": "send", "manage": "full"}


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "passalong-check"})
    with urllib.request.urlopen(request, timeout=30) as answer:
        return answer.read().decode("utf-8", "replace")


def tools_in(source):
    """Each tool registered in one file: its access level and the names its first choice field takes."""
    lists = {m[1]: re.findall(r'"(\w+)"', m[2]) for m in re.finditer(r"const (\w+) = \[(.*?)\]", source, re.S)}
    starts = list(re.finditer(r'\n  (?:tool|server\.tool)\(\s*"(\w+)"', source))
    for here, after in zip(starts, starts[1:] + [None]):
        body = source[here.start() : after.start() if after else len(source)]
        head = body[: body.find("readOnly")]
        scope = re.search(r'scope: "(\w+)"', head)
        if not scope:
            continue
        choice = re.search(r"areaInput\((\w+)\)", head) or re.search(
            r"\b(?:action|what|show): z\s*\.enum\(\s*(\[.*?\]|\w+)", head, re.S
        )
        names = []
        if choice:
            names = lists.get(choice[1]) or re.findall(r'"(\w+)"', choice[1])
        yield here[1], {"level": LEVELS.get(scope[1], scope[1]), "actions": names}


def main():
    recorded = json.loads((ROOT / "tests" / "connection.json").read_text(encoding="utf-8"))["tools"]
    today, called, defined = {}, set(), set()
    for name in FILES:
        source = fetch(f"{RAW}{name}.ts")
        today.update(tools_in(source))
        defined |= set(re.findall(r"export function (register\w+)\(", source))
        called |= set(re.findall(r"\bregister[A-Z]\w*Tools?\b", source))
    # A group of tools whose file is not in FILES would go unseen.
    changes = [f"Tools from a file this check does not read: {n}" for n in sorted(called - defined)]
    changes += [f"New tool: {n}" for n in sorted(today.keys() - recorded.keys())]
    changes += [f"Tool gone, or its code moved: {n}" for n in sorted(recorded.keys() - today.keys())]
    for name in sorted(today.keys() & recorded.keys()):
        old, new = recorded[name], today[name]
        if old["level"] != new["level"]:
            changes.append(f"{name} needs {new['level']} access now, not {old['level']}")
        before, now = set(old.get("actions", [])), set(new["actions"])
        changes += [f"New action: {name} {a}" for a in sorted(now - before)]
        changes += [f"Action gone: {name} {a}" for a in sorted(before - now)]
    text = (ROOT / "skills" / "passalong" / "SKILL.md").read_text(encoding="utf-8")
    text += (ROOT / "README.md").read_text(encoding="utf-8")
    for url in sorted(set(re.findall(r"https://agentes\.chat[\w/.-]*[\w/]", text))):
        try:
            fetch(url)
        except (urllib.error.URLError, TimeoutError) as error:
            changes.append(f"Link does not open: {url} ({error})")
    for change in changes:
        print(f"CHANGED {change}")
    print(f"{len(changes)} changes" if changes else f"No changes: {len(today)} tools, as recorded")
    return 1 if changes else 0


if __name__ == "__main__":
    sys.exit(main())
