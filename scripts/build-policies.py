#!/usr/bin/env python3
"""Build the three privacy policies, the data deletion page and the policy list from scripts/policies.py.
  python scripts/build-policies.py          write the pages
  python scripts/build-policies.py --check  exit 1 if a page is out of date
"""
from pathlib import Path
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import policies as P

ROOT = Path(__file__).resolve().parents[1]
L = ('tr', 'en', 'de', 'fr')
SITE = 'https://bershagames.github.io'
ARROW = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5m7-7-7 7 7 7"/></svg>'
BACK = f'<a class="back" href="/">{ARROW}<span data-t="home">Ana sayfa</span></a>'
W = {
    'policy': ('{} gizlilik politikası', '{} privacy policy', '{}: Datenschutzerklärung', '{} : politique de confidentialité'),
    'short': ('Kısaca', 'In short', 'Kurz gesagt', 'En bref'),
    'toc': ('Başlıklar', 'Contents', 'Inhalt', 'Sommaire'),
    'updated': ('Son güncelleme', 'Last updated', 'Zuletzt aktualisiert', 'Dernière mise à jour'),
    'del': ('Verilerini silme', 'Delete your data', 'Deine Daten löschen', 'Supprimer tes données'),
    'delsub': ('Hangi oyunun verilerini silmek istiyorsun? BERSHA GAMES oyunlarının hepsi için adımlar burada.', 'Which game’s data do you want to delete? The steps for every BERSHA GAMES game are here.', 'Die Daten welches Spiels möchtest du löschen? Hier stehen die Schritte für alle Spiele von BERSHA GAMES.', 'De quel jeu veux-tu supprimer les données ? Voici les étapes pour tous les jeux de BERSHA GAMES.'),
    'full': ('Gizlilik politikasının tamamı', 'Full privacy policy', 'Vollständige Datenschutzerklärung', 'Politique de confidentialité complète'),
    'list': ('Gizlilik politikaları', 'Privacy policies', 'Datenschutzerklärungen', 'Politiques de confidentialité'),
    'listsub': ('Hangi oyunun politikasını okumak istiyorsun? Hepsi aynı başlıkları aynı sırayla kullanır.', 'Which game’s policy would you like to read? They all use the same headings in the same order.', 'Zu welchem Spiel möchtest du die Erklärung lesen? Alle haben dieselben Überschriften in derselben Reihenfolge.', 'De quel jeu veux-tu lire la politique ? Toutes suivent les mêmes titres dans le même ordre.'),
    'p': ('Gizlilik politikası', 'Privacy policy', 'Datenschutzerklärung', 'Politique de confidentialité'),
    'd': ('Veri silme', 'Data deletion', 'Daten löschen', 'Suppression des données'),
    'site': ('Bu web sitesi', 'This website', 'Diese Website', 'Ce site web'),
}
GH = '<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">{}</a>'
WEB = P.ul(
    ('<b>Barındırma:</b> siteyi GitHub Pages barındırır. GitHub, güvenlik için ziyaretçilerin IP adresini kaydeder. ' + GH.format('GitHub gizlilik bildirimi'),
     '<b>Hosting:</b> GitHub Pages hosts this site. GitHub records visitors’ IP addresses for security. ' + GH.format('GitHub privacy statement'),
     '<b>Hosting:</b> Die Website liegt bei GitHub Pages. GitHub speichert aus Sicherheitsgründen die IP-Adressen der Besucher. ' + GH.format('Datenschutzhinweis von GitHub'),
     '<b>Hébergement :</b> le site est hébergé par GitHub Pages. GitHub enregistre l’adresse IP des visiteurs pour des raisons de sécurité. ' + GH.format('Déclaration de confidentialité de GitHub')),
    ('<b>Dil seçimin:</b> yalnızca tarayıcında saklanır. Site reklam ya da ziyaretçi takibi kullanmaz.', '<b>Your language:</b> stored only in your browser. The site uses no ads and no visitor tracking.',
     '<b>Deine Sprache:</b> wird nur in deinem Browser gespeichert. Die Website nutzt weder Werbung noch Besucher-Tracking.', '<b>Ta langue :</b> enregistrée uniquement dans ton navigateur. Le site n’utilise ni publicité ni suivi des visiteurs.'),
    ('<b>Teste katılım formu:</b> yazdığın e-posta adresi, seçtiğin oyunlar ve sayfanın dili Google (Apps Script ve Gmail) üzerinden bize e-posta olarak gelir. Seni teste eklemek ve hazır olunca testçilere özel hediye kodunu göndermek için kullanır, adresi Google Play Console’daki test listesine yazarız.',
     '<b>Test sign-up form:</b> the email address you enter, the games you pick and the page language reach us by email through Google (Apps Script and Gmail). We use them to add you to the test and, once it is ready, to send you the tester gift code, and enter the address in the tester list in Google Play Console.',
     '<b>Testanmeldung:</b> Deine E-Mail-Adresse, die gewählten Spiele und die Sprache der Seite erreichen uns per E-Mail über Google (Apps Script und Gmail). Wir nutzen sie, um dich zum Test hinzuzufügen und dir den Code des Testergeschenks zu schicken, sobald es fertig ist, und tragen die Adresse in die Testliste der Google Play Console ein.',
     '<b>Formulaire de test :</b> l’adresse e-mail saisie, les jeux choisis et la langue de la page nous arrivent par e-mail via Google (Apps Script et Gmail). Ils servent à t’ajouter au test et à t’envoyer le code cadeau des testeurs quand il sera prêt, et l’adresse est inscrite dans la liste de testeurs de la Google Play Console.'),
    ('<b>Formların kopyası:</b> destek ve test formlarında yazdıkların ayrıca kendi sunucumuzda (Google Cloud, Belçika; veritabanı Neon, Frankfurt) durur. Mesajın sonuçlandıktan en geç 180 gün sonra, her durumda bir yıl içinde silinir.',
     '<b>Copy of the forms:</b> what you enter in the support and test forms is also kept on our own server (Google Cloud, Belgium; database at Neon, Frankfurt). It is deleted no later than 180 days after your message is settled, and within a year in any case.',
     '<b>Kopie der Formulare:</b> Deine Angaben in den Support- und Testformularen liegen auch auf unserem eigenen Server (Google Cloud, Belgien; Datenbank bei Neon, Frankfurt). Sie werden spätestens 180 Tage nach Erledigung und in jedem Fall innerhalb eines Jahres gelöscht.',
     '<b>Copie des formulaires :</b> ce que tu saisis dans les formulaires d’assistance et de test est aussi conservé sur notre propre serveur (Google Cloud, Belgique ; base de données chez Neon, Francfort). C’est supprimé au plus tard 180 jours après le traitement de ton message, et dans tous les cas en moins d’un an.'),
    ('<b>E-posta:</b> bize yazarsan adresini ve mesajını sana cevap vermek için kullanırız. Test başvurunu ya da mesajını silmemizi istersen ' + P.MAIL + ' adresine yaz.',
     '<b>Email:</b> if you write to us, we use your address and message to reply. To have your test request or message deleted, write to ' + P.MAIL + '.',
     '<b>E-Mail:</b> Schreibst du uns, nutzen wir Adresse und Nachricht, um dir zu antworten. Soll deine Testanmeldung oder Nachricht gelöscht werden, schreib an ' + P.MAIL + '.',
     '<b>E-mail :</b> si tu nous écris, nous utilisons ton adresse et ton message pour te répondre. Pour faire supprimer ta demande de test ou ton message, écris à ' + P.MAIL + '.'))
