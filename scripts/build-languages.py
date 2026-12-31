#!/usr/bin/env python3
"""Build the English, German and French home and game pages from the Turkish ones.

Source: index.html and games, news, support and test pages (Turkish text, translations in data-en / data-de / data-fr) and the texts in
assets/site.js. Output: /en/, /de/, /fr/ with the same paths, plus sitemap.xml. Never edit the output by hand.
  python scripts/build-languages.py          write the pages
  python scripts/build-languages.py --check  exit 1 if a page is out of date
"""
from pathlib import Path
import html, json, re, sys

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://bershagames.github.io'
LANGS = ('en', 'de', 'fr')
PAGES = ['index.html'] + sorted(str(p.relative_to(ROOT)) for p in ROOT.glob('games/*/index.html')) + ['news/index.html', 'support/index.html', 'test/index.html']
DOCS = ['/privacy-policy.html', '/data-deletion.html', '/sizinti/', '/legal/', '/legal/transit-empire-world/']
LABELS = {'Menü': {'en': 'Menu', 'de': 'Menü', 'fr': 'Menu'}, 'Alt menü': {'en': 'Footer menu', 'de': 'Fußmenü', 'fr': 'Menu du bas'}}


def texts():
    out = {}
    for line in (ROOT / 'assets/site.js').read_text(encoding='utf-8').splitlines():
        m = re.match(r'    (tr|en|de|fr): \{(.*)\},$', line)
        if m:
            out[m[1]] = {k: a or b for k, a, b in re.findall(r"(\w+): (?:\"([^\"]*)\"|'([^']*)')", m[2])}
    assert set(out) == {'tr', *LANGS}, 'texts not found in assets/site.js'
    return out


T = texts()


def attr(tag, name):
    m = re.search(rf'\s{name}="([^"]*)"', tag)
    return html.unescape(m[1]) if m else None


def put(tag, name, value):
    new = f' {name}="{html.escape(value)}"'
    return re.sub(rf'\s{name}="[^"]*"', lambda _: new, tag, count=1)


def page(src, path, l):
    s = src

    def text(m):
        key, own = attr(m[1], 'data-t'), attr(m[1], f'data-{l}')
        if key is None and own is None:
            return m[0]
        return f'{m[1]}{html.escape(T[l][key] if key else own, quote=False)}</{m[2]}>'
    s = re.sub(r'(<(\w+)\b[^<>]*>)([^<]*)</\2>', text, s)

    def media(m):
        tag = m[0]
        if attr(tag, 'data-img'):
            img = attr(tag, 'data-img')
            tag = put(tag, 'src', f'/assets/img/{img}-{l if (ROOT / f"assets/img/{img}-{l}.webp").is_file() else "en"}.webp')
        if attr(tag, 'data-alt'):
            tag = put(tag, 'alt', T[l][attr(tag, 'data-alt')])
        if attr(tag, 'data-vid'):
            tag = put(tag, 'poster', f'/assets/video/{attr(tag, "data-vid")}-en.webp')
        return tag
    s = re.sub(r'<(?:img|video)\b[^>]*>', media, s)

    body = re.search(r'<body[^>]*>', s)[0]
    title = f'{attr(body, f"data-title-{l}")} | BERSHA GAMES' if attr(body, f'data-title-{l}') else T[l]['title']
    desc = attr(re.search(r'<meta name="description"[^>]*>', s)[0], f'data-d-{l}')
    assert desc, f'{path}: no {l} description'
    url = f'{SITE}/{l}{path}'
    s = re.sub(r'<title>[^<]*</title>', lambda _: f'<title>{html.escape(title, quote=False)}</title>', s)
    for key, value in (('name="description"', desc), ('property="og:title"', title), ('property="og:description"', desc), ('property="og:url"', url)):
        s, n = re.subn(rf'<meta {key} content="[^"]*"[^>]*>', lambda _: f'<meta {key} content="{html.escape(value)}">', s)
        assert n == 1, (path, key)
    s = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{url}">', s)
    s = s.replace('<html lang="tr">', f'<html lang="{l}">')

    def ld(m):
        d = json.loads(m[1])
        if d.get('description'):
            tr, d['name'] = d['name'], d.get('alternateName', d['name'])
            if 'alternateName' in d:
                d['alternateName'] = tr
            d['url'], d['description'] = url, desc
        for x in d.get('@graph', ()):   # one address for the studio and each game, texts in the language of the page
            kind = x['@type'] if isinstance(x['@type'], str) else x['@type'][0]
            if x.get('description'):
                x['description'] = desc
            if kind == 'VideoGame':
                tr, name = x['name'], x.get('alternateName', x['name'])
                x['name'], x['url'] = name, url
                if 'alternateName' in x:
                    x['alternateName'] = tr
                if 'installUrl' in x:
                    x['installUrl'] += f'&hl={l}'
            elif kind == 'WebPage':
                x.update({'@id': f'{url}#webpage', 'url': url, 'name': title, 'inLanguage': l, 'breadcrumb': {'@id': f'{url}#breadcrumb'}})
            elif kind == 'BreadcrumbList':
                home, game = x['itemListElement']
                x['@id'], home['item'], game['item'], game['name'] = f'{url}#breadcrumb', f'{SITE}/{l}/', url, name
            if 'mainEntityOfPage' in x:
                x['mainEntityOfPage'] = {'@id': f'{url}#webpage'}
        return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

    # links between the home and game pages stay in the language; the language menu keeps its own
    menu = re.search(r'<nav class="langs".*?</nav>', s, re.S)[0]
    s = s.replace(menu, '\0')
    s = re.sub(r'href="/(#[\w-]*|games/[^"]*|(?:news|support|test)/[^"]*)?"', lambda m: f'href="/{l}/{m[1] or ""}"', s)
    s = re.sub(r'(href="[^"]*store/apps/details\?id=[\w.]+)"', rf'\1&amp;hl={l}"', s) if 'data-play' in s else s
    for tr, d in LABELS.items():
        s = s.replace(f'aria-label="{tr}"', f'aria-label="{d[l]}"')
    menu = menu.replace(' aria-current="true"', '').replace(f'data-set="{l}"', f'data-set="{l}" aria-current="true"')
    s = s.replace('\0', menu)

    keep = s.split('<nav class="langs"')[1].split('</nav>')[0]
    s = re.sub(r'\sdata-(?:t|tr|en|de|fr|alt|img|pic|play|title-\w\w|d-\w\w)(?:="[^"]*")?(?=[\s>/])', '', s)
    assert keep in s
    return s.replace('<!doctype html>', '<!doctype html>\n<!-- built by scripts/build-languages.py from the Turkish page: do not edit -->', 1)


def main():
    out = {}
    paths = []
    for p in PAGES:
        src = (ROOT / p).read_text(encoding='utf-8')
        path = '/' + p.removesuffix('index.html')
        paths.append(path)
        for l in LANGS:
            out[f'{l}/{p}'] = page(src, path, l)
    urls = [('' if l == 'tr' else '/' + l) + p for p in paths for l in ('tr', *LANGS)] + DOCS
    out['sitemap.xml'] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n'
    old = [f for f, s in out.items() if not (ROOT / f).is_file() or (ROOT / f).read_text(encoding='utf-8') != s]
    if '--check' in sys.argv:
        print('\n'.join(f'Out of date: {f}' for f in old) or f'{len(out)} built files are up to date.')
        sys.exit(1 if old else 0)
    for f in old:
        (ROOT / f).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / f).write_text(out[f], encoding='utf-8')
    print(f'Wrote {len(old)} of {len(out)} files.')


main()
