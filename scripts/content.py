"""Texts of the news page, the support page and the news block on the home page. Every text: (Turkish, English, German, French).
New version of a game: add an entry at the top of its list in NEWS, then run build-news.py and build-languages.py."""

DEC = ('Aralık 2026', 'December 2026', 'Dezember 2026', 'Décembre 2026')

# key, icon, name (key in assets/site.js or plain text), state (key in assets/site.js or four texts), game page
GAMES = [
    ('bmr', 'bmr-icon', 'Block Merge Rush', 'live', '/games/block-merge-rush/'),
    ('sizinti', 'sizinti-icon', '@szName', 'closed', '/games/sizinti/'),
    ('transit', 'transit-icon', 'Transit Empire: World', 'closed', '/games/transit-empire-world/'),
    ('blackline', 'bl-icon', 'BLACKLINE', ('PC, yakında', 'PC, coming soon', 'PC, demnächst', 'PC, bientôt'), '/games/blackline/'),
]
IN_FORM = ('bmr', 'sizinti', 'transit')   # games the mail script (scripts/test-form.gs) knows

NEWS = {
    'bmr': [
        # after 15 January 2027: take the winter section off games/block-merge-rush/ (pictures bmr-kis, bmr-buzblok); the news stays
        ('1.0.19', ('Aralık 2026', 'December 2026', 'Dezember 2026', 'décembre 2026'),
         ('Kaçırdığın günlük bulmacaları şimdi oyna', 'Play the daily puzzles you missed', 'Hol verpasste Tagesrätsel nach', 'Rattrape les énigmes du jour manquées'), [
             ('Meydan okuma takvimiyle kaçırdığın günlerin bulmacasını oynayabilirsin.', 'The Challenge calendar lets you play the puzzles of the days you missed.', 'Im Kalender der Herausforderungen spielst du die Rätsel verpasster Tage nach.', 'Le calendrier des défis te permet de jouer les énigmes des jours manqués.'),
             ('Sonsuz bulmacalara Lav Vadisi ve Neon Okyanus gibi 8 yeni dünya geldi.', 'Endless puzzles have 8 new worlds, such as Lava Valley and Neon Ocean.', 'Die endlosen Rätsel haben 8 neue Welten, darunter ein Lavatal und einen Neon-Ozean.', 'Les énigmes sans fin ont 8 nouveaux mondes, dont une vallée de lave et un océan néon.'),
             ('Etkinliklerde bloklarını süsleyen blok çerçeveleri kazanabilirsin.', 'Events now let you win block borders that decorate your blocks.', 'Bei Events gewinnst du jetzt Blockränder, die deine Blöcke schmücken.', 'Les événements te font gagner des bordures qui décorent tes blocs.'),
             ('Büyük sayılı bloklar daha kolay okunuyor, oyun tablet ekranını dolduruyor.', 'High-number blocks are easier to read, and the game fills tablet screens.', 'Blöcke mit großen Zahlen sind besser lesbar, und auf Tablets füllt das Spiel den Bildschirm.', 'Les blocs aux grands nombres sont plus lisibles, et le jeu remplit l’écran des tablettes.'),
             ('Kış etkinliğine Buz Kristali Blokları ve Kar Taneli Blok Çerçevesi eklendi.', 'The winter event adds Ice Crystal Blocks and the Snowflake Block Border.', 'Das Winter-Event bringt Eiskristall-Blöcke und einen Schneeflocken-Blockrand.', 'L’événement d’hiver ajoute les Blocs cristal de glace et la Bordure flocon.'),
         ]),
        ('1.0.16', DEC,
         ('Bulmacada kaldığın yerden devam et', 'Pick up your puzzle where you left off', 'Rätsel dort fortsetzen, wo du warst', 'Reprends ton énigme là où tu t’es arrêté'), [
             ('Bulmacadaki Devam et düğmesi seni doğrudan bölümüne götürür.', 'The Continue button in Puzzle takes you straight to your level.', 'Die Taste „Weiterspielen“ bringt dich im Rätsel-Modus direkt zu deinem Level.', 'Le bouton Continuer t’amène directement à ton niveau.'),
             ('Ana menü, mağaza ve profil ekranları sadeleşti.', 'Cleaner main menu, shop and profile screens.', 'Hauptmenü, Shop und Profil sind übersichtlicher.', 'Le menu principal, la boutique et le profil sont plus clairs.'),
             ('Bütün yazılar Türkçe, İngilizce, Almanca ve Fransızca.', 'Every text is in English, Turkish, German and French.', 'Alle Texte gibt es auf Deutsch, Englisch, Türkisch und Französisch.', 'Tous les textes sont en français, anglais, allemand et turc.'),
             ('Özel etkinliklerdeki Coin ve XP artışı, kalan süresiyle menüde görünür.', 'Coin and XP boosts during special events are shown in the menu with the time left.', 'Mehr Münzen und XP bei Aktionen: Das Menü zeigt die Restzeit.', 'Les bonus de pièces et d’XP des événements s’affichent dans le menu avec le temps restant.'),
             ('Ödüller ve güçlendiriciler artık her zaman doğru oyuncuya kaydediliyor.', 'Rewards and power-ups are now always saved to the right player.', 'Belohnungen und Power-ups werden jetzt immer beim richtigen Spieler gespeichert.', 'Les récompenses et les bonus sont maintenant toujours enregistrés pour le bon joueur.'),
         ]),
        ('1.0.15', DEC,
         ('1M bloğu, Ateş Modu ve sonsuz bulmaca', 'The 1M block, Fever and endless puzzles', 'Der 1M-Block, Feuermodus und endlose Rätsel', 'Le bloc 1M, le mode Feu et des énigmes sans fin'), [
             ('Klasik mod 1M bloğuna kadar sürüyor. İki 1M yan yana gelince mega patlama olur.', 'Classic goes all the way to the 1M block. Two of them side by side set off a mega blast.', 'Klassisch geht bis zum 1M-Block. Zwei davon nebeneinander lösen eine Mega-Explosion aus.', 'Le mode Classique va jusqu’au bloc 1M. Deux blocs 1M côte à côte déclenchent une méga explosion.'),
             ('Birleştirdikçe Ateş Modu dolar ve 10 saniye çift puan verir.', 'Merging fills Fever, which gives you 10 seconds of double points.', 'Fusionen füllen den Feuermodus: 10 Sekunden doppelte Punkte.', 'Les fusions remplissent le mode Feu, qui double tes points pendant 10 secondes.'),
             ('Bulmaca artık bitmiyor; kalın buz ve zincir hedefleri geldi.', 'Puzzles are endless now, with thick ice and chain goals.', 'Rätsel hören nicht mehr auf, neu sind dickes Eis und Kettenziele.', 'Les énigmes sont sans fin, avec de la glace épaisse et des chaînes à réussir.'),
             ('Ayarlar’a hediye kodu ve destek kutusu eklendi.', 'Gift codes and a support box in Settings.', 'Geschenkcodes und Support in den Einstellungen.', 'Codes cadeaux et assistance dans les Paramètres.'),
         ]),
    ],
    'sizinti': [
        ('2.14.0', DEC,
         ('Sızıntı artık reklamsız', 'Sizinti is now ad-free', 'Sizinti ist jetzt werbefrei', 'Sizinti est maintenant sans publicité'), [
             ('Oyunda artık hiç reklam yok.', 'The game no longer has any ads.', 'Im Spiel gibt es keine Werbung mehr.', 'Le jeu n’a plus aucune publicité.'),
             ('Günlük bonuslar reklam izlemeden alınır, her gün yenilenir.', 'Daily bonuses can be claimed without watching an ad and renew every day.', 'Tagesboni gibt es ohne Werbung, jeden Tag neu.', 'Les bonus du jour se récupèrent sans regarder de publicité et reviennent chaque jour.'),
             ('Destekçi paketi yenilendi: daha çok günlük bonus hakkı, Altın damla teması ve profil rozeti.', 'The Supporter pack is new: more daily bonuses, the Golden drop theme and a profile badge.', 'Das Unterstützerpaket ist neu: mehr Tagesboni, das Design „Golden drop“ und ein Profilabzeichen.', 'Le pack Supporter a été revu : plus de bonus du jour, le thème Golden drop et un badge de profil.'),
             ('Çetede o hafta en çok puan toplayan üye “Haftanın en iyisi” rozetini taşır.', 'The gang member with the most points this week wears the “Top this week” badge.', 'Das Gangmitglied mit den meisten Punkten der Woche trägt das Abzeichen „Top this week“.', 'Le membre du gang qui a le plus de points de la semaine porte le badge « Top this week ».'),
         ]),
        ('2.13.0', DEC,
         ('Kendi çeteni kur', 'Start your own gang', 'Gründe deine eigene Gang', 'Crée ton propre gang'), [
             ('Çetem geldi: en çok 20 kişilik çeteni kur, her hafta ortak hedefe birlikte puan toplayın.', 'My Gang is here: start a gang of up to 20 players and collect points for a shared goal every week.', 'My Gang ist da: Gründe eine Gang mit bis zu 20 Spielern und sammelt jede Woche Punkte für ein gemeinsames Ziel.', 'My Gang est là : crée un gang de 20 joueurs au maximum et récoltez chaque semaine des points pour un objectif commun.'),
             ('Açık çetelere tek dokunuşla ya da arkadaşının davet koduyla katılabilirsin.', 'Join an open gang with one tap or use a friend’s invite code.', 'Tritt einer offenen Gang mit einem Tipp bei oder nutze den Einladungscode eines Freundes.', 'Rejoins un gang ouvert d’une simple pression ou avec le code d’invitation d’un ami.'),
             ('Sızıntı Yolu geldi: her ay 20 adımlık yeni bir ödül yolu, her 100 puan bir ödül açar.', 'Leak Road is here: a new 20-step reward road every month, with a reward for every 100 points.', 'Leak Road ist da: jeden Monat ein neuer Belohnungspfad mit 20 Stufen, eine Belohnung für je 100 Punkte.', 'Leak Road est là : chaque mois, un nouveau parcours de 20 étapes, avec une récompense tous les 100 points.'),
             ('Araya başka bir sezon etkinliği girse de biriktirdiklerin kaybolmaz.', 'What you collected in a season event is kept even if another event comes in between.', 'Was du in einem Saison-Event gesammelt hast, bleibt erhalten, auch wenn ein anderes Event dazwischenkommt.', 'Ce que tu as récolté pendant un événement de saison est gardé, même si un autre événement s’intercale.'),
             ('Play Games girişi başarısız olunca düğme artık takılı kalmıyor.', 'The Play Games button no longer gets stuck when sign-in fails.', 'Der Play-Games-Knopf hängt nicht mehr, wenn die Anmeldung fehlschlägt.', 'Le bouton Play Games ne se bloque plus quand la connexion échoue.'),
         ]),
        ('2.10.0', DEC,
         ('Hediye kodu, duyurular ve destek kutusu', 'Gift codes, announcements and a support box', 'Geschenkcodes, Neuigkeiten und Support', 'Codes cadeaux, annonces et assistance'), [
             ('Hediye kodunu gir, ödülün oyuna gelsin.', 'Enter a gift code and the reward comes to your game.', 'Gib einen Geschenkcode ein und die Belohnung kommt ins Spiel.', 'Saisis un code cadeau et la récompense arrive dans ton jeu.'),
             ('Yenilikleri ve etkinlikleri oyunun içinden takip et.', 'Follow news and events inside the game.', 'Neuigkeiten und Aktionen direkt im Spiel.', 'Suis les nouveautés et les événements dans le jeu.'),
             ('Destek kutusundan bize doğrudan yaz.', 'Write to us directly from the support box.', 'Schreib uns direkt über den Support im Spiel.', 'Écris-nous directement depuis l’assistance du jeu.'),
         ]),
        ('2.9.0', DEC,
         ('Google Play Games ile giriş', 'Sign in with Google Play Games', 'Anmeldung mit Google Play Games', 'Connexion avec Google Play Games'), [
             ('Google Play Games ile gir, başarımları topla, sıralamada yarış.', 'Sign in with Google Play Games, collect achievements and compete on the leaderboards.', 'Melde dich mit Google Play Games an, sammle Erfolge und miss dich in den Bestenlisten.', 'Connecte-toi avec Google Play Games, gagne des succès et grimpe au classement.'),
             ('Her hesabın kaydı ayrı tutulur.', 'Each account keeps its own save.', 'Jedes Konto hat seinen eigenen Spielstand.', 'Chaque compte garde sa propre sauvegarde.'),
             ('Hediye geldiğinde bildirim alabilirsin.', 'You can get a notification when a gift arrives.', 'Auf Wunsch meldet sich das Spiel, wenn ein Geschenk da ist.', 'Tu peux recevoir une notification quand un cadeau arrive.'),
         ]),
        ('2.7.0', DEC,
         ('Yeni evine taşın', 'Move to a new home', 'Zieh in ein neues Zuhause', 'Emménage dans un nouveau logement'), [
             ('Evler arasında taşınabilirsin; her evin kendine özel avantajı var.', 'Move between homes, each with its own advantage.', 'Zieh um: Jedes Zuhause hat einen eigenen Vorteil.', 'Change de logement : chacun a son propre avantage.'),
             ('Ayarlar ekranı baştan düzenlendi.', 'The Settings screen has a new layout.', 'Die Einstellungen sind neu geordnet.', 'L’écran des paramètres a été réorganisé.'),
         ]),
    ],
    'transit': [
        ('0.9.20', DEC,
         ('Haritada fırtına var', 'Storms on the map', 'Stürme auf der Karte', 'Tempêtes sur la carte'), [
             ('Fırtınalar artık haritada görünür ve yalnız yolu oradan geçen gemi ve uçak hatlarını etkiler.', 'Storms now appear on the map and only affect ship and air routes that run through them.', 'Stürme erscheinen jetzt auf der Karte und betreffen nur Schiffs- und Fluglinien, die hindurchführen.', 'Les tempêtes apparaissent maintenant sur la carte et ne touchent que les lignes de bateau et d’avion qui les traversent.'),
             ('Her hat için içinden geçmeyi, etrafından dolaşmayı ya da beklemeyi seçersin.', 'For each route you choose to go through, go around or wait.', 'Für jede Linie entscheidest du: hindurch, außen herum oder warten.', 'Pour chaque ligne, tu choisis de traverser, de contourner ou d’attendre.'),
         ]),
        ('0.9.19', DEC,
         ('Aktarma, hediyeler ve hatırlatmalar', 'Connections, gifts and reminders', 'Umsteigen, Geschenke und Erinnerungen', 'Correspondances, cadeaux et rappels'), [
             ('Bir şehirde buluşan iki yolcu hattın, uçlardaki şehirleri tek aktarmayla bağlar.', 'Two passenger routes that meet in a city now link their far ends with one change.', 'Zwei Fahrgastlinien, die sich in einer Stadt treffen, verbinden ihre Endpunkte jetzt mit einem Umstieg.', 'Deux lignes de voyageurs qui se croisent dans une ville relient leurs extrémités avec un seul changement.'),
             ('Hat ve şehir ekranındaki Aktarmalar bölümü en güçlü bağlantılarını gösterir.', 'The Connections section on route and city screens shows your strongest links.', 'Der Bereich Connections bei Linien und Städten zeigt deine stärksten Verbindungen.', 'La section Connections des lignes et des villes montre tes meilleures correspondances.'),
             ('Hediyeler oyunun içinde açılır ve Al deyince açık şirketine eklenir.', 'Gifts open inside the game and are added to your open company when you tap Take.', 'Geschenke öffnen sich im Spiel und kommen mit einem Tipp auf Take in deine geöffnete Firma.', 'Les cadeaux s’ouvrent dans le jeu et rejoignent ton entreprise ouverte quand tu appuies sur Take.'),
             ('Ayarlar’da Hediye kodu alanı ve bize yazabileceğin Destek bölümü var.', 'Settings now has a Gift code field and a Support section where you can write to us.', 'In den Einstellungen gibt es jetzt ein Feld für Geschenkcodes und einen Support-Bereich, in dem du uns schreiben kannst.', 'Les réglages ont maintenant un champ pour les codes cadeaux et une section d’assistance pour nous écrire.'),
             ('Oyun, araçların seni beklediğinde ya da yeni günlük görevlerin hazır olduğunda haber verebilir.', 'The game can tell you when vehicles are waiting for you or new daily quests are ready.', 'Das Spiel kann dir sagen, wenn Fahrzeuge auf dich warten oder neue Tagesaufgaben bereit sind.', 'Le jeu peut te prévenir quand des véhicules t’attendent ou que de nouvelles quêtes du jour sont prêtes.'),
             ('Şirketin sensiz çalışma süresi dolunca ve sezon bitmeden ödüllerin kaldıysa hatırlatır.', 'It reminds you when your company’s time without you runs out, or when season rewards are still waiting.', 'Es erinnert dich, wenn die Zeit abläuft, in der deine Firma ohne dich arbeitet, oder wenn noch Saisonbelohnungen warten.', 'Il te le rappelle quand ton entreprise arrive au bout de son temps sans toi ou que des récompenses de saison t’attendent encore.'),
             ('Hatırlatmalar sen istemeden açılmaz, gece gelmez ve Ayarlar > Hatırlatmalar’dan kapatılır.', 'Reminders stay off unless you want them, never come at night, and can be switched off in Settings > Reminders.', 'Erinnerungen bleiben aus, bis du sie willst, kommen nie nachts und lassen sich unter Settings > Reminders ausschalten.', 'Les rappels restent désactivés sans ton accord, n’arrivent jamais la nuit et se désactivent dans Settings > Reminders.'),
         ]),
        ('0.9.16', DEC,
         ('Hat Karnesi ve daha akıcı oyun', 'Route report and smoother play', 'Linienzeugnis und flüssigeres Spiel', 'Bulletin des lignes et jeu plus fluide'), [
             ('Hat Karnesi, her hattın son 7 gününü özetler ve ek araç gerekip gerekmediğini söyler.', 'The route report sums up each route’s last 7 days and tells you if it needs another vehicle.', 'Das Linienzeugnis fasst die letzten 7 Tage jeder Linie zusammen und zeigt, ob ein weiteres Fahrzeug nötig ist.', 'Le bulletin résume les 7 derniers jours de chaque ligne et indique s’il faut un véhicule de plus.'),
             ('Otobüs hattına durak eklemeden önce sefer sayısı, yolcu ve masraf farkını görürsün.', 'Before adding a bus stop, you see how trips, passengers and costs will change.', 'Bevor du eine Haltestelle hinzufügst, siehst du, wie sich Fahrten, Fahrgäste und Kosten ändern.', 'Avant d’ajouter un arrêt de bus, tu vois l’effet sur les trajets, les passagers et les coûts.'),
             ('Oyuna geri döndüğünde sen yokken neler olduğunu ve hangi araçların seni beklediğini görürsün.', 'When you come back, you see what happened while you were away and which vehicles need you.', 'Wenn du zurückkommst, siehst du, was in deiner Abwesenheit passiert ist und welche Fahrzeuge dich brauchen.', 'À ton retour, tu vois ce qui s’est passé en ton absence et quels véhicules ont besoin de toi.'),
             ('Altı sezon teması sırayla döner; temaya uygun seferler iki kat sezon XP kazandırır.', 'Six season themes take turns; trips that match the theme earn double season XP.', 'Sechs Saisonthemen wechseln sich ab; passende Fahrten bringen doppelte Saison-XP.', 'Six thèmes de saison se succèdent ; les trajets qui correspondent rapportent le double d’XP de saison.'),
             ('Başka uygulamadan dönünce yaşanan uzun donma için düzeltme yapıldı; kare hızını 30, 60, 90 ya da Maks. seçebilirsin.', 'We worked on the long freeze after switching apps, and you can choose 30, 60, 90 or Max frame rate.', 'Wir haben am langen Einfrieren nach dem App-Wechsel gearbeitet, und du kannst 30, 60, 90 oder Max. Bilder pro Sekunde wählen.', 'Nous avons travaillé sur le long blocage au retour d’une autre application, et tu peux choisir 30, 60, 90 ou Max images par seconde.'),
         ]),
    ],
    'blackline': [
        ('0.1', DEC,
         ('Aydınlık evler, gerçek aynalar', 'Brighter homes, real mirrors', 'Hellere Wohnungen, echte Spiegel', 'Des logements plus clairs, de vrais miroirs'), [
             ('Evler gündüzleri artık gün ışığıyla aydınlanıyor.', 'Homes are now lit by daylight during the day.', 'Tagsüber fällt jetzt Tageslicht in die Wohnungen.', 'En journée, la lumière du jour éclaire maintenant les logements.'),
             ('Yeni bir eve taşındıktan sonra da aynada karakterini görebiliyorsun.', 'You can now see your character in the mirror after moving to a new home, too.', 'Auch nach dem Umzug in eine neue Wohnung siehst du deine Spielfigur jetzt im Spiegel.', 'Tu vois maintenant ton personnage dans le miroir même après avoir emménagé dans un nouveau logement.'),
             ('Kediyi severken el artık her yerde kediye ulaşıyor.', 'When you pet the cat, your hand now reaches it wherever it sits.', 'Beim Streicheln erreicht deine Hand die Katze jetzt überall, wo sie sitzt.', 'Quand tu caresses le chat, ta main l’atteint maintenant où qu’il soit.'),
             ('Hikâyenin ara filmlerine gece pazarında geçen yeni sahneler eklendi.', 'The story films have new scenes set at the night market.', 'Die Kurzfilme der Geschichte haben neue Szenen auf dem Nachtmarkt.', 'Les courts films de l’histoire ont de nouvelles scènes au marché de nuit.'),
         ]),
        ('0.1', DEC,
         ('Açılış filmi baştan yapıldı', 'The opening film was remade', 'Der Eröffnungsfilm ist neu', 'Le film d’ouverture a été refait'), [
             ('Açılış filmine yağmurlu bir gece pazarı eklendi: tezgâhlar, pazarcılar, müşteriler ve kalabalık.', 'The opening film now has a night market in the rain, with stalls, traders, customers and a crowd.', 'Im Eröffnungsfilm gibt es jetzt einen Nachtmarkt im Regen, mit Ständen, Händlern, Kunden und Menschenmenge.', 'Le film d’ouverture a maintenant un marché de nuit sous la pluie, avec des étals, des marchands, des clients et la foule.'),
             ('Şehir sahneleri yenilendi: eski apartmanlar, neon tabelalar ve ışıkları yanan gökdelenler.', 'The city scenes are new: old apartment houses, neon signs and towers with lit windows.', 'Die Stadtszenen sind neu: alte Wohnhäuser, Neonschilder und Hochhäuser mit hellen Fenstern.', 'Les scènes de la ville sont nouvelles : vieux immeubles, enseignes au néon et tours aux fenêtres allumées.'),
             ('Altyazılar artık her zaman önde ve daha büyük.', 'Subtitles are now always in front and larger.', 'Untertitel liegen jetzt immer vorn und sind größer.', 'Les sous-titres sont maintenant toujours au premier plan et plus grands.'),
             ('Filmin oda sahnelerindeki görüntü hatası düzeltildi.', 'A picture error in the room scenes of the film was fixed.', 'Ein Bildfehler in den Zimmerszenen des Films ist behoben.', 'Un défaut d’image dans les scènes de la chambre a été corrigé.'),
         ]),
        ('0.1', DEC,
         ('Gerçekçi eller, kısa filmler, yeni telefonlar', 'Realistic hands, story films, new phones', 'Echte Hände, Kurzfilme, neue Handys', 'Mains réalistes, courts films, nouveaux téléphones'), [
             ('Karakterin elleri yenilendi: tavayı, kupayı, telefonu, klavyeyi ve kapı kolunu daha doğal tutuyor.', 'The character’s hands were remade: pans, mugs, phones, the keyboard and door handles are held more naturally.', 'Die Hände der Spielfigur sind neu: Pfanne, Tasse, Handy, Tastatur und Türgriff hält sie jetzt natürlicher.', 'Les mains du personnage ont été refaites : poêle, tasse, téléphone, clavier et poignée de porte sont tenus plus naturellement.'),
             ('Ana görevlerin arasına hikâyeyi anlatan 14 kısa film geldi.', '14 short films that tell the story now play between the main jobs.', 'Zwischen den Hauptaufträgen erzählen jetzt 14 Kurzfilme die Geschichte.', '14 courts films racontent maintenant l’histoire entre les missions principales.'),
             ('Fern 5, Tide 9 ve Obelisk X telefonlarının artık kendine özgü bir görünümü var.', 'The Fern 5, Tide 9 and Obelisk X phones now each have their own look.', 'Die Handys Fern 5, Tide 9 und Obelisk X haben jetzt jeweils ihr eigenes Aussehen.', 'Les téléphones Fern 5, Tide 9 et Obelisk X ont maintenant chacun leur propre apparence.'),
             ('Bilgisayara Kapında ve Notlar uygulamaları eklendi, siparişleri kapını çalan kuryeler getiriyor.', 'The computer has two new apps, Doorstep and Notes, and couriers ring your doorbell with your orders.', 'Neu auf dem Computer: die Apps Doorstep und Notes. Bestellungen bringen Kuriere, die an deiner Tür klingeln.', 'Deux nouvelles applications sur l’ordinateur, Doorstep et Notes, et des coursiers sonnent à ta porte avec tes commandes.'),
             ('Sistemlere sızarken çözülen dört yeni kilit türü geldi.', 'Four new kinds of locks to solve while breaking into systems.', 'Vier neue Arten von Schlössern beim Eindringen in Systeme.', 'Quatre nouveaux types de verrous à résoudre pour infiltrer les systèmes.'),
         ]),
    ],
}

