"""Corvane hotels: facts and per-language copy (from the Corvane design system)."""
import math

LANGS = ["en", "de", "fr", "it", "es", "nl"]

COUNTRIES = {
    "CH": {"en": "Switzerland", "de": "Schweiz", "fr": "Suisse", "it": "Svizzera", "es": "Suiza", "nl": "Zwitserland"},
    "FR": {"en": "France", "de": "Frankreich", "fr": "France", "it": "Francia", "es": "Francia", "nl": "Frankrijk"},
    "IT": {"en": "Italy", "de": "Italien", "fr": "Italie", "it": "Italia", "es": "Italia", "nl": "Italië"},
    "AT": {"en": "Austria", "de": "Österreich", "fr": "Autriche", "it": "Austria", "es": "Austria", "nl": "Oostenrijk"},
    "DE": {"en": "Germany", "de": "Deutschland", "fr": "Allemagne", "it": "Germania", "es": "Alemania", "nl": "Duitsland"},
}

# key, title, town, country, altitude, lift (m), rooms, page order, dining variant
HOTELS = [
    ("zermatt", "Corvane Zermatt", "Zermatt", "CH", 1620, 120, 64, "A", "breakfast"),
    ("verbier", "Corvane Verbier", "Verbier", "CH", 1530, 200, 48, "B", "lounge"),
    ("st-moritz", "Corvane St. Moritz", "St. Moritz", "CH", 1830, 350, 72, "C", "breakfast"),
    ("chamonix", "Corvane Chamonix", "Chamonix", "FR", 1040, 400, 56, "A", "breakfast"),
    ("val-disere", "Corvane Val d'Isère", "Val d'Isère", "FR", 1850, 50, 60, "B", "lounge"),
    ("courchevel", "Corvane Courchevel", "Courchevel", "FR", 1850, 80, 44, "C", "breakfast"),
    ("cortina", "Corvane Cortina", "Cortina d'Ampezzo", "IT", 1230, 300, 52, "A", "breakfast"),
    ("courmayeur", "Corvane Courmayeur", "Courmayeur", "IT", 1230, 250, 40, "B", "lounge"),
    ("st-anton", "Corvane St. Anton", "St. Anton am Arlberg", "AT", 1310, 150, 58, "C", "breakfast"),
    ("kitzbuehel", "Corvane Kitzbühel", "Kitzbühel", "AT", 770, 400, 66, "A", "breakfast"),
    ("ischgl", "Corvane Ischgl", "Ischgl", "AT", 1380, 100, 50, "B", "lounge"),
    ("garmisch", "Corvane Garmisch", "Garmisch-Partenkirchen", "DE", 710, 500, 46, "C", "breakfast"),
]

