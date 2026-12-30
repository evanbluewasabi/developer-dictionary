# Developer Dictionary

Search programming terms, API references, code review shorthand and coding agent vocabulary. Open index.html locally or publish the main branch root through GitHub Pages. Press / to search. Use Entry link to share a definition.

## Machine lookup

Run `python3 lookup.py "RAII" --domain "C++"` or `python3 lookup.py "borrow" --contains`. The helper returns up to five matches. No dependencies required beyond Python 3.

The UTF-8 dictionary.jsonl contains a catalog, entry records and license notices. Edit the JSONL, preserve existing IDs and update the catalog count when adding or removing entries. Run `python3 build.py` to refresh the embedded data in `index.html`, then `python3 validate.py`. Commit both editions together.

## Language and platform coverage

The dictionary contains 20,469 entries across 24 topics. For Roblox development, start with **Lua** for shared language concepts, **Luau** for Roblox's scripting language and type system, and **Roblox** for engine APIs and Studio. Standard Lua 5.4 and LuaJIT features may be unavailable in Luau.

| Added topic | Entries | Example lookup |
| --- | ---: | --- |
| Lua | 49 | `python3 lookup.py "metatable" --domain Lua` |
| Luau | 41 | `python3 lookup.py "Roblox Lua" --domain Luau` |
| Roblox | 80 | `python3 lookup.py "obby" --domain Roblox` |
| Java | 88 | `python3 lookup.py "POJO" --domain Java` |
| TypeScript | 33 | `python3 lookup.py "as const" --domain TypeScript` |
| Go | 33 | `python3 lookup.py "comma ok" --domain Go` |
| Kotlin | 26 | `python3 lookup.py "Elvis operator" --domain Kotlin` |

These 350 editorial additions include 45 slang or shorthand entries. Each has a definition, an example, an agent check and a reference. Examples can be fragments that assume surrounding declarations, imports or an engine context. Some illustrate deliberate errors. Check the target version before using a snippet.

## Sources and corrections

See Guide & sources in the site for credits and licenses. Each adapted extract retains its respective source terms. Report errors with an entry ID and a supporting reference.

## Checking the two editions

Run `python3 validate.py` after editing. This offline check compares every entry, the catalog and license notices. It checks unique IDs and HTTPS URL structure. It does not test network availability or factual accuracy.

The first reference audit revised 646 entries, including missing keyword explanations, cross-reference placeholders and examples cut off before a list. The audit used MDN's English sitemap and documentation source, publisher pages, package indexes and Swift documentation anchors. Automated text overlap checks can reveal missing material but cannot prove semantic correctness. Editorial notes and slang are interpretations with links for context.

## Editorial references

The 723 editorial entries include language notes, informal expressions and code review shorthand. Each has a `reference_scope` field. A **topic reference** addresses the main concept. **Background reading** illustrates the mechanism or practice behind an expression, such as the cascade behind “specificity war”. The linked author may use different wording. Examples and agent checks are editorial guidance. Local team conventions take precedence when interpreting review shorthand.

The earlier review of 373 entries revised 100 definitions, 16 agent checks and 22 alias lists. It preserved entry IDs. Searches for “sendable” and “posh” still work under the Rust and PowerShell headings Send and pwsh.
