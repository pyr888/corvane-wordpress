"""Pages: home, journal (posts page), contact, legal notice, privacy."""
from hotels import LANGS, CTA


def L(en, de, fr, it, es, nl):
    return {"en": en, "de": de, "fr": fr, "it": it, "es": es, "nl": nl}


HOME = {
    "title": L("Home", "Startseite", "Accueil", "Home", "Inicio", "Home"),
    "slug": L("home", "startseite", "accueil", "home-it", "inicio", "home-nl"),
    "excerpt": L(
        "Twelve ski hotels across the Alps, each a short walk from the lift.",
        "Zwölf Skihotels in den Alpen, jedes nur wenige Schritte vom Lift.",
        "Douze hôtels de ski dans les Alpes, tous à quelques pas des remontées.",
        "Dodici hotel sulla neve nelle Alpi, tutti a pochi passi dagli impianti.",
        "Doce hoteles de esquí en los Alpes, todos a un paso del remonte.",
        "Twaalf skihotels in de Alpen, elk op loopafstand van de lift.",
    ),
    "hero_eyebrow": L("Corvane Hotels · The Alps", "Corvane Hotels · Die Alpen", "Corvane Hotels · Les Alpes",
                      "Corvane Hotels · Le Alpi", "Corvane Hotels · Los Alpes", "Corvane Hotels · De Alpen"),
    "hero_title": L("Twelve hotels, one winter", "Zwölf Hotels, ein Winter", "Douze hôtels, un hiver",
                    "Dodici hotel, un inverno", "Doce hoteles, un invierno", "Twaalf hotels, één winter"),
    "hero_lead": L(
        "Ski hotels in Switzerland, France, Italy, Austria and Germany, each a short walk from the lift.",
        "Skihotels in der Schweiz, in Frankreich, Italien, Österreich und Deutschland, jedes nur wenige Schritte vom Lift.",
        "Des hôtels de ski en Suisse, en France, en Italie, en Autriche et en Allemagne, tous à quelques pas des remontées.",
        "Hotel sulla neve in Svizzera, Francia, Italia, Austria e Germania, tutti a pochi passi dagli impianti.",
        "Hoteles de esquí en Suiza, Francia, Italia, Austria y Alemania, todos a un paso del remonte.",
        "Skihotels in Zwitserland, Frankrijk, Italië, Oostenrijk en Duitsland, elk op loopafstand van de lift.",
    ),
    "hero_alt": L("Dolomite peaks at blue hour above a lit village", "Dolomitengipfel zur blauen Stunde über einem beleuchteten Dorf",
                  "Sommets des Dolomites à l'heure bleue au-dessus d'un village illuminé", "Cime dolomitiche all'ora blu sopra un paese illuminato",
                  "Cumbres de las Dolomitas en la hora azul sobre un pueblo iluminado", "Dolomietentoppen op het blauwe uur boven een verlicht dorp"),
    "intro_eyebrow": L("Our way", "Unsere Art", "Notre façon de faire", "Il nostro stile", "Nuestro estilo", "Onze manier"),
    "intro_heading": L("Close to the lift, quiet in the evening", "Nah am Lift, ruhig am Abend", "Près des remontées, au calme le soir",
                       "Vicino agli impianti, tranquilli la sera", "Cerca del remonte, tranquilos por la noche", "Dicht bij de lift, rustig in de avond"),
    "intro_body": L(
        "We run twelve hotels in the Alps, and each one is built around the same day: an early breakfast, the first lift, a long lunch on the mountain and a quiet evening by the fire.\n\nEvery room has wood, wool and a window onto the snow. Every hotel is a short walk from the slopes.",
        "Wir führen zwölf Hotels in den Alpen, und jedes ist um denselben Tag herum gebaut: ein frühes Frühstück, der erste Lift, ein langes Mittagessen am Berg und ein ruhiger Abend am Feuer.\n\nJedes Zimmer hat Holz, Wolle und ein Fenster zum Schnee. Jedes Hotel liegt nur wenige Schritte von der Piste.",
        "Nous tenons douze hôtels dans les Alpes, tous pensés autour de la même journée : un petit-déjeuner matinal, la première remontée, un long déjeuner en montagne et une soirée calme au coin du feu.\n\nChaque chambre a du bois, de la laine et une fenêtre sur la neige. Chaque hôtel est à quelques pas des pistes.",
        "Gestiamo dodici hotel nelle Alpi, tutti pensati attorno alla stessa giornata: una colazione presto, il primo impianto, un lungo pranzo in quota e una sera tranquilla davanti al fuoco.\n\nOgni camera ha legno, lana e una finestra sulla neve. Ogni hotel è a pochi passi dalle piste.",
        "Tenemos doce hoteles en los Alpes, y todos giran en torno al mismo día: un desayuno temprano, el primer remonte, una larga comida en la montaña y una noche tranquila junto al fuego.\n\nCada habitación tiene madera, lana y una ventana a la nieve. Cada hotel está a un paso de las pistas.",
        "We hebben twaalf hotels in de Alpen, en elk draait om dezelfde dag: een vroeg ontbijt, de eerste lift, een lange lunch op de berg en een rustige avond bij het vuur.\n\nElke kamer heeft hout, wol en een raam op de sneeuw. Elk hotel ligt op loopafstand van de piste.",
    ),
    "intro_button": L("See our hotels", "Unsere Hotels", "Voir nos hôtels", "Scopri i nostri hotel", "Ver nuestros hoteles", "Bekijk onze hotels"),
    "intro_alt": L("Bedroom with a large window and warm lamps", "Zimmer mit großem Fenster und warmen Lampen",
                   "Chambre avec une grande fenêtre et des lampes chaleureuses", "Camera con una grande finestra e luci calde",
                   "Habitación con un gran ventanal y lámparas cálidas", "Slaapkamer met een groot raam en warme lampen"),
    "grid_eyebrow": L("The Alps", "Die Alpen", "Les Alpes", "Le Alpi", "Los Alpes", "De Alpen"),
    "grid_heading": L("Our twelve ski hotels", "Unsere zwölf Skihotels", "Nos douze hôtels de ski",
                      "I nostri dodici hotel sulla neve", "Nuestros doce hoteles de esquí", "Onze twaalf skihotels"),
    "grid_lead": L(
        "Five countries, one way of doing things.",
        "Fünf Länder, eine Haltung.",
        "Cinq pays, une même façon de recevoir.",
        "Cinque paesi, un solo stile.",
        "Cinco países, una sola manera de hacer las cosas.",
        "Vijf landen, één manier van werken.",
    ),
    # The winter offer, verbatim from the design system ("The 12 ski hotels").
    "offer_badge": L("Winter offer", "Winterangebot", "Offre d'hiver", "Offerta invernale", "Oferta de invierno", "Winteraanbieding"),
    "offer_headline": L("Stay five nights, pay for four", "Fünf Nächte genießen und nur vier Nächte bezahlen",
                        "Restez cinq nuits, payez-en quatre", "Soggiorna cinque notti, ne paghi quattro",
                        "Quédate cinco noches y paga cuatro", "Blijf vijf nachten, betaal er vier"),
    "offer_terms": L(
        "Book by 15 December for stays between 5 January and 29 March. Breakfast and a one-day lift pass included.",
        "Buchen Sie bis zum 15. Dezember für Aufenthalte vom 5. Januar bis 29. März. Frühstück und ein Tagesskipass inklusive.",
        "Réservez jusqu'au 15 décembre pour un séjour entre le 5 janvier et le 29 mars. Petit-déjeuner et forfait de ski d'une journée inclus.",
        "Prenota entro il 15 dicembre per soggiorni dal 5 gennaio al 29 marzo. Colazione e skipass giornaliero inclusi.",
        "Reserva hasta el 15 de diciembre para estancias entre el 5 de enero y el 29 de marzo. Desayuno y forfait de un día incluidos.",
        "Boek uiterlijk 15 december voor een verblijf tussen 5 januari en 29 maart. Ontbijt en een dagskipas inbegrepen.",
    ),
    "offer_button": L("Get the offer", "Angebot sichern", "Profiter de l'offre", "Scopri l'offerta", "Ver la oferta", "Bekijk de aanbieding"),
    "spa_eyebrow": L("Spa", "Spa", "Spa", "Spa", "Spa", "Spa"),
    "spa_heading": L("Warm water after a cold day", "Warmes Wasser nach einem kalten Tag", "De l'eau chaude après une journée froide",
                     "Acqua calda dopo una giornata fredda", "Agua caliente tras un día frío", "Warm water na een koude dag"),
    "spa_body": L(
        "Most of our hotels have a pool and a sauna, open until nine. Book a massage at reception, or simply come down after the last run.",
        "Die meisten unserer Hotels haben ein Schwimmbad und eine Sauna, geöffnet bis neun Uhr. Buchen Sie eine Massage an der Rezeption oder kommen Sie einfach nach der letzten Abfahrt herunter.",
        "La plupart de nos hôtels ont une piscine et un sauna, ouverts jusqu'à 21 h. Réservez un massage à la réception, ou descendez simplement après la dernière descente.",
        "Quasi tutti i nostri hotel hanno una piscina e una sauna, aperte fino alle nove. Prenota un massaggio alla reception, o scendi semplicemente dopo l'ultima discesa.",
        "La mayoría de nuestros hoteles tienen piscina y sauna, abiertas hasta las nueve. Reserva un masaje en recepción o baja sin más después de la última bajada.",
        "De meeste van onze hotels hebben een zwembad en een sauna, open tot negen uur. Boek een massage bij de receptie, of kom gewoon naar beneden na de laatste afdaling.",
    ),
    "spa_alt": L("Indoor pool with wood walls and warm light", "Hallenbad mit Holzwänden und warmem Licht",
                 "Piscine intérieure aux murs de bois et lumière chaude", "Piscina coperta con pareti in legno e luce calda",
                 "Piscina cubierta con paredes de madera y luz cálida", "Binnenzwembad met houten wanden en warm licht"),
    "journal_eyebrow": L("Journal", "Journal", "Journal", "Journal", "Diario", "Journaal"),
    "journal_heading": L("Notes from the mountains", "Notizen aus den Bergen", "Carnets de montagne",
                         "Appunti dalla montagna", "Notas desde la montaña", "Notities uit de bergen"),
}


