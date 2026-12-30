/* Languages. Home and game pages: one address per language (/, /en/, /de/, /fr/), built from the Turkish pages and the texts below
   by scripts/build-languages.py; run it after every change here or in a Turkish page. Documents: one address, switched in place. */
(() => {
  'use strict';
  const T = {
    tr: { menu: "Menü", rights: "Tüm hakları saklıdır.", news: "Yenilikler", help: "Destek", close: "Kapat", also: "Bu sayfa Türkçe de var", vPause: "Videoyu durdur", vPlay: "Videoyu oynat", more: "Oyunu incele", home: "Ana sayfa", allPol: "Tüm gizlilik politikaları", title: 'BERSHA GAMES | Bağımsız oyun stüdyosu', v1: 'Birleştir.', v2: 'Sız.', v3: 'Kur.', v4: 'Saklan.', blVerb: 'BLACKLINE, PC’de yakında', studio: 'BERSHA GAMES bağımsız bir oyun stüdyosu. Bulmaca, strateji ve simülasyon oyunları yapıyoruz.', live: 'Android, yayında', lead: 'Aynı blokları birleştir, sayıları büyüt, rekorunu kır. Bulmacalar, meyveler ve daha fazlası tek oyunda.', get: 'Google Play’den', install: 'Ücretsiz indir', free: 'Android için. Uygulama içi satın alma ve reklam içerir.', privacy: 'Gizlilik politikası', del: 'Veri silme', docs: 'Yasal belgeler', skip: 'İçeriğe geç', a1: 'Klasik modda dolu bir oyun tahtası', a2: 'Meyve Füzyonu modu', a3: 'Bulmaca modunun ilk bölümü', games: "Oyunlarımız", aboutNav: "Biz kimiz", gamesSub: "Block Merge Rush yayında. Sızıntı ve Transit Empire Android’de kapalı testte; denemek istersen kısa formu doldur, seni test listesine ekleyelim. BLACKLINE ise PC için yolda.", closed: "Android, kapalı testte", join: "Teste katıl", szName: "Sızıntı: Hacker Hayatı", szText: "Helios ailenin evine el koydu. Elinde bir bodrum odası ve ikinci el bir bilgisayar var. Şehre sız, para kazan, evini geri al.", sz1: "5 şehirde 44 hikâye görevi ve iki farklı son", sz2: "Kasa açmadan polisten kaçmaya 12 mini oyun", sz3: "İnternetsiz oynanır, Türkçe ve İngilizce", szAlt: "Sızıntı: gece vakti Nova Liman şehri", twName: "Transit Empire: World", twText: "Gerçek bir şehirde tek otobüsle başla. Hat aç, bilet fiyatını belirle, küresel bir ulaşım şirketi kur.", tw1: "12.507 gerçek şehirli dünya haritası", tw2: "Otobüsten hızlı trene, feribottan kargo uçağına 9 ulaşım türü", tw3: "Türkçe ve İngilizce", twAlt: "Transit Empire: World: Türkiye haritasında otobüs, tren ve uçak hatları", about: "BERSHA GAMES kimdir?", aboutText: "BERSHA GAMES, mobil ve PC için oyun geliştiren bağımsız bir stüdyo. Bulmaca, strateji ve simülasyon oyunları yapıyoruz. Yeni oyunlarımızı ve geliştirme sürecini Instagram ve TikTok’ta paylaşıyoruz.", contact: "Bize ulaş", mail: "E-posta" },
    en: { menu: "Menu", rights: "All rights reserved.", news: "What’s new", help: "Support", close: "Close", also: "This page is also in English", vPause: "Pause video", vPlay: "Play video", more: "See the game", home: "Home", allPol: "All privacy policies", title: 'BERSHA GAMES | Independent game studio', v1: 'Merge.', v2: 'Hack.', v3: 'Build.', v4: 'Hide.', blVerb: 'BLACKLINE, coming to PC', studio: 'BERSHA GAMES is an independent game studio. We make puzzle, strategy and simulation games.', live: 'Android, out now', lead: 'Merge matching blocks, grow the numbers and beat your record. Puzzles, fruits and more in one game.', get: 'Get it on Google Play', install: 'Download free', free: 'For Android. Contains in-app purchases and ads.', privacy: 'Privacy policy', del: 'Data deletion', docs: 'Legal documents', skip: 'Skip to content', a1: 'A full board in Classic mode', a2: 'Fruit Fusion mode', a3: 'The first level of Puzzle mode', games: "Our games", aboutNav: "About us", gamesSub: "Block Merge Rush is out now. Sizinti and Transit Empire are in closed testing on Android. Want to try them? Fill in the short form and we will add you to the test list. BLACKLINE is on its way to PC.", closed: "Android, closed test", join: "Join the test", szName: "Sizinti: Hacker Life", szText: "Helios seized your family home. All you have is a basement room and a second-hand computer. Hack the city, earn money and take the house back.", sz1: "44 story missions in 5 cities, with two endings", sz2: "12 mini games, from safe cracking to police chases", sz3: "Plays offline, in English and Turkish", szAlt: "Sizinti: the city of Nova Harbour at night", twName: "Transit Empire: World", twText: "Start with one bus in a real city. Open routes, set ticket prices and build a global transport company.", tw1: "A world map with 12,507 real cities", tw2: "9 ways to travel, from buses and high-speed trains to ferries and cargo planes", tw3: "In English and Turkish", twAlt: "Transit Empire: World: bus, rail and air routes on the map of Turkey", about: "Who is BERSHA GAMES?", aboutText: "BERSHA GAMES is an independent studio making games for mobile and PC. We make puzzle, strategy and simulation games, and share new games and our progress on Instagram and TikTok.", contact: "Contact us", mail: "Email" },
    de: { menu: "Menü", rights: "Alle Rechte vorbehalten.", news: "Neuigkeiten", help: "Hilfe", close: "Schließen", also: "Diese Seite gibt es auf Deutsch", vPause: "Video anhalten", vPlay: "Video abspielen", more: "Zum Spiel", home: "Startseite", allPol: "Alle Datenschutzerklärungen", title: 'BERSHA GAMES | Unabhängiges Spielestudio', v1: 'Verschmelze.', v2: 'Hacke.', v3: 'Baue.', v4: 'Tauche ab.', blVerb: 'BLACKLINE, demnächst für PC', studio: 'BERSHA GAMES ist ein unabhängiges Spielestudio. Wir machen Rätsel-, Strategie- und Simulationsspiele.', live: 'Android, jetzt verfügbar', lead: 'Verschmelze gleiche Blöcke, lass die Zahlen wachsen und brich deinen Rekord. Rätsel, Früchte und mehr in einem Spiel.', get: 'Bei Google Play', install: 'Kostenlos laden', free: 'Für Android. Enthält In-App-Käufe und Werbung.', privacy: 'Datenschutz', del: 'Daten löschen', docs: 'Rechtliches', skip: 'Zum Inhalt', a1: 'Ein volles Spielfeld im Klassik-Modus', a2: 'Der Früchte-Modus', a3: 'Das erste Level im Rätsel-Modus', games: "Unsere Spiele", aboutNav: "Über uns", gamesSub: "Block Merge Rush ist verfügbar. Sizinti und Transit Empire sind auf Android im geschlossenen Test. Willst du sie ausprobieren? Fülle das kurze Formular aus, wir setzen dich auf die Testliste. BLACKLINE ist für PC unterwegs.", closed: "Android, geschlossener Test", join: "Am Test teilnehmen", szName: "Sizinti: Hacker Life", szText: "Helios hat das Haus deiner Familie beschlagnahmt. Dir bleiben ein Kellerzimmer und ein gebrauchter Computer. Hacke die Stadt, verdiene Geld und hol dir das Haus zurück.", sz1: "44 Story-Missionen in 5 Städten, zwei Enden", sz2: "12 Minispiele, vom Tresorknacken bis zur Flucht vor der Polizei", sz3: "Offline spielbar, auf Englisch und Türkisch", szAlt: "Sizinti: die Stadt Nova Harbour bei Nacht", twName: "Transit Empire: World", twText: "Beginne mit einem Bus in einer echten Stadt. Eröffne Linien, lege Ticketpreise fest und baue ein weltweites Transportunternehmen auf.", tw1: "Weltkarte mit 12.507 echten Städten", tw2: "9 Verkehrsarten, vom Bus über den Hochgeschwindigkeitszug bis zum Frachtflugzeug", tw3: "Auf Englisch und Türkisch", twAlt: "Transit Empire: World: Bus-, Bahn- und Fluglinien auf der Karte der Türkei", about: "Wer ist BERSHA GAMES?", aboutText: "BERSHA GAMES ist ein unabhängiges Studio, das Spiele für Handy und PC entwickelt. Wir machen Rätsel-, Strategie- und Simulationsspiele und zeigen neue Spiele und unsere Fortschritte auf Instagram und TikTok.", contact: "Kontakt", mail: "E-Mail" },
    fr: { menu: "Menu", rights: "Tous droits réservés.", news: "Nouveautés", help: "Aide", close: "Fermer", also: "Cette page existe en français", vPause: "Mettre la vidéo en pause", vPlay: "Lire la vidéo", more: "Voir le jeu", home: "Accueil", allPol: "Toutes les politiques", title: 'BERSHA GAMES | Studio de jeux indépendant', v1: 'Fusionne.', v2: 'Pirate.', v3: 'Bâtis.', v4: 'Cache-toi.', blVerb: 'BLACKLINE, bientôt sur PC', studio: 'BERSHA GAMES est un studio de jeux indépendant. Nous créons des jeux d’énigmes, de stratégie et de simulation.', live: 'Android, disponible', lead: 'Fusionne les blocs identiques, fais grandir les nombres et bats ton record. Énigmes, fruits et plus encore dans un seul jeu.', get: 'Sur Google Play', install: 'Télécharger', free: 'Gratuit, pour Android. Contient des achats intégrés et des publicités.', privacy: 'Confidentialité', del: 'Suppression des données', docs: 'Documents légaux', skip: 'Aller au contenu', a1: 'Un plateau rempli en mode Classique', a2: 'Le mode Fruits', a3: 'Le premier niveau du mode Énigme', games: "Nos jeux", aboutNav: "Qui sommes-nous", gamesSub: "Block Merge Rush est disponible. Sizinti et Transit Empire sont en test fermé sur Android. Envie de les essayer ? Remplis le petit formulaire et nous t’ajouterons à la liste de test. BLACKLINE arrive sur PC.", closed: "Android, test fermé", join: "Rejoindre le test", szName: "Sizinti: Hacker Life", szText: "Helios a saisi la maison de ta famille. Il te reste une chambre au sous-sol et un ordinateur d’occasion. Pirate la ville, gagne de l’argent et récupère la maison.", sz1: "44 missions dans 5 villes, avec deux fins", sz2: "12 mini-jeux, du coffre-fort à la course-poursuite", sz3: "Jouable hors ligne, en anglais et en turc", szAlt: "Sizinti : la ville de Nova Harbour la nuit", twName: "Transit Empire: World", twText: "Commence avec un seul bus dans une vraie ville. Ouvre des lignes, fixe le prix des billets et bâtis une entreprise de transport mondiale.", tw1: "Une carte du monde avec 12 507 vraies villes", tw2: "9 modes de transport, du bus au train à grande vitesse et à l’avion-cargo", tw3: "En anglais et en turc", twAlt: "Transit Empire: World : lignes de bus, de train et d’avion sur la carte de la Turquie", about: "Qui est BERSHA GAMES ?", aboutText: "BERSHA GAMES est un studio indépendant qui crée des jeux pour mobile et PC. Nous faisons des jeux d’énigmes, de stratégie et de simulation, et partageons nos nouveautés sur Instagram et TikTok.", contact: "Nous contacter", mail: "E-mail" },
  };
  const box = document.querySelector('.langs'), own = !!box.querySelector('a');   /* own: this page has its own address in each language */
  const ok = [...box.querySelectorAll('[data-set]')].map((b) => b.dataset.set);
  let saved = null; try { saved = localStorage.getItem('bg-lang'); } catch (_) {}
  const store = (l) => { try { localStorage.setItem('bg-lang', l); } catch (_) {} }, browser = (navigator.language || 'tr').slice(0, 2).toLowerCase();
  const here = document.documentElement.lang, link = (l) => box.querySelector('a[data-set="' + l + '"]');
  /* only a language the visitor chose earlier moves them on from the Turkish address; the browser language is just offered */
  if (own && here === 'tr' && T[saved] && saved !== 'tr') { location.replace(link(saved).getAttribute('href') + location.search + location.hash); return; }
  let doc = null; try { doc = sessionStorage.getItem('bg-doc'); } catch (_) {}
  /* documents: ?lang=tr|en|de|fr (the games open them so), else the language of the linked section (#en-1), else as chosen before or the browser's */
  const asked = own ? null : ((new URLSearchParams(location.search).get('lang') || '').match(/^(tr|en|de|fr)(?:[-_]\w+)?$/i) || location.hash.match(/^#(en|de|fr)-/) || [])[1]?.toLowerCase();
  if (asked) try { sessionStorage.setItem('bg-doc', asked); } catch (_) {}
  const wish = asked || (T[doc] ? doc : T[saved] ? saved : browser);
  /* gameplay videos: load and play only while on screen; not on their own with reduced motion or data saver */
  const vids = [...document.querySelectorAll('video[data-vid]')], calm = matchMedia('(prefers-reduced-motion: reduce)').matches || !!navigator.connection?.saveData;
  let lang = 'tr';
  const label = (v) => { const b = v.nextElementSibling; b.hidden = false; b.classList.toggle('on', !v.paused); b.setAttribute('aria-label', T[lang][v.paused ? 'vPlay' : 'vPause']); };
  const play = (v) => { v.play().catch(() => {}); };
  vids.forEach((v) => {
    ['play', 'pause'].forEach((n) => v.addEventListener(n, () => label(v)));
    v.nextElementSibling.addEventListener('click', () => { if (v.paused) { delete v.dataset.off; play(v); } else { v.dataset.off = 1; v.pause(); } });
    new IntersectionObserver(([e]) => { if (e.isIntersecting) { v.dataset.on = 1; if (!calm && !v.dataset.off) play(v); } else { delete v.dataset.on; v.pause(); } }, { threshold: .25 }).observe(v);
  });
  const media = (l) => {
    lang = l;
    vids.forEach((v) => { const f = '/assets/video/' + v.dataset.vid + (l === 'tr' ? '-tr' : '-en'); v.poster = f + '.webp'; v.src = f + '.mp4'; if (v.dataset.on && !calm && !v.dataset.off) play(v); label(v); });
  };
  const show = (want) => {
    const l = ok.includes(want) ? want : 'en';
    document.documentElement.lang = l;
    document.querySelectorAll('[data-t]').forEach((e) => { e.textContent = T[l][e.dataset.t]; });
    document.querySelectorAll('[data-tr]').forEach((e) => { e.textContent = e.getAttribute('data-' + l); });
    document.querySelectorAll('[data-lang]').forEach((e) => { e.hidden = e.dataset.lang !== l; });
    document.querySelectorAll('[data-play]').forEach((e) => { e.href = 'https://play.google.com/store/apps/details?id=com.bershagames.blockmergerush&hl=' + l; });
    document.querySelectorAll('a[href="/"],a[data-home]').forEach((e) => { e.dataset.home = 1; e.href = l === 'tr' ? '/' : '/' + l + '/'; });
    document.querySelectorAll('a[data-own]').forEach((e) => { e.href = (l === 'tr' ? '' : '/' + l) + e.dataset.own; });
    const h1 = document.querySelector('.doc section[data-lang="' + l + '"] h1');
    if (h1) document.title = h1.textContent + ' | BERSHA GAMES';
    box.querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.set === l)));
  };
  if (own) {
    media(here);
    box.addEventListener('click', (e) => { const a = e.target.closest('a'); if (a) store(a.dataset.set); });
    /* the documents open in the language of the page the visitor came from */
    document.addEventListener('click', (e) => { const a = e.target.closest('a[href^="/"]'); if (a && !a.dataset.set) try { sessionStorage.setItem('bg-doc', here); } catch (_) {} });
    if (!T[saved] && browser !== here && T[browser]) {
      const bar = document.createElement('div'), a = document.createElement('a'), x = document.createElement('button');
      bar.className = 'also'; bar.lang = browser;
      a.href = link(browser).getAttribute('href'); a.textContent = T[browser].also; a.addEventListener('click', () => store(browser));
      x.type = 'button'; x.textContent = '×'; x.setAttribute('aria-label', T[browser].close); x.addEventListener('click', () => { store(here); bar.remove(); });
      bar.append(a, x); document.body.append(bar);
    }
  } else {
    box.addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b) return;
      store(b.dataset.set); try { sessionStorage.setItem('bg-doc', b.dataset.set); } catch (_) {}
      if (asked) history.replaceState(null, '', location.pathname);   /* the choice beats the language in the address, also after a reload */
      show(b.dataset.set);
    });
    show(wish);
  }
  /* phone menu: links and languages behind one button; closes on a choice, outside, Escape, or when the wide header is back */
  const mbtn = document.querySelector('.mbtn'), bar = document.getElementById('menu');
  if (mbtn) {
    const set = (on) => { mbtn.setAttribute('aria-expanded', String(on)); bar.classList.toggle('open', on); };
    mbtn.addEventListener('click', () => set(mbtn.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('click', (e) => { if (!mbtn.contains(e.target) && (!bar.contains(e.target) || e.target.closest('a'))) set(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && bar.classList.contains('open')) { set(false); mbtn.focus(); } });
    bar.addEventListener('focusout', (e) => { if (e.relatedTarget && !bar.contains(e.relatedTarget) && e.relatedTarget !== mbtn) set(false); });
    matchMedia('(min-width:901px)').addEventListener('change', () => set(false));
    bar.querySelectorAll('.menu a').forEach((a) => { if (!a.hash && a.pathname === location.pathname) a.setAttribute('aria-current', 'page'); });
  }
  /* what the studio's panel put on the site (assets/panel.json): a notice at the top and news that are not built into the pages yet.
     Everything is set as text, never as HTML. News of the file are also built in by scripts/content.py, and then not shown twice. */
  const four = (o) => o && ['tr', 'en', 'de', 'fr'].every((l) => typeof o[l] === 'string' && o[l]), el = (n, c, x) => { const e = document.createElement(n); if (c) e.className = c; if (x) e.textContent = x; return e; };
  const texts = (e, o) => { ['tr', 'en', 'de', 'fr'].forEach((l) => e.setAttribute('data-' + l, o[l])); e.textContent = o[document.documentElement.lang] || o.en; return e; };
  const newer = (a, b) => { const x = String(a).split(/\D+/), y = String(b).split(/\D+/); for (let i = 0; i < Math.max(x.length, y.length); i++) { const d = (+x[i] || 0) - (+y[i] || 0); if (d) return d > 0; } return false; };
  const notice = (n) => {
    if (!n || !four(n.texts) || n.until && !(Date.parse(n.until) > Date.now())) return;
    let off = null; try { off = sessionStorage.getItem('bg-notice'); } catch (_) {} if (off === n.texts.tr) return;
    const bar = el('aside', 'pnotice'), ok1 = typeof n.url === 'string' && /^(\/(?!\/)|https:\/\/play\.google\.com\/)/.test(n.url), t = texts(el(ok1 ? 'a' : 'span'), n.texts), x = el('button', '', '×');
    if (ok1) t.href = n.url; t.setAttribute('data-tr', n.texts.tr); x.type = 'button'; x.setAttribute('aria-label', T[here in T ? here : 'en'].close);
    x.addEventListener('click', () => { bar.remove(); try { sessionStorage.setItem('bg-notice', n.texts.tr); } catch (_) {} });
    bar.append(t, x); document.querySelector('.skip').after(bar);
  };
  const fresh = (list) => {
    const l = T[here] ? here : 'en', when = (m) => { const d = new Intl.DateTimeFormat(l, { month: 'long', year: 'numeric' }).format(new Date(m + '-15T12:00:00Z')); return d[0].toLocaleUpperCase(l) + d.slice(1); };
    [...list].reverse().forEach((n) => {
      if (!n || !/^[a-z]+$/.test(n.game) || !four(n.title) || !n.items || !Array.isArray(n.items[l]) || !/^20\d\d-\d\d$/.test(n.month)) return;
      const box = document.querySelector('.ngame#' + n.game + ' .nlist'), top = box && box.querySelector('.ver b');
      if (top && newer(n.version, top.textContent)) {
        const a = el('article'), v = el('p', 'ver'), u = el('ul'); v.append(el('b', '', n.version), el('span', '', when(n.month))); n.items[l].forEach((i) => u.append(el('li', '', String(i)))); a.append(el('h3', '', n.title[l]), v, u); box.prepend(a);
      }
      const li = document.querySelector('.fresh .n-' + n.game), ver = li && li.querySelector('.ver b');
      if (ver && newer(n.version, ver.textContent)) { ver.textContent = n.version; li.querySelector('.ver span').textContent = when(n.month); li.querySelector('a > span > b').textContent = n.title[l]; }
    });
  };
  fetch('/assets/panel.json', { cache: 'no-cache' }).then((r) => r.ok ? r.json() : null).then((p) => { if (!p) return; notice(p.notice); if (own && Array.isArray(p.news)) fresh(p.news); }).catch(() => {});
  /* test and support forms: a copy goes to the studio's own server, so the message is also in the panel. They post to the studio's own Google Apps Script (scripts/test-form.gs), which mails the message; if that fails, the text to send by hand is shown */
  const wire = (form, read) => {
    const $ = (c) => form.querySelector(c), after = $('.after'), pre = after.querySelector('pre'), done = after.querySelector('.done'), send = $('[type=submit]'), wait = $('.wait'), sent = $('.sent');
    form.addEventListener('submit', async (ev) => {
      ev.preventDefault(); if (send.disabled) return;
      const { checks, body, text, panel } = read(), mail = form.mail.value.trim();
      checks.push(['mail', form.mail, /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail) && form.mail.checkValidity()]);
      checks.forEach(([id, e, good]) => { $('#e-' + id).hidden = good; e.setAttribute('aria-invalid', String(!good)); });
      const first = checks.find((c) => !c[2]); if (first) { first[1].focus(); return; }
      after.hidden = true; done.hidden = true; send.disabled = true; wait.hidden = false;
      const copy = fetch('https://liveops-api-ylwvsfrblq-ew.a.run.app/v1/site/messages', { method: 'POST', keepalive: true, headers: { 'content-type': 'application/json' }, body: JSON.stringify({ ...panel, email: mail, lang: T[here] ? here : 'en', web: form.web.value }) }).then((r) => r.ok).catch(() => false);
      let good = false; const stop = new AbortController(), timer = setTimeout(() => stop.abort(), 20000);
      try {
        const res = await fetch(form.dataset.endpoint, { method: 'POST', body: new URLSearchParams({ ...body, mail, dil: here, web: form.web.value }), signal: stop.signal });
        good = (await res.json()).ok === true;
      } catch (_) {}
      if (!good) good = await Promise.race([copy, new Promise((r) => setTimeout(() => r(false), 12000))]);
      clearTimeout(timer); send.disabled = false; wait.hidden = true;
      if (good) { form.classList.add('ok'); sent.hidden = false; sent.focus(); return; }
      pre.textContent = text(mail); after.hidden = false; after.scrollIntoView({ block: 'nearest' });
    });
    after.querySelector('.copy').addEventListener('click', () => { navigator.clipboard.writeText(pre.textContent).then(() => { done.hidden = false; }).catch(() => { getSelection().selectAllChildren(pre); }); });
  };
  const want = new URLSearchParams(location.search).get('oyun'), join = document.querySelector('form[data-join]'), help = document.querySelector('form[data-help]');
  if (join) {
    const box1 = want && [...join.oyun].find((e) => e.value === want);
    if (box1) box1.checked = true;
    wire(join, () => {
      const games = [...join.oyun].filter((e) => e.checked).map((e) => e.value);
      return { checks: [['oyun', join.oyun[0], games.length > 0]], body: { oyun: games.join(',') }, panel: { kind: 'test', games },
        text: (mail) => 'Oyun / Game: ' + games.map((e) => ({ sizinti: 'Sizinti', transit: 'Transit Empire: World' })[e]).join(' + ') + '\nGoogle Play: ' + mail + '\nDil / Language: ' + here.toUpperCase() };
    });
  }
  if (help) {
    if (want && [...help.oyun.options].some((o) => o.value === want)) help.oyun.value = want;
    const shown = (s) => s.selectedOptions[0].textContent;
    /* "destek", not "oyun": a script without support answers no, so a message is never lost as a test request */
    wire(help, () => ({ checks: [['oyun', help.oyun, !!help.oyun.value], ['konu', help.konu, !!help.konu.value], ['mesaj', help.mesaj, help.mesaj.value.trim().length > 4]],
      body: { destek: help.oyun.value, konu: help.konu.value, mesaj: help.mesaj.value.trim() }, panel: { kind: 'support', game: help.oyun.value, topic: help.konu.value, text: help.mesaj.value.trim() },
      text: (mail) => shown(help.oyun) + ' / ' + shown(help.konu) + '\n' + mail + ' / ' + here.toUpperCase() + '\n\n' + help.mesaj.value.trim() }));
  }
  /* an answer linked from elsewhere opens on arrival */
  const open1 = () => { const e = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1))); if (e && e.tagName === 'DETAILS') e.open = true; };
  open1(); addEventListener('hashchange', open1);
  /* a link to a section of a document works in every language: go to the same section in the shown language */
  const id = decodeURIComponent(location.hash.slice(1)), mark = id && document.getElementById(id);
  if (mark && mark.closest('[hidden]')) {
    const l = document.documentElement.lang, base = id.replace(/^(en|de|fr)-/, '').replace(/^(hesap-silme|delete)$/, 'silme');
    document.getElementById((l === 'tr' ? '' : l + '-') + base)?.scrollIntoView();
  }
})();