N = {
    'title': ('Oyunlarımızdaki yenilikler', 'What’s new in our games', 'Neues in unseren Spielen', 'Les nouveautés de nos jeux'),
    'desc': ('Block Merge Rush, Sızıntı, Transit Empire: World ve BLACKLINE’da neler değişti? Bütün sürüm notları tek sayfada.', 'What changed in Block Merge Rush, Sizinti, Transit Empire: World and BLACKLINE? All release notes on one page.', 'Was ist neu in Block Merge Rush, Sizinti, Transit Empire: World und BLACKLINE? Alle Versionshinweise auf einer Seite.', 'Quoi de neuf dans Block Merge Rush, Sizinti, Transit Empire: World et BLACKLINE ? Toutes les notes de version sur une seule page.'),
    'lead': ('Son sürümlerde neler değişti? Yeni sürümün Google Play’de sana ulaşması birkaç gün sürebilir.', 'What changed in the latest versions? A new version can take a few days to reach you on Google Play.', 'Was hat sich geändert? Bis eine neue Version bei Google Play bei dir ankommt, können ein paar Tage vergehen.', 'Qu’est-ce qui a changé ? Une nouvelle version peut mettre quelques jours à t’arriver sur Google Play.'),
    'older': ('Önceki sürümler', 'Earlier versions', 'Frühere Versionen', 'Versions précédentes'),
    'home': ('Son yenilikler', 'Latest updates', 'Das ist neu', 'Dernières nouveautés'),
    'all': ('Bütün yenilikleri gör', 'See all updates', 'Alle Neuigkeiten', 'Voir toutes les nouveautés'),
}

