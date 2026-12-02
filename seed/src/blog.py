"""30 legacy blog articles about skiing and the mountains, deliberately inconsistent.

The point is a realistic, slightly messy WordPress blog to migrate:
- some articles in one language, some in several, one with translations that
  were never linked, one in all six languages
- Gutenberg blocks, classic HTML with inline styles, shortcodes, embeds
- drafts, pending review, private, scheduled, trashed, sticky
- overlapping categories and tags with inconsistent spelling
- extra authors, junk custom fields, comments, hot-linked images
"""
from blog_helpers import P, H, UL, IMG, EXT_IMG, QUOTE, TABLE, COLUMNS, EMBED, BUTTON, SEP, MORE, HTML, doc

UNSPLASH = "https://images.unsplash.com/"

EXTRA_AUTHORS = [
    {"key": "marco", "login": "marco.bianchi", "name": "Marco Bianchi", "first": "Marco", "last": "Bianchi",
     "email": "marco.bianchi@corvane-hotels.example", "role": "contributor", "bio": "Boot room, Corvane Cortina."},
    {"key": "guest", "login": "guest-writer", "name": "Guest writer", "first": "", "last": "",
     "email": "guest@corvane-hotels.example", "role": "author", "bio": ""},
    {"key": "lukas", "login": "lukas.huber", "name": "Lukas Huber", "first": "Lukas", "last": "Huber",
     "email": "lukas.huber@corvane-hotels.example", "role": "author", "bio": "Ski host in Zermatt. Former instructor."},
    {"key": "admin", "login": "admin", "name": None},
]

# Category shortcuts: (name, slug)
C = {
    "tips_en": ("Ski tips", "ski-tips"), "tips2_en": ("Tips & Tricks", "tips-tricks"),
    "tips_fr": ("Conseils ski", "conseils-ski"), "tips_de": ("Skitipps", "skitipps"),
    "life_en": ("Mountain life", "mountain-life"), "life_fr": ("Vie en montagne", "vie-en-montagne"),
    "life_de": ("Bergleben", "bergleben"), "life_it": ("Vita in montagna", "vita-in-montagna"),
    "news_en": ("News", "news"), "news_de": ("News", "news-de"), "news_fr": ("Actualités", "actualites"),
    "dest_en": ("Destinations", "destinations"), "dest_es": ("Destinos", "destinos"),
    "dest_nl": ("Bestemmingen", "bestemmingen"), "dest_it": ("Destinazioni", "destinazioni"),
    "safe_en": ("Safety", "safety"), "safe_de": ("Sicherheit", "sicherheit"), "safe_fr": ("Sécurité", "securite"),
    "safe_it": ("Sicurezza", "sicurezza"), "safe_es": ("Seguridad", "seguridad"), "safe_nl": ("Veiligheid", "veiligheid"),
    "guides_en": ("Guides", "guides"), "food_en": ("Food & drink", "food-drink"), "food_fr": ("Gastronomie", "gastronomie"),
    "kids_en": ("Family", "family"), "kids_nl": ("Gezin", "gezin"),
}

POSTS = []


def add(**kw):
    POSTS.append(kw)


# 1 -----------------------------------------------------------------------------
add(key="ten-things-to-pack", author="guest", date="2021-11-03 10:12:00", status="publish",
    cats={"en": ["tips2_en"]}, tags={"en": ["Ski", "packing", "Packing list", "checklist"]}, image=None,
    meta={"subtitle": "The ultimate checklist!!", "views": "4821", "legacy_id": "1043"},
    tr={"en": {"title": "10 Things To Pack For Your Ski Week (2021 Edition)", "slug": "10-things-to-pack-ski-week-2021",
               "excerpt": "",
               "body": """<p style="font-size: 18px;"><strong>Heading to the Alps?</strong> Here's our list, updated for the 2021 season.</p>
<p>&nbsp;</p>
<ol>
<li><span style="color: #1f3a33;">Thermal base layers</span> (two sets!)</li>
<li>A good pair of gloves</li>
<li>Goggles <em>and</em> sunglasses</li>
<li>Neck warmer</li>
<li>Sun cream, SPF 50</li>
<li>Lip balm</li>
<li>Ski socks (not cotton)</li>
<li>A small backpack</li>
<li>Your ski pass card from last year (some resorts reload it)</li>
<li>Swimsuit for the spa</li>
</ol>
<p>Forgot something? Our boot rooms rent almost everything. <a href="http://corvane-hotels.local/contact/">Contact us</a> before you arrive.</p>
<p>[contact-form-7 id="12" title="Ski rental enquiry"]</p>"""}})

