# Developer Dictionary

Search programming terms, API references, code review shorthand and coding agent vocabulary. Open index.html locally or publish the main branch root through GitHub Pages. Press / to search. Use Entry link to share a definition.

## Machine lookup

Run `python3 lookup.py "RAII" --domain "C++"` or `python3 lookup.py "borrow" --contains`. The helper returns up to five matches. No dependencies required beyond Python 3.

The UTF-8 dictionary.jsonl contains a catalog, entry records and license notices. Preserve entry IDs and update the embedded data in index.html alongside the JSONL.

## Sources and corrections

See Guide & sources in the site for credits and licenses. Each adapted extract retains its respective source terms. Report errors with an entry ID and a supporting reference.

## Checking the two editions

Run `python3 validate.py` after editing. This offline check compares every entry, the catalog and license notices. It checks unique IDs and HTTPS URL structure. It does not test network availability or factual accuracy.

The first reference audit revised 646 entries, including missing keyword explanations, cross-reference placeholders and examples cut off before a list. The audit used MDN's English sitemap and documentation source, publisher pages, package indexes and Swift documentation anchors. Automated text overlap checks can reveal missing material but cannot prove semantic correctness. Editorial notes and slang are interpretations with links for context.
