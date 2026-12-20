"""Check the generated static site without fetching external links."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.headings = 0
        self.title = False
        self.images_without_alt = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'h1':
            self.headings += 1
        if tag == 'title':
            self.title = True
        if tag == 'img' and 'alt' not in attrs:
            self.images_without_alt += 1
        for key in ('href', 'src'):
            if attrs.get(key):
                self.links.append(attrs[key])


root = Path(sys.argv[1] if len(sys.argv) > 1 else '_site').resolve()
prefix = (sys.argv[2] if len(sys.argv) > 2 else '/research').rstrip('/')
pages = {}
errors = []
for path in root.rglob('*.html'):
    parser = Page()
    source = path.read_text()
    parser.feed(source)
    pages[path] = parser
    if parser.headings != 1 or not parser.title or parser.images_without_alt:
        errors.append(f'{path.relative_to(root)}: check title, h1, or image alt attributes')
    if re.search(r'{[{%].*?[%}]}', source):
        errors.append(f'{path.relative_to(root)}: unresolved template syntax')

if not pages:
    errors.append('No built HTML pages found')

for path, page in pages.items():
    for link in page.links:
        url = urlsplit(link)
        if url.scheme or url.netloc:
            continue
        local = unquote(url.path)
        if local.startswith('/'):
            if prefix and local != prefix and not local.startswith(prefix + '/'):
                errors.append(f'{path.relative_to(root)}: missing site prefix in {link}')
                continue
            local = local[len(prefix):].lstrip('/')
            target = root / local
        elif local:
            target = (path.parent / local).resolve()
        else:
            target = path
        if target.is_dir():
            target /= 'index.html'
        if not target.exists():
            errors.append(f'{path.relative_to(root)}: missing target {link}')
        elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            errors.append(f'{path.relative_to(root)}: missing anchor {link}')

if errors:
    print('\n'.join(errors))
    sys.exit(1)
print(f'Checked {len(pages)} HTML pages: local links, assets, anchors, and basic page structure passed.')