# 2 -----------------------------------------------------------------------------
add(key="off-piste-zermatt", author="lukas", date="2025-01-18 08:30:00", status="publish",
    cats={"en": ["tips_en", "dest_en"], "fr": ["tips_fr"], "de": ["tips_de"]},
    tags={"en": ["off-piste", "Zermatt", "freeride"], "fr": ["hors-piste", "Zermatt"], "de": ["Freeride", "zermatt"]},
    image="hero-zermatt.jpg", meta={"reading_time": "4"},
    comments=[("Anna K.", "anna@example.com", "Did Schwarzsee with a guide last March, unreal. Thanks for the tips!", 1),
              ("Pierre", "pierre@example.com", "Is the Stockhorn open in January usually?", 1),
              ("cheap-skis-online", "spam@example.com", "Best ski deals here!!! visit our shop", "spam")],
    tr={
        "en": {"title": "The best off-piste runs around Zermatt", "excerpt": "Five freeride classics above the village, and why you should never ski them without a guide.",
               "body": doc(P("Zermatt has some of the longest off-piste descents in the Alps. Most of them start from lifts you already know, which is exactly why people underestimate them."),
                           IMG("hero-zermatt.jpg", "The Matterhorn from the village at dusk."),
                           H("Our five favourites"),
                           UL(["Schwarzsee to Furi, through the larch forest", "Stockhorn, when the T-bar is open", "Hohtälli to Gant", "Triftji bumps, the unofficial way", "Rothorn north face (experts only)"]),
                           P("Always go with a mountain guide. Our reception books them the evening before."),
                           QUOTE("If you can see the tracks, so could the avalanche.", "Lukas, ski host"))},
        "fr": {"title": "Les plus beaux hors-pistes autour de Zermatt", "excerpt": "Cinq classiques du freeride au-dessus du village, et pourquoi ne jamais les faire sans guide.",
               "body": doc(P("Zermatt offre certaines des plus longues descentes hors-piste des Alpes. La plupart partent de remontées que vous connaissez déjà, et c'est justement pour ça qu'on les sous-estime."),
                           IMG("hero-zermatt.jpg", "Le Cervin depuis le village, au crépuscule."),
                           H("Nos cinq préférés"),
                           UL(["Schwarzsee jusqu'à Furi, à travers les mélèzes", "Le Stockhorn, quand le téléski est ouvert", "Hohtälli vers Gant", "Les bosses de Triftji", "La face nord du Rothorn (experts uniquement)"]),
                           P("Partez toujours avec un guide. La réception le réserve pour vous la veille."))},
        "de": {"title": "Die besten Freeride-Abfahrten rund um Zermatt", "excerpt": "",
               "body": doc(P("Zermatt hat einige der längsten Variantenabfahrten der Alpen. Die meisten beginnen an Liften, die Sie schon kennen – genau deshalb werden sie unterschätzt."),
                           H("Unsere Favoriten"),
                           UL(["Schwarzsee nach Furi", "Stockhorn", "Hohtälli nach Gant", "Rothorn Nordflanke (nur für Experten)"]),
                           P("Gehen Sie immer mit einem Bergführer. Die Rezeption bucht ihn am Vorabend."))},
    })

# 3 -----------------------------------------------------------------------------
add(key="spring-skiing", author="tomas", date="2024-03-22 14:00:00", status="trash",
    cats={"en": ["tips_en"]}, tags={"en": ["spring", "Spring skiing"]}, image="hero-st-moritz.jpg",
    tr={"en": {"title": "Why we love spring skiing", "excerpt": "Soft snow, long lunches and sunburn.",
               "body": doc(P("By late March the snow softens around eleven and the terraces fill up. Ski early, stop early."),
                           P("Spring is also the cheapest time to stay. Ask about our late-season rates."))}})

# 4 -----------------------------------------------------------------------------
add(key="avalanche-basics", author="lukas", date="2025-12-04 09:00:00", status="publish", sticky=False,
    cats={"en": ["safe_en", "guides_en"], "de": ["safe_de"], "fr": ["safe_fr"], "it": ["safe_it"]},
    tags={"en": ["avalanche", "safety", "Safety", "off-piste"], "de": ["Lawine", "Sicherheit"], "fr": ["avalanche", "sécurité"], "it": ["valanghe"]},
    image="hero-st-anton.jpg", meta={"_yoast_wpseo_metadesc": "Avalanche safety basics for skiers: danger scale, equipment, and what to do.", "reading_time": "6"},
    tr={
        "en": {"title": "Avalanche safety: the basics", "excerpt": "The five-level danger scale, the three pieces of kit you need, and the one rule that matters most.",
               "body": doc(P("You don't need to be a mountaineer to be caught by an avalanche. Most accidents happen a few metres from a marked piste."),
                           H("The European danger scale"),
                           TABLE(["Level", "Name", "What it means"], [["1", "Low", "Generally safe"], ["2", "Moderate", "Careful route choice"], ["3", "Considerable", "Most accidents happen here"], ["4", "High", "Stay on the piste"], ["5", "Very high", "Lifts often close"]]),
                           H("Kit: transceiver, shovel, probe"),
                           P("All three, every time, and know how to use them. Our ski hosts run a free practice session every Monday at 16:00."),
                           SEP(),
                           P("<strong>The rule:</strong> if in doubt, don't go."))},
        "de": {"title": "Lawinensicherheit: die Grundlagen", "excerpt": "Die fünfstufige Gefahrenskala und die wichtigste Regel.",
               "body": doc(P("Man muss kein Bergsteiger sein, um von einer Lawine erfasst zu werden. Die meisten Unfälle passieren wenige Meter neben der Piste."),
                           H("Die europäische Gefahrenskala"),
                           TABLE(["Stufe", "Bezeichnung", "Bedeutung"], [["1", "Gering", "Allgemein sicher"], ["2", "Mäßig", "Vorsichtige Routenwahl"], ["3", "Erheblich", "Hier passieren die meisten Unfälle"], ["4", "Groß", "Auf der Piste bleiben"], ["5", "Sehr groß", "Lifte oft geschlossen"]]),
                           P("<strong>Die Regel:</strong> Im Zweifel verzichten."))},
        "fr": {"title": "Sécurité avalanche : les bases", "excerpt": "",
               "body": doc(P("Pas besoin d'être alpiniste pour être pris dans une avalanche. La plupart des accidents ont lieu à quelques mètres d'une piste balisée."),
                           H("L'échelle européenne de risque"),
                           TABLE(["Niveau", "Nom", "Signification"], [["1", "Faible", "Généralement sûr"], ["2", "Limité", "Choisir son itinéraire"], ["3", "Marqué", "La majorité des accidents"], ["4", "Fort", "Restez sur les pistes"], ["5", "Très fort", "Remontées souvent fermées"]]),
                           P("<strong>La règle :</strong> dans le doute, on renonce."))},
        "it": {"title": "Sicurezza in valanga: le basi", "excerpt": "",
               "body": doc(P("Non serve essere alpinisti per essere travolti da una valanga. La maggior parte degli incidenti avviene a pochi metri da una pista battuta."),
                           P("Portate sempre ARTVA, pala e sonda, e sappiate usarli. <strong>La regola:</strong> nel dubbio, rinunciate."))},
    })