def home_blocks(lang):
    H = {k: v[lang] for k, v in HOME.items()}
    return [
        {"name": "corvane/hero", "attrs": {"eyebrow": H["hero_eyebrow"], "title": H["hero_title"], "lead": H["hero_lead"],
                                           "image": "hero-cortina.jpg", "imageAlt": H["hero_alt"], "showBookingBar": True, "destination": ""}},
        {"name": "corvane/text-image", "attrs": {"eyebrow": H["intro_eyebrow"], "heading": H["intro_heading"], "body": H["intro_body"],
                                                 "buttonLabel": H["intro_button"], "buttonUrl": "@hotels",
                                                 "image": "interior-room-2.jpg", "imageAlt": H["intro_alt"], "flipped": False}},
        {"name": "corvane/hotel-grid", "attrs": {"eyebrow": H["grid_eyebrow"], "heading": H["grid_heading"], "lead": H["grid_lead"], "columns": 3}},
        {"name": "corvane/offer", "attrs": {"badge": H["offer_badge"], "headline": H["offer_headline"], "terms": H["offer_terms"],
                                            "buttonLabel": H["offer_button"], "buttonUrl": "@page:contact"}},
        {"name": "corvane/text-image", "attrs": {"eyebrow": H["spa_eyebrow"], "heading": H["spa_heading"], "body": H["spa_body"],
                                                 "buttonLabel": "", "buttonUrl": "", "image": "interior-spa.jpg", "imageAlt": H["spa_alt"], "flipped": True}},
        {"name": "corvane/latest-posts", "attrs": {"eyebrow": H["journal_eyebrow"], "heading": H["journal_heading"], "count": 3}},
        {"name": "corvane/cta", "attrs": {"heading": CTA["heading"][lang], "buttonLabel": CTA["button"][lang], "buttonUrl": "@hotels"}},
    ]


