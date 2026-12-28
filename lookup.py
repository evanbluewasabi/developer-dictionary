"""Stream the dictionary and print matching JSON records. Python 3."""
import argparse
import json
from pathlib import Path
import sys

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("term")
    parser.add_argument("--domain")
    parser.add_argument("--contains", action="store_true", help="Search names and definitions by substring")
    args = parser.parse_args()
    query = args.term.strip()
    if not query:
        parser.error("Enter a term")
    matches = []
    with Path(__file__).with_name("dictionary.jsonl").open(encoding="utf-8") as source:
        for line in source:
            entry = json.loads(line)
            if entry["type"] != "entry":
                continue
            if args.domain and entry["domain"].casefold() != args.domain.casefold():
                continue
            names = [entry["term"], *entry["aliases"]]
            if query in names:
                rank = 0
            elif query.casefold() in [name.casefold() for name in names]:
                rank = 1
            elif args.contains and any(query.casefold() in s.casefold() for s in names + [entry["definition"]]):
                rank = 2
            else:
                continue
            matches.append((rank, line))
    for _, line in sorted(matches, key=lambda item: item[0])[:5]:
        sys.stdout.buffer.write(line.encode("utf-8"))
    if not matches:
        sys.exit("No matches. Try --contains or omit --domain.")
    if len(matches) > 5:
        print(f"Showing 5 of {len(matches)} matches. Narrow the domain or term.", file=sys.stderr)

if __name__ == "__main__":
    main()
