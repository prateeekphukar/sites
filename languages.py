"""Localized labels live in the document. Changing language preserves user input."""
from html import escape


def translator(row):
    french = row['state'] in ('LA', 'ME')

    def label(en, es, fr):
        alt = f' data-fr="{escape(fr)}"' if french else ''
        return f'<span data-es="{escape(es)}"{alt}>{escape(en)}</span>'

    return label


def switcher(row):
    fr = '<option value="fr">Français</option>' if row['state'] in ('LA', 'ME') else ''
    return f'''<select id="language" aria-label="Language / Idioma / Langue" hidden>
    <option value="en">English</option><option value="es">Español</option>{fr}</select>'''