# 5 -----------------------------------------------------------------------------
add(key="ski-rando-debuter", author="claire", date="2025-02-10 07:45:00", status="publish",
    cats={"fr": ["tips_fr"]}, tags={"fr": ["ski de randonnée", "débutant", "Randonnée"]}, image="hero-chamonix.jpg",
    tr={"fr": {"title": "Ski de randonnée : par où commencer ?", "slug": "ski-de-rando-par-ou-commencer", "excerpt": "Le matériel, les premières sorties et les erreurs à éviter.",
               "body": doc(P("Le ski de randonnée attire chaque hiver plus de monde. Bonne nouvelle : on peut commencer sans quitter le domaine skiable."),
                           H("Le matériel"),
                           UL(["Des skis avec fixations de randonnée", "Des peaux de phoque", "Des chaussures avec mode marche", "DVA, pelle, sonde"]),
                           H("Les premières sorties"),
                           P("Beaucoup de stations ont des itinéraires balisés de montée, souvent en soirée. À Chamonix, demandez à la réception les horaires des montées encadrées."))}})

# 6 -----------------------------------------------------------------------------
add(key="apres-ski-ischgl", author="hanna", date="2024-01-26 18:20:00", status="publish",
    cats={"en": ["life_en"], "de": ["life_de"]}, tags={"en": ["après-ski", "apres ski", "Ischgl"], "de": ["Après-Ski", "Ischgl"]},
    image="hero-ischgl.jpg",
    tr={"en": {"title": "Après-ski in Ischgl: a survival guide", "excerpt": "Ischgl is loud. Here's how to enjoy it, or avoid it.",
               "body": doc(P("Ischgl's après-ski is famous well beyond Austria. By four o'clock the bars at the bottom of the slopes are full and the music can be heard from the lifts."),
                           P("If that's your thing, start early and drink water. If it isn't, our lounge fire is lit at four and the spa is quiet until seven."),
                           EXT_IMG(UNSPLASH + "photo-1773997328500-fc7013cfd709?w=1600", "Ischgl at dusk"))},
        "de": {"title": "Après-Ski in Ischgl: ein Überlebensguide", "excerpt": "",
               "body": doc(P("Das Après-Ski in Ischgl ist weit über Österreich hinaus bekannt. Ab vier Uhr sind die Bars am Pistenende voll."),
                           P("Wer es ruhiger mag: Unser Kaminfeuer brennt ab vier, und das Spa ist bis sieben Uhr fast leer."))}})

# 7 — EN and FR versions exist but were never linked as translations ---------------
add(key="fondue-or-raclette", author="claire", date="2023-12-12 12:00:00", status="publish", link_translations=False,
    cats={"en": ["food_en"], "fr": ["food_fr"]}, tags={"en": ["cheese", "food"], "fr": ["fromage"]}, image="interior-breakfast.jpg",
    tr={"en": {"title": "Fondue or raclette?", "slug": "fondue-or-raclette", "excerpt": "The eternal Alpine question.",
               "body": doc(P("Both involve melted cheese, both are best after a cold day. The difference is in the pot."),
                           COLUMNS(doc(H("Fondue", 3), P("Cheese melted with white wine in a caquelon. You dip bread. Losing your bread means buying the next round.")),
                                   doc(H("Raclette", 3), P("Half a wheel heated and scraped onto potatoes, with pickles and onions. Slower, more social."))),
                           P("Our kitchens serve both on Thursday evenings."))},
        "fr": {"title": "Fondue ou raclette ?", "slug": "fondue-ou-raclette", "excerpt": "",
               "body": "<p>Les deux se mangent après une journée froide, les deux mettent du fromage partout.</p>\n<p>La <b>fondue</b> se fait au caquelon avec du vin blanc. La <b>raclette</b> se racle directement sur les pommes de terre.</p>\n<p>Nos cuisines servent les deux le jeudi soir.</p>"},
    })

