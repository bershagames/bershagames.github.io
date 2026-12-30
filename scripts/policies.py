"""Texts of the three game privacy policies: same 16 headings, same order. Built by scripts/build-policies.py.

Every value is (tr, en, de, fr). Change a fact here only after checking it in the game's or the server's code.
"""
DATE = ('27 Aralık 2026', 'December 27, 2026', '27. Dezember 2026', '27 décembre 2026')
MAIL = '<a href="mailto:bershagames@gmail.com">bershagames@gmail.com</a>'
GOOGLE = '<a href="https://policies.google.com/privacy">{}</a>'
ACCOUNT = '<a href="https://myaccount.google.com/">myaccount.google.com</a>'

HEADS = [
    ('BERSHA GAMES kimdir?', 'Who is BERSHA GAMES?', 'Wer ist BERSHA GAMES?', 'Qui est BERSHA GAMES ?'),
    ('Telefonundaki oyun verileri', 'Game data on your phone', 'Spieldaten auf deinem Handy', 'Données de jeu sur ton téléphone'),
    ('Google Play Games', 'Google Play Games', 'Google Play Games', 'Google Play Games'),
    ('Sunucumuz', 'Our server', 'Unser Server', 'Notre serveur'),
    ('Bildirimler', 'Notifications', 'Benachrichtigungen', 'Notifications'),
    ('Reklamlar ve tercihlerin', 'Ads and your choices', 'Werbung und deine Auswahl', 'Publicités et tes choix'),
    ('Satın almalar', 'Purchases', 'Käufe', 'Achats'),
    ('Bu oyuna özel', 'Specific to this game', 'Besonderheiten dieses Spiels', 'Propre à ce jeu'),
    ('İzinler', 'Permissions', 'Berechtigungen', 'Autorisations'),
    ('Verileri kim işliyor?', 'Who processes the data?', 'Wer verarbeitet die Daten?', 'Qui traite les données ?'),
    ('Ne kadar saklıyoruz?', 'How long we keep data', 'Wie lange wir Daten speichern', 'Durée de conservation'),
    ('Verilerini silme', 'Deleting your data', 'Deine Daten löschen', 'Supprimer tes données'),
    ('Hakların', 'Your rights', 'Deine Rechte', 'Tes droits'),
    ('Çocuklar', 'Children', 'Kinder', 'Enfants'),
    ('Güvenlik ve değişiklikler', 'Security and changes', 'Sicherheit und Änderungen', 'Sécurité et modifications'),
    ('İletişim', 'Contact', 'Kontakt', 'Contact'),
]


def ul(*rows):
    """rows: each a (tr, en, de, fr) tuple -> one list per language"""
    return tuple('<ul>' + ''.join(f'<li>{r[i]}</li>' for r in rows) + '</ul>' for i in range(4))


def p(*t):
    return tuple(f'<p>{x}</p>' for x in t)


def join(*parts):
    return tuple(''.join(x[i] for x in parts) for i in range(4))


# ---------- the same in every policy ----------
WHO = p('BERSHA GAMES, mobil ve PC için oyun geliştiren bağımsız bir stüdyo. {game} oyununu biz geliştiriyoruz; bu politikada “biz” BERSHA GAMES demektir. Bize ' + MAIL + ' adresinden ulaşabilirsin.',
        'BERSHA GAMES is an independent studio making games for mobile and PC. We develop {game}; in this policy “we” means BERSHA GAMES. You can reach us at ' + MAIL + '.',
        'BERSHA GAMES ist ein unabhängiges Studio für Handy- und PC-Spiele. Wir entwickeln {game}; „wir“ steht in dieser Erklärung für BERSHA GAMES. Du erreichst uns unter ' + MAIL + '.',
        'BERSHA GAMES est un studio indépendant qui crée des jeux pour mobile et PC. Nous développons {game} ; dans cette politique, « nous » désigne BERSHA GAMES. Tu peux nous écrire à ' + MAIL + '.')
RIGHTS = p('Yaşadığın yere göre (örneğin KVKK veya GDPR kapsamında) verilerine erişme, düzeltilmesini ya da silinmesini isteme, işlenmesine itiraz etme ve verdiğin onayı geri alma hakkın olabilir. Bunun için ' + MAIL + ' adresine yaz. Cevabımız seni tatmin etmezse ülkendeki veri koruma kurumuna şikâyette bulunabilirsin.',
           'Depending on where you live (for example under the GDPR or Türkiye’s KVKK), you may have the right to access your data, have it corrected or deleted, object to its processing and withdraw consent you gave. Write to ' + MAIL + '. If our answer does not satisfy you, you can complain to the data protection authority in your country.',
           'Je nach Wohnort (zum Beispiel nach der DSGVO oder dem türkischen KVKK) kannst du das Recht haben, Auskunft über deine Daten zu erhalten, sie berichtigen oder löschen zu lassen, der Verarbeitung zu widersprechen und eine Einwilligung zu widerrufen. Schreib an ' + MAIL + '. Bist du mit unserer Antwort nicht zufrieden, kannst du dich bei der Datenschutzbehörde deines Landes beschweren.',
           'Selon ton lieu de résidence (par exemple avec le RGPD ou la loi turque KVKK), tu peux avoir le droit d’accéder à tes données, de les faire corriger ou supprimer, de t’opposer à leur traitement et de retirer ton consentement. Écris à ' + MAIL + '. Si notre réponse ne te convient pas, tu peux saisir l’autorité de protection des données de ton pays.')
KIDS = p('Oyun 13 yaş ve üzeri oyuncular içindir, çocuklara yönelik değildir. 13 yaşından küçük birinin bize veri gönderdiğini düşünüyorsan yaz, silelim.',
         'The game is for players aged 13 and over and is not directed at children. If you think someone under 13 has sent us data, write to us and we will delete it.',
         'Das Spiel ist für Personen ab 13 Jahren und richtet sich nicht an Kinder. Wenn du glaubst, dass uns jemand unter 13 Daten geschickt hat, schreib uns und wir löschen sie.',
         'Le jeu s’adresse aux joueurs de 13 ans et plus et ne vise pas les enfants. Si tu penses qu’une personne de moins de 13 ans nous a envoyé des données, écris-nous et nous les supprimerons.')
SAFE = p('Google hizmetlerine ve sunucumuza giden veriler şifreli bağlantıyla (HTTPS) iletilir. Oyunun veri kullanımı değişirse bu sayfayı ve üstteki tarihi güncelleriz.',
         'Data sent to Google services and to our server travels over an encrypted connection (HTTPS). If the way the game uses data changes, we update this page and the date at the top.',
         'Daten an Google-Dienste und an unseren Server werden verschlüsselt übertragen (HTTPS). Ändert sich die Datennutzung des Spiels, aktualisieren wir diese Seite und das Datum oben.',
         'Les données envoyées aux services Google et à notre serveur passent par une connexion chiffrée (HTTPS). Si l’utilisation des données change, nous mettons à jour cette page et la date en haut.')
CONTACT = p('<b>BERSHA GAMES</b><br>E-posta: ' + MAIL + '<br>Web: <a href="/">bershagames.github.io</a>',
            '<b>BERSHA GAMES</b><br>Email: ' + MAIL + '<br>Web: <a href="/">bershagames.github.io</a>',
            '<b>BERSHA GAMES</b><br>E-Mail: ' + MAIL + '<br>Web: <a href="/">bershagames.github.io</a>',
            '<b>BERSHA GAMES</b><br>E-mail : ' + MAIL + '<br>Web : <a href="/">bershagames.github.io</a>')
ADMOB = p('Google reklamları göstermek, ölçmek ve sahteciliği önlemek için reklam kimliğini, IP adresini ve ondan çıkan yaklaşık konumu, cihaz ve uygulama bilgisini, reklam etkileşimlerini ve hata bilgisini işleyebilir. ' + GOOGLE.format('Google gizlilik politikası'),
          'To show and measure ads and prevent fraud, Google may process the advertising ID, the IP address and the approximate location derived from it, device and app information, ad interactions and diagnostics. ' + GOOGLE.format('Google Privacy Policy'),
          'Um Werbung zu zeigen, zu messen und Betrug zu verhindern, kann Google die Werbe-ID, die IP-Adresse und den daraus abgeleiteten ungefähren Standort, Geräte- und App-Informationen, Werbeinteraktionen und Diagnosedaten verarbeiten. ' + GOOGLE.format('Datenschutzerklärung von Google'),
          'Pour afficher et mesurer les publicités et empêcher la fraude, Google peut traiter l’identifiant publicitaire, l’adresse IP et la position approximative qui en découle, des informations sur l’appareil et l’application, les interactions avec les publicités et des données de diagnostic. ' + GOOGLE.format('Règles de confidentialité de Google'))


def consent(tr, en, de, fr):
    return p(f'Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre’de reklamlardan önce onayın sorulur. Kararını bu bölgelerde <b>{tr}</b> bölümünden değiştirebilirsin. Reklam kimliğini Android ayarlarından sıfırlayabilir ya da silebilirsin.',
             f'In the European Economic Area, the United Kingdom and Switzerland you are asked for consent before ads. In these regions you can change your choice under <b>{en}</b>. You can reset or delete the advertising ID in the Android settings.',
             f'Im Europäischen Wirtschaftsraum, im Vereinigten Königreich und in der Schweiz wirst du vor der Werbung um Einwilligung gebeten. Dort kannst du deine Wahl unter <b>{de}</b> ändern. Die Werbe-ID kannst du in den Android-Einstellungen zurücksetzen oder löschen.',
             f'Dans l’Espace économique européen, au Royaume-Uni et en Suisse, ton accord est demandé avant les publicités. Dans ces régions, tu peux changer d’avis dans <b>{fr}</b>. Tu peux réinitialiser ou supprimer l’identifiant publicitaire dans les réglages Android.')


# the gift server, shared by Block Merge Rush and Sızıntı
def gift_intro(v):
    return p(f'{v} sürümünden itibaren oyun, hediyeleri ve etkinlikleri ulaştırmak için kendi sunucumuza bağlanır. <b>Oyun ilerlemen ve kayıtların bu sunucuya gönderilmez.</b> Sunucuda şunlar tutulur:',
             f'From version {v} the game connects to our own server to deliver gifts and events. <b>Your progress and saves are not sent to this server.</b> It keeps:',
             f'Ab Version {v} verbindet sich das Spiel mit unserem eigenen Server, um Geschenke und Aktionen zuzustellen. <b>Dein Fortschritt und deine Spielstände werden nicht an diesen Server gesendet.</b> Er speichert:',
             f'À partir de la version {v}, le jeu se connecte à notre propre serveur pour livrer cadeaux et événements. <b>Ta progression et tes sauvegardes ne lui sont pas envoyées.</b> Il conserve :')


GUEST = ('<b>Misafir oynarsan:</b> telefonunda bir kez üretilen rastgele anahtarın geri çevrilemeyen özeti (SHA-256). Cihaz ya da reklam kimliğinden türetilmez.',
         '<b>If you play as a guest:</b> a one-way hash (SHA-256) of a random key made once on your phone. It is not derived from your device or advertising ID.',
         '<b>Wenn du als Gast spielst:</b> einen nicht umkehrbaren Hash (SHA-256) eines Zufallsschlüssels, der einmal auf deinem Handy erzeugt wird. Er wird nicht aus Geräte- oder Werbe-ID abgeleitet.',
         '<b>Si tu joues en invité :</b> une empreinte irréversible (SHA-256) d’une clé aléatoire créée une seule fois sur ton téléphone. Elle ne vient ni de l’appareil ni de l’identifiant publicitaire.')
PGSID = ('<b>Google Play Games ile girersen:</b> oyuncu kimliğin ve görünen adın. Sunucu bunları tek kullanımlık bir kodla Google’dan alır; şifren ve e-posta adresin bize ulaşmaz. Misafir kaydın varsa bu kayda eklenir.',
         '<b>If you sign in with Google Play Games:</b> your player ID and display name. The server gets them from Google with a one-time code; your password and email address never reach us. An earlier guest record is merged into this one.',
         '<b>Wenn du dich mit Google Play Games anmeldest:</b> deine Spieler-ID und deinen Anzeigenamen. Der Server erhält sie über einen Einmalcode von Google; Passwort und E-Mail-Adresse erreichen uns nie. Ein früherer Gasteintrag wird damit zusammengeführt.',
         '<b>Si tu te connectes avec Google Play Games :</b> ton identifiant de joueur et ton nom affiché. Le serveur les reçoit de Google avec un code à usage unique ; ton mot de passe et ton e-mail ne nous parviennent jamais. Une fiche d’invité existante y est fusionnée.')


def always(tr, en, de, fr):
    return (f'<b>Her oyuncu için:</b> rastgele bir {tr}, oyun sürümü, ilk ve son bağlantı zamanı, bağlandığın günler, sana gönderilen ve aldığın hediyeler, varsa destek notları.',
            f'<b>For every player:</b> a random {en}, the game version, first and last connection time, the days you connected, gifts sent to you and claimed, and support notes if any.',
            f'<b>Für alle:</b> einen zufälligen {de}, die Spielversion, Zeitpunkt der ersten und letzten Verbindung, die Tage deiner Verbindungen, gesendete und abgeholte Geschenke und gegebenenfalls Supportnotizen.',
            f'<b>Pour chaque joueur :</b> un {fr} aléatoire, la version du jeu, la date de la première et de la dernière connexion, les jours de connexion, les cadeaux envoyés et récupérés et, le cas échéant, des notes d’assistance.')


