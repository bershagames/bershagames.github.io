/* BERSHA GAMES test form. Runs in Google Apps Script (script.google.com), deployed as a web app; the address goes into
   data-endpoint in test/index.html. Mails each request to the studio, stores no list. */
var TO = 'bershagames@gmail.com';
var GAMES = { sizinti: 'Sızıntı', transit: 'Transit Empire: World' };

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p.web) return answer(true);                       // hidden field: only bots fill it in
  var mail = String(p.mail || '').trim().toLowerCase();
  var games = String(p.oyun || '').split(',').filter(function (g) { return GAMES.hasOwnProperty(g); });
  if (mail.length > 120 || !/^[^\s@<>",;]+@[^\s@<>",;]+\.[^\s@<>",;]+$/.test(mail) || !games.length) return answer(false);
  var lang = /^(tr|en|de|fr)$/.test(p.dil) ? p.dil : '?';
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var cache = CacheService.getScriptCache(), key = 'm:' + mail + ':' + games.join(), n = Number(cache.get('hour') || 0);
    if (cache.get(key)) return answer(true);            // same request again
    if (n >= 20 || MailApp.getRemainingDailyQuota() < 1) return answer(false);
    var names = games.map(function (g) { return GAMES[g]; }).join(' + ');
    MailApp.sendEmail({ to: TO, replyTo: mail, name: 'BERSHA GAMES sitesi', subject: 'Test başvurusu: ' + names,
      body: 'Oyun: ' + names + '\nGoogle Play e-postası: ' + mail + '\nDil: ' + lang.toUpperCase() + '\n\nBu e-postayı yanıtlarsan cevap doğrudan oyuncuya gider.' });
    cache.put('hour', String(n + 1), 3600);
    cache.put(key, '1', 21600);
    return answer(true);
  } finally { lock.releaseLock(); }
}

function answer(ok) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok })).setMimeType(ContentService.MimeType.JSON);
}

/* Run once from the editor: asks for permission and sends a sample mail. */
function dene() {
  Logger.log(doPost({ parameter: { mail: 'deneme' + Date.now() + '@example.com', oyun: 'sizinti,transit', dil: 'tr' } }).getContent());
}
