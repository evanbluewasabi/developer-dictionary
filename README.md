# Developer Dictionary

Search programming terms, API references, code review shorthand and coding agent vocabulary. Open index.html locally or publish the main branch root through GitHub Pages. Press / to search. Use Entry link to share a definition.

## Machine lookup

Run `python3 lookup.py "RAII" --domain "C++"` or `python3 lookup.py "borrow" --contains`. The helper returns up to five matches. It ranks exact spelling ahead of case variants and primary terms ahead of aliases within each group. No dependencies required beyond Python 3.

The UTF-8 dictionary.jsonl contains a catalog, entry records and license notices. Edit the JSONL, preserve existing IDs and update the catalog count when adding or removing entries. Run `python3 build.py` to refresh the embedded data in `index.html`, then `python3 validate.py`. Commit both editions together.

## Language and platform coverage

The dictionary contains 27,493 entries across 32 topics. For Roblox development, start with **Lua** for shared language concepts, **Luau** for Roblox's scripting language and type system, and **Roblox** for engine APIs and Studio. Standard Lua 5.4 and LuaJIT features may be unavailable in Luau.

The latest expansion adds 7,024 entries. It introduces eight topics and expands every previous topic, including Roblox, Go, JavaScript, Python, Java, Lua and Luau.

| New topic | Entries | Example lookup |
| --- | ---: | --- |
| C | 251 | `python3 lookup.py "array decay" --domain C` |
| PHP | 897 | `python3 lookup.py "spaceship operator" --domain PHP` |
| Ruby | 903 | `python3 lookup.py "bang method" --domain Ruby` |
| SQL | 358 | `python3 lookup.py "join fanout" --domain SQL` |
| Bash | 110 | `python3 lookup.py "UUOC" --domain Bash` |
| Dart | 252 | `python3 lookup.py "null safety" --domain Dart` |
| Elixir | 639 | `python3 lookup.py "pipe operator" --domain Elixir` |
| Julia | 511 | `python3 lookup.py "multiple dispatch" --domain Julia` |

Each new entry has a description, a source or background link and an example or call signature. The 450 original notes include 77 slang and shorthand entries, each with an agent check. The other 6,574 entries adapt reference documentation. SQL examples primarily use PostgreSQL 17. PHP and Roblox API links point to specific revisions of the upstream documentation.

Some examples are fragments that assume declarations, imports or an engine context. Others illustrate deliberate errors or include expected output. In Roblox engine examples, `obj` represents an instance of the named class and argument names stand for values you supply. Check the target version before using a snippet.

## Earlier additions

The previous expansion introduced 350 editorial entries across Lua, Luau, Roblox, Java, TypeScript, Go and Kotlin, including 45 slang and shorthand entries. Try `python3 lookup.py "obby" --domain Roblox` or `python3 lookup.py "POJO" --domain Java`.

## Sources and corrections

See Guide & sources in the site for credits and licenses. Each adapted extract retains its respective source terms. Report errors with an entry ID and a supporting reference.

## Checking the two editions

Run `python3 validate.py` after editing. This offline check compares every entry, the catalog and license notices. It checks unique IDs and HTTPS URL structure. It does not test network availability or factual accuracy.

The first reference audit revised 646 entries, including missing keyword explanations, cross-reference placeholders and examples cut off before a list. The audit used MDN's English sitemap and documentation source, publisher pages, package indexes and Swift documentation anchors. Automated text overlap checks can reveal missing material but cannot prove semantic correctness. Editorial notes and slang are interpretations with links for context.

## Editorial references

The 1,173 editorial entries include language notes, informal expressions and code review shorthand. Each has a `reference_scope` field. A **topic reference** addresses the main concept. **Background reading** illustrates the mechanism or practice behind an expression, such as the cascade behind “specificity war”. The linked author may use different wording. Examples and agent checks are editorial guidance. Local team conventions take precedence when interpreting review shorthand.

The earlier review of 373 entries revised 100 definitions, 16 agent checks and 22 alias lists. It preserved entry IDs. Searches for “sendable” and “posh” still work under the Rust and PowerShell headings Send and pwsh.