def support(v):
    return (f'<b>Hediye kodu ve destek kutusu ({v} ve sonrası):</b> kullandığın kodlar, yazdığın mesajlar, cevaplarımız ve oyun dilin. Mesajları yalnızca sana yardım etmek için okuruz; telefon numarası ya da şifre yazma.',
            f'<b>Gift codes and support box ({v} and later):</b> the codes you use, the messages you write, our answers and your game language. We read messages only to help you; please do not write a phone number or password.',
            f'<b>Geschenkcodes und Supportbox (ab {v}):</b> eingelöste Codes, deine Nachrichten, unsere Antworten und deine Spielsprache. Wir lesen Nachrichten nur, um dir zu helfen; schreib keine Telefonnummer und kein Passwort hinein.',
            f'<b>Codes cadeaux et assistance (à partir de {v}) :</b> les codes utilisés, tes messages, nos réponses et la langue du jeu. Nous lisons les messages uniquement pour t’aider ; n’y écris ni numéro de téléphone ni mot de passe.')


LOGS = ('<b>Bağlantı kayıtları:</b> IP adresi gibi teknik bilgiler, güvenlik ve hata giderme için sınırlı süre.',
        '<b>Connection logs:</b> technical details such as the IP address, for a limited time, for security and troubleshooting.',
        '<b>Verbindungsprotokolle:</b> technische Angaben wie die IP-Adresse, für begrenzte Zeit, zur Sicherheit und Fehlersuche.',
        '<b>Journaux de connexion :</b> des informations techniques comme l’adresse IP, pendant une durée limitée, pour la sécurité et le dépannage.')
NOSALE = p('Bu veriler reklam için kullanılmaz ve satılmaz.', 'This data is not used for advertising and is not sold.',
           'Diese Daten werden nicht für Werbung genutzt und nicht verkauft.', 'Ces données ne servent pas à la publicité et ne sont pas vendues.')
G_PROC = ('<b>Google:</b> Play Games, AdMob, Google Play ödemeleri{x}.', '<b>Google:</b> Play Games, AdMob, Google Play payments{x}.',
          '<b>Google:</b> Play Games, AdMob, Zahlungen bei Google Play{x}.', '<b>Google :</b> Play Games, AdMob, paiements Google Play{x}.')
HOSTS = ('<b>Sunucumuzu barındıranlar:</b> Google Cloud (Belçika) ve veritabanı için Neon (Frankfurt, Almanya).',
         '<b>Hosts of our server:</b> Google Cloud (Belgium) and, for the database, Neon (Frankfurt, Germany).',
         '<b>Hosting unseres Servers:</b> Google Cloud (Belgien) und für die Datenbank Neon (Frankfurt, Deutschland).',
         '<b>Hébergeurs de notre serveur :</b> Google Cloud (Belgique) et, pour la base de données, Neon (Francfort, Allemagne).')
SHARE = p('Kişisel verilerini satmayız. Google, verileri başka ülkelerde de işleyebilir. Yasa gerektirirse yetkili makamlara bilgi verebiliriz.',
          'We do not sell your personal data. Google may also process data in other countries. We may give information to authorities if the law requires it.',
          'Wir verkaufen deine personenbezogenen Daten nicht. Google kann Daten auch in anderen Ländern verarbeiten. Behörden geben wir Auskunft, wenn das Gesetz es verlangt.',
          'Nous ne vendons pas tes données personnelles. Google peut aussi traiter des données dans d’autres pays. Nous pouvons transmettre des informations aux autorités si la loi l’exige.')


def fill(t, *x):
    return tuple(a.replace('{x}', b) for a, b in zip(t, x))


FCM = (' ve bildirimler (Firebase)', ' and notifications (Firebase)', ' und Benachrichtigungen (Firebase)', ' et notifications (Firebase)')
NONE = ('', '', '', '')
PHONE_KEEP = ('<b>Telefonundaki veriler:</b> sen silene ya da oyunu kaldırana kadar.', '<b>Data on your phone:</b> until you delete it or uninstall the game.',
              '<b>Daten auf deinem Handy:</b> bis du sie löschst oder das Spiel deinstallierst.', '<b>Données sur ton téléphone :</b> jusqu’à ce que tu les supprimes ou désinstalles le jeu.')
SERVER_KEEP = ('<b>Sunucumuzdaki kayıt:</b> hediyeleri ulaştırmak ve aynı hediyeyi iki kez vermemek için gerektiği sürece ya da sen silinmesini isteyene kadar.',
               '<b>Record on our server:</b> as long as needed to deliver gifts and avoid giving the same gift twice, or until you ask us to delete it.',
               '<b>Eintrag auf unserem Server:</b> solange er nötig ist, um Geschenke zuzustellen und nicht doppelt zu vergeben, oder bis du die Löschung verlangst.',
               '<b>Fiche sur notre serveur :</b> aussi longtemps que nécessaire pour livrer les cadeaux et ne pas les donner deux fois, ou jusqu’à ta demande de suppression.')
GOOGLE_KEEP = ('<b>Google’daki veriler:</b> Google’ın kendi kurallarına göre.', '<b>Data at Google:</b> under Google’s own rules.',
               '<b>Daten bei Google:</b> nach den Regeln von Google.', '<b>Données chez Google :</b> selon les règles de Google.')
ERASED = p('Silince Play Games kimliğin ya da misafir özetin, adın, bağlantı günlerin, bildirim kimliğin, notlar, skorların ve destek mesajların kalıcı olarak silinir. Hediye kayıtları seninle bağı kalmadan durur. Veritabanının kısa süreli yedeklerinden de zamanla silinir. Oyunu yeniden açarsan yeni bir kayıt oluşur.',
           'Deletion permanently removes your Play Games ID or guest hash, name, connection days, notification ID, notes, scores and support messages. Gift records stay without any link to you. The data also expires from the database’s short-term backups. If you open the game again, a new record is created.',
           'Beim Löschen entfernen wir dauerhaft deine Play-Games-ID oder den Gast-Hash, Namen, Verbindungstage, Benachrichtigungs-ID, Notizen, Punktestände und Supportnachrichten. Geschenkeinträge bleiben ohne Bezug zu dir bestehen. Auch aus den kurzfristigen Sicherungen der Datenbank verschwinden die Daten mit der Zeit. Öffnest du das Spiel wieder, entsteht ein neuer Eintrag.',
           'La suppression efface définitivement ton identifiant Play Games ou ton empreinte d’invité, ton nom, tes jours de connexion, ton identifiant de notification, les notes, tes scores et tes messages d’assistance. Les cadeaux restent enregistrés sans lien avec toi. Les données disparaissent aussi avec le temps des sauvegardes à court terme de la base. Si tu rouvres le jeu, une nouvelle fiche est créée.')
PGS_DEL = (f'<b>Google Play Games:</b> başarımları, skorları ve kayıtlı oyunları Play Games uygulamasından ya da {ACCOUNT} adresinden silebilirsin.',
           f'<b>Google Play Games:</b> delete achievements, scores and saved games in the Play Games app or at {ACCOUNT}.',
           f'<b>Google Play Games:</b> Erfolge, Punktestände und gespeicherte Spiele löschst du in der Play-Games-App oder unter {ACCOUNT}.',
           f'<b>Google Play Games :</b> supprime succès, scores et parties enregistrées dans l’application Play Games ou sur {ACCOUNT}.')


def mailto(subject):
    return f'<a href="mailto:bershagames@gmail.com?subject={subject}">bershagames@gmail.com</a>'


# ---------- Block Merge Rush ----------
B = mailto('Block%20Merge%20Rush%20-%20Data%20deletion')
def swap(four, old, new):
    """A game's own sentence in place of the shared one."""
    assert all(o in x for x, o in zip(four, old)), old
    return tuple(x.replace(o, n) for x, o, n in zip(four, old, new))


# What erasing leaves behind, that it is done by hand, and what only Google can remove (checked in the server code, 2026-12-29).
_ASK = ('Sunucudaki kayıt kendiliğinden silinmez; sen isteyince biz sileriz. ',
        'The record on our server is not deleted automatically; we delete it when you ask us to. ',
        'Der Eintrag auf unserem Server wird nicht automatisch gelöscht; wir löschen ihn, wenn du uns darum bittest. ',
        'La fiche sur notre serveur n’est pas supprimée automatiquement ; nous la supprimons à ta demande. ')
_KEEP = ('bağı kalmadan durur.', 'without any link to you.', 'ohne Bezug zu dir bestehen.', 'sans lien avec toi.')
_LEFT = (' Bu kayıtlarda adın ve hesabın olmadan şunlar kalabilir: turnuva ödülünün metnindeki sıra ve elle incelediğimiz bir skorun haftası ile puanı.',
         ' Without your name or account, these records may still contain the place mentioned in a tournament prize message, and the week and score of a result we reviewed by hand.',
         ' Ohne deinen Namen und dein Konto können darin noch stehen: die Platzierung im Text eines Turnierpreises sowie Woche und Punktzahl eines Ergebnisses, das wir von Hand geprüft haben.',
         ' Sans ton nom ni ton compte, ces données peuvent encore contenir le classement cité dans le message d’un prix de tournoi, ainsi que la semaine et les points d’un score que nous avons vérifié à la main.')
BMR_ERASED = swap(swap(ERASED, ('<p>',) * 4, tuple('<p>' + x for x in _ASK)), _KEEP, tuple(a + b for a, b in zip(_KEEP, _LEFT)))
BMR_PGS_DEL = tuple(a + b for a, b in zip(PGS_DEL, (
    ' Google Play Games sıralamasındaki skorunu ve adını sunucumuz silemez; bunları Google hesabından sen yönetirsin.',
    ' Our server cannot delete your score and name in the Google Play Games leaderboards; you manage them through your Google account.',
    ' Deinen Punktestand und Namen in den Ranglisten von Google Play Games kann unser Server nicht löschen; du verwaltest sie über dein Google-Konto.',
    ' Notre serveur ne peut pas supprimer ton score ni ton nom dans les classements Google Play Games ; tu les gères depuis ton compte Google.')))
