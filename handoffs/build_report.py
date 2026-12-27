"""Step 5: put the checked prices, held-back rows and explanation on one page."""

import sys
from pathlib import Path

from handoffs.contracts import CHECKED, COLUMNS, EXPLANATION, HELD_BACK, REPORT, read_rows

UNITS = {"usd_per_lb": "per pound", "usd_per_12oz": "per 12 ounces"}


def percent(value: str) -> str:
    return f"{float(value):+.1f}%" if value else "not available"


def price_table(checked: list[dict]) -> list[str]:
    lines = [
        "| Crop | Latest checked month | Price | One month | One year |",
        "| --- | --- | --- | --- | --- |",
    ]
    for crop in dict.fromkeys(row["crop"] for row in checked):
        row = max((r for r in checked if r["crop"] == crop), key=lambda r: r["month"])
        lines.append(
            f"| {crop.capitalize()} | {row['month']} "
            f"| ${float(row['price_usd']):.2f} {UNITS[row['unit']]} "
            f"| {percent(row['change_1m_pct'])} | {percent(row['change_12m_pct'])} |"
        )
    return lines


def held_back_table(held_back: list[dict]) -> list[str]:
    if not held_back:
        return ["Nothing was held back."]
    lines = ["| Crop | Month | Price | Why |", "| --- | --- | --- | --- |"]
    for row in held_back:
        price = f"${row['price_usd']}" if row["price_usd"] else "none"
        lines.append(f"| {row['crop'].capitalize()} | {row['month']} | {price} | {row['reason']} |")
    return lines


def build(run_date: str, checked: list[dict], held_back: list[dict], explanation: str) -> str:
    return "\n".join(
        [
            f"# Crop prices, run of {run_date}",
            "",
            "U.S. city average retail prices, published by the Bureau of Labor Statistics on FRED.",
            "",
            *price_table(checked),
            "",
            "# Held back",
            "",
            "These rows are not used in the table above. To accept a price, a person adds it to",
            "`releases.csv` with their name and reason, then the run repeats from the price check.",
            "",
            *held_back_table(held_back),
            "",
            "# Why prices moved",
            "",
            explanation.strip(),
            "",
            "# Your decision",
            "",
            "The agents stop here. Record what you decide in `5_decision.md`.",
            "",
        ]
    )


def main(run_dir: Path) -> None:
    report = build(
        run_dir.name,
        read_rows(run_dir / CHECKED, COLUMNS[CHECKED]),
        read_rows(run_dir / HELD_BACK, COLUMNS[HELD_BACK]),
        (run_dir / EXPLANATION).read_text(encoding="utf-8"),
    )
    (run_dir / REPORT).write_text(report, encoding="utf-8", newline="\n")
    print(f"Wrote {run_dir / REPORT}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