H = {
    'title': ('Nasıl yardımcı olabiliriz?', 'How can we help?', 'Wie können wir helfen?', 'Comment pouvons-nous t’aider ?'),
    'desc': ('Kaydın kaybolduysa, satın aldığın ürün gelmediyse ya da bir hata gördüysen cevabı burada. Bulamazsan bize yaz.', 'Lost your progress, missing a purchase or found a bug? Find the answer here, or write to us.', 'Spielstand weg, Kauf nicht angekommen oder Fehler entdeckt? Hier findest du Antworten, oder du schreibst uns.', 'Progression perdue, achat manquant ou bug ? Trouve la réponse ici ou écris-nous.'),
    'lead': ('Önce sık gelen sorulara bak. Cevabın yoksa formu doldur, sana e-postayla yazalım.', 'Check the common questions first. If your answer is not there, fill in the form and we will reply by email.', 'Schau zuerst in die häufigen Fragen. Fehlt deine Antwort, fülle das Formular aus und wir antworten per E-Mail.', 'Regarde d’abord les questions fréquentes. Si ta réponse n’y est pas, remplis le formulaire et nous te répondrons par e-mail.'),
    'faq': ('Sık sorulan sorular', 'Common questions', 'Häufige Fragen', 'Questions fréquentes'),
    'form': ('Bize yaz', 'Write to us', 'Schreib uns', 'Écris-nous'),
    'game': ('Hangi oyun?', 'Which game?', 'Welches Spiel?', 'Quel jeu ?'),
    'topic': ('Konu', 'Topic', 'Thema', 'Sujet'),
    'choose': ('Seç', 'Choose', 'Auswählen', 'Choisir'),
    'other': ('Başka bir konu', 'Something else', 'Etwas anderes', 'Autre chose'),
    'mail': ('E-posta adresin', 'Your email address', 'Deine E-Mail-Adresse', 'Ton adresse e-mail'),
    'text': ('Ne oldu?', 'What happened?', 'Was ist passiert?', 'Que s’est-il passé ?'),
    'texthint': ('Telefonunun modelini ve oyunun sürümünü de yazarsan daha hızlı çözeriz. Şifre ya da kart bilgisi yazma.', 'Add your phone model and the game version and we can fix it faster. Never send passwords or card details.', 'Mit Handymodell und Spielversion können wir schneller helfen. Schick nie Passwörter oder Kartendaten.', 'Indique le modèle de ton téléphone et la version du jeu, nous irons plus vite. N’envoie jamais de mot de passe ni de données de carte.'),
    'use': ('Mesajın bize Google üzerinden e-posta olarak gelir ve sunucumuzda durur, sadece sana cevap vermek için kullanırız.', 'Your message reaches us by email through Google and is kept on our server. We use it only to answer you.', 'Deine Nachricht erreicht uns per E-Mail über Google und liegt auf unserem Server. Wir nutzen sie nur, um dir zu antworten.', 'Ton message nous arrive par e-mail via Google et est conservé sur notre serveur. Il ne sert qu’à te répondre.'),
    'send': ('Mesajı gönder', 'Send message', 'Nachricht senden', 'Envoyer le message'),
    'wait': ('Gönderiliyor…', 'Sending…', 'Wird gesendet…', 'Envoi…'),
    'ok': ('Mesajın bize ulaştı', 'We have your message', 'Deine Nachricht ist da', 'Ton message est arrivé'),
    'oktext': ('Cevabı yazdığın e-posta adresine göndereceğiz. Gelmezse spam klasörüne de bak.', 'We will reply to the email address you gave. If nothing arrives, check your spam folder too.', 'Wir antworten an deine E-Mail-Adresse. Falls nichts ankommt, schau auch im Spam-Ordner nach.', 'Nous répondrons à l’adresse que tu as donnée. Si rien n’arrive, regarde aussi dans tes spams.'),
    'fail': ('Mesaj şu an gönderilemedi. Bu metni kopyalayıp bershagames@gmail.com adresine gönder.', 'The message could not be sent right now. Copy this text and send it to bershagames@gmail.com.', 'Die Nachricht konnte gerade nicht gesendet werden. Kopiere diesen Text und sende ihn an bershagames@gmail.com.', 'Le message n’a pas pu être envoyé. Copie ce texte et envoie-le à bershagames@gmail.com.'),
    'copy': ('Metni kopyala', 'Copy the text', 'Text kopieren', 'Copier le texte'),
    'copied': ('Kopyalandı', 'Copied', 'Kopiert', 'Copié'),
    'e_oyun': ('Bir oyun seç.', 'Choose a game.', 'Wähle ein Spiel.', 'Choisis un jeu.'),
    'e_konu': ('Bir konu seç.', 'Choose a topic.', 'Wähle ein Thema.', 'Choisis un sujet.'),
    'e_mail': ('Geçerli bir e-posta adresi yaz.', 'Enter a valid email address.', 'Gib eine gültige E-Mail-Adresse ein.', 'Saisis une adresse e-mail valide.'),
    'e_mesaj': ('Ne olduğunu birkaç kelimeyle anlat.', 'Tell us in a few words what happened.', 'Beschreibe kurz, was passiert ist.', 'Explique en quelques mots ce qui s’est passé.'),
}

