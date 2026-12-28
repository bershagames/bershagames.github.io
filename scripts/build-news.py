#!/usr/bin/env python3
"""Build the Turkish news and support pages and the news block of the home page from scripts/content.py.
  python scripts/build-news.py          write (then run build-languages.py for /en/, /de/, /fr/)
  python scripts/build-news.py --check  exit 1 if a page is out of date
"""
from pathlib import Path
import html, re, sys
from content import FAQ, GAMES, H, IN_FORM, N, NEWS, TOPICS

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://bershagames.github.io'
LANGS = ('tr', 'en', 'de', 'fr')
q = lambda s: html.escape(s, quote=True)
q0 = lambda s: html.escape(s, quote=False)


def t(tag, text, attrs=''):
    """An element whose text exists in the four languages."""
    assert len(text) == 4 and all(text), text
    return f'<{tag}{" " + attrs if attrs else ""} ' + ' '.join(f'data-{l}="{q(x)}"' for l, x in zip(LANGS, text)) + f'>{q0(text[0])}</{tag}>'


def name(tag, n):
    if n[0] != '@':
        return f'<{tag}>{n}</{tag}>'
    return f'<{tag} data-t="{n[1:]}">{key("tr", n[1:])}</{tag}>'


def key(l, k):
    line = re.search(rf'^    {l}: \{{(.*)\}},$', (ROOT / 'assets/site.js').read_text(encoding='utf-8'), re.M)[1]
    m = re.search(rf"\b{k}: (?:\"([^\"]*)\"|'([^']*)')", line)
    return m[1] or m[2]


def shell(path, title, desc, cls, body):
    """Head, header and footer come from the test page, so every page keeps the same frame."""
    s = (ROOT / 'test/index.html').read_text(encoding='utf-8')
    head, rest = s.split('<main id="content">')
    foot = rest.split('</main>')[1]
    head = head.replace('/test/', path)
    head = re.sub(r'<title>[^<]*</title>', lambda _: f'<title>{q0(title[0])} | BERSHA GAMES</title>', head)
    d = ' '.join(f'data-d-{l}="{q(x)}"' for l, x in list(zip(LANGS, desc))[1:])
    head = re.sub(r'<meta name="description"[^>]*>', lambda _: f'<meta name="description" content="{q(desc[0])}" {d}>', head)
    head = re.sub(r'<meta property="og:title"[^>]*>', lambda _: f'<meta property="og:title" content="{q(title[0])} | BERSHA GAMES">', head)
    head = re.sub(r'<meta property="og:description"[^>]*>', lambda _: f'<meta property="og:description" content="{q(desc[0])}">', head)
    head = re.sub(r'<body[^>]*>', lambda _: f'<body class="gp {cls}" ' + ' '.join(f'data-title-{l}="{q(x)}"' for l, x in zip(LANGS, title)) + '>', head)
    head = head.replace('<!doctype html>', '<!doctype html>\n<!-- built by scripts/build-news.py from scripts/content.py: do not edit -->', 1)
    return f'{head}<main id="content">{body}</main>{foot}'


def entry(e, h):
    v, when, title, items = e
    return f'<article>{t(h, title)}<p class="ver"><b>{v}</b>{t("span", when)}</p><ul>' + ''.join(t('li', i) for i in items) + '</ul></article>'


def st(state):
    if isinstance(state, tuple):
        return t('p', state, 'class="state"')
    return f'<p class="state" data-t="{state}">{key("tr", state)}</p>'


def news():
    out = f'<section class="nhead">{t("h1", N["title"])}{t("p", N["lead"], "class=\"lead\"")}</section>'
    for k, icon, n, state, page in GAMES:
        new, *old = NEWS[k]
        out += (f'<section class="ngame n-{k}" id="{k}"><div class="nid"><img src="/assets/img/{icon}.webp" alt="" width="88" height="88"><div>{name("h2", n)}'
                f'{st(state)}<a href="{page}" data-t="more">{key("tr", "more")}</a></div></div><div class="nlist">{entry(new, "h3")}'
                + (f'<details><summary>{t("span", N["older"])}</summary>' + ''.join(entry(e, 'h3') for e in old) + '</details>' if old else '') + '</div></section>')
    return shell('/news/', N['title'], N['desc'], 'gp-news', out)


