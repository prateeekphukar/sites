"""Offline regression checks; fixture URLs are never visited."""
from bookings import validate_bookings
from studio import render
from html.parser import HTMLParser

TEST_URL='https://calendar.google.com/calendar/appointments/schedules/TEST_ONLY'
SHORT_URL='https://calendar.app.google/TEST_ONLY'

class Preview(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links=[]
        self.forms=[]
        self.feed(html)
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if tag=='a': self.links.append(attrs)
        if tag=='form': self.forms.append(attrs)

def check_bookings(rows):
    row, other = rows[0], rows[1]
    slug, second = row['slug'], other['slug']
    slugs={r['slug'] for r in rows}
    for url in (TEST_URL, SHORT_URL, TEST_URL+'?gv=true'):
        cfg={'approved':True,'booking_url':url}
        validate_bookings({slug:cfg},slugs)
        p=Preview(render(row,booking=cfg))
        link=[a for a in p.links if a.get('href')==url]
        assert len(link)==1 and link[0]['target']=='_blank'
        assert 'noopener' in link[0]['rel'] and 'noreferrer' in link[0]['rel']
        assert 'btn primary'==link[0]['class']
        assert len(p.forms)==1 and p.forms[0]['data-endpoint']==''
        assert not any(a.get('href')==url for a in Preview(render(other)).links)
        # Live inquiry delivery and external scheduling remain independent.
        f=Preview(render(row,{'form_id':'testonly','privacy_url':'https://example.org'},cfg))
        assert f.forms[0]['data-endpoint']=='https://formspree.io/f/testonly'
    default=Preview(render(row))
    assert any(a.get('data-mode')=='appointment' and a.get('href')=='#book' for a in default.links)
    assert len(default.forms)==1 and default.forms[0]['data-endpoint']==''
    for url in ['http://calendar.google.com/calendar/appointments/schedules/TEST_ONLY',
                'https://calendar.google.com.evil.example/calendar/appointments/schedules/TEST_ONLY',
                'https://calendar.google.com@evil.example/calendar/appointments/schedules/TEST_ONLY',
                'https://calendar.google.com/calendar/u/0/r',
                'https://calendar.app.google/TEST_ONLY?redirect=evil',
                'https://calendar.google.com/calendar/appointments/schedules/TEST_ONLY#fake',
                'javascript:alert(1)','https://calendar.app.google/TEST_ONLY\n']:
        try: validate_bookings({slug:{'approved':True,'booking_url':url}},slugs)
        except ValueError: pass
        else: raise AssertionError('Unsafe URL accepted')
    for bad in [{slug:{'approved':False,'booking_url':TEST_URL}},
                {slug:{'approved':True}},
                {'unknown':{'approved':True,'booking_url':TEST_URL}},
                {slug:{'approved':True,'booking_url':TEST_URL},second:{'approved':True,'booking_url':TEST_URL+'?gv=true'}}]:
        try: validate_bookings(bad,slugs)
        except ValueError: pass
        else: raise AssertionError('Bad booking configuration accepted')
    print('Google booking integration: 3 valid URL variants; 8 unsafe URLs and 4 invalid configs rejected; default and configured rendering, separate inquiry routing, and isolated salon checked.')