# 8 -----------------------------------------------------------------------------
add(key="rodelbahnen-tirol", author="hanna", date="2025-01-08 16:10:00", status="publish",
    cats={"de": ["life_de"]}, tags={"de": ["Rodeln", "Tirol", "Familie"]}, image="hero-kitzbuehel.jpg",
    tr={"de": {"title": "Die schönsten Rodelbahnen in Tirol", "excerpt": "Von Kitzbühel bis St. Anton: fünf Bahnen für einen Abend auf dem Schlitten.",
               "body": doc(P("Rodeln ist in Tirol kein Kinderspiel, sondern Tradition. Viele Bahnen sind abends beleuchtet und enden an einer Hütte."),
                           UL(["Gaisberg, Kitzbühel – 3,5 km, beleuchtet", "Rodelbahn Rosshütte, Seefeld", "Gampen, St. Anton", "Bärenbadalm, Achenkirch"]),
                           P("Schlitten gibt es im Skiraum zu leihen. Helm nicht vergessen."))}})

# 9 -----------------------------------------------------------------------------
add(key="learning-at-40", author="guest", date="2022-02-14 09:00:00", status="publish",
    cats={"en": ["life_en", "tips_en"]}, tags={"en": ["beginner", "Beginners", "ski school"]}, image=None,
    meta={"subtitle": "A guest post", "guest_author_name": "Sarah M."},
    comments=[("Mike", "mike@example.com", "Same here, started at 43. Best decision ever.", 1),
              ("Corvane Hotels", "hello@corvane-hotels.example", "Thank you Sarah, see you next winter!", 1),
              ("Julie", "julie@example.com", "Which hotel did you stay at?", 0)],
    tr={"en": {"title": "I learned to ski at 40. Here's what nobody told me", "excerpt": "",
               "body": doc(P("<em>Guest post by Sarah M., who spent a week with us in Verbier.</em>"),
                           P("I had never stood on skis before my fortieth birthday. My children had, my partner had, and every holiday I sat on the terrace."),
                           MORE(),
                           P("Three things nobody told me: private lessons are worth it for the first two days; your legs will hurt on day three, not day one; and the green runs in Verbier are not that green."),
                           P("By the end of the week I skied down to the village with my kids. Slowly."))}})

# 10 ----------------------------------------------------------------------------
add(key="cortina-olympics-legacy", author="marco", date="2026-03-02 10:00:00", status="publish",
    cats={"en": ["news_en", "dest_en"], "it": ["dest_it"]}, tags={"en": ["Cortina", "Olympics", "olympics 2026"], "it": ["Cortina", "Olimpiadi"]},
    image="hero-cortina.jpg",
    tr={"en": {"title": "Cortina 2026: what the Olympics left behind", "excerpt": "New lifts, a renovated bobsleigh track and a town that is busier than ever.",
               "body": doc(P("The Winter Games are over, and Cortina d'Ampezzo has new lifts, upgraded pistes on the Tofane and a renovated sliding track."),
                           P("For skiers, the biggest change is the new gondola link, which shortens the trip between the Tofane and Cinque Torri areas."),
                           BUTTON("Book Corvane Cortina", "/hotels/cortina/"))},
        "it": {"title": "Cortina 2026: l'eredità delle Olimpiadi", "excerpt": "",
               "body": doc(P("I Giochi sono finiti e Cortina d'Ampezzo ha nuovi impianti, piste rinnovate sulle Tofane e una pista da bob ristrutturata."),
                           P("Per chi scia, la novità più grande è il nuovo collegamento in cabinovia tra Tofane e Cinque Torri."))}})

# 11 ----------------------------------------------------------------------------
add(key="mont-blanc-hiver", author="claire", date="2020-01-15 11:00:00", status="publish",
    cats={"fr": ["life_fr"]}, tags={"fr": ["Mont-Blanc", "Chamonix", "hiver"]}, image="hero-chamonix.jpg",
    meta={"views": "12093", "legacy_id": "877"},
    tr={"fr": {"title": "Le Mont-Blanc en hiver", "slug": "le-mont-blanc-en-hiver", "excerpt": "Aiguille du Midi, Vallée Blanche et quelques conseils.",
               "body": """[caption id="attachment_501" align="aligncenter" width="1200"]<img class="size-full wp-image-501" src="http://corvane-hotels.local/wp-content/uploads/2019/12/chamonix-mont-blanc.jpg" alt="Chamonix" width="1200" height="800" /> Chamonix et le Mont-Blanc[/caption]

L'hiver, le Mont-Blanc se découvre depuis l'Aiguille du Midi, à 3 842 m. La benne part de Chamonix toutes les dix minutes.

<h3>La Vallée Blanche</h3>
Vingt kilomètres de descente hors-piste sur le glacier, <strong>uniquement avec un guide</strong>. Comptez une journée.

<span style="color: #ff0000;">Mise à jour 2021 : la Vallée Blanche est fermée en début de saison, renseignez-vous.</span>"""}})

