"""The files that agents and scripts hand to each other in one run."""

import csv
from pathlib import Path
from typing import NamedTuple

SERIES_FILE = Path(__file__).parent / "series.csv"
SERIES_COLUMNS = ["crop", "page_item", "unit", "source_url"]

COLLECTED = "1_collected.csv"
CHECKED = "2_checked.csv"
HELD_BACK = "2_held_back.csv"
EXPLANATION = "3_explanation.md"
REPORT = "4_report.md"
DECISION = "5_decision.md"
RELEASES = "releases.csv"

COLUMNS = {
    COLLECTED: ["crop", "month", "price_usd", "unit", "source_url", "retrieved_at"],
    CHECKED: ["crop", "month", "price_usd", "unit", "change_1m_pct", "change_12m_pct"],
    HELD_BACK: ["crop", "month", "price_usd", "unit", "reason"],
    RELEASES: ["crop", "month", "released_by", "reason"],
}


class Step(NamedTuple):
    done_by: str
    reads: tuple[str, ...]
    writes: tuple[str, ...]


STEPS = {
    "price-collector": Step("agent", ("series.csv",), (COLLECTED,)),
    "check_prices": Step("script", (COLLECTED, RELEASES), (CHECKED, HELD_BACK)),
    "price-explainer": Step("agent", (CHECKED, HELD_BACK), (EXPLANATION,)),
    "check_explanation": Step("script", (CHECKED, HELD_BACK, EXPLANATION), ()),
    "build_report": Step("script", (CHECKED, HELD_BACK, EXPLANATION), (REPORT,)),
    "person": Step("person", (REPORT,), (RELEASES, DECISION)),
}


class ContractError(Exception):
    """A handoff file is missing or does not have the agreed columns."""


def read_rows(path: Path, columns: list[str]) -> list[dict[str, str]]:
    if not path.exists():
        raise ContractError(f"{path} is missing")
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != columns:
            raise ContractError(f"{path} has columns {reader.fieldnames}, expected {columns}")
        return list(reader)


def write_rows(path: Path, columns: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
