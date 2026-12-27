from handoffs.check_explanation import check

CHECKED = [
    {
        "crop": "tomatoes",
        "month": "2026-10",
        "price_usd": "2.084",
        "unit": "usd_per_lb",
        "change_1m_pct": "4.6",
        "change_12m_pct": "",
    }
]
HELD_BACK = [
    {
        "crop": "tomatoes",
        "month": "2026-11",
        "price_usd": "2.532",
        "unit": "usd_per_lb",
        "reason": "moved +21.5% in one month",
    }
]
SOURCE = "[A report](https://example.com/a) says rain cut the harvest by 42%."


def problems(body, held_back=()):
    return check(f"## Tomatoes\n\n{body}\n", CHECKED, list(held_back))


def test_checked_figures_and_sourced_figures_pass():
    assert problems(f"The price is $2.08, up 4.6%. {SOURCE}") == []


def test_invented_figures_fail():
    found = problems(f"The price is $2.19, up 9%. {SOURCE}")
    assert len(found) == 2
    assert all("EXP-01" in problem for problem in found)


def test_reason_without_a_source_fails():
    assert "EXP-02" in problems("The price is $2.08 because of rain.")[0]
    assert problems("The price is $2.08. No sourced reason found.") == []


def test_held_back_price_must_be_called_that():
    body = f"November shows $2.53, up 21.5%. {SOURCE}"
    assert "EXP-03" in problems(body, HELD_BACK)[0]
    assert problems(f"{body} It is waiting for a person.", HELD_BACK) == []


def test_missing_section_fails():
    assert check("## Romaine\n\nText.", CHECKED, []) == ["tomatoes: no section"]