# 12 ----------------------------------------------------------------------------
add(key="read-a-piste-map", author="tomas", date="2025-11-20 09:00:00", status="publish",
    cats={"en": ["tips_en", "guides_en"], "fr": ["tips_fr"], "de": ["tips_de"], "es": ["dest_es"]},
    tags={"en": ["piste map", "beginner", "Beginners"], "fr": ["débutant"], "de": ["Pistenplan"], "es": ["principiantes"]},
    image="hero-val-disere.jpg",
    tr={"en": {"title": "How to read a piste map", "excerpt": "Colours, numbers and the symbols everyone ignores.",
               "body": doc(P("Piste maps look simple until you are standing at a junction in fog."),
                           COLUMNS(doc(H("Colours", 3), UL(["Green: very easy (France, Spain)", "Blue: easy", "Red: intermediate", "Black: difficult"])),
                                   doc(H("Other signs", 3), UL(["Dotted lines: itineraries, not groomed", "Orange: ski routes in Switzerland", "Numbers: piste and lift references"]))),
                           P("Tip: take a photo of the map at breakfast. Phone signal is not guaranteed at the top."))},
        "fr": {"title": "Comment lire un plan des pistes", "excerpt": "",
               "body": doc(P("Un plan des pistes paraît simple, jusqu'au moment où l'on se retrouve à un croisement dans le brouillard."),
                           UL(["Vert : très facile", "Bleu : facile", "Rouge : difficile", "Noir : très difficile"]),
                           P("Astuce : photographiez le plan au petit-déjeuner."))},
        "de": {"title": "Wie man einen Pistenplan liest", "excerpt": "",
               "body": doc(P("In der Schweiz und Österreich gibt es keine grünen Pisten: Blau ist leicht, Rot mittel, Schwarz schwer."),
                           P("Gestrichelte Linien sind Skirouten – markiert, aber nicht präpariert."))},
        "es": {"title": "Cómo leer un mapa de pistas", "excerpt": "",
               "body": doc(P("Verde, azul, roja y negra: los colores cambian según el país. En Suiza y Austria no hay pistas verdes."),
                           P("Consejo: haz una foto del mapa en el desayuno."))}})

# 13 ----------------------------------------------------------------------------
add(key="kids-ski-school", author="marco", date="2026-11-28 15:30:00", status="pending",
    cats={"en": ["kids_en"]}, tags={"en": ["kids", "Family", "ski school"]}, image=None,
    tr={"en": {"title": "Kids' ski school: a parent's guide", "excerpt": "",
               "body": doc(P("Most ski schools take children from four years old. Book early for February half-term."),
                           P("[TODO Claire: add prices per resort?]"),
                           UL(["Helmet (mandatory)", "Mittens, not gloves", "Snacks in the pocket", "Name label on everything"]))}})

# 14 ----------------------------------------------------------------------------
add(key="wax-your-skis", author="marco", date="2023-10-30 17:00:00", status="publish",
    cats={"en": ["tips2_en"]}, tags={"en": ["gear", "Gear", "wax", "DIY"]}, image=None,
    tr={"en": {"title": "Waxing your skis at home", "excerpt": "Ten minutes, an old iron and a scraper.",
               "body": doc(P("A fresh wax makes skis glide better and protects the base. You don't need a workshop."),
                           EMBED("https://www.youtube.com/watch?v=corvane-ski-wax"),
                           UL(["Clean the base", "Drip the wax with the iron", "Iron it in, never stop moving", "Let it cool for 30 minutes", "Scrape and brush"], ordered=True),
                           P("Or leave them in our boot room overnight: we wax for free."))}})

# 15 ----------------------------------------------------------------------------
add(key="cross-country-engadin", author="hanna", date="2024-12-15 08:00:00", status="publish",
    cats={"en": ["dest_en"], "de": ["life_de"]}, tags={"en": ["cross-country", "Engadin", "St. Moritz"], "de": ["Langlauf", "Engadin"]},
    image="hero-st-moritz.jpg",
    tr={"en": {"title": "Cross-country skiing in the Engadin", "excerpt": "230 km of trails on frozen lakes and through larch forests.",
               "body": doc(P("The Upper Engadin valley around St. Moritz has more than 200 km of groomed cross-country trails, many of them across frozen lakes."),
                           P("Every March, the Engadin Ski Marathon brings 14,000 skiers from Maloja to S-chanf."))},
        "de": {"title": "Langlauf im Engadin", "excerpt": "",
               "body": doc(P("Das Oberengadin bietet über 200 Kilometer präparierte Loipen, viele davon über zugefrorene Seen."),
                           P("Jeden März startet der Engadin Skimarathon mit 14 000 Teilnehmenden in Maloja."))}})

# 16 ----------------------------------------------------------------------------
add(key="piste-courmayeur", author="marco", date="2025-02-02 13:00:00", status="publish",
    cats={"it": ["dest_it"]}, tags={"it": ["Courmayeur", "piste", "Monte Bianco"]}, image="hero-courmayeur.jpg",
    tr={"it": {"title": "Sciare a Courmayeur: le piste da non perdere", "slug": "sciare-courmayeur-piste", "excerpt": "",
               "body": doc(P("Courmayeur è piccola ma sorprendente: cento chilometri di piste sotto il Monte Bianco e rifugi dove si mangia davvero bene."),
                           UL(["Pista Internazionale, la più lunga", "Il fuoripista del Checrouit, con guida", "Skyway Monte Bianco per il panorama"]),
                           P("Il consiglio di Marco: pranzo al rifugio Maison Vieille, prenotando la sera prima."))}})