# old addresses that other pages, stores and app versions may still point at
ANCHORS = {'transit-empire-world': {'tr': {3: 'test', 8: 'r75', 12: 'hesap-silme'}, 'en': {3: 'en-test', 8: 'en-r75', 12: 'en-delete'}, 'de': {3: 'de-test', 8: 'de-r75'}, 'fr': {3: 'fr-test', 8: 'fr-r75'}}}


def shell(title, desc, url, main):
    langs = ''.join(f'<button type="button" data-set="{l}" lang="{l}" aria-pressed="{"true" if l == "tr" else "false"}">{l.upper()}</button>' for l in L)
    return f'''<!doctype html>
<!-- built by scripts/build-policies.py from scripts/policies.py: do not edit -->
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0c0628"><title>{title} | BERSHA GAMES</title><meta name="description" content="{desc}"><link rel="canonical" href="{SITE}{url}"><link rel="stylesheet" href="/assets/site.css?v=20"><script src="/assets/site.js?v=20" defer></script><link rel="icon" type="image/svg+xml" href="/assets/img/favicon.svg"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png"></head>
<body><a class="skip" href="#content" data-t="skip">İçeriğe geç</a><header class="top"><a class="brand" href="/" aria-label="BERSHA GAMES"><img src="/assets/img/logo.svg" alt="" width="38" height="39"><div>BERSHA<span>GAMES</span></div></a><div class="langs" role="group" aria-label="Dil / Language">{langs}</div></header>
<main id="content" class="doc">{main}</main>
<footer class="foot"><p>© 2026 BERSHA GAMES. <span data-t="rights">Tüm hakları saklıdır.</span></p><nav aria-label="Alt menü"><a href="/support/" data-own="/support/" data-t="help">Destek</a><a href="/legal/" data-t="privacy">Gizlilik politikası</a><a href="/data-deletion.html" data-t="del">Veri silme</a><a href="mailto:bershagames@gmail.com">bershagames@gmail.com</a></nav></footer></body></html>
'''


