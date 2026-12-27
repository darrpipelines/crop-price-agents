"""Check that the explanation uses only checked figures and sourced reasons."""

import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from handoffs.contracts import CHECKED, COLUMNS, EXPLANATION, HELD_BACK, ContractError, read_rows

NO_REASON = "No sourced reason found."
WAITING = "waiting for a person"
LINK = re.compile(r"\]\(https://[^)\s]+\)")
PERCENT = re.compile(r"(\d+(?:\.\d+)?)%")
FIGURE = re.compile(r"\$(\d+(?:\.\d+)?)|(\d+(?:\.\d+)?)\s?%")


def sections(text: str) -> dict[str, str]:
    parts = re.split(r"^## +(.+)$", text, flags=re.MULTILINE)
    return {name.strip().lower(): body for name, body in zip(parts[1::2], parts[2::2], strict=True)}


def rounded(value: str) -> set[Decimal]:
    """The published value and its usual roundings, without the sign."""
    number = abs(Decimal(value))
    return {number} | {
        number.quantize(Decimal(places), ROUND_HALF_UP) for places in ("1", "0.1", "0.01")
    }


def check(text: str, checked: list[dict], held_back: list[dict]) -> list[str]:
    problems = []
    found = sections(text)
    for crop in dict.fromkeys(row["crop"] for row in checked + held_back):
        body = found.get(crop.lower())
        if body is None:
            problems.append(f"{crop}: no section")
            continue
        if not LINK.search(body) and NO_REASON not in body:
            problems.append(f"{crop}: no source link, and no '{NO_REASON}' (EXP-02)")

        doubtful = [row for row in held_back if row["crop"] == crop and row["price_usd"]]
        if doubtful and WAITING not in body:
            problems.append(f"{crop}: does not say a price is '{WAITING}' (EXP-03)")

        rows = [row for row in checked if row["crop"] == crop]
        prices = set().union(*(rounded(row["price_usd"]) for row in rows + doubtful))
        changes = set().union(
            *(
                rounded(row[c])
                for row in rows
                for c in ("change_1m_pct", "change_12m_pct")
                if row[c]
            )
        )
        for row in doubtful:
            changes |= set().union(*(rounded(n) for n in PERCENT.findall(row["reason"])))
        for sentence in re.split(r"(?<=[.!?])\s+", body):
            if LINK.search(sentence):
                continue  # the figure belongs to the linked source
            for dollars, percent in FIGURE.findall(sentence):
                if dollars and Decimal(dollars) not in prices:
                    problems.append(f"{crop}: ${dollars} is not a checked price (EXP-01)")
                if percent and Decimal(percent) not in changes:
                    problems.append(f"{crop}: {percent}% is not a checked change (EXP-01)")
    return problems


def main(run_dir: Path) -> None:
    path = run_dir / EXPLANATION
    if not path.exists():
        raise ContractError(f"{path} is missing")
    problems = check(
        path.read_text(encoding="utf-8"),
        read_rows(run_dir / CHECKED, COLUMNS[CHECKED]),
        read_rows(run_dir / HELD_BACK, COLUMNS[HELD_BACK]),
    )
    if problems:
        sys.exit("\n".join(problems))
    print("Explanation passed")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