BMR = dict(
    file='privacy-policy.html', url='/privacy-policy.html', icon='bmr-icon', page='block-merge-rush',
    name=('Block Merge Rush',) * 4,
    date=('29 Aralık 2026', 'December 29, 2026', '29. Dezember 2026', '29 décembre 2026'),
    scope=('1.0.4 ve sonraki sürümler', 'Version 1.0.4 and later', 'Ab Version 1.0.4', 'Version 1.0.4 et suivantes'),
    short=ul(('Oynamak için hesap gerekmez, ilerlemen telefonunda durur.', 'No account is needed to play; your progress stays on your phone.', 'Zum Spielen brauchst du kein Konto; dein Fortschritt bleibt auf deinem Handy.', 'Aucun compte n’est nécessaire pour jouer ; ta progression reste sur ton téléphone.'),
             ('Hediye sunucumuz küçük bir oyuncu kaydı tutar, ilerlemeni görmez.', 'Our gift server keeps a small player record and does not see your progress.', 'Unser Geschenkserver führt einen kleinen Spielereintrag und sieht deinen Fortschritt nicht.', 'Notre serveur de cadeaux garde une petite fiche de joueur et ne voit pas ta progression.'),
             ('Reklamları Google AdMob gösterir.', 'Ads are shown by Google AdMob.', 'Werbung zeigt Google AdMob.', 'Les publicités sont diffusées par Google AdMob.'),
             ('Verilerini istediğin zaman sildirebilirsin.', 'You can have your data deleted at any time.', 'Du kannst deine Daten jederzeit löschen lassen.', 'Tu peux faire supprimer tes données à tout moment.')),
    phone=p('İlerlemen, iki kayıt slotun, ayarların, skorların, Coin ve Nova Gem’lerin, kozmetiklerin ve satın alma fişlerin telefonunda saklanır. Android yedeklemen açıksa bunlar kendi Google hesabının yedeğine girebilir; biz erişemeyiz.',
            'Your progress, two save slots, settings, scores, Coins and Nova Gems, cosmetics and purchase receipts are stored on your phone. If Android backup is on, they may be included in your own Google account backup, which we cannot access.',
            'Fortschritt, zwei Speicherplätze, Einstellungen, Punktestände, Coins und Nova Gems, Kosmetik und Kaufbelege werden auf deinem Handy gespeichert. Ist die Android-Sicherung aktiv, können sie in der Sicherung deines Google-Kontos landen; darauf haben wir keinen Zugriff.',
            'Ta progression, tes deux emplacements de sauvegarde, tes réglages, scores, Coins et Nova Gems, objets cosmétiques et reçus d’achat sont stockés sur ton téléphone. Si la sauvegarde Android est active, ils peuvent figurer dans la sauvegarde de ton compte Google, à laquelle nous n’avons pas accès.'),
    pgs=join(p('Giriş isteğe bağlıdır. Giriş yaparsan:', 'Signing in is optional. If you sign in:', 'Die Anmeldung ist freiwillig. Wenn du dich anmeldest:', 'La connexion est facultative. Si tu te connectes :'),
             ul(('Başarımların ve skorların Google Play Games’e gönderilir, profil ayarına göre diğer oyunculara görünebilir.', 'your achievements and scores are sent to Google Play Games and, depending on your profile settings, may be visible to other players;', 'werden Erfolge und Punktestände an Google Play Games gesendet und können je nach Profileinstellung für andere sichtbar sein;', 'tes succès et scores sont envoyés à Google Play Games et peuvent être visibles des autres selon les réglages de ton profil ;'),
                ('İki kayıt slotunun bir kopyası Google hesabında saklanır.', 'a copy of both save slots is kept in your Google account;', 'wird eine Kopie beider Speicherplätze in deinem Google-Konto aufbewahrt;', 'une copie des deux emplacements est conservée dans ton compte Google ;'),
                ('Oyun, hesapları ayırt etmek için oyuncu kimliğini alır. Kişilerine, Drive dosyalarına ya da diğer Google verilerine erişmez.', 'the game receives your player ID to tell accounts apart. It does not access your contacts, Drive files or other Google data.', 'erhält das Spiel deine Spieler-ID, um Konten zu unterscheiden. Es greift nicht auf Kontakte, Drive-Dateien oder andere Google-Daten zu.', 'le jeu reçoit ton identifiant de joueur pour distinguer les comptes. Il n’accède ni à tes contacts, ni à tes fichiers Drive, ni à d’autres données Google.')),
             p('Bağlantıyı <b>Ayarlar → Google Play bağlantısını kes</b> ile kesebilirsin.', 'You can disconnect under <b>Settings → Disconnect Google Play</b>.', 'Trennen kannst du die Verbindung unter <b>Einstellungen → Google Play trennen</b>.', 'Tu peux te déconnecter dans <b>Paramètres → Déconnecter Google Play</b>.')),
    server=join(gift_intro('1.0.13'), ul(GUEST, PGSID, always('oyuncu kodu', 'player code', 'Spielercode', 'code de joueur'), support('1.0.15'), LOGS), NOSALE),
    push=p('Bildirimler yalnızca izin verirsen gelir. İzin verirsen Google Firebase telefonundaki oyuna bir bildirim kimliği verir; bu kimlik ve oyun dilin sunucumuzda tutulur ve sadece hediye, etkinlik ve destek cevabı haberi için kullanılır. Oyun hatırlatıcıları telefonunda kurulur. İzni Android ayarlarından kapatabilirsin.',
           'Notifications arrive only if you allow them. If you do, Google Firebase gives the game on your phone a notification ID; this ID and your game language are kept on our server and used only for news about gifts, events and support answers. Game reminders are set on your phone. You can turn the permission off in the Android settings.',
           'Benachrichtigungen kommen nur, wenn du sie erlaubst. Dann vergibt Google Firebase eine Benachrichtigungs-ID für das Spiel auf deinem Handy; diese ID und deine Spielsprache liegen auf unserem Server und dienen nur Hinweisen zu Geschenken, Aktionen und Supportantworten. Spielerinnerungen werden auf deinem Handy eingerichtet. Die Erlaubnis kannst du in den Android-Einstellungen entziehen.',
           'Les notifications n’arrivent que si tu les autorises. Dans ce cas, Google Firebase attribue un identifiant de notification au jeu sur ton téléphone ; cet identifiant et la langue du jeu sont conservés sur notre serveur et ne servent qu’à annoncer cadeaux, événements et réponses de l’assistance. Les rappels du jeu sont programmés sur ton téléphone. Tu peux retirer l’autorisation dans les réglages Android.'),
    ads=join(p('Reklamları Google AdMob gösterir: ana menüde banner, oyunlar arasında seyrek geçiş reklamı ve kendi isteğinle izlediğin ödüllü reklam. Nova Gem satın aldıysan geçiş reklamı görmezsin; “Reklamsız Oyna” banner ve geçiş reklamlarını kaldırır.',
                 'Ads are shown by Google AdMob: a banner on the main menu, occasional interstitials between games and rewarded ads you choose to watch. If you have bought Nova Gems you do not see interstitials; “Play Ad-Free” removes the banner and interstitials.',
                 'Werbung zeigt Google AdMob: ein Banner im Hauptmenü, gelegentliche Zwischenanzeigen zwischen den Spielen und Werbung mit Belohnung, die du selbst startest. Nach einem Nova-Gems-Kauf siehst du keine Zwischenanzeigen; „Werbefrei spielen“ entfernt Banner und Zwischenanzeigen.',
                 'Les publicités sont diffusées par Google AdMob : une bannière dans le menu principal, de rares interstitiels entre les parties et des publicités avec récompense que tu choisis de regarder. Après un achat de Nova Gems, tu ne vois plus d’interstitiels ; « Jouer sans pub » retire bannière et interstitiels.'),
             ADMOB, consent('Ayarlar → Gizlilik &amp; Veriler → Reklam gizlilik tercihleri', 'Settings → Privacy &amp; Data → Ad privacy choices', 'Einstellungen → Datenschutz → Werbe-Datenschutz', 'Paramètres → Confidentialité → Choix de confidentialité (pub)')),
    buy=p('Nova Gem paketleri, “Reklamsız Oyna” ve Kumbara Google Play üzerinden satılır. Ödemeyi Google Play yürütür; kart bilgin ve ödeme bilgilerin bize ulaşmaz. Satın alma sunucumuz yoktur: oyun, ürünü telefonunda teslim eder ve iki kez vermemek için fişi telefonda saklar.',
          'Nova Gems packs, “Play Ad-Free” and the Piggy Bank are sold through Google Play. Google Play handles the payment; your card and payment details never reach us. We run no purchase server: the game delivers the product on your phone and keeps the receipt there so nothing is given twice.',
          'Nova-Gems-Pakete, „Werbefrei spielen“ und das Sparschwein werden über Google Play verkauft. Die Zahlung wickelt Google Play ab; Karten- und Zahlungsdaten erreichen uns nie. Einen Kaufserver haben wir nicht: Das Spiel liefert das Produkt auf deinem Handy aus und bewahrt dort den Beleg auf, damit nichts doppelt vergeben wird.',
          'Les packs de Nova Gems, « Jouer sans pub » et la tirelire sont vendus via Google Play. Google Play gère le paiement ; ta carte et tes données de paiement ne nous parviennent jamais. Nous n’avons pas de serveur d’achat : le jeu livre le produit sur ton téléphone et y garde le reçu pour ne rien donner deux fois.'),
    own=ul(('<b>Haftalık turnuva (1.0.14 ve sonrası):</b> Play Games ile giriş yaptıysan haftanın en iyi Klasik skoru sunucumuza gönderilir. Adın ve skorun turnuva sıralamasında diğer oyunculara görünür.',
            '<b>Weekly tournament (1.0.14 and later):</b> if you are signed in to Play Games, your best Classic score of the week is sent to our server. Your name and score are visible to other players in the tournament ranking.',
            '<b>Wochenturnier (ab 1.0.14):</b> Bist du bei Play Games angemeldet, wird dein bester Klassik-Punktestand der Woche an unseren Server gesendet. Name und Punktestand sind in der Turnierrangliste für andere sichtbar.',
            '<b>Tournoi hebdomadaire (à partir de 1.0.14) :</b> si tu es connecté à Play Games, ton meilleur score Classique de la semaine est envoyé à notre serveur. Ton nom et ton score sont visibles des autres dans le classement.'),
           ('<b>Yedek dışa aktarma:</b> kaydını dosya olarak dışa aktarırsan dosya yalnızca senin seçtiğin yere gider.', '<b>Exporting a backup:</b> if you export your save as a file, it goes only where you choose.',
            '<b>Sicherung exportieren:</b> Exportierst du deinen Spielstand als Datei, landet sie nur dort, wo du es wählst.', '<b>Export d’une sauvegarde :</b> si tu exportes ta partie dans un fichier, il va uniquement là où tu le décides.')),
    perm=p('İnternet ve ağ durumu (reklam, Play Games, satın alma, hediye), titreşim, bildirim (yalnızca izin verirsen), telefon yeniden açılınca hatırlatıcıları kurma, Google Play Faturalandırma ve reklam kimliği. Konum, kişiler, kamera, mikrofon ve dosya izni istemez.',
           'Internet and network state (ads, Play Games, purchases, gifts), vibration, notifications (only if you allow them), restoring reminders after a restart, Google Play Billing and the advertising ID. It does not ask for location, contacts, camera, microphone or files.',
           'Internet und Netzwerkstatus (Werbung, Play Games, Käufe, Geschenke), Vibration, Benachrichtigungen (nur mit deiner Erlaubnis), Wiederherstellen von Erinnerungen nach einem Neustart, Google Play-Abrechnung und Werbe-ID. Standort, Kontakte, Kamera, Mikrofon und Dateien werden nicht angefragt.',
           'Internet et état du réseau (publicités, Play Games, achats, cadeaux), vibration, notifications (seulement avec ton accord), rétablissement des rappels après un redémarrage, facturation Google Play et identifiant publicitaire. Il ne demande ni position, ni contacts, ni caméra, ni micro, ni fichiers.'),
    who2=join(ul(fill(G_PROC, *FCM), HOSTS), SHARE),
    keep=ul(PHONE_KEEP, SERVER_KEEP, GOOGLE_KEEP),
    delete=join(ul((f'<b>Önce kodunu kopyala, sonra bize yaz:</b> sunucudaki kayıt için <b>Ayarlar → Hesap → Gizlilik &amp; Veriler</b> bölümündeki oyuncu kodunu {B} adresine gönder. Kodun yoksa Play Games oyuncu adını yaz. Misafirsen telefonu temizlemeden önce kodu kopyala; kod olmadan kaydını bulamayız.',
                    f'<b>Copy your code first, then write to us:</b> for the record on our server, send the player code from <b>Settings → Account → Privacy &amp; Data</b> to {B}. Without a code, write your Play Games player name. If you are a guest, copy the code before clearing the phone; without it we cannot find your record.',
                    f'<b>Erst Code kopieren, dann schreiben:</b> Für den Eintrag auf unserem Server sende den Spielercode aus <b>Einstellungen → Konto → Datenschutz</b> an {B}. Ohne Code nenne deinen Play-Games-Namen. Als Gast kopiere den Code, bevor du das Handy leerst; ohne ihn finden wir den Eintrag nicht.',
                    f'<b>Copie d’abord ton code, puis écris-nous :</b> pour la fiche sur notre serveur, envoie le code de joueur affiché dans <b>Paramètres → Compte → Confidentialité</b> à {B}. Sans code, indique ton nom Play Games. En invité, copie le code avant d’effacer le téléphone ; sans lui, nous ne pouvons pas retrouver ta fiche.'),
                   ('<b>Telefon ve bulut kaydı:</b> <b>Ayarlar → Gizlilik &amp; Veriler → Veri / Hesap Silme → Yerel verileri sil</b>. Play Games’e girdiysen bulut kaydı da silinir. Geri alınamaz.',
                    '<b>Phone and cloud save:</b> <b>Settings → Privacy &amp; Data → Delete data / account → Delete local data</b>. If you are signed in to Play Games, the cloud save is deleted too. This cannot be undone.',
                    '<b>Handy und Cloud-Spielstand:</b> <b>Einstellungen → Datenschutz → Lokale Daten löschen</b>. Bist du bei Play Games angemeldet, wird auch der Cloud-Spielstand gelöscht. Das lässt sich nicht rückgängig machen.',
                    '<b>Téléphone et sauvegarde en ligne :</b> <b>Paramètres → Confidentialité → Supprimer les données locales</b>. Si tu es connecté à Play Games, la sauvegarde en ligne est aussi supprimée. C’est irréversible.'),
                   ('<b>Android:</b> oyunu kaldırmak ya da uygulama verilerini temizlemek telefondaki kaydı siler, bulut kaydını silmez.', '<b>Android:</b> uninstalling the game or clearing its data removes the save on the phone, not the cloud save.',
                    '<b>Android:</b> Deinstallieren oder App-Daten löschen entfernt den Spielstand auf dem Handy, nicht den in der Cloud.', '<b>Android :</b> désinstaller le jeu ou effacer ses données supprime la partie du téléphone, pas la sauvegarde en ligne.'), BMR_PGS_DEL), BMR_ERASED),
)

# ---------- Sızıntı ----------
SZ_SHORT = swap(BMR['short'],
    ('Hediye sunucumuz küçük bir oyuncu kaydı tutar, ilerlemeni görmez.', 'Our gift server keeps a small player record and does not see your progress.', 'Unser Geschenkserver führt einen kleinen Spielereintrag und sieht deinen Fortschritt nicht.', 'Notre serveur de cadeaux garde une petite fiche de joueur et ne voit pas ta progression.'),
    ('Hediye sunucumuz küçük bir oyuncu kaydı ve ilerlemenle ilgili birkaç sayı tutar, oyun kaydını görmez.', 'Our gift server keeps a small player record and a few numbers about your progress; it does not see your save.', 'Unser Geschenkserver führt einen kleinen Spielereintrag und einige Zahlen zu deinem Fortschritt; deinen Spielstand sieht er nicht.', 'Notre serveur de cadeaux garde une petite fiche de joueur et quelques chiffres sur ta progression ; il ne voit pas ta sauvegarde.'))
SZ_INTRO = swap(gift_intro('2.8.0'),
    ('Oyun ilerlemen ve kayıtların bu sunucuya gönderilmez.', 'Your progress and saves are not sent to this server.', 'Dein Fortschritt und deine Spielstände werden nicht an diesen Server gesendet.', 'Ta progression et tes sauvegardes ne lui sont pas envoyées.'),
    ('Oyun kaydın bu sunucuya gönderilmez.', 'Your save is not sent to this server.', 'Dein Spielstand wird nicht an diesen Server gesendet.', 'Ta sauvegarde ne lui est pas envoyée.'))
