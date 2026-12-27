"""Step 2: accept good prices, hold back doubtful ones, and work out the changes."""

import sys
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path

from handoffs.contracts import (
    CHECKED,
    COLLECTED,
    COLUMNS,
    HELD_BACK,
    RELEASES,
    SERIES_FILE,
    read_rows,
    write_rows,
)

MAX_MONTHLY_MOVE_PCT = Decimal(20)

Key = tuple[str, str]


def months_before(month: str, count: int) -> str:
    year, number = map(int, month.split("-"))
    index = year * 12 + (number - 1) - count
    return f"{index // 12}-{index % 12 + 1:02d}"


def parse_price(text: str) -> Decimal | None:
    try:
        price = Decimal(text)
    except InvalidOperation:
        return None
    return price if price.is_finite() and price > 0 else None


def change_pct(price: Decimal, earlier: Decimal | None) -> Decimal | None:
    if earlier is None:
        return None
    return (price / earlier - 1) * 100


def check(
    collected: list[dict], units: dict[str, str], released: set[Key]
) -> tuple[list[dict], list[dict]]:
    """Split collected rows into checked rows and held-back rows."""
    counts = Counter((row["crop"], row["month"]) for row in collected)
    prices: dict[Key, Decimal] = {}
    reasons: dict[int, str] = {}

    for index, row in enumerate(collected):
        key = (row["crop"], row["month"])
        price = parse_price(row["price_usd"])
        if row["crop"] not in units:
            reasons[index] = "crop is not in series.csv"
        elif not (row["source_url"] and row["retrieved_at"]):
            reasons[index] = "no source or no time read"
        elif row["unit"] != units[row["crop"]]:
            reasons[index] = f"unit is {row['unit']}, expected {units[row['crop']]}"
        elif counts[key] > 1:
            reasons[index] = "month appears more than once"
        elif not row["price_usd"]:
            reasons[index] = "source published no value"
        elif price is None:
            reasons[index] = "price is not a positive number"
        else:
            prices[key] = price

    # Judge every move first, against any readable price, held back or not.
    for index, row in enumerate(collected):
        key = (row["crop"], row["month"])
        if index in reasons or key in released:
            continue
        move = change_pct(prices[key], prices.get((key[0], months_before(key[1], 1))))
        if move is not None and abs(move) > MAX_MONTHLY_MOVE_PCT:
            reasons[index] = f"moved {move:+.1f}% in one month"

    # Then publish changes, against accepted prices only.
    accepted = {
        (row["crop"], row["month"]): prices[row["crop"], row["month"]]
        for index, row in enumerate(collected)
        if index not in reasons
    }
    checked, held_back = [], []
    for index, row in enumerate(collected):
        base = {name: row[name] for name in ("crop", "month", "price_usd", "unit")}
        if index in reasons:
            held_back.append(base | {"reason": reasons[index]})
        else:
            crop, month = row["crop"], row["month"]
            price = accepted[crop, month]
            change_1m = change_pct(price, accepted.get((crop, months_before(month, 1))))
            change_12m = change_pct(price, accepted.get((crop, months_before(month, 12))))
            checked.append(
                base
                | {
                    "change_1m_pct": "" if change_1m is None else f"{change_1m:.1f}",
                    "change_12m_pct": "" if change_12m is None else f"{change_12m:.1f}",
                }
            )
    return checked, held_back + missing_latest(collected)


def missing_latest(collected: list[dict]) -> list[dict]:
    """Return a held-back row for each crop whose newest month is behind the others."""
    newest_by_crop: dict[str, dict] = {}
    for row in collected:
        newest = newest_by_crop.get(row["crop"])
        if newest is None or row["month"] > newest["month"]:
            newest_by_crop[row["crop"]] = row
    latest = max((row["month"] for row in newest_by_crop.values()), default="")
    return [
        {
            "crop": crop,
            "month": latest,
            "price_usd": "",
            "unit": row["unit"],
            "reason": f"not collected: the source copy read {row['retrieved_at'][:10]} "
            f"ends at {row['month']}",
        }
        for crop, row in newest_by_crop.items()
        if row["month"] < latest
    ]


def main(run_dir: Path) -> None:
    units = {
        row["crop"]: row["unit"]
        for row in read_rows(SERIES_FILE, ["crop", "series_id", "unit", "source_url"])
    }
    collected = read_rows(run_dir / COLLECTED, COLUMNS[COLLECTED])
    releases_file = run_dir / RELEASES
    releases = read_rows(releases_file, COLUMNS[RELEASES]) if releases_file.exists() else []
    released = {
        (row["crop"], row["month"]) for row in releases if row["released_by"] and row["reason"]
    }

    checked, held_back = check(collected, units, released)
    write_rows(run_dir / CHECKED, COLUMNS[CHECKED], checked)
    write_rows(run_dir / HELD_BACK, COLUMNS[HELD_BACK], held_back)
    print(f"{len(checked)} rows checked, {len(held_back)} held back")
    for row in held_back:
        print(f"  {row['crop']} {row['month']}: {row['reason']}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
