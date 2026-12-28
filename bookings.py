"""Accept only explicit, owner-approved Google appointment booking pages."""
import re
from urllib.parse import urlsplit

def validate_bookings(bookings, slugs):
    if not isinstance(bookings, dict) or not bookings.keys() <= slugs:
        raise ValueError('Unknown slug in bookings.json')
    seen = set()
    for slug, config in bookings.items():
        if not isinstance(config, dict) or config.get('approved') is not True:
            raise ValueError(f'Owner approval required for {slug}')
        url = config.get('booking_url')
        if not isinstance(url, str) or not url.isascii() or any(c.isspace() for c in url):
            raise ValueError(f'Invalid Google booking URL for {slug}')
        p = urlsplit(url)
        valid = (
            p.scheme == 'https' and not p.fragment and
            ((p.netloc == 'calendar.google.com' and
              re.fullmatch(r'/calendar/appointments/schedules/[A-Za-z0-9_-]+/?', p.path)
              and p.query in ('', 'gv=true')) or
             (p.netloc == 'calendar.app.google' and
              re.fullmatch(r'/[A-Za-z0-9_-]+/?', p.path) and not p.query))
        )
        if not valid:
            raise ValueError(f'Use the owner-provided public appointment page for {slug}')
        key = (p.netloc, p.path.rstrip('/'))
        if key in seen:
            raise ValueError(f'Duplicate Google booking page for {slug}')
        seen.add(key)
