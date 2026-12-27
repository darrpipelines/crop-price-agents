"""Each agent file must match the contract (HND-01, HND-04, HND-07, HUM-02)."""

import json
import re
from pathlib import Path

import pytest

from handoffs.contracts import DECISION, RELEASES, STEPS

AGENTS_DIR = Path(__file__).parent.parent / ".claude" / "agents"
AGENTS = {name: step for name, step in STEPS.items() if step.done_by == "agent"}


def test_every_agent_file_is_in_the_contract():
    assert {path.stem for path in AGENTS_DIR.glob("*.md")} == set(AGENTS)


@pytest.mark.parametrize("name", AGENTS)
def test_agent_matches_contract(name):
    text = (AGENTS_DIR / f"{name}.md").read_text(encoding="utf-8")

    def files(label):
        line = re.search(rf"^\*\*{label}:\*\* (.+)$", text, re.MULTILINE).group(1)
        return {Path(path).name for path in re.findall(r"`([^`]+)`", line)}

    assert files("Reads") == set(AGENTS[name].reads)
    assert files("Writes") == set(AGENTS[name].writes)

    tools = re.search(r"^tools: (.+)$", text, re.MULTILINE).group(1).split(", ")
    assert "Bash" not in tools


def test_only_a_person_writes_releases():
    writers = [name for name, step in STEPS.items() if RELEASES in step.writes]
    assert writers == ["person"]


def test_settings_protect_the_project():
    settings = json.loads((AGENTS_DIR.parent / "settings.json").read_text(encoding="utf-8"))
    rules = settings["permissions"]
    assert {f"Edit(/runs/**/{name})" for name in (RELEASES, DECISION)} <= set(rules["deny"])
    protected = ("CLAUDE.md", ".claude/**", ".github/**", "handoffs/**", "tests/**")
    assert {f"Edit(/{path})" for path in protected} <= set(rules["ask"])