def each(f):
    return '\n'.join(f'<section lang="{l}" data-lang="{l}"{"" if l == "tr" else " hidden"}>{f(i, l)}</section>' for i, l in enumerate(L))


def nav(more=True):
    return f'<nav class="docnav" aria-label="Sayfa">{BACK}' + ('<a href="/legal/" data-t="allPol">Tüm gizlilik politikaları</a>' if more else '') + '</nav>\n'


END = f'\n<nav class="docnav end" aria-label="Sayfa">{BACK}<a href="/legal/" data-t="allPol">Tüm gizlilik politikaları</a></nav>'


def policy(g):
    secs = P.sections(g)

    def body(i, l):
        pre = '' if l == 'tr' else l + '-'
        toc = ''.join(f'<li><a href="#{pre}{n}">{h[i]}</a></li>' for n, h in enumerate(P.HEADS, 1))
        out = f'<header class="polhead"><img src="/assets/img/{g["icon"]}.webp" alt="" width="76" height="76"><div><h1>{W["policy"][i].format(g["name"][i])}</h1><p class="muted">{W["updated"][i]}: {g.get("date", P.DATE)[i]} · {g["scope"][i]}</p></div></header>'
        out += f'<div class="short"><h2>{W["short"][i]}</h2>{g["short"][i]}</div><details class="toc"><summary>{W["toc"][i]}</summary><ol>{toc}</ol></details>'
        for n, (h, s) in enumerate(zip(P.HEADS, secs), 1):
            old = ANCHORS.get(g['page'], {}).get(l, {}).get(n)
            old = f'<span id="{old}"></span>' if old else ''
            if n == 12:
                old += f'<span id="{pre}silme" data-del></span>'
            out += f'\n<h2 id="{pre}{n}">{old}{n}. {h[i]}</h2>{s[i]}'
        return out
    t = W['policy'][0].format(g['name'][0])
    return shell(t, f'{t}: hangi veriler neden kullanılıyor, nasıl silinir.', g['url'], nav() + each(body) + END)


def deletion():
    def body(i, l):
        pre = '' if l == 'tr' else l + '-'
        out = f'<h1>{W["del"][i]}</h1><p class="muted">{W["delsub"][i]}</p>'
        for g in P.GAMES:
            out += f'\n<article class="delgame" id="{pre}{g["page"]}"><header class="polhead"><img src="/assets/img/{g["icon"]}.webp" alt="" width="60" height="60"><h2>{g["name"][i]}</h2></header>{g["delete"][i]}<p><a href="{g["url"]}">{W["full"][i]}</a></p></article>'
        return out
    return shell('Verilerini silme', 'Block Merge Rush, Sızıntı ve Transit Empire: World verilerini silme adımları.', '/data-deletion.html', nav() + each(body) + END)


def hub():
    def body(i, l):
        rows = ''.join(f'<li><img src="/assets/img/{g["icon"]}.webp" alt="" width="68" height="68" loading="lazy"><div><h2>{g["name"][i]}</h2><p><a href="{g["url"]}">{W["p"][i]}</a><a href="{g["url"]}#{"" if l == "tr" else l + "-"}silme">{W["d"][i]}</a></p></div></li>' for g in P.GAMES)
        return f'<h1>{W["list"][i]}</h1><p class="muted">{W["listsub"][i]}</p><ul class="pols">{rows}</ul><h2>{W["site"][i]}</h2>{WEB[i]}'
    return shell('Gizlilik politikaları', 'BERSHA GAMES oyunlarının ve web sitesinin gizlilik politikaları.', '/legal/', nav(False) + each(body) + f'<nav class="docnav end" aria-label="Sayfa">{BACK}</nav>')


out = {g['file']: policy(g) for g in P.GAMES} | {'data-deletion.html': deletion(), 'legal/index.html': hub()}
old = [f for f, s in out.items() if (ROOT / f).read_text(encoding='utf-8') != s]
if '--check' in sys.argv:
    print('\n'.join(f'Out of date: {f}' for f in old) or f'{len(out)} policy pages are up to date.')
    sys.exit(1 if old else 0)
for f in old:
    (ROOT / f).write_text(out[f], encoding='utf-8')
print(f'Wrote {len(old)} of {len(out)} policy pages.')