JOURNAL = {
    "title": L("Journal", "Journal", "Journal", "Journal", "Diario", "Journaal"),
    "slug": L("journal", "journal-de", "journal-fr", "journal-it", "diario", "journaal"),
    "excerpt": L(
        "Stories from our twelve hotels: food, the mountains and the people who keep them running.",
        "Geschichten aus unseren zwölf Hotels: Essen, die Berge und die Menschen, die alles am Laufen halten.",
        "Des histoires de nos douze hôtels : la table, la montagne et les gens qui les font vivre.",
        "Storie dai nostri dodici hotel: la cucina, la montagna e le persone che li fanno vivere.",
        "Historias de nuestros doce hoteles: la cocina, la montaña y las personas que los hacen funcionar.",
        "Verhalen uit onze twaalf hotels: eten, de bergen en de mensen die alles draaiende houden.",
    ),
}

CONTACT = {
    "title": L("Contact", "Kontakt", "Contact", "Contatti", "Contacto", "Contact"),
    "slug": L("contact", "kontakt", "nous-contacter", "contatti", "contacto", "contact-nl"),
    "excerpt": L("We answer every message within a day.", "Wir beantworten jede Nachricht innerhalb eines Tages.",
                 "Nous répondons à chaque message sous 24 heures.", "Rispondiamo a ogni messaggio entro un giorno.",
                 "Respondemos a cada mensaje en un día.", "We beantwoorden elk bericht binnen een dag."),
    "html": L(
        """<h2>Reservations</h2>
<p>Our reservations team speaks English, German, French, Italian, Spanish and Dutch. Call us every day from 8:00 to 20:00 (CET) on <a href="tel:+41445550142">+41 44 555 01 42</a>, or write to <a href="mailto:reservations@corvane-hotels.example">reservations@corvane-hotels.example</a>.</p>
<h2>Groups and events</h2>
<p>For groups of more than eight rooms, ski clubs and private events, write to <a href="mailto:groups@corvane-hotels.example">groups@corvane-hotels.example</a> with your dates and the hotel you have in mind.</p>
<h2>Press</h2>
<p>Journalists can reach our communications team at <a href="mailto:press@corvane-hotels.example">press@corvane-hotels.example</a>.</p>
<h2>Head office</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88<br>8008 Zürich<br>Switzerland</p>""",
        """<h2>Reservierungen</h2>
<p>Unser Reservierungsteam spricht Deutsch, Englisch, Französisch, Italienisch, Spanisch und Niederländisch. Sie erreichen uns täglich von 8:00 bis 20:00 Uhr (MEZ) unter <a href="tel:+41445550142">+41 44 555 01 42</a> oder per E-Mail an <a href="mailto:reservations@corvane-hotels.example">reservations@corvane-hotels.example</a>.</p>
<h2>Gruppen und Veranstaltungen</h2>
<p>Für Gruppen ab acht Zimmern, Skiclubs und private Feiern schreiben Sie bitte an <a href="mailto:groups@corvane-hotels.example">groups@corvane-hotels.example</a>, mit Ihren Reisedaten und dem gewünschten Hotel.</p>
<h2>Presse</h2>
<p>Journalistinnen und Journalisten erreichen unser Kommunikationsteam unter <a href="mailto:press@corvane-hotels.example">press@corvane-hotels.example</a>.</p>
<h2>Hauptsitz</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88<br>8008 Zürich<br>Schweiz</p>""",
        """<h2>Réservations</h2>
<p>Notre équipe de réservation parle français, anglais, allemand, italien, espagnol et néerlandais. Appelez-nous tous les jours de 8 h à 20 h (HEC) au <a href="tel:+41445550142">+41 44 555 01 42</a>, ou écrivez à <a href="mailto:reservations@corvane-hotels.example">reservations@corvane-hotels.example</a>.</p>
<h2>Groupes et événements</h2>
<p>Pour les groupes de plus de huit chambres, les clubs de ski et les événements privés, écrivez à <a href="mailto:groups@corvane-hotels.example">groups@corvane-hotels.example</a> en précisant vos dates et l'hôtel souhaité.</p>
<h2>Presse</h2>
<p>Les journalistes peuvent joindre notre équipe communication à <a href="mailto:press@corvane-hotels.example">press@corvane-hotels.example</a>.</p>
<h2>Siège</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88<br>8008 Zurich<br>Suisse</p>""",
        """<h2>Prenotazioni</h2>
<p>Il nostro team prenotazioni parla italiano, inglese, tedesco, francese, spagnolo e olandese. Chiamaci tutti i giorni dalle 8:00 alle 20:00 (CET) al <a href="tel:+41445550142">+41 44 555 01 42</a>, oppure scrivi a <a href="mailto:reservations@corvane-hotels.example">reservations@corvane-hotels.example</a>.</p>
<h2>Gruppi ed eventi</h2>
<p>Per gruppi di oltre otto camere, sci club ed eventi privati, scrivi a <a href="mailto:groups@corvane-hotels.example">groups@corvane-hotels.example</a> indicando le date e l'hotel che preferisci.</p>
<h2>Stampa</h2>
<p>I giornalisti possono contattare il nostro ufficio comunicazione a <a href="mailto:press@corvane-hotels.example">press@corvane-hotels.example</a>.</p>
<h2>Sede</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88<br>8008 Zurigo<br>Svizzera</p>""",
        """<h2>Reservas</h2>
<p>Nuestro equipo de reservas habla español, inglés, alemán, francés, italiano y neerlandés. Llámanos todos los días de 8:00 a 20:00 (CET) al <a href="tel:+41445550142">+41 44 555 01 42</a>, o escribe a <a href="mailto:reservations@corvane-hotels.example">reservations@corvane-hotels.example</a>.</p>
<h2>Grupos y eventos</h2>
<p>Para grupos de más de ocho habitaciones, clubes de esquí y eventos privados, escribe a <a href="mailto:groups@corvane-hotels.example">groups@corvane-hotels.example</a> con tus fechas y el hotel que te interesa.</p>
<h2>Prensa</h2>
<p>Los periodistas pueden contactar con nuestro equipo de comunicación en <a href="mailto:press@corvane-hotels.example">press@corvane-hotels.example</a>.</p>
<h2>Sede central</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88<br>8008 Zúrich<br>Suiza</p>""",
        """<h2>Reserveringen</h2>
<p>Ons reserveringsteam spreekt Nederlands, Engels, Duits, Frans, Italiaans en Spaans. Bel ons elke dag van 8.00 tot 20.00 uur (CET) op <a href="tel:+41445550142">+41 44 555 01 42</a>, of mail naar <a href="mailto:reservations@corvane-hotels.example">reservations@corvane-hotels.example</a>.</p>
<h2>Groepen en evenementen</h2>
<p>Voor groepen vanaf acht kamers, skiclubs en privé-evenementen kunt u mailen naar <a href="mailto:groups@corvane-hotels.example">groups@corvane-hotels.example</a>, met uw data en het hotel van uw keuze.</p>
<h2>Pers</h2>
<p>Journalisten kunnen ons communicatieteam bereiken via <a href="mailto:press@corvane-hotels.example">press@corvane-hotels.example</a>.</p>
<h2>Hoofdkantoor</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88<br>8008 Zürich<br>Zwitserland</p>""",
    ),
}