# Block Merge Rush sends one thing about the game itself: the weekly best Classic score of a signed-in player (owner, checked in 1.0.16 and 1.0.17)
BMR['short'] = swap(BMR['short'],
    ('Hediye sunucumuz küçük bir oyuncu kaydı tutar, ilerlemeni görmez.', 'Our gift server keeps a small player record and does not see your progress.', 'Unser Geschenkserver führt einen kleinen Spielereintrag und sieht deinen Fortschritt nicht.', 'Notre serveur de cadeaux garde une petite fiche de joueur et ne voit pas ta progression.'),
    ('Hediye sunucumuz küçük bir oyuncu kaydı tutar. İlerlemen ve kayıtların gönderilmez; yalnız Play Games ile girdiysen haftalık turnuva için en iyi Klasik skorun gönderilir.', 'Our gift server keeps a small player record. Your progress and saves are not sent; only if you sign in with Play Games, your best Classic score of the week is sent for the weekly tournament.', 'Unser Geschenkserver führt einen kleinen Spielereintrag. Fortschritt und Spielstände werden nicht gesendet; nur wenn du mit Play Games angemeldet bist, wird für das Wochenturnier dein bester Klassik-Punktestand der Woche gesendet.', 'Notre serveur de cadeaux garde une petite fiche de joueur. Ta progression et tes sauvegardes ne sont pas envoyées ; seulement si tu es connecté à Play Games, ton meilleur score Classique de la semaine est envoyé pour le tournoi.'))
BMR['server'] = swap(BMR['server'],
    ('Oyun ilerlemen ve kayıtların bu sunucuya gönderilmez.</b>', 'Your progress and saves are not sent to this server.</b>', 'Dein Fortschritt und deine Spielstände werden nicht an diesen Server gesendet.</b>', 'Ta progression et tes sauvegardes ne lui sont pas envoyées.</b>'),
    ('Oyun ilerlemen ve kayıtların bu sunucuya gönderilmez.</b> Tek istisna haftalık turnuvadır: Play Games ile girdiysen haftanın en iyi Klasik skoru gönderilir. Giriş yapmazsan ya da Ayarlar’dan bağlantıyı kesersen yeni skor gönderilmez.', 'Your progress and saves are not sent to this server.</b> The only exception is the weekly tournament: if you are signed in to Play Games, your best Classic score of the week is sent. If you do not sign in, or disconnect in Settings, no new score is sent.', 'Dein Fortschritt und deine Spielstände werden nicht an diesen Server gesendet.</b> Einzige Ausnahme ist das Wochenturnier: Bist du bei Play Games angemeldet, wird dein bester Klassik-Punktestand der Woche gesendet. Ohne Anmeldung oder nach dem Trennen in den Einstellungen wird kein neuer Punktestand gesendet.', 'Ta progression et tes sauvegardes ne lui sont pas envoyées.</b> Seule exception, le tournoi de la semaine : si tu es connecté à Play Games, ton meilleur score Classique de la semaine est envoyé. Sans connexion, ou après déconnexion dans les Paramètres, aucun nouveau score n’est envoyé.'))
BMR['date'] = ('29 Aralık 2026', 'December 29, 2026', '29. Dezember 2026', '29 décembre 2026')
SZ_GANG = ('<b>Çete (2.12.0 ve sonrası):</b> bir çeteye katılırsan çete üyeliğin ve oyunun gönderdiği haftalık puanın. Play Games adın ve puanın çete üyelerine görünür. Çeteden istediğin an ayrılabilirsin.',
           '<b>Gang (2.12.0 and later):</b> if you join a gang, your membership and the weekly points the game sends. Gang members can see your Play Games name and points. You can leave a gang at any time.',
           '<b>Gang (ab 2.12.0):</b> wenn du einer Gang beitrittst, deine Mitgliedschaft und die wöchentlichen Punkte, die das Spiel sendet. Gangmitglieder sehen deinen Play-Games-Namen und deine Punkte. Du kannst die Gang jederzeit verlassen.',
           '<b>Gang (à partir de 2.12.0) :</b> si tu rejoins un gang, ton appartenance et les points hebdomadaires envoyés par le jeu. Les membres du gang voient ton nom Play Games et tes points. Tu peux quitter un gang à tout moment.')
SZ_PROGRESS = ('<b>Oyundaki ilerlemen (2.13.0 ve sonrası):</b> Destek verebilmek için oyundaki ilerlemeni (seviye, kredi, sızma sayısı gibi sayılar) hediye sunucumuza göndeririz. Verinin silinmesini isteyince bu da silinir.',
               '<b>Your in-game progress (2.13.0 and later):</b> so that we can help you, the game sends your progress (numbers such as level, credits and hacks) to our gift server. It is deleted too when you ask us to delete your data.',
               '<b>Dein Spielfortschritt (ab 2.13.0):</b> Damit wir dir helfen können, sendet das Spiel deinen Fortschritt (Zahlen wie Level, Credits und Hacks) an unseren Geschenkserver. Er wird ebenfalls gelöscht, wenn du die Löschung deiner Daten verlangst.',
               '<b>Ta progression dans le jeu (à partir de 2.13.0) :</b> pour pouvoir t’aider, le jeu envoie ta progression (des chiffres comme le niveau, les crédits et les piratages) à notre serveur de cadeaux. Elle est aussi supprimée quand tu demandes la suppression de tes données.')
SZ_ERASED = swap(ERASED, ('notlar, skorların ve destek mesajların', 'notes, scores and support messages', 'Notizen, Punktestände und Supportnachrichten', 'les notes, tes scores et tes messages d’assistance'),
                 ('notlar, skorların, oyundaki ilerlemen, çete üyeliğin ve destek mesajların', 'notes, scores, in-game progress, gang membership and support messages', 'Notizen, Punktestände, Spielfortschritt, Gang-Mitgliedschaft und Supportnachrichten', 'les notes, tes scores, ta progression, ton appartenance à un gang et tes messages d’assistance'))
Z = mailto('Sizinti%20-%20Data%20deletion')
SIZINTI = dict(
    file='sizinti/index.html', url='/sizinti/', icon='sizinti-icon', page='sizinti',
    name=('Sızıntı: Hacker Hayatı',) + ('Sizinti: Hacker Life',) * 3,
    scope=('Bütün sürümler, en yenisi 2.13.0', 'All versions, latest 2.13.0', 'Alle Versionen, aktuell 2.13.0', 'Toutes les versions, la plus récente étant la 2.13.0'),
    short=SZ_SHORT,
    date=('29 Aralık 2026', 'December 29, 2026', '29. Dezember 2026', '29 décembre 2026'),
    phone=p('Oyun ilerlemen, ayarların ve işlenen satın alma fişleri telefonunda saklanır. Android yedeklemen açıksa bunlar kendi Google hesabının yedeğine girebilir; biz erişemeyiz.',
            'Your progress, settings and processed purchase receipts are stored on your phone. If Android backup is on, they may be included in your own Google account backup, which we cannot access.',
            'Fortschritt, Einstellungen und verarbeitete Kaufbelege werden auf deinem Handy gespeichert. Ist die Android-Sicherung aktiv, können sie in der Sicherung deines Google-Kontos landen; darauf haben wir keinen Zugriff.',
            'Ta progression, tes réglages et les reçus d’achat traités sont stockés sur ton téléphone. Si la sauvegarde Android est active, ils peuvent figurer dans la sauvegarde de ton compte Google, à laquelle nous n’avons pas accès.'),
    pgs=join(p('Giriş isteğe bağlıdır. Giriş yaparsan:', 'Signing in is optional. If you sign in:', 'Die Anmeldung ist freiwillig. Wenn du dich anmeldest:', 'La connexion est facultative. Si tu te connectes :'),
             ul(BMR_ACH := ('Başarımların ve skorların Google Play Games’e gönderilir, profil ayarına göre diğer oyunculara görünebilir.', 'your achievements and scores are sent to Google Play Games and, depending on your profile settings, may be visible to other players;', 'werden Erfolge und Punktestände an Google Play Games gesendet und können je nach Profileinstellung für andere sichtbar sein;', 'tes succès et scores sont envoyés à Google Play Games et peuvent être visibles des autres selon les réglages de ton profil ;'),
                ('Oyun kaydının bir kopyası Google hesabında saklanır.', 'a copy of your save is kept in your Google account;', 'wird eine Kopie deines Spielstands in deinem Google-Konto aufbewahrt;', 'une copie de ta partie est conservée dans ton compte Google ;'),
                ('Oyun, kayıtları ayırmak için oyuncu kimliğini ve adını alır.', 'the game receives your player ID and name to keep saves apart.', 'erhält das Spiel deine Spieler-ID und deinen Namen, um Spielstände zu trennen.', 'le jeu reçoit ton identifiant et ton nom de joueur pour séparer les parties.')),
             p('Görünürlüğü ve verileri Play Games uygulamasının ayarlarından yönetebilirsin.', 'You can manage visibility and data in the settings of the Play Games app.', 'Sichtbarkeit und Daten verwaltest du in den Einstellungen der Play-Games-App.', 'Tu gères la visibilité et les données dans les réglages de l’application Play Games.')),
    server=join(SZ_INTRO, ul(GUEST, PGSID, always('destek kodu', 'support code', 'Supportcode', 'code d’assistance'), support('2.10.0'), SZ_GANG, SZ_PROGRESS, LOGS), NOSALE),
    push=p('Bildirimler yalnızca açarsan gelir. 2.9.0 sürümünden itibaren, açtığında Google Firebase telefonundaki oyuna bir bildirim kimliği verir; bu kimlik ve oyun dilin sunucumuzda tutulur ve sadece hediye ve destek cevabı haberi için kullanılır. Bildirimde ödül ya da mesaj metni yazmaz. Oyunun ayarlarından kapatınca kimlik silinir. Oyun hatırlatıcıları telefonunda kurulur.',
           'Notifications arrive only if you turn them on. From version 2.9.0, Google Firebase then gives the game on your phone a notification ID; this ID and your game language are kept on our server and used only for news about gifts and support answers. The notification contains no reward or message text. Turning notifications off in the game settings deletes the ID. Game reminders are set on your phone.',
           'Benachrichtigungen kommen nur, wenn du sie einschaltest. Ab Version 2.9.0 vergibt Google Firebase dann eine Benachrichtigungs-ID für das Spiel auf deinem Handy; diese ID und deine Spielsprache liegen auf unserem Server und dienen nur Hinweisen zu Geschenken und Supportantworten. Belohnung und Nachrichtentext stehen nicht darin. Schaltest du sie in den Spieleinstellungen aus, wird die ID gelöscht. Spielerinnerungen werden auf deinem Handy eingerichtet.',
           'Les notifications n’arrivent que si tu les actives. À partir de la version 2.9.0, Google Firebase attribue alors un identifiant de notification au jeu sur ton téléphone ; cet identifiant et la langue du jeu sont conservés sur notre serveur et ne servent qu’à annoncer cadeaux et réponses de l’assistance. La notification ne contient ni récompense ni texte de message. Si tu les désactives dans les réglages du jeu, l’identifiant est supprimé. Les rappels du jeu sont programmés sur ton téléphone.'),
    ads=join(p('Reklamları Google AdMob gösterir: görevler arasında seyrek geçiş reklamı ve kendi isteğinle izlediğin ödüllü reklam. Destekçi paketi görev arası reklamları kaldırır.',
                 'Ads are shown by Google AdMob: occasional interstitials between missions and rewarded ads you choose to watch. The Supporter pack removes the ads between missions.',
                 'Werbung zeigt Google AdMob: gelegentliche Zwischenanzeigen zwischen Missionen und Werbung mit Belohnung, die du selbst startest. Das Unterstützerpaket entfernt die Werbung zwischen Missionen.',
                 'Les publicités sont diffusées par Google AdMob : de rares interstitiels entre les missions et des publicités avec récompense que tu choisis de regarder. Le pack Supporter retire les publicités entre les missions.'),
             ADMOB, consent('Ayarlar → Gizlilik → Reklam tercihleri', 'Settings → Privacy → Ad choices', 'Settings → Privacy → Ad choices', 'Settings → Privacy → Ad choices')),
    buy=p('Destekçi paketi, başlangıç paketi ve kredi paketleri Google Play üzerinden satılır. Ödemeyi Google Play yürütür; kart bilgin ve ödeme bilgilerin bize ulaşmaz. Satın alma sunucumuz yoktur: oyun hangi ürünü aldığını Google Play’den öğrenir ve iki kez vermemek için fişi telefonda saklar.',
          'The Supporter pack, starter pack and credit packs are sold through Google Play. Google Play handles the payment; your card and payment details never reach us. We run no purchase server: the game learns from Google Play what you bought and keeps the receipt on the phone so nothing is given twice.',
          'Unterstützerpaket, Startpaket und Kreditpakete werden über Google Play verkauft. Die Zahlung wickelt Google Play ab; Karten- und Zahlungsdaten erreichen uns nie. Einen Kaufserver haben wir nicht: Das Spiel erfährt von Google Play, was du gekauft hast, und bewahrt den Beleg auf dem Handy auf, damit nichts doppelt vergeben wird.',
          'Le pack Supporter, le pack de départ et les packs de crédits sont vendus via Google Play. Google Play gère le paiement ; ta carte et tes données de paiement ne nous parviennent jamais. Nous n’avons pas de serveur d’achat : le jeu apprend de Google Play ce que tu as acheté et garde le reçu sur le téléphone pour ne rien donner deux fois.'),
    own=ul(('<b>Değerlendirme:</b> oyun Google Play’in değerlendirme penceresini açabilir. Yazdığın yorumu Google işler.', '<b>Rating:</b> the game may open Google Play’s rating window. Google processes what you write there.',
            '<b>Bewertung:</b> Das Spiel kann das Bewertungsfenster von Google Play öffnen. Was du dort schreibst, verarbeitet Google.', '<b>Évaluation :</b> le jeu peut ouvrir la fenêtre d’évaluation de Google Play. Google traite ce que tu y écris.'),
           ('<b>Kurgu:</b> oyundaki hack, banka ve borsa tamamen kurgudur. Oyun telefonundaki dosyalara, mesajlara ya da banka uygulamalarına erişmez.', '<b>Fiction:</b> the hacking, banking and stock market in the game are pure fiction. The game does not access files, messages or banking apps on your phone.',
            '<b>Fiktion:</b> Hacking, Bank und Börse im Spiel sind frei erfunden. Das Spiel greift nicht auf Dateien, Nachrichten oder Banking-Apps deines Handys zu.', '<b>Fiction :</b> le piratage, la banque et la bourse du jeu sont inventés. Le jeu n’accède ni aux fichiers, ni aux messages, ni aux applications bancaires de ton téléphone.')),
    perm=p('İnternet ve ağ durumu (reklam, Play Games, satın alma, hediye), titreşim, bildirim (yalnızca izin verirsen), Google Play Faturalandırma ve reklam kimliği. Konum, kişiler, kamera, mikrofon ve dosya izni istemez.',
           'Internet and network state (ads, Play Games, purchases, gifts), vibration, notifications (only if you allow them), Google Play Billing and the advertising ID. It does not ask for location, contacts, camera, microphone or files.',
           'Internet und Netzwerkstatus (Werbung, Play Games, Käufe, Geschenke), Vibration, Benachrichtigungen (nur mit deiner Erlaubnis), Google Play-Abrechnung und Werbe-ID. Standort, Kontakte, Kamera, Mikrofon und Dateien werden nicht angefragt.',
           'Internet et état du réseau (publicités, Play Games, achats, cadeaux), vibration, notifications (seulement avec ton accord), facturation Google Play et identifiant publicitaire. Il ne demande ni position, ni contacts, ni caméra, ni micro, ni fichiers.'),
    who2=BMR['who2'], keep=BMR['keep'],
    delete=join(ul((f'<b>Önce kodunu kopyala, sonra bize yaz:</b> sunucudaki kayıt için <b>Ayarlar</b>’ın en altındaki destek kodunu {Z} adresine gönder. Misafirsen oyunu kaldırmadan önce kodu kopyala; kod olmadan kaydını bulamayız.',
                    f'<b>Copy your code first, then write to us:</b> for the record on our server, send the support code at the bottom of <b>Settings</b> to {Z}. If you are a guest, copy the code before uninstalling; without it we cannot find your record.',
                    f'<b>Erst Code kopieren, dann schreiben:</b> Für den Eintrag auf unserem Server sende den Supportcode ganz unten in den Einstellungen (<b>Settings</b>) an {Z}. Als Gast kopiere den Code vor dem Deinstallieren; ohne ihn finden wir den Eintrag nicht.',
                    f'<b>Copie d’abord ton code, puis écris-nous :</b> pour la fiche sur notre serveur, envoie le code d’assistance en bas des réglages (<b>Settings</b>) à {Z}. En invité, copie le code avant de désinstaller ; sans lui, nous ne pouvons pas retrouver ta fiche.'),
                   ('<b>Telefon:</b> oyunu kaldırmak ya da Android ayarlarından uygulama verilerini temizlemek telefondaki kaydı siler, bulut kaydını silmez.', '<b>Phone:</b> uninstalling the game or clearing its data in the Android settings removes the save on the phone, not the cloud save.',
                    '<b>Handy:</b> Deinstallieren oder App-Daten in den Android-Einstellungen löschen entfernt den Spielstand auf dem Handy, nicht den in der Cloud.', '<b>Téléphone :</b> désinstaller le jeu ou effacer ses données dans les réglages Android supprime la partie du téléphone, pas la sauvegarde en ligne.'), PGS_DEL), SZ_ERASED),
)

