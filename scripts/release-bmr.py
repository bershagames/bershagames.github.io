"""Release day of Block Merge Rush 1.0.19, run ONCE and only when the owner says "yayınla":
news and support answer go from WAITING to the site, the game page gets the new pictures and texts, the policy gets the birthday gift.
Winter event texts are left out after 15 January (the event is over). Afterwards run the builders and checks, then delete this file."""
import datetime
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ('tr', 'en', 'de', 'fr')
NOW = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).date()
WINTER = NOW <= datetime.date(2027, 1, 15)
MONTHS = {12: ('Aralık', 'December', 'Dezember', 'décembre'), 1: ('Ocak', 'January', 'Januar', 'janvier'), 2: ('Şubat', 'February', 'Februar', 'février'), 3: ('Mart', 'March', 'März', 'mars')}
m = MONTHS[NOW.month]


def once(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80])
    return s.replace(a, b)


def tag(name, x):
    return f'<{name} ' + ' '.join(f'data-{l}="{escape(v)}"' for l, v in zip(LANGS, x)) + f'>{escape(x[0], quote=False)}</{name}>'


# news and support
f = ROOT / 'scripts/content.py'
s = f.read_text(encoding='utf-8')
i = s.index("    'bmr 1.0.19': {")
j = s.index('\n    },', i) + 8
b, s = s[i:j], s[:i] + s[j:]
news = b[b.index("'news': ") + 8:b.index("        'faq'")].rstrip().rstrip(',')
when = "('" + "', '".join(f'{x} {NOW.year}' for x in m) + "')"
news = re.sub(r"\('1\.0\.19', DEC,[^\n]*", f"('1.0.19', {when},", news, count=1)
lines = news.replace('\n        ', '\n').split('\n')
lines = [re.sub(r'   # (tablet|only while).*', '', x) for x in lines if WINTER or 'Buz Kristali' not in x]
faq = b[b.index("'faq': ") + 7:b.index("        'page'")].rstrip().rstrip(',')
k = s.index("    'bmr': [\n") + len("    'bmr': [\n")
s = s[:k] + '        ' + '\n'.join(lines) + ',\n' + s[k:]
s = once(s, "    ('cete', (", '    ' + faq + ",\n    ('cete', (")
f.write_text(s, encoding='utf-8')

# policy
f = ROOT / 'scripts/policies.py'
s = once(f.read_text(encoding='utf-8'), 'BMR_BIRTHDAY = False', 'BMR_BIRTHDAY = True')
d = f"('{NOW.day} {m[0]} {NOW.year}', '{m[1]} {NOW.day}, {NOW.year}', '{NOW.day}. {m[2]} {NOW.year}', '{NOW.day} {m[3]} {NOW.year}')"
s = once(s, 'BMR_BIRTHDAY = True\nif BMR_BIRTHDAY:\n', f"BMR_BIRTHDAY = True\nif BMR_BIRTHDAY:\n    BMR['date'] = {d}\n")
f.write_text(s, encoding='utf-8')

# game page
f = ROOT / 'games/block-merge-rush/index.html'
s = f.read_text(encoding='utf-8')
for a, b in (('bmr-harita', 'bmr-lav'), ('bmr-buz', 'bmr-neon'), ('bmr-gunluk', 'bmr-takvim'), ('bmr-menu', 'bmr-menu-119')):
    s = once(s, f'data-img="{a}" data-pic src="/assets/img/{a}-tr.webp"', f'data-img="{b}" data-pic src="/assets/img/{b}-tr.webp"')


def text(s, start, name, x):
    """Replace the whole element whose Turkish text starts so."""
    i = s.index(f'<{name} data-tr="{start}')
    return s[:i] + tag(name, x) + s[s.index(f'</{name}>', i) + len(name) + 3:]


s = text(s, '4 dünyada 60 bölümle', 'p', (
    '4 dünyada 60 bölümle başla. Sonra Lav Vadisi ve Neon Okyanus gibi 8 yeni dünyada bölümler hiç bitmez. Her bölümde blokların sırası bellidir; şans değil, plan kazandırır.',
    'Start with 60 levels in 4 worlds. After that, 8 new worlds such as Lava Valley and Neon Ocean keep the levels coming. The order of blocks is fixed in every level, so planning wins, not luck.',
    'Beginne mit 60 Leveln in 4 Welten. Danach gehen die Level in 8 neuen Welten weiter, darunter ein Lavatal und ein Neon-Ozean. Die Reihenfolge der Blöcke steht in jedem Level fest: Es zählt der Plan, nicht das Glück.',
    'Commence par 60 niveaux dans 4 mondes. Ensuite, 8 nouveaux mondes, dont une vallée de lave et un océan néon, prolongent le jeu sans fin. L’ordre des blocs est fixe : c’est le plan qui gagne, pas la chance.'))
s = text(s, 'Her gün yeni bir bulmaca', 'span', (
    'Her gün yeni bir bulmaca, herkes için aynı. Kaçırdığın günü takvimden oyna.', 'A new puzzle every day, the same for everyone. Play missed days from the calendar.',
    'Jeden Tag ein neues Rätsel, für alle dasselbe. Verpasste Tage holst du im Kalender nach.', 'Une nouvelle énigme chaque jour, la même pour tous. Rattrape les jours manqués dans le calendrier.'))
if WINTER:
    pic = lambda n: f'<img data-img="{n}" data-pic src="/assets/img/{n}-tr.webp" alt="" width="640" height="1351" loading="lazy">'
    s = once(s, '<section class="gfeat themes">', '<section class="gfeat"><div class="gpic fan duo">' + pic('bmr-kis') + pic('bmr-buzblok') + '</div><div>'
             + tag('h2', ('Kış etkinliği sürüyor', 'The winter event is on', 'Das Winter-Event läuft', 'L’événement d’hiver est en cours'))
             + tag('p', ('Oynadıkça kar tanesi topla; Kar Taneli Blok Çerçevesi’ni ve Buz Kristali Blokları’nı kazan. Etkinlik 15 Ocak’ta bitiyor.',
                         'Collect snowflakes as you play and win the Snowflake Block Border and Ice Crystal Blocks. The event ends on January 15.',
                         'Sammle beim Spielen Schneeflocken und gewinne den Schneeflocken-Blockrahmen und die Eiskristall-Blöcke. Das Event endet am 15. Januar.',
                         'Récolte des flocons en jouant et gagne la bordure à flocons et les blocs de cristal de glace. L’événement se termine le 15 janvier.'))
             + '</div></section>\n<section class="gfeat themes">')
f.write_text(s, encoding='utf-8')
print('Block Merge Rush 1.0.19 opened, winter event', 'included.' if WINTER else 'left out.')