HERO_LEADS = {
    "zermatt": {
        "en": "Ski-in, ski-out, with the slopes right outside the boot room door.",
        "de": "Ski-in, Ski-out: Die Piste beginnt direkt vor dem Skiraum.",
        "fr": "Ski aux pieds : les pistes commencent devant la porte du local à skis.",
        "it": "Sci ai piedi: le piste iniziano davanti alla porta del deposito sci.",
        "es": "Esquí a pie de pista: las pistas empiezan en la puerta del guardaesquís.",
        "nl": "Ski-in, ski-out: de piste begint direct bij de deur van de skiruimte.",
    },
    "verbier": {
        "en": "A quiet base above the village, a short walk from the gondola.",
        "de": "Ein ruhiger Ort über dem Dorf, nur ein kurzer Spaziergang zur Gondel.",
        "fr": "Une adresse calme au-dessus du village, à quelques pas de la télécabine.",
        "it": "Un rifugio tranquillo sopra il paese, a pochi passi dalla cabinovia.",
        "es": "Un refugio tranquilo sobre el pueblo, a un paso de la telecabina.",
        "nl": "Een rustige plek boven het dorp, op korte loopafstand van de gondel.",
    },
    "st-moritz": {
        "en": "Lake views, long sunny pistes and a fire waiting in the lounge.",
        "de": "Seeblick, lange sonnige Pisten und ein Kaminfeuer in der Lounge.",
        "fr": "Vue sur le lac, longues pistes ensoleillées et un feu qui vous attend au salon.",
        "it": "Vista lago, lunghe piste al sole e un camino acceso nel salotto.",
        "es": "Vistas al lago, largas pistas al sol y una chimenea encendida en el salón.",
        "nl": "Uitzicht op het meer, lange zonnige pistes en een haardvuur in de lounge.",
    },
    "chamonix": {
        "en": "Under Mont Blanc, in the heart of town, with the valley's best guides at the door.",
        "de": "Unter dem Mont Blanc, mitten im Ort, mit den besten Bergführern des Tals vor der Tür.",
        "fr": "Au pied du Mont-Blanc, au cœur de la ville, avec les meilleurs guides de la vallée à la porte.",
        "it": "Sotto il Monte Bianco, nel cuore del paese, con le migliori guide della valle alla porta.",
        "es": "Bajo el Mont Blanc, en el centro del pueblo, con los mejores guías del valle en la puerta.",
        "nl": "Onder de Mont Blanc, midden in het dorp, met de beste gidsen van het dal voor de deur.",
    },
    "val-disere": {
        "en": "Fifty metres from the first lift, at the top of a snow-sure valley.",
        "de": "Fünfzig Meter vom ersten Lift, oben in einem schneesicheren Tal.",
        "fr": "À cinquante mètres de la première remontée, en haut d'une vallée où la neige ne manque jamais.",
        "it": "A cinquanta metri dal primo impianto, in cima a una valle dalla neve sicura.",
        "es": "A cincuenta metros del primer remonte, en lo alto de un valle con nieve asegurada.",
        "nl": "Vijftig meter van de eerste lift, boven in een sneeuwzeker dal.",
    },
    "courchevel": {
        "en": "Ski home to the terrace, in the largest ski area in the world.",
        "de": "Mit Ski bis auf die Terrasse, im größten Skigebiet der Welt.",
        "fr": "Retour skis aux pieds jusqu'à la terrasse, au cœur du plus grand domaine skiable du monde.",
        "it": "Rientro con gli sci fino alla terrazza, nel comprensorio più grande del mondo.",
        "es": "Vuelve esquiando hasta la terraza, en el mayor dominio esquiable del mundo.",
        "nl": "Skiën tot aan het terras, in het grootste skigebied ter wereld.",
    },
    "cortina": {
        "en": "Pink Dolomite peaks at sunset, and a long lunch on the way down.",
        "de": "Rosa Dolomitengipfel bei Sonnenuntergang und ein langes Mittagessen auf dem Weg ins Tal.",
        "fr": "Les Dolomites roses au coucher du soleil, et un long déjeuner en redescendant.",
        "it": "Le Dolomiti rosa al tramonto e un lungo pranzo durante la discesa.",
        "es": "Las Dolomitas rosadas al atardecer y una larga comida bajando la montaña.",
        "nl": "Roze Dolomietentoppen bij zonsondergang en een lange lunch op weg naar beneden.",
    },
    "courmayeur": {
        "en": "The Italian side of Mont Blanc, with espresso at every lift.",
        "de": "Die italienische Seite des Mont Blanc, mit Espresso an jedem Lift.",
        "fr": "Le versant italien du Mont-Blanc, avec un espresso à chaque remontée.",
        "it": "Il versante italiano del Monte Bianco, con un espresso a ogni impianto.",
        "es": "La cara italiana del Mont Blanc, con un espresso en cada remonte.",
        "nl": "De Italiaanse kant van de Mont Blanc, met espresso bij elke lift.",
    },
    "st-anton": {
        "en": "Steep runs by day and a quiet room above the village by night.",
        "de": "Steile Abfahrten am Tag, ein ruhiges Zimmer über dem Dorf in der Nacht.",
        "fr": "Des pistes raides le jour, une chambre calme au-dessus du village la nuit.",
        "it": "Piste ripide di giorno, una camera tranquilla sopra il paese di notte.",
        "es": "Pistas empinadas de día y una habitación tranquila sobre el pueblo de noche.",
        "nl": "Steile afdalingen overdag, een rustige kamer boven het dorp 's nachts.",
    },
    "kitzbuehel": {
        "en": "A medieval town, the Streif above it and a warm table after skiing.",
        "de": "Eine mittelalterliche Stadt, darüber die Streif und ein warmer Tisch nach dem Skifahren.",
        "fr": "Une ville médiévale, la Streif au-dessus et une table chaleureuse après le ski.",
        "it": "Una cittadina medievale, la Streif sopra di lei e una tavola calda dopo lo sci.",
        "es": "Una villa medieval, la Streif encima y una mesa cálida después de esquiar.",
        "nl": "Een middeleeuws stadje, de Streif erboven en een warme tafel na het skiën.",
    },
    "ischgl": {
        "en": "A hundred metres to the Silvretta lifts, and a spa for the evening.",
        "de": "Hundert Meter zu den Silvretta-Bahnen und ein Spa für den Abend.",
        "fr": "À cent mètres des remontées de la Silvretta, et un spa pour la soirée.",
        "it": "A cento metri dagli impianti della Silvretta, con una spa per la sera.",
        "es": "A cien metros de los remontes de la Silvretta, y un spa para la tarde.",
        "nl": "Honderd meter naar de Silvretta-liften, en een spa voor de avond.",
    },
    "garmisch": {
        "en": "Germany's highest peak in view, and a lake walk before breakfast.",
        "de": "Deutschlands höchster Gipfel im Blick und ein Spaziergang am See vor dem Frühstück.",
        "fr": "Le plus haut sommet d'Allemagne en vue, et une promenade au bord du lac avant le petit-déjeuner.",
        "it": "La vetta più alta della Germania all'orizzonte e una passeggiata sul lago prima di colazione.",
        "es": "La cima más alta de Alemania a la vista y un paseo junto al lago antes del desayuno.",
        "nl": "De hoogste top van Duitsland in zicht, en een wandeling langs het meer voor het ontbijt.",
    },
}