# ---------- Transit Empire: World ----------
W = mailto('Transit%20Empire%20World%20-%20Data%20deletion')
OSM = '<a href="https://osmfoundation.org/wiki/Privacy_Policy">{}</a>'
TRANSIT = dict(
    file='legal/transit-empire-world/index.html', url='/legal/transit-empire-world/', icon='transit-icon', page='transit-empire-world',
    name=('Transit Empire: World',) * 4,
    scope=('Kapalı test, sürüm 0.9.16 ve öncesi', 'Closed test, version 0.9.16 and earlier', 'Geschlossener Test, Version 0.9.16 und früher', 'Test fermé, version 0.9.16 et antérieures'),
    short=ul(('Oynamak için hesap gerekmez, şirketin telefonunda durur.', 'No account is needed to play; your company stays on your phone.', 'Zum Spielen brauchst du kein Konto; dein Unternehmen bleibt auf deinem Handy.', 'Aucun compte n’est nécessaire pour jouer ; ton entreprise reste sur ton téléphone.'),
             ('Sunucumuz yalnızca satın almaları doğrulamak içindir.', 'Our server is only there to verify purchases.', 'Unser Server dient nur der Prüfung von Käufen.', 'Notre serveur sert uniquement à vérifier les achats.'),
             ('Yalnızca kendi isteğinle izlediğin ödüllü reklam var; Google AdMob gösterir.', 'There are only rewarded ads you choose to watch, shown by Google AdMob.', 'Es gibt nur Werbung mit Belohnung, die du selbst startest; sie kommt von Google AdMob.', 'Il n’y a que des publicités avec récompense que tu choisis de regarder, diffusées par Google AdMob.'),
             ('Harita OpenStreetMap’ten indirilir, konumun kullanılmaz.', 'The map is downloaded from OpenStreetMap; your location is not used.', 'Die Karte kommt von OpenStreetMap; dein Standort wird nicht genutzt.', 'La carte vient d’OpenStreetMap ; ta position n’est pas utilisée.')),
    phone=p('Şirket adın ve logon, filon, hatların, ilerlemen, ayarların, satın alma onayların ve indirilen harita parçaları telefonunda saklanır.',
            'Your company name and logo, fleet, routes, progress, settings, purchase confirmations and downloaded map tiles are stored on your phone.',
            'Name und Logo deines Unternehmens, Flotte, Linien, Fortschritt, Einstellungen, Kaufbestätigungen und geladene Kartenteile werden auf deinem Handy gespeichert.',
            'Le nom et le logo de ton entreprise, ta flotte, tes lignes, ta progression, tes réglages, les confirmations d’achat et les morceaux de carte téléchargés sont stockés sur ton téléphone.'),
    pgs=join(p('Giriş isteğe bağlıdır ve yalnızca Play Games’in açık olduğu sürümlerde görünür. Giriş yaparsan:', 'Signing in is optional and appears only in versions where Play Games is switched on. If you sign in:', 'Die Anmeldung ist freiwillig und erscheint nur in Versionen, in denen Play Games aktiv ist. Wenn du dich anmeldest:', 'La connexion est facultative et n’apparaît que dans les versions où Play Games est activé. Si tu te connectes :'),
             ul(('Oyun, oyuncu kimliğini ve adını alır.', 'the game receives your player ID and name;', 'erhält das Spiel deine Spieler-ID und deinen Namen;', 'le jeu reçoit ton identifiant et ton nom de joueur ;'),
                ('Bulut yedekleme açıkken şirket kayıtlarının bir kopyası Google hesabında saklanır.', 'while cloud backup is on, a copy of your company saves is kept in your Google account.', 'wird bei aktiver Cloud-Sicherung eine Kopie deiner Spielstände in deinem Google-Konto aufbewahrt.', 'une copie de tes parties est conservée dans ton compte Google tant que la sauvegarde en ligne est active.')),
             p('Yedeklemeyi ve bağlantıyı <b>Ayarlar → Hesap</b> bölümünden yönetirsin.', 'Manage backup and connection under <b>Settings → Account</b>.', 'Sicherung und Verbindung verwaltest du unter <b>Settings → Account</b>.', 'Tu gères la sauvegarde et la connexion dans <b>Settings → Account</b>.')),
    server=join(p('Doğrulama sunucumuz yalnızca satın almanın açık olduğu sürümlerde kullanılır. Hediye sunucusuna bağlanmaz ve şirket kayıtların sunucumuza gönderilmez. İşlenenler:',
                  'Our verification server is used only in versions where purchases are switched on. The game does not use a gift server, and your company saves are not sent to our server. It processes:',
                  'Unser Prüfserver wird nur in Versionen genutzt, in denen Käufe aktiv sind. Einen Geschenkserver nutzt das Spiel nicht, und deine Spielstände werden nicht an unseren Server gesendet. Verarbeitet werden:',
                  'Notre serveur de vérification n’est utilisé que dans les versions où les achats sont activés. Le jeu n’utilise pas de serveur de cadeaux et tes parties ne sont pas envoyées à notre serveur. Il traite :'),
                ul(('<b>Satın alırken:</b> ürün, satın alma kodu, sezon, uygulama adı ve Google sipariş numarası. Satın alma kodunun yalnızca özeti saklanır.', '<b>When you buy:</b> product, purchase token, season, app name and Google order number. Only a hash of the purchase token is stored.',
                    '<b>Beim Kauf:</b> Produkt, Kauf-Token, Saison, App-Name und Google-Bestellnummer. Vom Kauf-Token wird nur ein Hash gespeichert.', '<b>Lors d’un achat :</b> le produit, le jeton d’achat, la saison, le nom de l’application et le numéro de commande Google. Seule une empreinte du jeton est conservée.'),
                   ('<b>Play Games ile girdiysen:</b> oyuncu kimliğin ve ona bağlı sezon bileti ya da başlangıç paketi; böylece yeni telefonda geri gelir.', '<b>If you are signed in to Play Games:</b> your player ID and the season pass or starter pack linked to it, so they return on a new phone.',
                    '<b>Wenn du bei Play Games angemeldet bist:</b> deine Spieler-ID und der damit verknüpfte Saisonpass oder das Startpaket, damit sie auf einem neuen Handy zurückkommen.', '<b>Si tu es connecté à Play Games :</b> ton identifiant de joueur et le pass de saison ou le pack de départ qui y sont liés, pour les retrouver sur un nouveau téléphone.')),
                NOSALE),
    push=p('Oyun bildirim göndermez ve bildirim kimliği toplamaz.', 'The game sends no notifications and collects no notification ID.', 'Das Spiel sendet keine Benachrichtigungen und erfasst keine Benachrichtigungs-ID.', 'Le jeu n’envoie pas de notifications et ne collecte aucun identifiant de notification.'),
    ads=join(p('Yalnızca kendi isteğinle izlediğin ödüllü reklamlar vardır, bunları Google AdMob gösterir. Reklam önceden yüklendiği için oyun, reklam izlemesen de Google’a bağlanabilir.',
                 'There are only rewarded ads you choose to watch, shown by Google AdMob. Because an ad is loaded in advance, the game may connect to Google even if you do not watch one.',
                 'Es gibt nur Werbung mit Belohnung, die du selbst startest; sie kommt von Google AdMob. Da eine Anzeige vorab geladen wird, kann sich das Spiel auch dann mit Google verbinden, wenn du keine ansiehst.',
                 'Il n’y a que des publicités avec récompense que tu choisis de regarder, diffusées par Google AdMob. Comme une publicité est chargée à l’avance, le jeu peut se connecter à Google même si tu n’en regardes pas.'),
             ADMOB, consent('Ayarlar → Reklam gizlilik tercihleri', 'Settings → Ad privacy choices', 'Settings → Ad privacy choices', 'Settings → Ad privacy choices')),
    buy=p('Satın alma açık olduğunda altın paketleri, başlangıç paketi ve sezon bileti Google Play üzerinden satılır. Ödemeyi Google Play yürütür; kart bilgin ve ödeme bilgilerin bize ulaşmaz. Satın almayı yukarıdaki doğrulama sunucumuz Google Play’den kontrol eder. Satın alma kapalıyken de oyun, ürün bilgisi için Google Play’e bağlanabilir.',
          'When purchases are switched on, gold packs, the starter pack and the season pass are sold through Google Play. Google Play handles the payment; your card and payment details never reach us. Our verification server above checks the purchase with Google Play. Even when purchases are off, the game may connect to Google Play for product information.',
          'Sind Käufe aktiv, werden Goldpakete, Startpaket und Saisonpass über Google Play verkauft. Die Zahlung wickelt Google Play ab; Karten- und Zahlungsdaten erreichen uns nie. Unser oben beschriebener Prüfserver gleicht den Kauf mit Google Play ab. Auch wenn Käufe aus sind, kann sich das Spiel für Produktinformationen mit Google Play verbinden.',
          'Quand les achats sont activés, les packs d’or, le pack de départ et le pass de saison sont vendus via Google Play. Google Play gère le paiement ; ta carte et tes données de paiement ne nous parviennent jamais. Notre serveur de vérification décrit plus haut contrôle l’achat auprès de Google Play. Même quand les achats sont désactivés, le jeu peut se connecter à Google Play pour les informations produit.'),
    own=ul(('<b>Sokak haritası:</b> harita parçaları OpenStreetMap Vakfı’nın sunucularından indirilir. Bu sunucular IP adresini, oyunu tanıtan bilgiyi ve baktığın harita bölgesini görür; bu, telefonunun konumu değildir. ' + OSM.format('OpenStreetMap gizlilik politikası'),
            '<b>Street map:</b> map tiles are downloaded from the servers of the OpenStreetMap Foundation. They see your IP address, information identifying the game and the map area you are viewing; this is not the location of your phone. ' + OSM.format('OpenStreetMap privacy policy'),
            '<b>Straßenkarte:</b> Kartenteile werden von den Servern der OpenStreetMap Foundation geladen. Diese sehen deine IP-Adresse, Angaben zum Spiel und den angezeigten Kartenausschnitt; das ist nicht der Standort deines Handys. ' + OSM.format('Datenschutz bei OpenStreetMap'),
            '<b>Carte des rues :</b> les morceaux de carte sont téléchargés depuis les serveurs de la Fondation OpenStreetMap. Ils voient ton adresse IP, des informations identifiant le jeu et la zone de carte affichée ; ce n’est pas la position de ton téléphone. ' + OSM.format('Politique de confidentialité d’OpenStreetMap')),
           ('<b>Yol çizimi:</b> hatların gerçek yolları izlemesi için oyun, iki terminalin koordinatlarını FOSSGIS e.V.’nin (Almanya) işlettiği <a href="https://routing.openstreetmap.de/about.html">routing.openstreetmap.de</a> sunucusuna gönderir. Bu sunucu da IP adresini ve oyunu tanıtan bilgiyi görür. Gönderilen, oyundaki terminallerin yeridir, senin konumun değil.',
            '<b>Drawing roads:</b> so that lines follow real roads, the game sends the coordinates of two terminals to the server <a href="https://routing.openstreetmap.de/about.html">routing.openstreetmap.de</a>, run by FOSSGIS e.V. (Germany). It also sees your IP address and information identifying the game. What is sent is the position of terminals in the game, not your location.',
            '<b>Straßenverlauf:</b> Damit Linien echten Straßen folgen, sendet das Spiel die Koordinaten zweier Terminals an den Server <a href="https://routing.openstreetmap.de/about.html">routing.openstreetmap.de</a>, betrieben vom FOSSGIS e.V. (Deutschland). Auch er sieht deine IP-Adresse und Angaben zum Spiel. Gesendet wird die Lage der Terminals im Spiel, nicht dein Standort.',
            '<b>Tracé des routes :</b> pour que les lignes suivent de vraies routes, le jeu envoie les coordonnées de deux terminaux au serveur <a href="https://routing.openstreetmap.de/about.html">routing.openstreetmap.de</a>, exploité par FOSSGIS e.V. (Allemagne). Il voit aussi ton adresse IP et des informations identifiant le jeu. Ce qui est envoyé est la position de terminaux du jeu, pas la tienne.'),
           ('<b>Eski test sürümleri:</b> 0.9.6 R75 sürümünde Play Games hesabı ve gerçek parayla satın alma yoktur. 0.9.15’ten önceki sürümler satın alma doğrulamasında cihaz kimliğinin kısaltılmış özetini de gönderebilir; yeni sürümler göndermez.',
            '<b>Older test versions:</b> version 0.9.6 R75 has no Play Games account and no real-money purchases. Versions before 0.9.15 may also send a shortened hash of the device ID when verifying a purchase; newer versions do not.',
            '<b>Ältere Testversionen:</b> Version 0.9.6 R75 hat kein Play-Games-Konto und keine Käufe mit echtem Geld. Versionen vor 0.9.15 können bei der Kaufprüfung auch einen gekürzten Hash der Geräte-ID senden; neuere nicht.',
            '<b>Anciennes versions de test :</b> la version 0.9.6 R75 n’a ni compte Play Games ni achats réels. Les versions antérieures à 0.9.15 peuvent aussi envoyer une empreinte raccourcie de l’identifiant de l’appareil lors de la vérification d’un achat ; les plus récentes ne le font pas.')),
    perm=p('İnternet ve ağ durumu (harita, reklam, Play Games, satın alma), Google Play Faturalandırma ve reklam kimliği. Google’ın reklam ve ödeme kitaplıkları birkaç teknik izin daha ekler. Konum, kişiler, kamera, mikrofon ve dosya izni istemez.',
           'Internet and network state (map, ads, Play Games, purchases), Google Play Billing and the advertising ID. Google’s ad and payment libraries add a few more technical permissions. It does not ask for location, contacts, camera, microphone or files.',
           'Internet und Netzwerkstatus (Karte, Werbung, Play Games, Käufe), Google Play-Abrechnung und Werbe-ID. Googles Werbe- und Zahlungsbibliotheken fügen einige technische Berechtigungen hinzu. Standort, Kontakte, Kamera, Mikrofon und Dateien werden nicht angefragt.',
           'Internet et état du réseau (carte, publicités, Play Games, achats), facturation Google Play et identifiant publicitaire. Les bibliothèques publicitaires et de paiement de Google ajoutent quelques autorisations techniques. Il ne demande ni position, ni contacts, ni caméra, ni micro, ni fichiers.'),
    who2=join(ul(fill(G_PROC, *NONE), ('<b>OpenStreetMap Vakfı:</b> harita parçaları.', '<b>OpenStreetMap Foundation:</b> map tiles.', '<b>OpenStreetMap Foundation:</b> Kartenteile.', '<b>Fondation OpenStreetMap :</b> morceaux de carte.'), ('<b>FOSSGIS e.V. (Almanya):</b> yol çizimi.', '<b>FOSSGIS e.V. (Germany):</b> drawing roads.', '<b>FOSSGIS e.V. (Deutschland):</b> Straßenverlauf.', '<b>FOSSGIS e.V. (Allemagne) :</b> tracé des routes.')), SHARE),
    keep=ul(PHONE_KEEP, ('<b>Doğrulama sunucusundaki kayıt:</b> hesabını silene kadar. Satın alma kodunun özeti ve sipariş numarası, tekrar kullanımı ve iadeleri kontrol etmek için seninle bağı kalmadan saklanır.',
                         '<b>Record on the verification server:</b> until you delete your account data. The hash of the purchase token and the order number are kept, without any link to you, to check reuse and refunds.',
                         '<b>Eintrag auf dem Prüfserver:</b> bis du deine Kontodaten löschst. Hash des Kauf-Tokens und Bestellnummer bleiben ohne Bezug zu dir gespeichert, um Mehrfachnutzung und Erstattungen zu prüfen.',
                         '<b>Fiche sur le serveur de vérification :</b> jusqu’à la suppression de tes données de compte. L’empreinte du jeton d’achat et le numéro de commande sont conservés, sans lien avec toi, pour contrôler les réutilisations et les remboursements.'), GOOGLE_KEEP),
    delete=ul(('<b>Oyunun içinden:</b> <b>Ayarlar → Hesap → Hesap verilerimi sil</b>. Sunucudaki oyuncu kaydını, bu oyunun bulut kayıtlarını ve telefondaki bütün kayıtları siler. Bağlantı hatası olursa telefondan hiçbir şey silinmez, tekrar deneyebilirsin. Bulut kayıtlarının da silinmesi için önce giriş yap.',
               '<b>In the game:</b> <b>Settings → Account → Delete my account data</b>. It deletes the player record on our server, this game’s cloud saves and every save on the phone. If the connection fails, nothing is deleted from the phone and you can try again. Sign in first if you also want your cloud saves deleted.',
               '<b>Im Spiel:</b> <b>Settings → Account → Delete my account data</b>. Das löscht den Spielereintrag auf unserem Server, die Cloud-Spielstände dieses Spiels und alle Spielstände auf dem Handy. Bei einem Verbindungsfehler wird auf dem Handy nichts gelöscht und du kannst es erneut versuchen. Melde dich vorher an, wenn auch deine Cloud-Spielstände gelöscht werden sollen.',
               '<b>Dans le jeu :</b> <b>Settings → Account → Delete my account data</b>. Cela supprime ta fiche sur notre serveur, les sauvegardes en ligne de ce jeu et toutes les parties du téléphone. Si la connexion échoue, rien n’est supprimé du téléphone et tu peux réessayer. Connecte-toi d’abord si tu veux aussi supprimer tes sauvegardes cloud.'),
              ('<b>Tek bir şirket:</b> ana menüdeki <b>Kayıtları Yönet</b> bölümünden.', '<b>A single company:</b> under <b>Manage saves</b> in the main menu.', '<b>Ein einzelnes Unternehmen:</b> im Hauptmenü unter <b>Manage saves</b>.', '<b>Une seule entreprise :</b> dans <b>Manage saves</b> du menu principal.'),
              (f'<b>Oyuna giremiyorsan:</b> oyunun adını ve neyin silinmesini istediğini {W} adresine yaz. Telefondaki kaydı, oyunu kaldırarak silebilirsin.', f'<b>If you cannot open the game:</b> write the name of the game and what you want deleted to {W}. Uninstalling the game removes the saves on the phone.',
               f'<b>Wenn du das Spiel nicht öffnen kannst:</b> Schreib Spielname und was gelöscht werden soll an {W}. Beim Deinstallieren werden die Spielstände auf dem Handy entfernt.', f'<b>Si tu ne peux pas ouvrir le jeu :</b> écris le nom du jeu et ce que tu veux supprimer à {W}. Désinstaller le jeu supprime les parties du téléphone.'),
              (f'<b>Google’da kalanlar:</b> Google Play satın alma geçmişin ve Play Games profilin. Bunları {ACCOUNT} adresinden yönetirsin.', f'<b>What stays with Google:</b> your Google Play purchase history and Play Games profile. Manage them at {ACCOUNT}.',
               f'<b>Bei Google bleiben:</b> dein Kaufverlauf bei Google Play und dein Play-Games-Profil. Du verwaltest sie unter {ACCOUNT}.', f'<b>Ce qui reste chez Google :</b> ton historique d’achats Google Play et ton profil Play Games. Tu les gères sur {ACCOUNT}.')),
)

