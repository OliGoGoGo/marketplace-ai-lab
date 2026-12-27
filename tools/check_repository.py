"""Offline compatibility checks. Never reads research inputs or uses the network."""
from html.parser import HTMLParser
from pathlib import Path
import json
import subprocess
from urllib.parse import unquote, urlsplit
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        self.links.extend(value for key, value in attrs
                          if key in ('href', 'src') and value)


def main():
    count = 0
    for page in SITE.glob('*.html'):
        parser = Links()
        parser.feed(page.read_text())
        for link in parser.links:
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            path = (SITE / unquote(url.path).lstrip('/') if url.path.startswith('/')
                    else page.parent / unquote(url.path))
            if not path.exists():
                raise ValueError(f'Broken site path: {page.name}: {link}')
            count += 1
    required = ['src/coupon.py', 'tests/test_research.py',
                'coupon/docs/source_manifest.json', 'coupon/reports/metrics.json',
                'coupon/reports/dedup_sensitivity.json', 'notebooks/coupon-colab.ipynb',
                '.github/workflows/research.yml', '.github/workflows/pages.yml',
                '.github/workflows/lab00.yml']
    for name in required:
        if not (ROOT / name).is_file():
            raise ValueError(f'Missing compatibility path: {name}')
    metrics = json.loads((ROOT / 'coupon/reports/metrics.json').read_text())
    published = json.loads((SITE / 'downloads/coupon-metrics.json').read_text())
    if metrics != published:
        raise ValueError('Website metrics differ from research metrics')
    notebook = json.loads((ROOT / 'notebooks/coupon-colab.ipynb').read_text())
    source = ''.join(''.join(cell['source']) for cell in notebook['cells'])
    if '/content/research/olivia-ai-lab' not in source:
        raise ValueError('Review notebook archive root before changing it')
    with zipfile.ZipFile(SITE / 'downloads/coupon-research.zip') as archive:
        if archive.testzip() is not None:
            raise ValueError('Corrupt downloadable archive')
        for path in ['src/coupon.py', 'tests/test_research.py',
                     'coupon/docs/source_manifest.json']:
            if 'olivia-ai-lab/' + path not in archive.namelist():
                raise ValueError(f'Notebook archive lacks {path}')
    forbidden = ('labs/lab-00/data/', 'labs/lab-00/reports/',
                 'labs/lab-00/artifacts/')
    tracked = subprocess.check_output(
        ['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
    if any(path.startswith(forbidden) for path in tracked):
        raise ValueError('LAB-00 private data/output directory is tracked')
    print(f'Compatibility paths, {count} site links, metrics and notebook archive OK')


if __name__ == '__main__':
    main()
