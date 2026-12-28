"""Run with Python 3 to verify both editions locally."""
import json
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).parent
page = (root / 'index.html').read_text(encoding='utf-8')
catalog, entries, licenses = json.loads(page.split('id="data">', 1)[1].split('</script>', 1)[0])
seen = set()
with (root / 'dictionary.jsonl').open(encoding='utf-8') as stream:
    if json.loads(next(stream)) != catalog or len(entries) != catalog['entries']:
        raise ValueError('Catalog mismatch')
    for line, entry in enumerate(entries, 2):
        url = urlsplit(entry['source'])
        if (json.loads(next(stream)) != dict(type='entry', **entry)
                or not entry['term'].strip() or not entry['definition'].strip()
                or entry['id'] in seen or entry['domain'] not in catalog['contexts']
                or entry['credit'] not in catalog['credits']
                or url.scheme != 'https' or not url.hostname):
            raise ValueError(f'Invalid or mismatched entry on line {line}')
        if entry['credit'] == 'Editorial':
            if entry.get('reference_scope') not in ('topic', 'background') or not entry['agent_note'].strip():
                raise ValueError(f'Incomplete editorial record on line {line}')
        seen.add(entry['id'])
    if json.loads(next(stream)) != dict(type='notices', licenses=licenses) or stream.read().strip():
        raise ValueError('License mismatch or extra records')
print(f'{len(seen):,} matching records with unique IDs and HTTPS source URLs')