# Sızıntı's gang prizes: no amounts on the site before the first ones were really given out (Monday, 4 January 2027). Picture sz-cete-214 has that line removed.
TOPICS = [
    ('hata', ('Hata ya da donma', 'Bug or freeze', 'Fehler oder Absturz', 'Bug ou blocage')),
    ('kayit', ('Kaybolan kayıt ya da hesap', 'Lost progress or account', 'Spielstand oder Konto', 'Progression ou compte')),
    ('satin-alma', ('Satın alma', 'Purchase', 'Kauf', 'Achat')),
    ('oneri', ('Öneri', 'Idea', 'Vorschlag', 'Suggestion')),
    ('diger', ('Diğer', 'Other', 'Sonstiges', 'Autre')),
]

# id, question, paragraphs, optional link (address, text)
FAQ = [
    ('kayit', ('Kaydım kayboldu, geri gelir mi?', 'My progress is gone. Can I get it back?', 'Mein Spielstand ist weg. Bekomme ich ihn zurück?', 'Ma progression a disparu. Puis-je la récupérer ?'), [
        ('Bulut kaydın açıktıysa evet. Oyunun Ayarlar bölümünden aynı Google Play Games hesabıyla giriş yap ve buluttaki kaydını seç.', 'Yes, if cloud save was on. Sign in with the same Google Play Games account in the game’s settings and choose your cloud save.', 'Ja, wenn der Cloud-Spielstand an war. Melde dich in den Einstellungen des Spiels mit demselben Google-Play-Games-Konto an und wähle den Stand aus der Cloud.', 'Oui, si la sauvegarde cloud était activée. Connecte-toi avec le même compte Google Play Games dans les paramètres du jeu et choisis ta sauvegarde cloud.'),
        ('Giriş yapmadan oynadıysan kayıt yalnızca telefonundadır. Oyunu silince o da silinir, biz geri getiremeyiz.', 'If you played without signing in, the save is only on your phone. It goes when you uninstall the game, and we cannot bring it back.', 'Ohne Anmeldung liegt der Spielstand nur auf deinem Handy. Er verschwindet mit der Deinstallation und wir können ihn nicht zurückholen.', 'Si tu as joué sans te connecter, la sauvegarde est seulement sur ton téléphone. Elle disparaît avec le jeu et nous ne pouvons pas la restaurer.')], None),
    ('satin-alma', ('Satın aldım ama gelmedi', 'I bought something and it did not arrive', 'Mein Kauf ist nicht angekommen', 'Mon achat n’est pas arrivé'), [
        ('İnternetin açıkken oyunu tamamen kapatıp yeniden aç. Sızıntı’da Mağaza’daki “Satın almaları geri yükle” düğmesine de bas.', 'With the internet on, close the game completely and open it again. In Sizinti, also press “Restore purchases” in the shop.', 'Schließe das Spiel bei bestehender Internetverbindung ganz und öffne es neu. In Sizinti tippe im Shop auch auf „Restore purchases“.', 'Avec Internet activé, ferme complètement le jeu et rouvre-le. Dans Sizinti, appuie aussi sur « Restore purchases » dans la boutique.'),
        ('Yine gelmezse Google Play’den gelen makbuzdaki sipariş numarasını (GPA ile başlar) bize yaz.', 'Still missing? Send us the order number from your Google Play receipt. It starts with GPA.', 'Fehlt er immer noch? Schick uns die Bestellnummer aus dem Google-Play-Beleg. Sie beginnt mit GPA.', 'Toujours rien ? Envoie-nous le numéro de commande de ton reçu Google Play. Il commence par GPA.')], None),
    ('reklam', ('Ödüllü reklam açılmıyor', 'Reward ads do not open', 'Belohnte Werbung öffnet sich nicht', 'Les pubs avec récompense ne s’ouvrent pas'), [
        ('Her an gösterilecek reklam olmayabilir. İnternetini kontrol et, biraz sonra yeniden dene. Reklam engelleyici ya da VPN kullanıyorsan kapatıp bak.', 'There is not always an ad to show. Check your connection and try again a little later. If you use an ad blocker or VPN, try without it.', 'Es ist nicht immer Werbung verfügbar. Prüfe deine Verbindung und versuche es später noch einmal. Mit Werbeblocker oder VPN: probier es ohne.', 'Il n’y a pas toujours de pub disponible. Vérifie ta connexion et réessaie un peu plus tard. Si tu utilises un bloqueur ou un VPN, essaie sans.'),
        ('Ödül, reklamı sonuna kadar izleyince verilir.', 'You get the reward after watching the ad to the end.', 'Die Belohnung gibt es, wenn du die Werbung bis zum Ende ansiehst.', 'La récompense arrive quand tu regardes la pub jusqu’au bout.'),
        ('Sızıntı’da 2.14.0 sürümünden beri reklam yok, bonuslar reklamsız alınır.', 'Sizinti has had no ads since version 2.14.0; its bonuses need no ad.', 'Sizinti hat seit Version 2.14.0 keine Werbung mehr; die Boni gibt es ohne.', 'Sizinti n’a plus de publicité depuis la version 2.14.0 ; ses bonus se récupèrent sans pub.')], None),
    ('giris', ('Google Play Games girişi çalışmıyor', 'Google Play Games sign-in does not work', 'Die Anmeldung bei Google Play Games klappt nicht', 'La connexion à Google Play Games ne marche pas'), [
        ('Google Play Games uygulamasını güncelle, içinde profilinin açık olduğunu gör ve oyunu yeniden başlat. Hata mesajı çıkıyorsa aynısını bize yaz.', 'Update the Google Play Games app, make sure your profile is set up there and restart the game. If you see an error message, send us its exact text.', 'Aktualisiere die App Google Play Games, prüfe dort dein Profil und starte das Spiel neu. Erscheint eine Fehlermeldung, schick uns den genauen Text.', 'Mets à jour l’application Google Play Games, vérifie que ton profil y est créé et relance le jeu. Si un message d’erreur s’affiche, envoie-nous son texte exact.')], None),
    ('test', ('Teste katıldım ama oyunu bulamıyorum', 'I joined the test but cannot find the game', 'Ich bin im Test, finde das Spiel aber nicht', 'J’ai rejoint le test mais je ne trouve pas le jeu'), [
        ('Google Play’de, bize yazdığın hesapla giriş yaptığından emin ol. Gönderdiğimiz linki aç, testi kabul et ve oyunu oradan indir.', 'Make sure you are signed in to Google Play with the account you gave us. Open the link we sent, accept the test and install the game from there.', 'Melde dich bei Google Play mit dem Konto an, das du uns genannt hast. Öffne unseren Link, nimm die Testeinladung an und installiere das Spiel von dort.', 'Vérifie que tu es connecté à Google Play avec le compte que tu nous as donné. Ouvre le lien reçu, accepte le test et installe le jeu depuis cette page.')],
     ('/test/', ('Teste katılma formu', 'Test sign-up form', 'Zum Testformular', 'Formulaire du test'))),
    ('takvim', ('Kaçırdığım günü oynadım, neden Coin almadım?', 'I played a missed day. Why did I get no Coins?', 'Ich habe einen verpassten Tag nachgeholt. Warum gab es keine Münzen?', 'J’ai joué un jour manqué. Pourquoi n’ai-je pas reçu de pièces ?'), [
            ('Günlük ödül ve seri yalnızca o günün kendisinde sayılır. Sonradan oynadığın gün takvime işlenir.', 'The daily reward and streak count only on the day itself. A day you play later is marked in the calendar.', 'Tagesbelohnung und Serie zählen nur am Tag selbst. Ein nachgeholter Tag wird im Kalender markiert.', 'La récompense et la série ne comptent que le jour même. Un jour joué plus tard est marqué dans le calendrier.')], None),
    ('cete', ('Sızıntı’da Çetem nerede, neden göremiyorum?', 'Where is My Gang in Sizinti, and why can’t I see it?', 'Wo ist My Gang in Sizinti und warum sehe ich es nicht?', 'Où est My Gang dans Sizinti et pourquoi je ne le vois pas ?'), [
        ('Menü’de Rekabet bölümünde. Oyunu güncelle, internete bağlan ve Play Games ile gir. Kilitliyse önce “Kurye Selim’in telefonu” görevini bitir.', 'It is under Rivals in Apps. Update the game, go online and sign in with Play Games. If it is locked, finish “Selim the courier’s phone” first.', 'Unter Apps im Bereich Rivals. Aktualisiere das Spiel, geh online und melde dich mit Play Games an. Ist es gesperrt, beende zuerst die Mission „Selim the courier’s phone“.', 'Dans Apps, section Rivals. Mets le jeu à jour, connecte-toi à Internet et à Play Games. Si c’est verrouillé, termine d’abord la mission « Selim the courier’s phone ».'),
        ('Çete değiştirirsen o haftaki puanın eski çetende kalır, yeni çetene pazartesiden itibaren puan verirsin.', 'If you change gangs, this week’s points stay with your old gang, and you score for the new one from Monday.', 'Wechselst du die Gang, bleiben die Punkte dieser Woche bei der alten, und ab Montag sammelst du für die neue.', 'Si tu changes de gang, les points de la semaine restent à l’ancien et tu marques pour le nouveau dès lundi.')], None),
    ('sizinti-yolu', ('Sızıntı Yolu ödülümü toplamadan ay bitti, kayboldu mu?', 'The month ended before I collected my Leak Road reward. Is it lost?', 'Der Monat ist vorbei und ich habe meine Leak-Road-Belohnung nicht abgeholt. Ist sie weg?', 'Le mois est fini et je n’ai pas récupéré ma récompense Leak Road. Est-elle perdue ?'), [
        ('Hayır, açtığın ödüller yeni ayda oyuna girince kendiliğinden verilir.', 'No, rewards you opened are given to you when you play in the new month.', 'Nein, freigeschaltete Belohnungen bekommst du, sobald du im neuen Monat spielst.', 'Non, les récompenses débloquées te sont données dès que tu joues le mois suivant.')], None),
    ('destekci', ('Sızıntı’da Destekçi paketi almıştım, reklam kalktığına göre ne oldu?', 'I bought the Supporter pack in Sizinti. What happens now that ads are gone?', 'Ich habe in Sizinti das Unterstützerpaket gekauft. Was gilt jetzt ohne Werbung?', 'J’avais acheté le pack Supporter dans Sizinti. Que devient-il sans publicité ?'), [
            ('Paketin sürüyor. Günlük bonus hakların aynı kaldı ve paketi almayanlardan daha fazla, teman ve rozetin de duruyor.', 'Your pack still works. Your daily bonuses are unchanged and higher than without the pack, and you keep the theme and badge.', 'Dein Paket gilt weiter. Deine Tagesboni bleiben gleich und sind höher als ohne Paket, Design und Abzeichen behältst du.', 'Ton pack reste valable. Tes bonus du jour ne changent pas et sont plus nombreux que sans le pack, et tu gardes le thème et le badge.')], None),
    ('aktarma', ('Transit’te neden aktarmalı yolcum yok?', 'Why do I have no connecting passengers in Transit Empire?', 'Warum habe ich in Transit Empire keine Umsteiger?', 'Pourquoi n’ai-je pas de voyageurs en correspondance dans Transit Empire ?'), [
            ('İki yolcu hattın aynı şehirde buluşmalı, ikisinde de araç olmalı, yol çok dolambaçlı olmamalı ve uçlar arasında doğrudan hattın bulunmamalı.', 'Two of your passenger routes must meet in the same city, both need vehicles, the trip must not be a big detour, and there must be no direct route between the far ends.', 'Zwei deiner Fahrgastlinien müssen sich in derselben Stadt treffen, beide brauchen Fahrzeuge, die Strecke darf kein großer Umweg sein und zwischen den Endpunkten darf es keine direkte Linie geben.', 'Deux de tes lignes de voyageurs doivent se croiser dans la même ville, avoir toutes deux des véhicules, le trajet ne doit pas faire un grand détour et il ne doit pas y avoir de ligne directe entre les extrémités.')], None),
    ('hatirlatma', ('Transit’te hatırlatma neden gelmiyor?', 'Why do I get no reminders in Transit Empire?', 'Warum bekomme ich in Transit Empire keine Erinnerungen?', 'Pourquoi je ne reçois pas de rappels dans Transit Empire ?'), [
            ('Ayarlar > Hatırlatmalar açık olmalı ve telefonun oyunun bildirimlerine izin vermeli. Telefonunu yeniden başlattıysan oyunu bir kez aç.', 'Settings > Reminders must be on and your phone must allow notifications for the game. If you restarted your phone, open the game once.', 'Settings > Reminders muss an sein, und dein Handy muss Benachrichtigungen des Spiels erlauben. Hast du das Handy neu gestartet, öffne das Spiel einmal.', 'Settings > Reminders doit être activé et ton téléphone doit autoriser les notifications du jeu. Si tu as redémarré ton téléphone, ouvre le jeu une fois.')], None),
    ('yedek', ('Transit’te otomatik yedeğim neden bekliyor?', 'Why is my automatic backup waiting in Transit Empire?', 'Warum wartet meine automatische Sicherung in Transit Empire?', 'Pourquoi ma sauvegarde automatique est-elle en attente dans Transit Empire ?'), [
            ('Bulutta başka ya da daha ileri bir kaydın var. Ayarlar > Hesap’tan üzerine yazabilir ya da ana menüden geri yükleyebilirsin.', 'The cloud holds another or a further save. Overwrite it in Settings > Account or restore it from the main menu.', 'In der Cloud liegt ein anderer oder weiter fortgeschrittener Spielstand. Überschreib ihn unter Settings > Account oder stell ihn im Hauptmenü wieder her.', 'Le cloud contient une autre sauvegarde ou une partie plus avancée. Remplace-la dans Settings > Account ou restaure-la depuis le menu principal.')], None),
    ('iphone', ('iPhone’da oynayabilir miyim?', 'Can I play on iPhone?', 'Kann ich auf dem iPhone spielen?', 'Puis-je jouer sur iPhone ?'), [
        ('Şimdilik hayır. Oyunlarımız Android telefon ve tabletlerde çalışıyor.', 'Not at the moment. Our games run on Android phones and tablets.', 'Im Moment nicht. Unsere Spiele laufen auf Android-Handys und -Tablets.', 'Pas pour le moment. Nos jeux fonctionnent sur les téléphones et tablettes Android.')], None),
    ('blackline-internet', ('BLACKLINE’ı oynamak için internet gerekiyor mu?', 'Do I need the internet to play BLACKLINE?', 'Brauche ich Internet, um BLACKLINE zu spielen?', 'Faut-il Internet pour jouer à BLACKLINE ?'), [
        ('Hayır, oyun internetsiz oynanır.', 'No, the game is played offline.', 'Nein, das Spiel läuft offline.', 'Non, le jeu se joue hors ligne.')], None),
    ('blackline-kalite', ('BLACKLINE bilgisayarıma göre ayarlanıyor mu?', 'Does BLACKLINE adjust itself to my PC?', 'Passt sich BLACKLINE an meinen PC an?', 'BLACKLINE s’adapte-t-il à mon PC ?'), [
        ('Evet. Ayarlar > Grafik bölümünde “Otomatik kalite” açıkken oyun görüntü kalitesini bilgisayarına göre seçer. İstersen kendin de değiştirebilirsin.', 'Yes. With “Automatic quality” on in Settings > Graphics, the game picks the picture quality for your PC. You can also change it yourself.', 'Ja. Ist unter Settings > Graphics „Automatic quality“ an, wählt das Spiel die Bildqualität passend zu deinem PC. Du kannst sie auch selbst ändern.', 'Oui. Quand « Automatic quality » est activé dans Settings > Graphics, le jeu choisit la qualité d’image adaptée à ton PC. Tu peux aussi la changer toi-même.')], None),
    ('silme', ('Verilerimi nasıl silerim?', 'How do I delete my data?', 'Wie lösche ich meine Daten?', 'Comment supprimer mes données ?'), [
        ('Her oyunun içinde silme seçeneği var. Adımları tek sayfada topladık.', 'Every game has a delete option inside. All the steps are on one page.', 'Jedes Spiel hat eine Löschfunktion. Alle Schritte stehen auf einer Seite.', 'Chaque jeu a une option de suppression. Toutes les étapes sont sur une seule page.')],
     ('/data-deletion.html', ('Veri silme adımları', 'Data deletion steps', 'Schritte zum Löschen', 'Étapes de suppression'))),
]

