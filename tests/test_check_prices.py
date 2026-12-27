from handoffs.check_prices import check, months_before

UNITS = {"tomatoes": "usd_per_lb", "strawberries": "usd_per_12oz"}


def row(month, price, crop="tomatoes", unit=None, read="2026-12-25T21:01Z"):
    return {
        "crop": crop,
        "month": month,
        "price_usd": price,
        "unit": unit or UNITS[crop],
        "source_url": "https://example.com",
        "retrieved_at": read,
    }


def reasons(held_back):
    return {(r["crop"], r["month"]): r["reason"] for r in held_back}


def test_months_before_crosses_the_year():
    assert months_before("2026-01", 1) == "2025-12"
    assert months_before("2026-11", 12) == "2025-11"


def test_big_move_is_held_back_until_released():
    rows = [row("2026-10", "2.084"), row("2026-11", "2.532")]
    checked, held_back = check(rows, UNITS, set())
    assert [r["month"] for r in checked] == ["2026-10"]
    assert reasons(held_back) == {("tomatoes", "2026-11"): "moved +21.5% in one month"}

    checked, held_back = check(rows, UNITS, {("tomatoes", "2026-11")})
    assert checked[1]["change_1m_pct"] == "21.5"
    assert held_back == []


def test_missing_value_is_held_back_and_not_compared_across():
    rows = [row("2025-09", "1.910"), row("2025-10", ""), row("2025-11", "1.828")]
    checked, held_back = check(rows, UNITS, set())
    assert reasons(held_back) == {("tomatoes", "2025-10"): "source published no value"}
    assert checked[1]["change_1m_pct"] == ""


def test_no_change_is_published_against_a_held_back_price():  # DAT-04
    rows = [row("2026-10", "2.00"), row("2026-11", "2.50"), row("2026-12", "2.40")]
    checked, _ = check(rows, UNITS, set())
    assert [(r["month"], r["change_1m_pct"]) for r in checked] == [("2026-10", ""), ("2026-12", "")]


def test_crop_that_ends_early_gets_a_held_back_row():  # DAT-05
    rows = [
        row("2026-11", "2.10"),
        row("2026-10", "2.806", crop="strawberries", read="2026-11-28T17:20Z"),
    ]
    _, held_back = check(rows, UNITS, set())
    assert "ends at 2026-10" in reasons(held_back)["strawberries", "2026-11"]


def test_bad_rows_are_held_back_with_a_reason():
    rows = [
        row("2026-06", "2.1", unit="usd_per_kg"),
        row("2026-07", "abc"),
        row("2026-08", "NaN"),
        row("2026-09", "2.1"),
        row("2026-09", "2.2"),
        row("2026-10", "2.1", read=""),
    ]
    checked, held_back = check(rows, UNITS, set())
    assert checked == []
    assert len(held_back) == len(rows)