FACT_LABELS = {
    "en": ["Altitude", "To the lift", "Rooms", "Season"],
    "de": ["Höhe", "Zum Lift", "Zimmer", "Saison"],
    "fr": ["Altitude", "Jusqu'aux remontées", "Chambres", "Saison"],
    "it": ["Altitudine", "Agli impianti", "Camere", "Stagione"],
    "es": ["Altitud", "Hasta el remonte", "Habitaciones", "Temporada"],
    "nl": ["Hoogte", "Tot de lift", "Kamers", "Seizoen"],
}

SEASON = {
    "en": "5 Dec – 12 Apr", "de": "5. Dez. – 12. Apr.", "fr": "5 déc. – 12 avr.",
    "it": "5 dic. – 12 apr.", "es": "5 dic. – 12 abr.", "nl": "5 dec. – 12 apr.",
}


def fmt_m(n, lang):
    """Metres in each language's number format (1,620 m / 1.620 m / 1 620 m / 1620 m)."""
    if n < 1000:
        return f"{n} m"
    s = f"{n:,}"
    if lang == "en":
        return f"{s} m"
    if lang == "fr":
        return s.replace(",", " ") + " m"
    if lang == "es":
        return f"{n} m"  # Spanish leaves four-digit numbers unseparated
    return s.replace(",", ".") + " m"


ROOMS = {
    "eyebrow": {"en": "Rooms", "de": "Zimmer", "fr": "Chambres", "it": "Camere", "es": "Habitaciones", "nl": "Kamers"},
    "heading": {
        "en": "Wood, wool and a window onto the snow",
        "de": "Holz, Wolle und ein Fenster zum Schnee",
        "fr": "Du bois, de la laine et une fenêtre sur la neige",
        "it": "Legno, lana e una finestra sulla neve",
        "es": "Madera, lana y una ventana a la nieve",
        "nl": "Hout, wol en een raam op de sneeuw",
    },
    "body": {
        "en": "Each of our {n} rooms faces the mountain, with larch floors and wool blankets. {lift}",
        "de": "Alle {n} Zimmer blicken auf den Berg, mit Lärchenholzböden und Wolldecken. {lift}",
        "fr": "Nos {n} chambres font toutes face à la montagne, avec parquet en mélèze et couvertures en laine. {lift}",
        "it": "Tutte le nostre {n} camere guardano la montagna, con pavimenti in larice e coperte di lana. {lift}",
        "es": "Nuestras {n} habitaciones miran a la montaña, con suelos de alerce y mantas de lana. {lift}",
        "nl": "Al onze {n} kamers kijken uit op de berg, met lariksvloeren en wollen dekens. {lift}",
    },
    "lift_near": {
        "en": "The slopes start at the boot room door.",
        "de": "Die Piste beginnt direkt am Skiraum.",
        "fr": "Les pistes commencent à la porte du local à skis.",
        "it": "Le piste iniziano alla porta del deposito sci.",
        "es": "Las pistas empiezan en la puerta del guardaesquís.",
        "nl": "De piste begint bij de deur van de skiruimte.",
    },
    "lift_walk": {
        "en": "The nearest lift is a {m}-minute walk from the door.",
        "de": "Der nächste Lift ist {m} Gehminuten entfernt.",
        "fr": "La remontée la plus proche est à {m} minutes à pied.",
        "it": "L'impianto più vicino è a {m} minuti a piedi.",
        "es": "El remonte más cercano está a {m} minutos a pie.",
        "nl": "De dichtstbijzijnde lift ligt op {m} minuten lopen.",
    },
    "button": {"en": "See the rooms", "de": "Zimmer ansehen", "fr": "Voir les chambres", "it": "Vedi le camere", "es": "Ver las habitaciones", "nl": "Bekijk de kamers"},
    "alt": {
        "en": "Bedroom with a large window and warm lamps",
        "de": "Zimmer mit großem Fenster und warmen Lampen",
        "fr": "Chambre avec une grande fenêtre et des lampes chaleureuses",
        "it": "Camera con una grande finestra e luci calde",
        "es": "Habitación con un gran ventanal y lámparas cálidas",
        "nl": "Slaapkamer met een groot raam en warme lampen",
    },
}