LEGAL = {
    "title": L("Legal notice", "Impressum", "Mentions légales", "Note legali", "Aviso legal", "Colofon"),
    "slug": L("legal-notice", "impressum", "mentions-legales", "note-legali", "aviso-legal", "colofon"),
    "excerpt": L("", "", "", "", "", ""),
    "html": L(
        """<p><strong>Corvane Hotels is a fictional hotel group.</strong> This website was built for a product demonstration. The hotels, people and prices on it are invented, and no booking can be made.</p>
<h2>Publisher</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88, 8008 Zürich, Switzerland<br>Company number: CHE-000.000.000 (fictional)<br>Email: <a href="mailto:hello@corvane-hotels.example">hello@corvane-hotels.example</a></p>
<h2>Photography</h2>
<p>Photographs from Unsplash, used under the Unsplash License.</p>
<h2>Liability</h2>
<p>We check the information on this site carefully, but we cannot guarantee that it is complete or up to date. Links to other websites are provided for convenience; we are not responsible for their content.</p>""",
        """<p><strong>Corvane Hotels ist eine fiktive Hotelgruppe.</strong> Diese Website wurde für eine Produktdemonstration erstellt. Hotels, Personen und Preise sind erfunden, Buchungen sind nicht möglich.</p>
<h2>Herausgeber</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88, 8008 Zürich, Schweiz<br>UID: CHE-000.000.000 (fiktiv)<br>E-Mail: <a href="mailto:hello@corvane-hotels.example">hello@corvane-hotels.example</a></p>
<h2>Fotografie</h2>
<p>Fotos von Unsplash, verwendet unter der Unsplash-Lizenz.</p>
<h2>Haftung</h2>
<p>Wir prüfen die Inhalte dieser Website sorgfältig, übernehmen aber keine Gewähr für Vollständigkeit und Aktualität. Für die Inhalte verlinkter Websites sind deren Betreiber verantwortlich.</p>""",
        """<p><strong>Corvane Hotels est un groupe hôtelier fictif.</strong> Ce site a été créé pour une démonstration de produit. Les hôtels, les personnes et les prix sont inventés, et aucune réservation n'est possible.</p>
<h2>Éditeur</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88, 8008 Zurich, Suisse<br>IDE : CHE-000.000.000 (fictif)<br>E-mail : <a href="mailto:hello@corvane-hotels.example">hello@corvane-hotels.example</a></p>
<h2>Photographies</h2>
<p>Photographies Unsplash, utilisées selon la licence Unsplash.</p>
<h2>Responsabilité</h2>
<p>Nous vérifions soigneusement les informations de ce site, sans pouvoir garantir qu'elles sont complètes ou à jour. Les liens vers d'autres sites sont fournis à titre indicatif ; nous ne sommes pas responsables de leur contenu.</p>""",
        """<p><strong>Corvane Hotels è un gruppo alberghiero immaginario.</strong> Questo sito è stato creato per una dimostrazione di prodotto. Hotel, persone e prezzi sono inventati e non è possibile prenotare.</p>
<h2>Editore</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88, 8008 Zurigo, Svizzera<br>IDI: CHE-000.000.000 (fittizio)<br>E-mail: <a href="mailto:hello@corvane-hotels.example">hello@corvane-hotels.example</a></p>
<h2>Fotografie</h2>
<p>Fotografie di Unsplash, utilizzate secondo la licenza Unsplash.</p>
<h2>Responsabilità</h2>
<p>Verifichiamo con cura le informazioni di questo sito, ma non possiamo garantirne completezza e aggiornamento. I link ad altri siti sono forniti per comodità; non siamo responsabili del loro contenuto.</p>""",
        """<p><strong>Corvane Hotels es un grupo hotelero ficticio.</strong> Este sitio web se creó para una demostración de producto. Los hoteles, las personas y los precios son inventados, y no se puede reservar.</p>
<h2>Editor</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88, 8008 Zúrich, Suiza<br>Número de empresa: CHE-000.000.000 (ficticio)<br>Correo: <a href="mailto:hello@corvane-hotels.example">hello@corvane-hotels.example</a></p>
<h2>Fotografía</h2>
<p>Fotografías de Unsplash, utilizadas bajo la licencia de Unsplash.</p>
<h2>Responsabilidad</h2>
<p>Revisamos con cuidado la información de este sitio, pero no podemos garantizar que sea completa o esté actualizada. Los enlaces a otros sitios se ofrecen por comodidad; no somos responsables de su contenido.</p>""",
        """<p><strong>Corvane Hotels is een fictieve hotelgroep.</strong> Deze website is gemaakt voor een productdemonstratie. De hotels, personen en prijzen zijn verzonnen en er kan niet worden geboekt.</p>
<h2>Uitgever</h2>
<p>Corvane Hotels AG<br>Seefeldstrasse 88, 8008 Zürich, Zwitserland<br>Ondernemingsnummer: CHE-000.000.000 (fictief)<br>E-mail: <a href="mailto:hello@corvane-hotels.example">hello@corvane-hotels.example</a></p>
<h2>Fotografie</h2>
<p>Foto's van Unsplash, gebruikt onder de Unsplash-licentie.</p>
<h2>Aansprakelijkheid</h2>
<p>We controleren de informatie op deze site zorgvuldig, maar kunnen niet garanderen dat die volledig of actueel is. Links naar andere websites zijn een service; voor hun inhoud zijn wij niet verantwoordelijk.</p>""",
    ),
}

