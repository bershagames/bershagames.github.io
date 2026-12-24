/* Language switch. Home: tr, en, de, fr. Documents: tr or en (German and French visitors get English). */
(() => {
  'use strict';
  const T = {
    tr: { title: 'Block Merge Rush | BERSHA GAMES', lead: 'Aynı blokları birleştir, sayıları büyüt, rekorunu kır. Bulmacalar, meyveler ve daha fazlası tek oyunda.', get: 'Google Play’den', install: 'Ücretsiz indir', free: 'Android için. Uygulama içi satın alma ve reklam içerir.', privacy: 'Gizlilik politikası', del: 'Veri silme', docs: 'Yasal belgeler', skip: 'İçeriğe geç', a1: 'Klasik modda dolu bir oyun tahtası', a2: 'Meyve Füzyonu modu', a3: 'Bulmaca modunun ilk bölümü' },
    en: { title: 'Block Merge Rush | BERSHA GAMES', lead: 'Merge matching blocks, grow the numbers and beat your record. Puzzles, fruits and more in one game.', get: 'Get it on Google Play', install: 'Download free', free: 'For Android. Contains in-app purchases and ads.', privacy: 'Privacy policy', del: 'Data deletion', docs: 'Legal documents', skip: 'Skip to content', a1: 'A full board in Classic mode', a2: 'Fruit Fusion mode', a3: 'The first level of Puzzle mode' },
    de: { title: 'Block Merge Rush | BERSHA GAMES', lead: 'Verschmelze gleiche Blöcke, lass die Zahlen wachsen und brich deinen Rekord. Rätsel, Früchte und mehr in einem Spiel.', get: 'Bei Google Play', install: 'Kostenlos laden', free: 'Für Android. Enthält In-App-Käufe und Werbung.', privacy: 'Datenschutz', del: 'Daten löschen', docs: 'Rechtliches', skip: 'Zum Inhalt', a1: 'Ein volles Spielfeld im Klassik-Modus', a2: 'Der Früchte-Modus', a3: 'Das erste Level im Rätsel-Modus' },
    fr: { title: 'Block Merge Rush | BERSHA GAMES', lead: 'Fusionne les blocs identiques, fais grandir les nombres et bats ton record. Énigmes, fruits et plus encore dans un seul jeu.', get: 'Sur Google Play', install: 'Télécharger', free: 'Gratuit, pour Android. Contient des achats intégrés et des publicités.', privacy: 'Confidentialité', del: 'Suppression des données', docs: 'Documents légaux', skip: 'Aller au contenu', a1: 'Un plateau rempli en mode Classique', a2: 'Le mode Fruits', a3: 'Le premier niveau du mode Énigme' },
  };
  const box = document.querySelector('.langs'), home = document.body.classList.contains('home');
  const ok = home ? ['tr', 'en', 'de', 'fr'] : ['tr', 'en'];
  let saved = null; try { saved = localStorage.getItem('bg-lang'); } catch (_) {}
  const wish = T[saved] ? saved : (navigator.language || 'tr').slice(0, 2).toLowerCase();
  const show = (want) => {
    const l = ok.includes(want) ? want : 'en';
    document.documentElement.lang = l;
    document.querySelectorAll('[data-t]').forEach((e) => { e.textContent = T[l][e.dataset.t]; });
    document.querySelectorAll('[data-alt]').forEach((e) => { e.alt = T[l][e.dataset.alt]; e.src = '/assets/img/' + e.dataset.img + (l === 'tr' ? '-tr' : '-en') + '.webp'; });
    document.querySelectorAll('[data-tr]').forEach((e) => { e.textContent = e.getAttribute('data-' + l); });
    document.querySelectorAll('[data-lang]').forEach((e) => { e.hidden = e.dataset.lang !== l; });
    document.querySelectorAll('[data-play]').forEach((e) => { e.href = 'https://play.google.com/store/apps/details?id=com.bershagames.blockmergerush&hl=' + l; });
    if (home) document.title = T[l].title;
    box?.querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.set === l)));
  };
  box?.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    try { localStorage.setItem('bg-lang', b.dataset.set); } catch (_) {}
    show(b.dataset.set);
  });
  show(wish);
})();