DINING = {
    "eyebrow": {"en": "Dining", "de": "Restaurant", "fr": "Restaurant", "it": "Ristorante", "es": "Restaurante", "nl": "Restaurant"},
    "button": {"en": "See the restaurant", "de": "Restaurant ansehen", "fr": "Voir le restaurant", "it": "Scopri il ristorante", "es": "Ver el restaurante", "nl": "Bekijk het restaurant"},
    "breakfast": {
        "image": "interior-breakfast.jpg",
        "heading": {
            "en": "Breakfast before the first lift",
            "de": "Frühstück vor dem ersten Lift",
            "fr": "Le petit-déjeuner avant la première remontée",
            "it": "Colazione prima del primo impianto",
            "es": "Desayuno antes del primer remonte",
            "nl": "Ontbijt voor de eerste lift",
        },
        "body": {
            "en": "Breakfast starts at seven, so you can be on the first lift. In the evening, the kitchen cooks with produce from the valley.",
            "de": "Das Frühstück beginnt um sieben, damit Sie den ersten Lift erreichen. Abends kocht die Küche mit Produkten aus dem Tal.",
            "fr": "Le petit-déjeuner est servi dès 7 h, pour être sur la première remontée. Le soir, la cuisine travaille les produits de la vallée.",
            "it": "La colazione inizia alle sette, così puoi prendere il primo impianto. La sera, la cucina lavora con i prodotti della valle.",
            "es": "El desayuno empieza a las siete, para que llegues al primer remonte. Por la noche, la cocina trabaja con productos del valle.",
            "nl": "Het ontbijt begint om zeven uur, zodat u de eerste lift haalt. 's Avonds kookt de keuken met producten uit het dal.",
        },
        "alt": {
            "en": "Breakfast table in soft daylight",
            "de": "Frühstückstisch im weichen Tageslicht",
            "fr": "Table du petit-déjeuner dans une lumière douce",
            "it": "Tavola della colazione nella luce del mattino",
            "es": "Mesa de desayuno con luz suave",
            "nl": "Ontbijttafel in zacht daglicht",
        },
    },
    "lounge": {
        "image": "interior-lounge.jpg",
        "heading": {
            "en": "A fire, a long table, a quiet evening",
            "de": "Ein Feuer, ein langer Tisch, ein ruhiger Abend",
            "fr": "Un feu, une longue table, une soirée calme",
            "it": "Un camino, una lunga tavola, una sera tranquilla",
            "es": "Una chimenea, una mesa larga, una noche tranquila",
            "nl": "Een haardvuur, een lange tafel, een rustige avond",
        },
        "body": {
            "en": "The lounge fire is lit from four. Dinner is served at one long table, with produce from the valley.",
            "de": "Ab vier Uhr brennt das Kaminfeuer in der Lounge. Das Abendessen wird an einem langen Tisch serviert, mit Produkten aus dem Tal.",
            "fr": "Le feu du salon est allumé dès 16 h. Le dîner est servi à une grande table commune, avec les produits de la vallée.",
            "it": "Il camino del salotto è acceso dalle quattro. La cena è servita a un'unica lunga tavola, con i prodotti della valle.",
            "es": "La chimenea del salón se enciende a las cuatro. La cena se sirve en una única mesa larga, con productos del valle.",
            "nl": "Vanaf vier uur brandt het vuur in de lounge. Het diner wordt geserveerd aan één lange tafel, met producten uit het dal.",
        },
        "alt": {
            "en": "Fireplace and lamp in a wood-panelled room",
            "de": "Kamin und Lampe in einem holzgetäfelten Raum",
            "fr": "Cheminée et lampe dans une pièce lambrissée",
            "it": "Camino e lampada in una stanza rivestita in legno",
            "es": "Chimenea y lámpara en una sala revestida de madera",
            "nl": "Haard en lamp in een met hout beklede kamer",
        },
    },
}