# News written in the panel (assets/panel.json) that are newer than the lists above: built into the pages, too.
def _panel():
    import json, re
    from pathlib import Path
    f = Path(__file__).resolve().parents[1] / 'assets/panel.json'
    num = lambda v: [int(x) for x in re.findall(r'\d+', v)]
    months = (('Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'),
              ('January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'),
              ('Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'),
              ('Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre'))
    langs = ('tr', 'en', 'de', 'fr')
    for n in reversed(json.loads(f.read_text(encoding='utf-8'))['news'] if f.is_file() else []):
        old = NEWS[n['game']]
        if old and num(n['version']) <= num(old[0][0]):
            continue
        y, m = n['month'].split('-')
        old.insert(0, (n['version'], tuple(f'{l[int(m) - 1]} {y}' for l in months), tuple(n['title'][l] for l in langs), list(zip(*(n['items'][l] for l in langs)))))


_panel()

# Ready but NOT on the site: versions that are not open to everyone yet. On release day move the entry to the top of its game in NEWS,
# the answer to FAQ, and do what "page" says.
WAITING = {
    'bmr 1.0.20': {   # goes on the site only when the owner says "yayınla". Same day: BMR_120 = True in scripts/policies.py.
        # Not tried on a real phone yet: merge speed, rankings and cloud save on two devices. Ask before publishing those lines.
        'news': ('1.0.20', DEC,   # month of the public release
                 ('Birleşmeler artık anında', 'Merges Now Feel Instant', 'Fusionen jetzt ohne Verzögerung', 'Des fusions instantanées'), [
                     ('Birleşmelerde görüntü, ses ve titreşim artık birlikte geliyor.', 'Picture, sound and vibration now play together when blocks merge.', 'Bild, Ton und Vibration kommen beim Verschmelzen jetzt gleichzeitig.', 'Image, son et vibration arrivent maintenant ensemble lors des fusions.'),
                     ('Yeni ücretsiz birleşme efektleri eklendi.', 'New free merge effects have been added.', 'Neue kostenlose Fusionseffekte sind da.', 'De nouveaux effets de fusion gratuits ont été ajoutés.'),
                     ('Bloğu tutarken zincirin sonucunu önceden görebilirsin.', 'See the result of a chain while you hold a block.', 'Solange du einen Block hältst, siehst du das Ergebnis der Kette vorab.', 'Tant que tu tiens un bloc, tu vois à l’avance le résultat de la chaîne.'),
                     ('“Bugün” ve “Bu hafta” sıralamalarında günün en iyi skorun da sayılıyor.', 'The “Today” and “This week” rankings now count your best run of the day.', 'In den Ranglisten für heute und diese Woche zählt jetzt auch dein bestes Ergebnis des Tages.', 'Les classements du jour et de la semaine comptent maintenant aussi ton meilleur score de la journée.'),
                     ('İki cihazda oynayanlar için bulut kaydı daha güvenli.', 'Cloud save is safer when you play on two devices.', 'Der Cloud-Spielstand ist sicherer, wenn du auf zwei Geräten spielst.', 'La sauvegarde cloud est plus sûre quand tu joues sur deux appareils.'),
                 ]),
        'faq': ('siralama', ('Block Merge Rush’ta bugün oynadım ama “Bugün” listesinde yokum, neden?', 'I played Block Merge Rush today. Why am I not in the “Today” list?', 'Ich habe heute Block Merge Rush gespielt. Warum stehe ich nicht in der heutigen Rangliste?', 'J’ai joué à Block Merge Rush aujourd’hui. Pourquoi ne suis-je pas dans le classement du jour ?'), [
            ('Google Play Games ile giriş yapmış olmalısın. Herkese açık listede görünmek için Play Games profilin de herkese açık olmalı. Günlük liste Google’ın saatine göre sıfırlanır.', 'You must be signed in with Google Play Games, and your Play Games profile must be public to appear in the public list. The daily list resets on Google’s clock.', 'Du musst mit Google Play Games angemeldet sein, und dein Play-Games-Profil muss öffentlich sein, damit du in der öffentlichen Liste erscheinst. Die Tagesliste wird nach der Uhr von Google zurückgesetzt.', 'Tu dois être connecté avec Google Play Games, et ton profil Play Games doit être public pour apparaître dans la liste publique. Le classement du jour est remis à zéro selon l’heure de Google.')], None),
        'page': 'No change on the game page, no pictures. The game opens /privacy-policy.html?lang= and /data-deletion.html?lang= (tr, en, de, fr): never change these.',
    },
    'transit 0.9.21': {   # goes on the site when the owner says it is in the closed test. Same day: scope and date 0.9.21 in scripts/policies.py (TRANSIT; no other policy change).
        'news': ('0.9.21', DEC,   # month it reaches the testers
                 ('Rakibini satın al', 'Buy your rival', 'Kauf deinen Rivalen', 'Rachète ton rival'), [
                     ('Zarar eden ya da senden çok küçük kalan rakibi Rakipler ekranından satın alabilirsin.', 'You can buy a rival that is losing money or far smaller than you on the Rivals screen.', 'Einen Rivalen, der Verlust macht oder viel kleiner ist als du, kannst du im Bildschirm Rivals kaufen.', 'Dans l’écran Rivals, tu peux racheter un rival qui perd de l’argent ou qui est bien plus petit que toi.'),
                     ('Satın aldığın rakibin sana açık hatları ve kullanabileceğin araçları sana geçer.', 'You take over its routes that are open to you and the vehicles you can use.', 'Du übernimmst seine Linien, die für dich offen sind, und die Fahrzeuge, die du nutzen kannst.', 'Tu reprends ses lignes qui te sont ouvertes et les véhicules que tu peux utiliser.'),
                     ('Öğretici yenilendi, her adımda nereye dokunacağın açıkça yazıyor.', 'The tutorial is reworked and every step clearly says where to tap.', 'Das Tutorial ist überarbeitet, und jeder Schritt sagt dir klar, wo du tippen musst.', 'Le tutoriel a été revu et chaque étape indique clairement où appuyer.'),
                     ('İlk seferinde yolcular ya da yük seni hazır bekliyor.', 'Passengers or freight are ready and waiting for your first trip.', 'Bei deiner ersten Fahrt warten Fahrgäste oder Fracht schon auf dich.', 'Pour ton premier trajet, des voyageurs ou du fret t’attendent déjà.'),
                 ]),
        'faq': ('rakip', ('Transit’te rakibimi neden satın alamıyorum?', 'Why can’t I buy my rival in Transit Empire?', 'Warum kann ich meinen Rivalen in Transit Empire nicht kaufen?', 'Pourquoi ne puis-je pas racheter mon rival dans Transit Empire ?'), [
            ('Rakip iki hafta üst üste zarar etmeli ya da senden çok küçük olmalı. Paran yetmeli, araçlarının ulaşım türü sana açık olmalı ve filonda yer bulunmalı.', 'It must lose money two weeks in a row or be far smaller than you. You also need the cash, its transport type unlocked and room in your fleet.', 'Er muss zwei Wochen in Folge Verlust machen oder viel kleiner sein als du. Außerdem brauchst du genug Geld, seine Verkehrsart muss freigeschaltet sein und in deiner Flotte muss Platz sein.', 'Il doit perdre de l’argent deux semaines de suite ou être bien plus petit que toi. Il te faut aussi assez d’argent, son type de transport débloqué et de la place dans ta flotte.')], None),
        'page': 'No change on the game page, no pictures.',
    },
    'transit cloud save': {   # left out of the 0.9.20 news: add them to that entry when the owner has tried cloud save on a real phone
        'news': [
             ('Buluttaki kaydın, sen onaylamadan başka bir kayıtla değiştirilmez.', 'Your cloud save is never replaced by another one without your confirmation.', 'Dein Cloud-Spielstand wird nie ohne deine Bestätigung durch einen anderen ersetzt.', 'Ta sauvegarde cloud n’est jamais remplacée par une autre sans ta confirmation.'),
             ('Yeni telefonda şirketini ana menüden buluttan geri yükleyebilirsin.', 'On a new phone you can restore your company from the cloud in the main menu.', 'Auf einem neuen Handy stellst du deine Firma im Hauptmenü aus der Cloud wieder her.', 'Sur un nouveau téléphone, tu peux restaurer ton entreprise depuis le cloud dans le menu principal.'),
        ],
    },
}
