"""One document per listing, plus the searchable portfolio."""
import json
from pathlib import Path
import re
import shutil
from urllib.parse import urlsplit

from audit import audit
from bookings import validate_bookings
from booking_test import check_bookings
from browser_check import check
from directory import directory
from engagement import PHONES, REELS, COMMENTS
from graphics import favicons
from studio import render
from profiles import validate
from three_build import install, test_models

ROOT = Path(__file__).parent
OUT = ROOT / '_site'


def validate_forms(forms, slugs):
    """Only explicitly approved businesses get a public Formspree ID."""
    if not isinstance(forms, dict) or not forms.keys() <= slugs:
        raise ValueError('Unknown slug in forms.json')
    seen = set()
    for slug, config in forms.items():
        form_id = config['form_id']
        policy = urlsplit(config['privacy_url'])
        if (config.get('approved') is not True
                or not re.fullmatch('[a-zA-Z0-9]{6,32}', form_id)
                or form_id in seen or policy.scheme != 'https'
                or not policy.hostname or policy.username is not None):
            raise ValueError(f'Check approval, recipient and privacy URL for {slug}')
        seen.add(form_id)


def main():
    rows = [r for f in sorted((ROOT/'data').glob('salons-*.json')) for r in json.loads(f.read_text())]
    slugs = {r['slug'] for r in rows}
    assert len(rows) == len(slugs) == 915
    assert all(re.fullmatch('[a-z0-9-]+', slug) for slug in slugs)
    ids = {r['facebook'].split('/')[-1] for r in rows}
    assert set(PHONES) | set(REELS) | set(COMMENTS) <= ids
    forms = json.loads((ROOT/'forms.json').read_text())
    validate_forms(forms, slugs)
    bookings = json.loads((ROOT/'bookings.json').read_text())
    validate_bookings(bookings, slugs)
    check_bookings(rows)
    validate(rows)
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT/'assets', OUT/'assets')
    install(OUT/'assets')
    favicons(OUT)
    for row in rows:
        slug = row['slug']
        folder = OUT/slug
        folder.mkdir()
        page = render(row, forms.get(slug), bookings.get(slug))
        assert page.count('<form ') == page.count('<h1') == page.count('class="showroom"') == 1
        assert ('https://formspree.io/f/' in page) == (slug in forms)
        assert ('tel:+1' in page) == (row['facebook'].split('/')[-1] in PHONES)
        assert page.count('id="story"') == 1
        assert 'noindex' in page and 'booking.html' not in page
        (folder/'index.html').write_text(page, encoding='utf-8')
    (OUT/'index.html').write_text(directory(rows), encoding='utf-8')
    (OUT/'.nojekyll').touch()
    audit(OUT)
    check(OUT)
    test_models(OUT)
    print(f'{len(rows)} single-page sites, {len(forms)} configured forms, {len(bookings)} configured Google booking pages.')


if __name__ == '__main__':
    main()