PRIVACY = {
    "title": L("Privacy policy", "Datenschutz", "Confidentialité", "Privacy", "Privacidad", "Privacy"),
    "slug": L("privacy-policy", "datenschutz", "confidentialite", "privacy-it", "privacidad", "privacy-nl"),
    "excerpt": L("What we collect, why, and what you can ask us to do with it.",
                 "Welche Daten wir erheben, warum, und welche Rechte Sie haben.",
                 "Ce que nous collectons, pourquoi, et ce que vous pouvez nous demander.",
                 "Quali dati raccogliamo, perché e quali sono i tuoi diritti.",
                 "Qué datos recogemos, por qué y qué puedes pedirnos.",
                 "Welke gegevens we verzamelen, waarom, en wat u ons kunt vragen."),
    "html": L(
        """<h2>What we collect</h2>
<p>When you book or write to us, we keep your name, contact details and the details of your stay. We use them to run your booking and to answer your questions.</p>
<h2>Cookies</h2>
<p>This site uses only the cookies it needs to work, such as remembering your language. We do not use advertising cookies.</p>
<h2>Your rights</h2>
<ul><li>Ask for a copy of the data we hold about you</li><li>Ask us to correct or delete it</li><li>Withdraw your consent to our newsletter at any time</li></ul>
<p>Write to <a href="mailto:privacy@corvane-hotels.example">privacy@corvane-hotels.example</a> and we will reply within 30 days.</p>""",
        """<h2>Welche Daten wir erheben</h2>
<p>Wenn Sie buchen oder uns schreiben, speichern wir Ihren Namen, Ihre Kontaktdaten und die Angaben zu Ihrem Aufenthalt. Wir nutzen sie, um Ihre Buchung abzuwickeln und Ihre Fragen zu beantworten.</p>
<h2>Cookies</h2>
<p>Diese Website verwendet nur technisch notwendige Cookies, zum Beispiel um sich Ihre Sprache zu merken. Werbe-Cookies setzen wir nicht ein.</p>
<h2>Ihre Rechte</h2>
<ul><li>Auskunft über die zu Ihnen gespeicherten Daten</li><li>Berichtigung oder Löschung dieser Daten</li><li>Jederzeitiger Widerruf Ihrer Einwilligung zum Newsletter</li></ul>
<p>Schreiben Sie an <a href="mailto:privacy@corvane-hotels.example">privacy@corvane-hotels.example</a>, wir antworten innerhalb von 30 Tagen.</p>""",
        """<h2>Ce que nous collectons</h2>
<p>Lorsque vous réservez ou nous écrivez, nous conservons votre nom, vos coordonnées et les détails de votre séjour. Nous les utilisons pour gérer votre réservation et répondre à vos questions.</p>
<h2>Cookies</h2>
<p>Ce site n'utilise que les cookies nécessaires à son fonctionnement, par exemple pour retenir votre langue. Nous n'utilisons pas de cookies publicitaires.</p>
<h2>Vos droits</h2>
<ul><li>Obtenir une copie des données que nous détenons sur vous</li><li>Les faire corriger ou supprimer</li><li>Retirer à tout moment votre consentement à notre newsletter</li></ul>
<p>Écrivez à <a href="mailto:privacy@corvane-hotels.example">privacy@corvane-hotels.example</a> : nous répondons sous 30 jours.</p>""",
        """<h2>Quali dati raccogliamo</h2>
<p>Quando prenoti o ci scrivi, conserviamo il tuo nome, i tuoi recapiti e i dettagli del soggiorno. Li usiamo per gestire la prenotazione e rispondere alle tue domande.</p>
<h2>Cookie</h2>
<p>Questo sito usa solo i cookie necessari al suo funzionamento, ad esempio per ricordare la lingua. Non usiamo cookie pubblicitari.</p>
<h2>I tuoi diritti</h2>
<ul><li>Chiedere una copia dei dati che conserviamo su di te</li><li>Chiederne la correzione o la cancellazione</li><li>Revocare in qualsiasi momento il consenso alla newsletter</li></ul>
<p>Scrivi a <a href="mailto:privacy@corvane-hotels.example">privacy@corvane-hotels.example</a>: rispondiamo entro 30 giorni.</p>""",
        """<h2>Qué datos recogemos</h2>
<p>Cuando reservas o nos escribes, guardamos tu nombre, tus datos de contacto y los detalles de tu estancia. Los usamos para gestionar tu reserva y responder a tus preguntas.</p>
<h2>Cookies</h2>
<p>Este sitio solo usa las cookies necesarias para funcionar, por ejemplo para recordar tu idioma. No usamos cookies publicitarias.</p>
<h2>Tus derechos</h2>
<ul><li>Pedir una copia de los datos que tenemos sobre ti</li><li>Pedir que los corrijamos o eliminemos</li><li>Retirar en cualquier momento tu consentimiento al boletín</li></ul>
<p>Escribe a <a href="mailto:privacy@corvane-hotels.example">privacy@corvane-hotels.example</a> y te responderemos en un plazo de 30 días.</p>""",
        """<h2>Welke gegevens we verzamelen</h2>
<p>Als u boekt of ons schrijft, bewaren we uw naam, contactgegevens en de details van uw verblijf. We gebruiken ze om uw boeking af te handelen en uw vragen te beantwoorden.</p>
<h2>Cookies</h2>
<p>Deze site gebruikt alleen cookies die nodig zijn om te werken, bijvoorbeeld om uw taal te onthouden. We gebruiken geen advertentiecookies.</p>
<h2>Uw rechten</h2>
<ul><li>Een kopie opvragen van de gegevens die we over u hebben</li><li>Ze laten corrigeren of verwijderen</li><li>Uw toestemming voor onze nieuwsbrief op elk moment intrekken</li></ul>
<p>Mail naar <a href="mailto:privacy@corvane-hotels.example">privacy@corvane-hotels.example</a>; we antwoorden binnen 30 dagen.</p>""",
    ),
}


def pages():
    out = []
    out.append({"key": "home", "role": "front", "order": 0, "translations": {
        lang: {"title": HOME["title"][lang], "slug": HOME["slug"][lang], "excerpt": HOME["excerpt"][lang],
               "blocks": home_blocks(lang)} for lang in LANGS}})
    out.append({"key": "journal", "role": "posts", "order": 1, "translations": {
        lang: {"title": JOURNAL["title"][lang], "slug": JOURNAL["slug"][lang], "excerpt": JOURNAL["excerpt"][lang], "html": ""}
        for lang in LANGS}})
    for i, (key, P) in enumerate((("contact", CONTACT), ("legal", LEGAL), ("privacy", PRIVACY))):
        out.append({"key": key, "role": None, "order": 2 + i, "translations": {
            lang: {"title": P["title"][lang], "slug": P["slug"][lang], "excerpt": P["excerpt"][lang], "html": P["html"][lang]}
            for lang in LANGS}})
    return out