# ---------- Block Merge Rush after 1.0.16: birthday gift (1.0.18 and later) and rating window (1.0.17 and later) ----------
# ON since 30 December 2026: 1.0.19 is open to everyone.
BMR_BIRTHDAY = True
if BMR_BIRTHDAY:
    BMR['date'] = ('30 Aralık 2026', 'December 30, 2026', '30. Dezember 2026', '30 décembre 2026')
    BMR['phone'] = join(BMR['phone'], p(
        '<b>Doğum günü hediyesi (1.0.18 ve sonrası)</b> isteğe bağlıdır. İstersen yalnızca gün ve ay girersin, yıl sorulmaz. Tarih telefonunda saklanır, sunucumuza gönderilmez. Hediyeni alınca o günün tarihi oyun kaydına da yazılır; Play Games’e girdiysen kendi Google hesabındaki bulut kaydında da bulunur.',
        '<b>The birthday gift (1.0.18 and later)</b> is optional. If you want it, you enter only the day and month; we do not ask for the year. The date is stored on your phone and is not sent to our server. When you take the gift, the date of that day is also written into your save; if you are signed in to Play Games, it is also in the cloud save in your own Google account.',
        '<b>Das Geburtstagsgeschenk (ab 1.0.18)</b> ist freiwillig. Wenn du es möchtest, gibst du nur Tag und Monat ein; nach dem Jahr fragen wir nicht. Das Datum wird auf deinem Handy gespeichert und nicht an unseren Server gesendet. Wenn du das Geschenk abholst, wird das Datum dieses Tages auch in deinen Spielstand geschrieben; bist du bei Play Games angemeldet, steht es auch im Cloud-Spielstand in deinem eigenen Google-Konto.',
        '<b>Le cadeau d’anniversaire (à partir de 1.0.18)</b> est facultatif. Si tu le souhaites, tu indiques seulement le jour et le mois ; nous ne demandons pas l’année. La date est enregistrée sur ton téléphone et n’est pas envoyée à notre serveur. Quand tu prends le cadeau, la date de ce jour est aussi inscrite dans ta partie ; si tu es connecté à Play Games, elle figure aussi dans la sauvegarde en ligne de ton propre compte Google.'))
    BMR['own'] = join(BMR['own'], ul((
        '<b>Değerlendirme (1.0.17 ve sonrası):</b> Google Play’in değerlendirme penceresi çıkarsa değerlendirmen doğrudan Google’a gider; oyun ne verdiğini görmez.',
        '<b>Rating (1.0.17 and later):</b> if the Google Play rating window appears, your rating goes directly to Google; the game does not see what you gave.',
        '<b>Bewertung (ab 1.0.17):</b> Erscheint das Bewertungsfenster von Google Play, geht deine Bewertung direkt an Google; das Spiel sieht sie nicht.',
        '<b>Évaluation (à partir de 1.0.17) :</b> si la fenêtre d’évaluation de Google Play apparaît, ta note va directement à Google ; le jeu ne la voit pas.')))
    BMR['delete'] = swap(BMR['delete'],
        (' Geri alınamaz.</li>', ' This cannot be undone.</li>', ' Das lässt sich nicht rückgängig machen.</li>', ' C’est irréversible.</li>'),
        (' Girdiysen doğum günün de telefondan silinir. Geri alınamaz.</li>', ' Your birthday, if you entered it, is also deleted from the phone. This cannot be undone.</li>', ' Dein Geburtstag wird, falls du ihn eingegeben hast, ebenfalls vom Handy gelöscht. Das lässt sich nicht rückgängig machen.</li>', ' Ton anniversaire, si tu l’as indiqué, est aussi supprimé du téléphone. C’est irréversible.</li>'))