# 17 ----------------------------------------------------------------------------
add(key="new-spa-st-moritz", author="claire", date="2025-10-01 09:00:00", status="private",
    cats={"en": ["news_en"]}, tags={"en": ["spa", "St. Moritz", "internal"]}, image="interior-spa.jpg",
    tr={"en": {"title": "INTERNAL – New spa St. Moritz (do not publish before opening)", "excerpt": "",
               "body": doc(P("Draft announcement for the new spa at Corvane St. Moritz. Opening date to be confirmed by the hotel manager."),
                           P("Pool 18 m, two saunas, steam room, three treatment rooms."))}})

# 18 ----------------------------------------------------------------------------
add(key="mountain-photography", author="tomas", date="2022-12-05 10:00:00", status="publish",
    cats={"en": ["tips2_en", "life_en"]}, tags={"en": ["photography", "Photography", "blue hour"]}, image="hero-verbier.jpg",
    tr={"en": {"title": "Mountain photography: 7 tips for better winter pictures", "slug": "mountain-photography-tips", "excerpt": "Snow fools your camera. Here's how to fix it.",
               "body": """<p>Snow is bright, and your camera thinks it is too bright. Add one stop of exposure compensation and your white snow will stop looking grey.</p>
<!--more-->
<p>Our favourite time is the <strong>blue hour</strong>, just after sunset, when the villages light up.</p>
[gallery ids="9001,9002,9003" columns="3" size="medium"]
<p>Keep a spare battery in an inside pocket: cold drains them fast.</p>"""}})

# 19 ----------------------------------------------------------------------------
add(key="snowshoeing-beginners", author="hanna", date="2025-01-30 11:30:00", status="publish",
    cats={"en": ["life_en"], "fr": ["life_fr"], "nl": ["dest_nl"]}, tags={"en": ["snowshoeing", "beginner"], "fr": ["raquettes"], "nl": ["sneeuwschoenwandelen"]},
    image="hero-courchevel.jpg",
    tr={"en": {"title": "Snowshoeing for beginners", "excerpt": "No lift pass, no lessons, just walking.",
               "body": doc(P("If you can walk, you can snowshoe. It's the easiest way to reach quiet valleys away from the pistes."),
                           P("Our hotels lend snowshoes and poles for free. Ask for the marked trails map."))},
        "fr": {"title": "Les raquettes pour les débutants", "excerpt": "",
               "body": doc(P("Si vous savez marcher, vous savez faire de la raquette. C'est le moyen le plus simple de rejoindre des vallons tranquilles."),
                           P("Nos hôtels prêtent raquettes et bâtons gratuitement."))},
        "nl": {"title": "Sneeuwschoenwandelen voor beginners", "excerpt": "",
               "body": doc(P("Kunt u wandelen, dan kunt u sneeuwschoenwandelen. De makkelijkste manier om rustige dalen te bereiken."),
                           P("Onze hotels lenen gratis sneeuwschoenen en stokken uit."))}})

# 20 ----------------------------------------------------------------------------
add(key="wintersport-met-kinderen", author="admin", date="2024-11-11 10:00:00", status="publish",
    cats={"nl": ["kids_nl"]}, tags={"nl": ["kinderen", "wintersport"]}, image=None,
    tr={"nl": {"title": "Wintersport met kinderen: zo houdt u het leuk", "excerpt": "",
               "body": "<p>Korte dagen, veel pauzes en warme chocolademelk: met kinderen op wintersport draait alles om het tempo.</p>\n<ul>\n<li>Kies een hotel dicht bij de lift</li>\n<li>Boek skiles in de ochtend</li>\n<li>Plan een rustdag midden in de week</li>\n</ul>"}})

# 21 ----------------------------------------------------------------------------
add(key="esqui-alpes-principiantes", author="tomas", date="2025-12-10 10:00:00", status="publish",
    cats={"es": ["dest_es"]}, tags={"es": ["principiantes", "Alpes"]}, image="hero-garmisch.jpg",
    tr={"es": {"title": "Esquí en los Alpes: guía para principiantes", "excerpt": "Dónde empezar, qué reservar y cuánto cuesta.",
               "body": doc(P("Los Alpes no son solo para expertos. Muchas estaciones tienen zonas para principiantes con cintas transportadoras y pistas muy suaves."),
                           H("Dónde empezar"),
                           P("Garmisch-Partenkirchen y Kitzbühel tienen buenas escuelas y precios más razonables que Suiza."))}})