def block():
    out = f'<section class="band fresh" id="news">{t("h2", N["home"])}<ul>'
    for k, icon, n, _, _ in GAMES:
        v, when, title, items = NEWS[k][0]
        out += f'<li class="n-{k}"><a href="/news/#{k}"><img src="/assets/img/{icon}.webp" alt="" width="56" height="56"><span>{name("small", n)}{t("b", title)}<span class="ver"><b>{v}</b>{t("span", when)}</span></span></a></li>'
    return out + f'</ul>{t("a", N["all"], "class=\"nall\" href=\"/news/\"")}</section>'


def support():
    faq = ''
    for i, qu, paras, link in FAQ:
        faq += f'<details id="{i}"><summary>{t("span", qu)}</summary><div>' + ''.join(t('p', p) for p in paras) + (t('a', link[1], f'href="{link[0]}"') if link else '') + '</div></details>'
    err = lambda k: t('p', H['e_' + k], f'class="err" id="e-{k}" role="alert" hidden')
    opts = ''.join((f'<option value="{k}">{n}</option>' if n[0] != '@' else f'<option value="{k}" data-t="{n[1:]}">{key("tr", n[1:])}</option>') for k, _, n, _, _ in GAMES if k in IN_FORM) + t('option', H['other'], 'value="diger"')
    topics = ''.join(t('option', x, f'value="{k}"') for k, x in TOPICS)
    endpoint = re.search(r'data-endpoint="([^"]+)"', (ROOT / 'test/index.html').read_text(encoding='utf-8'))[1]
    form = (f'<form data-help data-endpoint="{endpoint}" novalidate>{t("h2", H["form"])}'
            f'{t("label", H["game"], "for=\"oyun\"")}<select id="oyun" name="oyun" aria-describedby="e-oyun" required>{t("option", H["choose"], "value=\"\"")}{opts}</select>{err("oyun")}'
            f'{t("label", H["topic"], "for=\"konu\"")}<select id="konu" name="konu" aria-describedby="e-konu" required>{t("option", H["choose"], "value=\"\"")}{topics}</select>{err("konu")}'
            f'{t("label", H["text"], "for=\"mesaj\"")}<textarea id="mesaj" name="mesaj" rows="6" maxlength="2000" aria-describedby="e-mesaj h-mesaj" required></textarea>{err("mesaj")}{t("p", H["texthint"], "class=\"hint\" id=\"h-mesaj\"")}'
            f'{t("label", H["mail"], "for=\"mail\"")}<input id="mail" name="mail" type="email" maxlength="120" autocomplete="email" inputmode="email" placeholder="name@gmail.com" aria-describedby="e-mail h-mail" required>{err("mail")}{t("p", H["use"], "class=\"hint\" id=\"h-mail\"")}'
            f'<p class="web" aria-hidden="true"><input name="web" type="text" tabindex="-1" autocomplete="off"></p>{t("button", H["send"], "class=\"gjoin\" type=\"submit\"")}{t("p", H["wait"], "class=\"wait\" role=\"status\" hidden")}'
            f'<div class="sent" tabindex="-1" hidden>{t("h2", H["ok"])}{t("p", H["oktext"])}</div><div class="after" role="status" hidden>{t("p", H["fail"])}<pre></pre>{t("button", H["copy"], "type=\"button\" class=\"copy\"")}{t("span", H["copied"], "class=\"done\" hidden")}</div></form>')
    return shell('/support/', H['title'], H['desc'], 'gp-test', f'<section class="nhead">{t("h1", H["title"])}{t("p", H["lead"], "class=\"lead\"")}</section><section class="tform help"><div class="faq">{t("h2", H["faq"])}{faq}</div>{form}</section>')


def main():
    home = (ROOT / 'index.html').read_text(encoding='utf-8')
    home, n = re.subn(r'<!-- news -->.*?<!-- /news -->', lambda _: f'<!-- news -->{block()}<!-- /news -->', home, flags=re.S)
    assert n == 1, 'news block not found in index.html'
    out = {'news/index.html': news(), 'support/index.html': support(), 'index.html': home}
    old = [f for f, s in out.items() if not (ROOT / f).is_file() or (ROOT / f).read_text(encoding='utf-8') != s]
    if '--check' in sys.argv:
        print('\n'.join(f'Out of date: {f}' for f in old) or f'{len(out)} news and support files are up to date.')
        sys.exit(1 if old else 0)
    for f in old:
        (ROOT / f).parent.mkdir(exist_ok=True)
        (ROOT / f).write_text(out[f], encoding='utf-8')
    print(f'Wrote {len(old)} of {len(out)} files.')


main()
