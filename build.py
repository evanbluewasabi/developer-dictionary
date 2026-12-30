"""Refresh the offline HTML edition from dictionary.jsonl without changing its UI."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
page = root / "index.html"
start = '<script type="application/json" id="data">'
end = "</script>"


def build():
    with (root / "dictionary.jsonl").open(encoding="utf-8") as stream:
        catalog, *entries, notices = map(json.loads, stream)
    if catalog["type"] != "catalog" or catalog["entries"] != len(entries):
        raise ValueError("Check the catalog and entry count")
    if notices["type"] != "notices" or any(row.pop("type") != "entry" for row in entries):
        raise ValueError("Unexpected record type")
    html = page.read_text(encoding="utf-8")
    if html.count(start) != 1:
        raise ValueError("Expected one embedded dictionary")
    before, data = html.split(start)
    _, after = data.split(end, 1)
    # A literal closing script tag in a code example would end the HTML block.
    payload = json.dumps([catalog, entries, notices["licenses"]],
                         ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    page.write_text(before + start + payload + end + after, encoding="utf-8")


if __name__ == "__main__":
    build()