# 22 ----------------------------------------------------------------------------
add(key="hahnenkamm-history", author="hanna", date="2024-01-19 07:00:00", status="publish",
    cats={"en": ["life_en", "news_en"], "de": ["news_de"]}, tags={"en": ["Kitzbühel", "racing", "Streif"], "de": ["Streif", "Hahnenkamm"]},
    image="hero-kitzbuehel.jpg",
    tr={"en": {"title": "The Streif: a short history of the Hahnenkamm race", "excerpt": "",
               "body": doc(P("Since 1931, the Hahnenkamm downhill on the Streif has been the race every skier wants to win and every spectator wants to see."),
                           QUOTE("You don't race the Streif. You survive it.", "Old saying in Kitzbühel"),
                           P("The race takes place every January. Book early: the town fills up for the weekend."))},
        "de": {"title": "Die Streif: kurze Geschichte des Hahnenkammrennens", "excerpt": "",
               "body": doc(P("Seit 1931 ist die Abfahrt auf der Streif das Rennen, das jeder Skifahrer gewinnen will."),
                           P("Das Rennen findet jedes Jahr im Januar statt."))}})

# 23 ----------------------------------------------------------------------------
add(key="ski-boots-comfort", author="marco", date="2019-12-01 12:00:00", status="publish",
    cats={"en": ["tips2_en", "tips_en"]}, tags={"en": ["boots", "Boots", "ski boots", "gear", "Gear"]}, image=None,
    meta={"views": "28410", "legacy_id": "312", "old_url": "/blog/2019/12/ski-boots-that-dont-hurt.html"},
    tr={"en": {"title": "Ski boots that don't hurt (yes, really)", "slug": "ski-boots-that-dont-hurt", "excerpt": "",
               "body": "<p>Painful boots ruin more holidays than bad weather.</p><p>Three rules from our boot fitters:<br>1. Buy for length, not width<br>2. Thin socks, one pair<br>3. Heat-moulded liners are worth it</p><p><img src=\"http://corvane-hotels.local/wp-content/uploads/2019/11/boots.jpg\" width=\"600\" height=\"400\" class=\"alignright\" /></p><p>Updated 2022: our boot room in Cortina now does custom footbeds.</p>"}})

# 24 ----------------------------------------------------------------------------
add(key="nachtskilauf-garmisch", author="hanna", date="2025-02-20 19:00:00", status="publish",
    cats={"de": ["life_de", "tips_de"]}, tags={"de": ["Nachtskilauf", "Garmisch"]}, image="hero-garmisch.jpg",
    tr={"de": {"title": "Nachtskilauf in Garmisch-Partenkirchen", "excerpt": "",
               "body": doc(P("Mittwochs und freitags ist die Piste am Hausberg bis 22 Uhr beleuchtet. Ein besonderes Erlebnis, vor allem bei Neuschnee."),
                           P("Tickets gibt es an der Talstation. Hotelgäste bekommen an der Rezeption 20 % Rabatt."))}})

# 25 ----------------------------------------------------------------------------
add(key="altitude-sickness", author="lukas", date="2027-01-15 09:00:00", status="future",
    cats={"en": ["safe_en"]}, tags={"en": ["health", "altitude"]}, image="hero-st-moritz.jpg",
    tr={"en": {"title": "Altitude sickness: is it a thing in the Alps?", "excerpt": "Rarely below 2,500 m, but here's what to watch for.",
               "body": doc(P("Most Alpine resorts sit between 1,000 and 2,000 metres, where altitude sickness is rare. Glacier areas above 3,000 metres are a different story."),
                           UL(["Headache", "Poor sleep", "Shortness of breath"]),
                           P("Drink water, go up slowly and come down if symptoms get worse."))}})

# 26 ----------------------------------------------------------------------------
add(key="glacier-summer", author="tomas", date="2026-06-12 10:00:00", status="draft",
    cats={}, tags={"en": ["summer", "glacier"]}, image=None,
    tr={"en": {"title": "Glacier skiing in summer", "excerpt": "",
               "body": doc(P("TODO: Zermatt Theodul glacier open all year? Check with Lukas."), P("Ideas: summer camps, early mornings, combine with hiking."))}})

# 27 ----------------------------------------------------------------------------
add(key="val-disere-vs-courchevel", author="tomas", date="2025-11-05 08:00:00", status="publish", sticky=True,
    cats={"en": ["dest_en"], "fr": ["tips_fr"]}, tags={"en": ["Val d'Isère", "Courchevel", "comparison"], "fr": ["Val d'Isère", "Courchevel"]},
    image="hero-courchevel.jpg",
    tr={"en": {"title": "Val d'Isère vs Courchevel: which one is for you?", "excerpt": "Two giants of the French Alps, two very different weeks.",
               "body": doc(P("Both are high, snow-sure and part of huge ski areas. The difference is the atmosphere."),
                           TABLE(["", "Val d'Isère", "Courchevel"], [["Ski area", "Espace Killy, 300 km", "Les 3 Vallées, 600 km"], ["Vibe", "Sporty, freeride", "Polished, gastronomic"], ["Best for", "Strong skiers", "Mixed groups"]]),
                           P("Can't decide? Spend three nights in each. Our two hotels are a two-hour transfer apart."))},
        "fr": {"title": "Val d'Isère ou Courchevel : laquelle choisir ?", "excerpt": "",
               "body": doc(P("Deux stations d'altitude, deux immenses domaines, deux ambiances très différentes."),
                           P("Val d'Isère pour le ski sportif et le freeride, Courchevel pour la gastronomie et les groupes de niveaux mélangés."))}})

