"""Each agent file must match the contract (HND-01, HND-04, HUM-02)."""

import re
from pathlib import Path

import pytest

from handoffs.contracts import RELEASES, STEPS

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
