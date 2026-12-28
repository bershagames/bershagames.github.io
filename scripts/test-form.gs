/* BERSHA GAMES test and support forms. Runs in Google Apps Script (script.google.com), deployed as a web app; the address goes into
   data-endpoint in test/index.html (build-news.py copies it to the support page). Mails each message to the studio, stores no list. */
var TO = 'bershagames@gmail.com';
var GAMES = { sizinti: 'Sızıntı', transit: 'Transit Empire: World' };

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p.web) return answer(true);                       // hidden field: only bots fill it in
  if (p.destek) return support(p);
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

/* Support message: at most 20 an hour, and 5 from one address in six hours; the same message twice is mailed once. */
var HELP = { bmr: 'Block Merge Rush', sizinti: 'Sızıntı', transit: 'Transit Empire: World', diger: 'Diğer' };
var TOPICS = { hata: 'Hata ya da donma', kayit: 'Kaybolan kayıt ya da hesap', 'satin-alma': 'Satın alma', oneri: 'Öneri', diger: 'Diğer' };

function support(p) {
  var mail = String(p.mail || '').trim().toLowerCase(), text = String(p.mesaj || '').trim();
  if (mail.length > 120 || !/^[^\s@<>",;]+@[^\s@<>",;]+\.[^\s@<>",;]+$/.test(mail) || text.length < 5 || text.length > 2000) return answer(false);
  if (!HELP.hasOwnProperty(p.destek) || !TOPICS.hasOwnProperty(p.konu)) return answer(false);
  var lang = /^(tr|en|de|fr)$/.test(p.dil) ? p.dil : '?';
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var cache = CacheService.getScriptCache(), hour = Number(cache.get('help') || 0), mine = Number(cache.get('h:' + mail) || 0);
    var key = 't:' + Utilities.base64Encode(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, mail + p.destek + p.konu + text, Utilities.Charset.UTF_8));
    if (cache.get(key)) return answer(true);
    if (hour >= 20 || mine >= 5 || MailApp.getRemainingDailyQuota() < 1) return answer(false);
    MailApp.sendEmail({ to: TO, replyTo: mail, name: 'BERSHA GAMES sitesi', subject: 'Destek: ' + HELP[p.destek] + ' / ' + TOPICS[p.konu],
      body: text + '\n\n---\nOyun: ' + HELP[p.destek] + '\nKonu: ' + TOPICS[p.konu] + '\nOyuncunun e-postası: ' + mail + '\nDil: ' + lang.toUpperCase() + '\n\nBu e-postayı yanıtlarsan cevap doğrudan oyuncuya gider. Mesajdaki linklere dikkat et.' });
    cache.put('help', String(hour + 1), 3600);
    cache.put('h:' + mail, String(mine + 1), 21600);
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
  Logger.log(doPost({ parameter: { mail: 'deneme' + Date.now() + '@example.com', destek: 'bmr', konu: 'oneri', mesaj: 'Deneme mesajı, destek formu çalışıyor.', dil: 'tr' } }).getContent());
}