# 28 ----------------------------------------------------------------------------
add(key="petit-dejeuner-skieur", author="claire", date="2024-12-02 07:30:00", status="publish",
    cats={"fr": ["food_fr"]}, tags={"fr": ["petit-déjeuner", "nutrition"]}, image="interior-breakfast.jpg",
    tr={"fr": {"title": "Le petit-déjeuner du skieur", "excerpt": "Ce que nos chefs conseillent avant une journée sur les pistes.",
               "body": doc(P("Une journée de ski, c'est jusqu'à 3 000 calories. Le petit-déjeuner compte."),
                           UL(["Des flocons d'avoine ou du pain complet", "Des œufs", "Un fruit", "Peu de sucre rapide"]),
                           P("Et un grand verre d'eau : on se déshydrate vite en altitude."))}})

# 29 — all six languages ----------------------------------------------------------
add(key="white-out-day", author="lukas", date="2026-01-07 08:00:00", status="publish",
    cats={"en": ["tips_en"], "de": ["tips_de"], "fr": ["tips_fr"], "it": ["life_it"], "es": ["dest_es"], "nl": ["dest_nl"]},
    tags={"en": ["weather", "bad weather"], "de": ["Wetter"], "fr": ["météo"], "it": ["meteo"], "es": ["tiempo"], "nl": ["weer"]},
    image="interior-lounge.jpg",
    tr={"en": {"title": "What to do on a white-out day", "excerpt": "Flat light, no visibility. Here are six better plans.",
               "body": doc(P("Some days the cloud sits on the mountain and you can't tell the snow from the sky. Skiing is possible, but not much fun."),
                           UL(["Ski the tree-lined runs lower down", "Book a massage", "Visit the village museum", "Long lunch, longer coffee", "Try the indoor climbing wall", "Read by the fire"]),
                           P("The forecast usually clears overnight. Tomorrow will be better."))},
        "de": {"title": "Was tun bei Whiteout?", "excerpt": "",
               "body": doc(P("Manche Tage liegt die Wolke auf dem Berg, und Schnee und Himmel sind nicht zu unterscheiden."),
                           UL(["Waldabfahrten weiter unten", "Massage buchen", "Dorfmuseum besuchen", "Lesen am Kamin"]))},
        "fr": {"title": "Que faire un jour de jour blanc ?", "excerpt": "",
               "body": doc(P("Certains jours, le nuage est posé sur la montagne et on ne distingue plus la neige du ciel."),
                           UL(["Skier en forêt, plus bas", "Réserver un massage", "Visiter le musée du village", "Lire au coin du feu"]))},
        "it": {"title": "Cosa fare in una giornata di whiteout", "excerpt": "",
               "body": doc(P("Ci sono giorni in cui la nuvola si appoggia sulla montagna e non si distingue la neve dal cielo."),
                           UL(["Sciare nei boschi più in basso", "Prenotare un massaggio", "Leggere davanti al camino"]))},
        "es": {"title": "Qué hacer en un día de niebla cerrada", "excerpt": "",
               "body": doc(P("Hay días en que la nube se posa sobre la montaña y no se distingue la nieve del cielo."),
                           UL(["Esquiar en el bosque, más abajo", "Reservar un masaje", "Leer junto al fuego"]))},
        "nl": {"title": "Wat te doen bij een whiteout?", "excerpt": "",
               "body": doc(P("Soms ligt de wolk op de berg en is sneeuw niet van lucht te onderscheiden."),
                           UL(["Skiën tussen de bomen, lager", "Een massage boeken", "Lezen bij het haardvuur"]))},
    })

# 30 — outdated offer, still published ---------------------------------------------
add(key="winter-offer-2024", author="claire", date="2023-11-15 09:00:00", status="publish",
    cats={"en": ["news_en"], "de": ["news_de"], "fr": ["news_fr"]}, tags={"en": ["offer", "Offers", "2024"], "de": ["Angebot"], "fr": ["offre"]},
    image="hero-verbier.jpg", meta={"offer_expires": "2024-03-31"},
    tr={"en": {"title": "Winter offer 2024: 7 nights for the price of 6", "slug": "winter-offer-2024",
               "excerpt": "Book by 30 November 2023. Valid until 31 March 2024.",
               "body": doc(P("<strong>This offer has expired.</strong>"), P("Book seven nights between 6 January and 31 March 2024 and pay for six. Valid at all twelve Corvane hotels."),
                           BUTTON("Book now", "http://corvane-hotels.local/booking/?promo=WINTER24"))},
        "de": {"title": "Winterangebot 2024: 7 Nächte zum Preis von 6", "excerpt": "",
               "body": doc(P("Buchen Sie sieben Nächte zwischen 6. Januar und 31. März 2024 und zahlen Sie nur sechs."))},
        "fr": {"title": "Offre d'hiver 2024 : 7 nuits pour le prix de 6", "excerpt": "",
               "body": "<p>Réservez sept nuits entre le 6 janvier et le 31 mars 2024, payez-en six.</p><p><a href=\"http://corvane-hotels.local/fr/reservation/?promo=WINTER24\">Réserver</a></p>"},
    })

assert len(POSTS) == 30, len(POSTS)


def blog():
    return {"authors": EXTRA_AUTHORS, "categories": C, "posts": POSTS}