# Sızıntı, all current versions: full list of the progress numbers, and what Play Games collects itself
SIZINTI.update(
    pgs=join(SIZINTI['pgs'], p('Google Play Games ayrıca kendi analiz ve tanılama verilerini toplar.', 'Google Play Games also collects its own analytics and diagnostics.', 'Google Play Games erfasst außerdem eigene Analyse- und Diagnosedaten.', 'Google Play Games collecte aussi ses propres données d’analyse et de diagnostic.')),
    server=swap(SIZINTI['server'],
        ('(seviye, kredi, sızma sayısı gibi sayılar)', '(numbers such as level, credits and hacks)', '(Zahlen wie Level, Credits und Hacks)', '(des chiffres comme le niveau, les crédits et les piratages)'),
        ('(seviye, kredi, itibar, sızma, yıldız, bölge, koleksiyon, Sızıntı Yolu adımı ve Yeni Oyun+ sayıları)', '(numbers for level, credits, reputation, hacks, stars, districts, collection, Leak Road step and New Game+)', '(Zahlen zu Level, Credits, Ruf, Hacks, Sternen, Gebieten, Sammlung, Leak-Road-Stufe und New Game+)', '(des chiffres sur le niveau, les crédits, la réputation, les piratages, les étoiles, les zones, la collection, l’étape Leak Road et New Game+)')),
)

# ---------- Sızıntı 2.14.0: no ads, new Supporter pack, golden ticket ----------
# ON since 29 December 2026, just before 2.14.0 went to the closed test. The golden ticket is named only here, nowhere else on the site,
# until the owner says it is on sale. The news and the game page wait in WAITING (content.py) until the owner says 2.14.0 is out.
SZ_214 = True
if SZ_214:
    SIZINTI.update(
        scope=tuple(x.replace('2.13.0', '2.14.0') for x in SIZINTI['scope']),
        date=('29 Aralık 2026', 'December 29, 2026', '29. Dezember 2026', '29 décembre 2026'),
        short=swap(SIZINTI['short'],
            ('Reklamları Google AdMob gösterir.', 'Ads are shown by Google AdMob.', 'Werbung zeigt Google AdMob.', 'Les publicités sont diffusées par Google AdMob.'),
            ('2.14.0 sürümünden itibaren oyunda reklam yoktur.', 'From version 2.14.0 the game has no ads.', 'Ab Version 2.14.0 gibt es im Spiel keine Werbung.', 'À partir de la version 2.14.0, le jeu n’a pas de publicité.')),
        ads=join(p('<b>2.14.0 sürümünden itibaren oyunda reklam yoktur ve reklam kimliği kullanılmaz.</b> Aşağıdakiler yalnızca 2.13.0 ve önceki sürümler içindir:',
                   '<b>From version 2.14.0 the game has no ads and does not use the advertising ID.</b> The following applies only to version 2.13.0 and earlier:',
                   '<b>Ab Version 2.14.0 gibt es im Spiel keine Werbung, und die Werbe-ID wird nicht genutzt.</b> Das Folgende gilt nur für Version 2.13.0 und früher:',
                   '<b>À partir de la version 2.14.0, le jeu n’a pas de publicité et n’utilise pas l’identifiant publicitaire.</b> Ce qui suit ne concerne que la version 2.13.0 et les précédentes :'), SIZINTI['ads']),
        buy=join(SIZINTI['buy'], ul(
            ('<b>Destekçi paketi:</b> 2.14.0 sürümünden itibaren günlük bonus hakkını artırır, bir tema ve bir profil rozeti verir.', '<b>Supporter pack:</b> from version 2.14.0 it raises your daily bonuses and gives a theme and a profile badge.', '<b>Unterstützerpaket:</b> Ab Version 2.14.0 erhöht es deine Tagesboni und enthält ein Design und ein Profilabzeichen.', '<b>Pack Supporter :</b> à partir de la version 2.14.0, il augmente tes bonus du jour et donne un thème et un badge de profil.'),
            ('<b>Altın bilet:</b> satışa açıldığında Google Play’den tek seferlik alınır, Sızıntı Yolu’nda alındığı ay için geçerlidir ve kendiliğinden yenilenmez. Yeni bir veri toplamaz.', '<b>Golden ticket:</b> once on sale, it is a one-time purchase through Google Play, valid on Leak Road for the month in which it is bought, and does not renew automatically. It collects no new data.', '<b>Goldenes Ticket:</b> Sobald es verkauft wird, ist es ein einmaliger Kauf über Google Play, gilt auf der Leak Road für den Monat des Kaufs und verlängert sich nicht automatisch. Es erfasst keine neuen Daten.', '<b>Ticket d’or :</b> une fois en vente, c’est un achat unique via Google Play, valable sur Leak Road pour le mois de l’achat, sans renouvellement automatique. Il ne collecte aucune nouvelle donnée.'))),
        perm=swap(SIZINTI['perm'],
            ('(reklam, Play Games, satın alma, hediye)', '(ads, Play Games, purchases, gifts)', '(Werbung, Play Games, Käufe, Geschenke)', '(publicités, Play Games, achats, cadeaux)'),
            ('(Play Games, satın alma, hediye, çete)', '(Play Games, purchases, gifts, gangs)', '(Play Games, Käufe, Geschenke, Gangs)', '(Play Games, achats, cadeaux, gangs)')),
        who2=swap(SIZINTI['who2'], ('Play Games, AdMob, ',) * 4, ('Play Games, AdMob (yalnızca 2.13.0 ve öncesi), ', 'Play Games, AdMob (only 2.13.0 and earlier), ', 'Play Games, AdMob (nur 2.13.0 und früher), ', 'Play Games, AdMob (seulement 2.13.0 et avant), ')),
    )
    SIZINTI['perm'] = swap(SIZINTI['perm'],
        ('Google Play Faturalandırma ve reklam kimliği.', 'Google Play Billing and the advertising ID.', 'Google Play-Abrechnung und Werbe-ID.', 'facturation Google Play et identifiant publicitaire.'),
        ('Google Play Faturalandırma; 2.13.0 ve önceki sürümlerde ayrıca reklam ve reklam kimliği.', 'Google Play Billing; in version 2.13.0 and earlier also ads and the advertising ID.', 'Google Play-Abrechnung; in Version 2.13.0 und früher auch Werbung und Werbe-ID.', 'facturation Google Play ; dans la version 2.13.0 et les précédentes, aussi la publicité et l’identifiant publicitaire.'))

# ---------- Sızıntı 2.15.0: vault war and gang chat ----------
# On the site before the server and the version, as the owner asked (30 December 2026). Only here: not open to players yet, so no news and no game page.
SZ_WAR = ('<b>Kasa savaşı (2.15.0 ve sonrası):</b> katılırsan yayınladığın kasa, saldırılar ve sonuçları, haftalık savaş puanın. Play Games adın, kasana saldıranlara, saldırdığın oyuncuya ve sıralamada görünür. Katılmak isteğe bağlıdır; kasanı istediğin an yayından kaldırabilirsin.',
          '<b>Vault war (2.15.0 and later):</b> if you take part, the vault you publish, attacks and their results, and your weekly war points. Your Play Games name is visible to players who attack your vault, to players you attack and in the ranking. Taking part is optional; you can take your vault down at any time.',
          '<b>Tresorkrieg, „Vault war“ (ab 2.15.0):</b> wenn du mitmachst, deinen veröffentlichten Tresor, Angriffe und ihre Ergebnisse sowie deine wöchentlichen Kriegspunkte. Deinen Play-Games-Namen sehen Spieler, die deinen Tresor angreifen, Spieler, die du angreifst, und alle in der Rangliste. Die Teilnahme ist freiwillig; du kannst deinen Tresor jederzeit zurückziehen.',
          '<b>Guerre des coffres, « Vault war » (à partir de 2.15.0) :</b> si tu participes, le coffre que tu publies, les attaques et leurs résultats, et tes points de guerre hebdomadaires. Ton nom Play Games est visible par ceux qui attaquent ton coffre, par les joueurs que tu attaques et dans le classement. La participation est facultative ; tu peux retirer ton coffre à tout moment.')
SZ_CHAT = ('<b>Çete sohbeti (2.15.0 ve sonrası):</b> çetene gönderdiğin hazır mesajlar. Serbest yazı yoktur. Mesajları yalnızca çeten görür.',
           '<b>Gang chat (2.15.0 and later):</b> the ready-made messages you send to your gang. There is no free text. Only your gang sees the messages.',
           '<b>Gang-Chat (ab 2.15.0):</b> die vorgefertigten Nachrichten, die du an deine Gang schickst. Freien Text gibt es nicht. Nur deine Gang sieht die Nachrichten.',
           '<b>Discussion de gang (à partir de 2.15.0) :</b> les messages prédéfinis que tu envoies à ton gang. Il n’y a pas de texte libre. Seul ton gang voit les messages.')
SZ_KEEP = (('<b>Kasa saldırıları:</b> 30 gün.', '<b>Vault attacks:</b> 30 days.', '<b>Tresorangriffe:</b> 30 Tage.', '<b>Attaques de coffres :</b> 30 jours.'),
           ('<b>Çete sohbeti mesajları:</b> en çok 7 gün.', '<b>Gang chat messages:</b> up to 7 days.', '<b>Nachrichten im Gang-Chat:</b> höchstens 7 Tage.', '<b>Messages de la discussion de gang :</b> 7 jours au maximum.'))
SIZINTI.update(
    scope=tuple(x.replace('2.14.0', '2.15.0') for x in SIZINTI['scope']),
    date=('30 Aralık 2026', 'December 30, 2026', '30. Dezember 2026', '30 décembre 2026'),
    server=swap(SIZINTI['server'], tuple(f'<li>{x}</li>' for x in LOGS), tuple(f'<li>{a}</li><li>{b}</li><li>{c}</li>' for a, b, c in zip(SZ_WAR, SZ_CHAT, LOGS))),
    push=join(swap(SIZINTI['push'],
        ('sadece hediye ve destek cevabı haberi için kullanılır.', 'used only for news about gifts and support answers.', 'dienen nur Hinweisen zu Geschenken und Supportantworten.', 'ne servent qu’à annoncer cadeaux et réponses de l’assistance.'),
        ('sadece hediye, destek cevabı ve 2.15.0 sürümünden itibaren kasana saldırı haberi için kullanılır.', 'used only for news about gifts, support answers and, from version 2.15.0, attacks on your vault.', 'dienen nur Hinweisen zu Geschenken, Supportantworten und ab Version 2.15.0 zu Angriffen auf deinen Tresor.', 'ne servent qu’à annoncer les cadeaux, les réponses de l’assistance et, à partir de la version 2.15.0, les attaques contre ton coffre.')),
        p('Kasaya saldırı bildirimini oyunun ayarlarından ayrıca kapatabilirsin.', 'You can switch off notifications about attacks on your vault separately in the game settings.', 'Hinweise auf Angriffe auf deinen Tresor kannst du in den Spieleinstellungen einzeln ausschalten.', 'Tu peux désactiver séparément les notifications d’attaque contre ton coffre dans les réglages du jeu.')),
    keep=swap(SIZINTI['keep'], tuple(f'<li>{x}</li>' for x in SERVER_KEEP), tuple(f'<li>{a}</li><li>{b}</li><li>{c}</li>' for a, b, c in zip(SERVER_KEEP, *SZ_KEEP))),
    delete=swap(SIZINTI['delete'],
        ('çete üyeliğin ve destek mesajların', 'gang membership and support messages', 'Gang-Mitgliedschaft und Supportnachrichten', 'ton appartenance à un gang et tes messages d’assistance'),
        ('çete üyeliğin, çete sohbeti mesajların, kasan, saldırıların, savaş puanın ve destek mesajların', 'gang membership, gang chat messages, vault, attacks, war points and support messages', 'Gang-Mitgliedschaft, Nachrichten im Gang-Chat, deinen Tresor, deine Angriffe, Kriegspunkte und Supportnachrichten', 'ton appartenance à un gang, tes messages de discussion de gang, ton coffre, tes attaques, tes points de guerre et tes messages d’assistance')),
)

