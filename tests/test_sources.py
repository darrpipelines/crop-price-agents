"""Every site a run relies on must be listed in DATA_SOURCES.md (DAT-06)."""

import re
from pathlib import Path
from urllib.parse import urlparse

from handoffs.contracts import SERIES_COLUMNS, SERIES_FILE, read_rows

ROOT = Path(__file__).parent.parent


def sites(text):
    return {urlparse(url).hostname for url in re.findall(r"https://[^\s)>\"]+", text)}


def test_every_source_is_listed():
    listed = sites((ROOT / "DATA_SOURCES.md").read_text(encoding="utf-8"))
    used = {urlparse(row["source_url"]).hostname for row in read_rows(SERIES_FILE, SERIES_COLUMNS)}
    for explanation in (ROOT / "runs").glob("*/3_explanation.md"):
        used |= sites(explanation.read_text(encoding="utf-8"))
    assert used - listed == set()