CTA = {
    "heading": {
        "en": "Ready for the first lift?",
        "de": "Bereit für den ersten Lift?",
        "fr": "On se retrouve sur la première remontée ?",
        "it": "Ci vediamo sul primo impianto?",
        "es": "¿Nos vemos en el primer remonte?",
        "nl": "Klaar voor de eerste lift?",
    },
    "button": {
        "en": "Book your stay", "de": "Aufenthalt buchen", "fr": "Réserver votre séjour",
        "it": "Prenota il tuo soggiorno", "es": "Reserva tu estancia", "nl": "Boek uw verblijf",
    },
}

HERO_ALT = {
    "en": "{town} in winter at dusk", "de": "{town} im Winter in der Abenddämmerung",
    "fr": "{town} en hiver à la tombée de la nuit", "it": "{town} d'inverno al crepuscolo",
    "es": "{town} en invierno al anochecer", "nl": "{town} in de winter bij schemering",
}


def hotel_blocks(h, lang):
    key, title, town, cc, alt, lift, rooms, order, dining = h
    country = COUNTRIES[cc][lang]
    labels = FACT_LABELS[lang]
    lift_sentence = (
        ROOMS["lift_near"][lang] if lift <= 150
        else ROOMS["lift_walk"][lang].format(m=math.ceil(lift / 80))
    )
    hero = {"name": "corvane/hero", "attrs": {
        "eyebrow": f"{town} · {country}", "title": title, "lead": HERO_LEADS[key][lang],
        "image": f"hero-{key}.jpg", "imageAlt": HERO_ALT[lang].format(town=town),
        "showBookingBar": True, "destination": title,
    }}
    facts = {"name": "corvane/hotel-facts", "attrs": {"items": [
        {"label": labels[0], "value": fmt_m(alt, lang)},
        {"label": labels[1], "value": f"{lift} m"},
        {"label": labels[2], "value": str(rooms)},
        {"label": labels[3], "value": SEASON[lang]},
    ]}}

    def rooms_block(flipped):
        return {"name": "corvane/text-image", "attrs": {
            "eyebrow": ROOMS["eyebrow"][lang], "heading": ROOMS["heading"][lang],
            "body": ROOMS["body"][lang].format(n=rooms, lift=lift_sentence),
            "buttonLabel": ROOMS["button"][lang], "buttonUrl": "@page:contact",
            "image": "interior-room-2.jpg", "imageAlt": ROOMS["alt"][lang], "flipped": flipped,
        }}

    def dining_block(flipped):
        d = DINING[dining]
        return {"name": "corvane/text-image", "attrs": {
            "eyebrow": DINING["eyebrow"][lang], "heading": d["heading"][lang], "body": d["body"][lang],
            "buttonLabel": DINING["button"][lang], "buttonUrl": "@page:contact",
            "image": d["image"], "imageAlt": d["alt"][lang], "flipped": flipped,
        }}

    cta = {"name": "corvane/cta", "attrs": {
        "heading": CTA["heading"][lang], "buttonLabel": CTA["button"][lang], "buttonUrl": "@page:contact",
    }}
    if order == "A":
        return [hero, facts, rooms_block(False), dining_block(True), cta]
    if order == "B":
        return [hero, rooms_block(True), facts, dining_block(False), cta]
    return [hero, dining_block(False), rooms_block(True), facts, cta]


def hotels():
    out = []
    for i, h in enumerate(HOTELS):
        key, title, town, cc, alt, lift, rooms, order, dining = h
        tr = {}
        for lang in LANGS:
            lead = HERO_LEADS[key][lang]
            tr[lang] = {
                "title": title,
                "slug": key if lang == "en" else f"{key}-{lang}",
                "excerpt": lead,
                "meta": {
                    "country": COUNTRIES[cc][lang],
                    "season": SEASON[lang],
                    "meta_description": f"{title}, {town}. {lead}",
                },
                "blocks": hotel_blocks(h, lang),
            }
        out.append({
            "key": key, "order": i + 1, "image": f"hero-{key}.jpg",
            "meta": {"town": town, "altitude": alt, "lift_distance": lift, "rooms": rooms,
                     "booking_code": "CV-" + key.upper()},
            "translations": tr,
        })
    return out
