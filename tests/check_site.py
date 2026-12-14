from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re

root = Path(__file__).resolve().parents[1]
refs = set()

def add(url):
    parsed = urlsplit(url)
    if not (parsed.scheme or parsed.netloc) and parsed.path:
        refs.add(parsed.path.lstrip('/'))

class Page(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('href', 'src') and value:
                add(value)
            if key == 'srcset' and value:
                for choice in value.split(','):
                    if choice.strip():
                        add(choice.strip().split()[0])

Page().feed((root / 'index.html').read_text(encoding='utf-8'))
assert 'index.html' not in refs
for sheet in root.glob('*.css'):
    for double, single, bare in re.findall(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^\s)]+))\s*\)""", sheet.read_text(encoding='utf-8')):
        add(double or single or bare)
ids = re.findall(r'\["(\d+)"', (root / 'listings.js').read_text(encoding='utf-8'))
assert ids and len(ids) == len(set(ids)), 'Missing or duplicate listing IDs'
refs.update(f'assets/listings/{listing_id}.webp' for listing_id in ids)
missing = sorted(p for p in refs if not (root / p).is_file() or (root / p).stat().st_size == 0)
assert not missing, 'Missing static files: ' + ', '.join(missing)
print(f'Checked {len(refs)} local references, including {len(ids)} listing photos.')