# ---------- Transit Empire 0.9.18: our gift server (LiveOps) ----------
# ON: 0.9.19 went to the closed test in December 2026; 0.9.17 and 0.9.18 never came out on their own.
# Same server as Block Merge Rush and Sızıntı, so hosts, logs and keeping time are their checked texts.
TEW_LIVEOPS = True
if TEW_LIVEOPS:
    TRANSIT.update(
        scope=('Kapalı test, sürüm 0.9.18 ve öncesi', 'Closed test, version 0.9.18 and earlier', 'Geschlossener Test, Version 0.9.18 und früher', 'Test fermé, version 0.9.18 et antérieures'),
        date=DATE,
        short=swap(TRANSIT['short'],
            ('Sunucumuz yalnızca satın almaları doğrulamak içindir.', 'Our server is only there to verify purchases.', 'Unser Server dient nur der Prüfung von Käufen.', 'Notre serveur sert uniquement à vérifier les achats.'),
            ('Sunucumuz hediyeler, duyurular ve destek için küçük bir oyuncu kaydı ve ilerlemenle ilgili birkaç sayı tutar. Şirket adın ve şirket kaydın gönderilmez.', 'For gifts, announcements and support, our server keeps a small player record and a few numbers about your progress. Your company name and save are not sent.', 'Für Geschenke, Neuigkeiten und Support führt unser Server einen kleinen Spielereintrag und einige Zahlen zu deinem Fortschritt. Name und Spielstand deines Unternehmens werden nicht gesendet.', 'Pour les cadeaux, les annonces et l’assistance, notre serveur garde une petite fiche de joueur et quelques chiffres sur ta progression. Le nom et la sauvegarde de ton entreprise ne sont pas envoyés.')),
        phone=swap(TRANSIT['phone'],
            ('satın alma onayların ve indirilen', 'purchase confirmations and downloaded', 'Kaufbestätigungen und geladene', 'les confirmations d’achat et les morceaux'),
            ('satın alma onayların, misafir kimliğin ve indirilen', 'purchase confirmations, your guest ID and downloaded', 'Kaufbestätigungen, deine Gast-ID und geladene', 'les confirmations d’achat, ton identifiant d’invité et les morceaux')),
        server=join(
            p('0.9.18 sürümünden itibaren oyun, hediye, hediye kodu, duyuru, destek ve uzaktan ayarlar için kendi sunucumuza bağlanır. Giriş yapmasan da rastgele bir misafir kimliği oluşur. <b>Şirket adın, şirket kaydın, Play Games adın ve kimliğin bu sunucuya gönderilmez.</b> Sunucuda şunlar tutulur:',
              'From version 0.9.18 the game connects to our own server for gifts, gift codes, announcements, support and remote settings. A random guest ID is created even if you do not sign in. <b>Your company name, company save, Play Games name and ID are not sent to this server.</b> It keeps:',
              'Ab Version 0.9.18 verbindet sich das Spiel für Geschenke, Geschenkcodes, Neuigkeiten, Support und Ferneinstellungen mit unserem eigenen Server. Auch ohne Anmeldung wird eine zufällige Gast-ID erstellt. <b>Name und Spielstand deines Unternehmens sowie dein Play-Games-Name und deine Play-Games-ID werden nicht an diesen Server gesendet.</b> Er speichert:',
              'À partir de la version 0.9.18, le jeu se connecte à notre propre serveur pour les cadeaux, les codes cadeaux, les annonces, l’assistance et les réglages à distance. Un identifiant d’invité aléatoire est créé même sans connexion. <b>Le nom et la sauvegarde de ton entreprise, ton nom et ton identifiant Play Games ne lui sont pas envoyés.</b> Il conserve :'),
            ul(tuple(a.replace(b, c) for a, b, c in zip(GUEST, ('Misafir oynarsan:', 'If you play as a guest:', 'Wenn du als Gast spielst:', 'Si tu joues en invité :'), ('Misafir kimliğin:', 'Your guest ID:', 'Deine Gast-ID:', 'Ton identifiant d’invité :'))), always('destek kodu', 'support code', 'Supportcode', 'code d’assistance'), support('0.9.18'),
               ('<b>Duyurular:</b> hangi duyuruları gördüğün.', '<b>Announcements:</b> which announcements you have seen.', '<b>Neuigkeiten:</b> welche Mitteilungen du gesehen hast.', '<b>Annonces :</b> les annonces que tu as vues.'),
               ('<b>Oyundaki ilerlemen:</b> sana yardım edebilmek ve oyunun genel durumunu izlemek için şirket değeri, nakit, Altın, seviye, aşama, araç, hat ve ülke sayısı, dünya sırası, sezon kademesi ve oyun günü.',
                '<b>Your in-game progress:</b> so that we can help you and follow how the game is doing overall, company value, cash, Gold, level, stage, number of vehicles, routes and countries, world rank, season tier and game day.',
                '<b>Dein Spielfortschritt:</b> damit wir dir helfen und den allgemeinen Zustand des Spiels verfolgen können: Unternehmenswert, Bargeld, Gold, Level, Phase, Zahl der Fahrzeuge, Linien und Länder, Weltrang, Saisonstufe und Spieltag.',
                '<b>Ta progression dans le jeu :</b> pour pouvoir t’aider et suivre l’état général du jeu, la valeur de l’entreprise, l’argent, l’Or, le niveau, l’étape, le nombre de véhicules, de lignes et de pays, le rang mondial, le palier de saison et le jour de jeu.'),
               LOGS),
            NOSALE,
            swap(TRANSIT['server'],
                (' Hediye sunucusuna bağlanmaz ve şirket kayıtların sunucumuza gönderilmez. İşlenenler:', ' The game does not use a gift server, and your company saves are not sent to our server. It processes:', ' Einen Geschenkserver nutzt das Spiel nicht, und deine Spielstände werden nicht an unseren Server gesendet. Verarbeitet werden:', ' Le jeu n’utilise pas de serveur de cadeaux et tes parties ne sont pas envoyées à notre serveur. Il traite :'),
                (' Bu, yukarıdaki sunucudan ayrıdır. İşlenenler:', ' It is separate from the server above. It processes:', ' Er ist vom oben genannten Server getrennt. Verarbeitet werden:', ' Il est distinct du serveur décrit plus haut. Il traite :'))),
        perm=swap(TRANSIT['perm'],
            ('(harita, reklam, Play Games, satın alma)', '(map, ads, Play Games, purchases)', '(Karte, Werbung, Play Games, Käufe)', '(carte, publicités, Play Games, achats)'),
            ('(harita, reklam, Play Games, satın alma, hediye ve destek)', '(map, ads, Play Games, purchases, gifts and support)', '(Karte, Werbung, Play Games, Käufe, Geschenke und Support)', '(carte, publicités, Play Games, achats, cadeaux et assistance)')),
        who2=swap(TRANSIT['who2'], ('<ul>',) * 4, tuple(f'<ul><li>{x}</li>' for x in HOSTS)),
        keep=swap(TRANSIT['keep'], tuple(f'<li>{x}</li>' for x in PHONE_KEEP), tuple(f'<li>{a}</li><li>{b}</li>' for a, b in zip(PHONE_KEEP, SERVER_KEEP))),
        delete=join(
            ul((f'<b>Önce kodunu kopyala, sonra bize yaz:</b> <b>Ayarlar → Hesap</b> bölümündeki <b>destek kodunu</b> {W} adresine gönder, sunucumuzdaki kaydı biz sileriz. Kodu kopyalamadan oyunun verilerini silersen ya da oyunu kaldırırsan kaydını bulamayız.',
                f'<b>Copy your code first, then write to us:</b> send the <b>support code</b> under <b>Settings → Account</b> to {W} and we will delete the record on our server. If you delete the game’s data or uninstall the game before copying the code, we cannot find your record.',
                f'<b>Erst den Code kopieren, dann schreiben:</b> Schick den <b>Supportcode</b> unter <b>Settings → Account</b> an {W}, und wir löschen den Eintrag auf unserem Server. Löschst du vorher die Spieldaten oder das Spiel, können wir deinen Eintrag nicht mehr finden.',
                f'<b>Copie d’abord ton code, puis écris-nous :</b> envoie le <b>code d’assistance</b> affiché dans <b>Settings → Account</b> à {W} et nous supprimerons la fiche sur notre serveur. Si tu effaces les données du jeu ou le désinstalles avant de copier le code, nous ne pourrons plus retrouver ta fiche.')),
            swap(TRANSIT['delete'],
                ('Sunucudaki oyuncu kaydını, bu oyunun bulut kayıtlarını ve telefondaki bütün kayıtları siler.', 'It deletes the player record on our server, this game’s cloud saves and every save on the phone.', 'Das löscht den Spielereintrag auf unserem Server, die Cloud-Spielstände dieses Spiels und alle Spielstände auf dem Handy.', 'Cela supprime ta fiche sur notre serveur, les sauvegardes en ligne de ce jeu et toutes les parties du téléphone.'),
                ('Satın alma doğrulama sunucusundaki kaydı, bu oyunun bulut kayıtlarını, telefondaki bütün kayıtları ve misafir kimliğini siler. Hediye ve destek sunucumuzdaki kaydı silmez; onun için destek kodunu bize gönder.', 'It deletes the record on the purchase verification server, this game’s cloud saves, every save on the phone and your guest ID. It does not delete the record on our gift and support server; for that, send us your support code.', 'Das löscht den Eintrag auf dem Prüfserver für Käufe, die Cloud-Spielstände dieses Spiels, alle Spielstände auf dem Handy und deine Gast-ID. Den Eintrag auf unserem Geschenk- und Supportserver löscht es nicht; schick uns dafür deinen Supportcode.', 'Cela supprime la fiche sur le serveur de vérification des achats, les sauvegardes en ligne de ce jeu, toutes les parties du téléphone et ton identifiant d’invité. Cela ne supprime pas la fiche sur notre serveur de cadeaux et d’assistance ; pour cela, envoie-nous ton code d’assistance.')),
            p('Sunucudaki kaydı silince misafir özetin, bağlantı günlerin, oyundaki ilerlemen, notlar ve destek mesajların kalıcı olarak silinir. Hediye kayıtları seninle bağı kalmadan durur. Veritabanının kısa süreli yedeklerinden de zamanla silinir. Oyunu yeniden açarsan yeni bir kayıt oluşur.',
              'Deleting the record on our server permanently removes your guest hash, connection days, in-game progress, notes and support messages. Gift records stay without any link to you. The data also expires from the database’s short-term backups. If you open the game again, a new record is created.',
              'Beim Löschen auf unserem Server entfernen wir dauerhaft deinen Gast-Hash, Verbindungstage, Spielfortschritt, Notizen und Supportnachrichten. Geschenkeinträge bleiben ohne Bezug zu dir bestehen. Auch aus den kurzfristigen Sicherungen der Datenbank verschwinden die Daten mit der Zeit. Öffnest du das Spiel wieder, entsteht ein neuer Eintrag.',
              'La suppression sur notre serveur efface définitivement ton empreinte d’invité, tes jours de connexion, ta progression, les notes et tes messages d’assistance. Les cadeaux restent enregistrés sans lien avec toi. Les données disparaissent aussi avec le temps des sauvegardes à court terme de la base. Si tu rouvres le jeu, une nouvelle fiche est créée.')),
    )

# ---------- Transit Empire 0.9.19: optional reminders ----------
# ON, together with TEW_LIVEOPS. Reminders are planned on the phone; no notification ID, nothing is sent.
TEW_REMINDERS = True
if TEW_REMINDERS:
    assert TEW_LIVEOPS, '0.9.19 also holds the gift server of 0.9.18'
    TRANSIT.update(
        scope=tuple(x.replace('0.9.18', '0.9.20') for x in TRANSIT['scope']),
        date=('30 Aralık 2026', 'December 30, 2026', '30. Dezember 2026', '30 décembre 2026'),
        push=p('<b>Hatırlatmalar (0.9.19 ve sonrası):</b> yalnızca sen istersen açılır ve <b>Ayarlar → Hatırlatmalar</b> bölümünden kapatılır. Telefonunda planlanır; bildirim kimliği oluşmaz, sunucumuza ya da başka bir hizmete veri gönderilmez. 0.9.18 ve önceki sürümler bildirim göndermez.',
               '<b>Reminders (0.9.19 and later):</b> they are on only if you want them, and you can switch them off in <b>Settings → Reminders</b>. They are planned on your phone; no notification ID is created and no data is sent to our server or any other service. Version 0.9.18 and earlier send no notifications.',
               '<b>Erinnerungen (ab 0.9.19):</b> Sie sind nur an, wenn du es möchtest, und lassen sich unter <b>Settings → Reminders</b> ausschalten. Geplant werden sie auf deinem Handy; es entsteht keine Benachrichtigungs-ID, und es gehen keine Daten an unseren Server oder andere Dienste. Version 0.9.18 und früher sendet keine Benachrichtigungen.',
               '<b>Rappels (à partir de 0.9.19) :</b> ils ne sont activés que si tu le souhaites et se désactivent dans <b>Settings → Reminders</b>. Ils sont programmés sur ton téléphone ; aucun identifiant de notification n’est créé et aucune donnée n’est envoyée à notre serveur ni à un autre service. La version 0.9.18 et les précédentes n’envoient pas de notifications.'),
        perm=join(TRANSIT['perm'],
            p('Bildirim izni (0.9.19 ve sonrası) yalnızca hatırlatmalara “Evet” dersen istenir.', 'Notification permission (0.9.19 and later) is requested only if you say “Yes” to reminders.', 'Die Erlaubnis für Benachrichtigungen (ab 0.9.19) wird nur angefragt, wenn du Erinnerungen mit „Ja“ zustimmst.', 'L’autorisation de notification (à partir de 0.9.19) n’est demandée que si tu réponds « Oui » aux rappels.')),
    )

# ---------- Block Merge Rush 1.0.20: best score of the day goes to Play Games ----------
# OFF until the owner says "yayınla". Then: True, set the day in 'date', run build-policies.py, publish.
BMR_120 = False
if BMR_120:
    BMR.update(
        date=DATE,
        pgs=swap(BMR['pgs'], tuple(f'<li>{x}</li>' for x in BMR_ACH), tuple(f'<li>{x}</li><li>{y}</li>' for x, y in zip(BMR_ACH, (
            '1.0.20 sürümünden itibaren yalnızca tüm zamanların rekoru değil, günün en iyi skoru da gönderilir; günlük ve haftalık sıralamalar bunu kullanır.',
            'from version 1.0.20, your best score of the day is sent as well as your all-time record, for the daily and weekly rankings;',
            'wird ab Version 1.0.20 neben deinem Rekord auch dein bestes Ergebnis des Tages gesendet, für die Tages- und Wochenranglisten;',
            'à partir de la version 1.0.20, ton meilleur score de la journée est envoyé en plus de ton record, pour les classements du jour et de la semaine ;')))),
    )

GAMES = [BMR, SIZINTI, TRANSIT]


def sections(g):
    return [tuple(x.replace('{game}', g['name'][i]) for i, x in enumerate(WHO)), g['phone'], g['pgs'], g['server'], g['push'], g['ads'], g['buy'], g['own'],
            g['perm'], g['who2'], g['keep'], g['delete'], RIGHTS, KIDS, SAFE, CONTACT]
