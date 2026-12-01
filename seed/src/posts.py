"""Journal stories (core blocks), categories and authors."""
from pages import L

AUTHORS = [
    {"key": "tomas", "login": "tomas.ferreira", "name": "Tomás Ferreira", "first": "Tomás", "last": "Ferreira",
     "email": "tomas.ferreira@corvane-hotels.example", "role": "author",
     "bio": "Web marketing lead at Corvane Hotels. Skis the shady side in the morning."},
    {"key": "hanna", "login": "hanna.vogel", "name": "Hanna Vogel", "first": "Hanna", "last": "Vogel",
     "email": "hanna.vogel@corvane-hotels.example", "role": "author",
     "bio": "Market manager for Germany, Austria and Switzerland."},
    {"key": "claire", "login": "claire.dubois", "name": "Claire Dubois", "first": "Claire", "last": "Dubois",
     "email": "claire.dubois@corvane-hotels.example", "role": "editor",
     "bio": "Head of digital at Corvane Hotels."},
]

CATEGORIES = [
    {"key": "guides",
     "name": L("Guides", "Ratgeber", "Guides", "Guide", "Guías", "Gidsen"),
     "slug": L("guides", "ratgeber", "guides-fr", "guide", "guias", "gidsen")},
    {"key": "food",
     "name": L("Food & drink", "Essen & Trinken", "Gastronomie", "Cucina", "Gastronomía", "Eten & drinken"),
     "slug": L("food-drink", "essen-trinken", "gastronomie", "cucina", "gastronomia", "eten-drinken")},
    {"key": "stories",
     "name": L("Stories", "Geschichten", "Histoires", "Storie", "Historias", "Verhalen"),
     "slug": L("stories", "geschichten", "histoires", "storie", "historias", "verhalen")},
]


def p(t):
    return f"<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->"


def h2(t):
    return f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->'


def quote(t, cite):
    return (f'<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n<p>{t}</p>\n'
            f'<!-- /wp:paragraph --><cite>{cite}</cite></blockquote>\n<!-- /wp:quote -->')


def ul(items):
    lis = "".join(f"<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->" for i in items)
    return f'<!-- wp:list -->\n<ul class="wp-block-list">{lis}</ul>\n<!-- /wp:list -->'


def doc(*parts):
    return "\n\n".join(parts)


POSTS = []

# 1 — Zermatt morning ---------------------------------------------------------
POSTS.append({
    "key": "first-morning-zermatt", "author": "tomas", "category": "guides", "image": "hero-zermatt.jpg",
    "date": "2026-11-12 09:00:00", "hotel": "zermatt",
    "translations": {
        "en": {"title": "Your first morning in Zermatt", "slug": "first-morning-in-zermatt",
               "excerpt": "Where to have breakfast, which lift to take first and how to see the Matterhorn before the crowds.",
               "html": doc(
                   p("The first gondola on the Matterhorn Express leaves at half past eight. If you are in the breakfast room at seven, you have time for coffee, a second coffee and a slow walk through the village with your skis on your shoulder."),
                   h2("Take the first gondola up"),
                   p("Ride straight to Trockener Steg and ski the long blue run back towards Furi while the pistes are still empty. By ten, the light has moved round and the Matterhorn is lit from the east."),
                   quote("Ski the shady side in the morning and the sunny side after lunch. It sounds simple, and it works.", "Lukas, ski host at Corvane Zermatt"),
                   h2("Lunch on the mountain"),
                   p("Book a table for half past twelve. The huts fill up quickly on clear days, and our reception is happy to call ahead for you."))},
        "de": {"title": "Ihr erster Morgen in Zermatt", "slug": "erster-morgen-in-zermatt",
               "excerpt": "Wo Sie frühstücken, welchen Lift Sie zuerst nehmen und wie Sie das Matterhorn vor dem Andrang sehen.",
               "html": doc(
                   p("Die erste Gondel des Matterhorn Express fährt um halb neun. Wenn Sie um sieben beim Frühstück sind, bleibt Zeit für einen Kaffee, einen zweiten Kaffee und einen ruhigen Spaziergang durchs Dorf, die Ski auf der Schulter."),
                   h2("Mit der ersten Gondel hinauf"),
                   p("Fahren Sie direkt zum Trockenen Steg und nehmen Sie die lange blaue Piste Richtung Furi, solange sie noch leer ist. Gegen zehn hat das Licht gedreht, und das Matterhorn leuchtet von Osten."),
                   quote("Morgens auf der Schattenseite fahren, nach dem Mittagessen auf der Sonnenseite. Klingt einfach und funktioniert.", "Lukas, Ski-Host im Corvane Zermatt"),
                   h2("Mittagessen am Berg"),
                   p("Reservieren Sie einen Tisch für halb eins. An klaren Tagen sind die Hütten schnell voll, und unsere Rezeption ruft gern für Sie an."))},
        "fr": {"title": "Votre premier matin à Zermatt", "slug": "premier-matin-a-zermatt",
               "excerpt": "Où prendre le petit-déjeuner, quelle remontée prendre en premier et comment voir le Cervin avant la foule.",
               "html": doc(
                   p("La première cabine du Matterhorn Express part à 8 h 30. Si vous êtes au petit-déjeuner à 7 h, vous avez le temps d'un café, d'un deuxième café et d'une promenade tranquille dans le village, skis sur l'épaule."),
                   h2("Montez avec la première télécabine"),
                   p("Allez directement à Trockener Steg et descendez la longue piste bleue vers Furi tant qu'elle est encore vide. Vers 10 h, la lumière a tourné et le Cervin s'éclaire par l'est."),
                   quote("Le matin côté ombre, l'après-midi côté soleil. Ça paraît simple, et ça marche.", "Lukas, hôte ski au Corvane Zermatt"),
                   h2("Déjeuner en montagne"),
                   p("Réservez une table pour 12 h 30. Les refuges se remplissent vite par beau temps, et la réception se fera un plaisir d'appeler pour vous."))},
        "it": {"title": "La tua prima mattina a Zermatt", "slug": "prima-mattina-a-zermatt",
               "excerpt": "Dove fare colazione, quale impianto prendere per primo e come vedere il Cervino prima della folla.",
               "html": doc(
                   p("La prima cabina del Matterhorn Express parte alle otto e mezza. Se sei a colazione alle sette, hai il tempo per un caffè, un secondo caffè e una passeggiata tranquilla in paese con gli sci in spalla."),
                   h2("Sali con la prima cabinovia"),
                   p("Vai dritto a Trockener Steg e scendi la lunga pista blu verso Furi finché è ancora vuota. Verso le dieci la luce è girata e il Cervino è illuminato da est."),
                   quote("La mattina sul versante in ombra, dopo pranzo su quello al sole. Sembra semplice, e funziona.", "Lukas, ski host al Corvane Zermatt"),
                   h2("Pranzo in quota"),
                   p("Prenota un tavolo per le dodici e mezza. Nei giorni sereni i rifugi si riempiono in fretta, e la nostra reception chiama volentieri per te."))},
        "es": {"title": "Tu primera mañana en Zermatt", "slug": "primera-manana-en-zermatt",
               "excerpt": "Dónde desayunar, qué remonte tomar primero y cómo ver el Cervino antes que la multitud.",
               "html": doc(
                   p("La primera cabina del Matterhorn Express sale a las ocho y media. Si estás desayunando a las siete, tienes tiempo para un café, un segundo café y un paseo tranquilo por el pueblo con los esquís al hombro."),
                   h2("Sube en la primera telecabina"),
                   p("Ve directo a Trockener Steg y baja la larga pista azul hacia Furi mientras sigue vacía. Hacia las diez, la luz ha girado y el Cervino se ilumina desde el este."),
                   quote("Por la mañana, la cara de sombra; después de comer, la de sol. Parece sencillo, y funciona.", "Lukas, anfitrión de esquí en Corvane Zermatt"),
                   h2("Comer en la montaña"),
                   p("Reserva mesa para las doce y media. Los refugios se llenan rápido los días despejados, y en recepción llamarán por ti con gusto."))},
        "nl": {"title": "Uw eerste ochtend in Zermatt", "slug": "eerste-ochtend-in-zermatt",
               "excerpt": "Waar u ontbijt, welke lift u als eerste neemt en hoe u de Matterhorn ziet voordat het druk wordt.",
               "html": doc(
                   p("De eerste gondel van de Matterhorn Express vertrekt om half negen. Zit u om zeven uur aan het ontbijt, dan heeft u tijd voor koffie, nog een koffie en een rustige wandeling door het dorp, met de ski's op de schouder."),
                   h2("Neem de eerste gondel naar boven"),
                   p("Ga direct naar Trockener Steg en skie de lange blauwe piste richting Furi terwijl die nog leeg is. Rond tien uur is het licht gedraaid en wordt de Matterhorn vanuit het oosten verlicht."),
                   quote("'s Ochtends de schaduwkant, na de lunch de zonkant. Het klinkt simpel, en het werkt.", "Lukas, skihost bij Corvane Zermatt"),
                   h2("Lunch op de berg"),
                   p("Reserveer een tafel voor half een. Op heldere dagen zitten de hutten snel vol, en onze receptie belt graag voor u."))},
    },
})

# 2 — Producers ----------------------------------------------------------------
POSTS.append({
    "key": "valley-producers", "author": "claire", "category": "food", "image": "interior-breakfast.jpg",
    "date": "2026-10-28 09:00:00", "hotel": None,
    "translations": {
        "en": {"title": "What our kitchens buy in the valley", "slug": "what-our-kitchens-buy-in-the-valley",
               "excerpt": "Cheese, rye bread, dried meat and apples: the small producers behind breakfast at our hotels.",
               "html": doc(
                   p("Every Corvane kitchen keeps a list of producers within an hour's drive. Some of them have supplied the same hotel for twenty years."),
                   h2("Breakfast, from the ground up"),
                   p("The bread is baked in the village before six. The butter and the mountain cheese come from dairies that bring their herds down from the summer pastures in October."),
                   ul(["Rye bread from the village bakery", "Alpine cheese aged for at least ten months", "Apples and pears from orchards lower in the valley"]),
                   p("In the evening, the menu changes with what arrives that week. Ask where the fish came from: the answer is usually a lake you can see from the terrace."))},
        "de": {"title": "Was unsere Küchen im Tal einkaufen", "slug": "was-unsere-kuechen-im-tal-einkaufen",
               "excerpt": "Käse, Roggenbrot, Trockenfleisch und Äpfel: die kleinen Produzenten hinter dem Frühstück in unseren Hotels.",
               "html": doc(
                   p("Jede Corvane-Küche führt eine Liste von Produzenten, die höchstens eine Autostunde entfernt sind. Manche beliefern dasselbe Hotel seit zwanzig Jahren."),
                   h2("Frühstück von Grund auf"),
                   p("Das Brot wird vor sechs Uhr im Dorf gebacken. Butter und Bergkäse kommen aus Sennereien, die ihre Herden im Oktober von den Sommerweiden ins Tal holen."),
                   ul(["Roggenbrot aus der Dorfbäckerei", "Alpkäse, mindestens zehn Monate gereift", "Äpfel und Birnen aus den Obstgärten weiter unten im Tal"]),
                   p("Abends ändert sich die Karte mit dem, was in der Woche geliefert wird. Fragen Sie, woher der Fisch kommt: Meist aus einem See, den Sie von der Terrasse aus sehen."))},
        "fr": {"title": "Ce que nos cuisines achètent dans la vallée", "slug": "ce-que-nos-cuisines-achetent-dans-la-vallee",
               "excerpt": "Fromage, pain de seigle, viande séchée et pommes : les petits producteurs derrière le petit-déjeuner de nos hôtels.",
               "html": doc(
                   p("Chaque cuisine Corvane tient une liste de producteurs à moins d'une heure de route. Certains fournissent le même hôtel depuis vingt ans."),
                   h2("Le petit-déjeuner, à la source"),
                   p("Le pain est cuit au village avant 6 h. Le beurre et le fromage d'alpage viennent de fromageries qui redescendent leurs troupeaux des pâturages d'été en octobre."),
                   ul(["Pain de seigle de la boulangerie du village", "Fromage d'alpage affiné au moins dix mois", "Pommes et poires des vergers du bas de la vallée"]),
                   p("Le soir, la carte change selon les arrivages de la semaine. Demandez d'où vient le poisson : le plus souvent d'un lac que l'on voit depuis la terrasse."))},
        "it": {"title": "Cosa comprano le nostre cucine in valle", "slug": "cosa-comprano-le-nostre-cucine-in-valle",
               "excerpt": "Formaggio, pane di segale, carne secca e mele: i piccoli produttori dietro la colazione dei nostri hotel.",
               "html": doc(
                   p("Ogni cucina Corvane tiene un elenco di produttori a meno di un'ora di auto. Alcuni riforniscono lo stesso hotel da vent'anni."),
                   h2("La colazione, dalla terra"),
                   p("Il pane è sfornato in paese prima delle sei. Burro e formaggio d'alpe arrivano da caseifici che a ottobre riportano le mandrie a valle dai pascoli estivi."),
                   ul(["Pane di segale del forno del paese", "Formaggio d'alpe stagionato almeno dieci mesi", "Mele e pere dei frutteti più a valle"]),
                   p("La sera il menù cambia con quello che arriva in settimana. Chiedi da dove viene il pesce: di solito da un lago che si vede dalla terrazza."))},
        "es": {"title": "Lo que nuestras cocinas compran en el valle", "slug": "lo-que-nuestras-cocinas-compran-en-el-valle",
               "excerpt": "Queso, pan de centeno, cecina y manzanas: los pequeños productores detrás del desayuno de nuestros hoteles.",
               "html": doc(
                   p("Cada cocina Corvane tiene una lista de productores a menos de una hora en coche. Algunos abastecen al mismo hotel desde hace veinte años."),
                   h2("El desayuno, desde el origen"),
                   p("El pan se hornea en el pueblo antes de las seis. La mantequilla y el queso de montaña vienen de queserías que en octubre bajan sus rebaños de los pastos de verano."),
                   ul(["Pan de centeno de la panadería del pueblo", "Queso alpino curado al menos diez meses", "Manzanas y peras de los huertos del fondo del valle"]),
                   p("Por la noche, la carta cambia según lo que llega esa semana. Pregunta de dónde viene el pescado: casi siempre de un lago que se ve desde la terraza."))},
        "nl": {"title": "Wat onze keukens in het dal inkopen", "slug": "wat-onze-keukens-in-het-dal-inkopen",
               "excerpt": "Kaas, roggebrood, gedroogd vlees en appels: de kleine producenten achter het ontbijt in onze hotels.",
               "html": doc(
                   p("Elke Corvane-keuken heeft een lijst met producenten op minder dan een uur rijden. Sommigen leveren al twintig jaar aan hetzelfde hotel."),
                   h2("Ontbijt, vanaf de bron"),
                   p("Het brood wordt voor zessen in het dorp gebakken. Boter en bergkaas komen van zuivelboerderijen die hun kuddes in oktober van de zomerweiden naar het dal halen."),
                   ul(["Roggebrood van de dorpsbakker", "Alpenkaas, minstens tien maanden gerijpt", "Appels en peren uit de boomgaarden lager in het dal"]),
                   p("'s Avonds verandert de kaart met wat er die week binnenkomt. Vraag waar de vis vandaan komt: meestal uit een meer dat u vanaf het terras ziet."))},
    },
})

# 3 — Packing ------------------------------------------------------------------
POSTS.append({
    "key": "packing-list", "author": "hanna", "category": "guides", "image": "interior-room-2.jpg",
    "date": "2026-10-09 09:00:00", "hotel": None,
    "translations": {
        "en": {"title": "How to pack for a week of skiing", "slug": "how-to-pack-for-a-week-of-skiing",
               "excerpt": "Three layers, one good pair of gloves and less than you think. Our boot room team shares their list.",
               "html": doc(
                   p("Our boot room teams see every kind of suitcase. The guests who enjoy their week most usually packed the least."),
                   h2("Layers, not bulk"),
                   p("A thin base layer, a warm mid layer and a waterproof shell cover almost every day in the Alps. Bring two base layers so one can dry overnight."),
                   h2("What you can leave at home"),
                   p("Boot dryers, helmets and ski lockers are waiting in every Corvane boot room. Skis and boots can be rented at the hotel and fitted on the evening you arrive."),
                   quote("Cold hands ruin a day faster than bad snow. Spend your money on gloves.", "Marco, boot room, Corvane Cortina"))},
        "de": {"title": "Richtig packen für eine Woche Skiurlaub", "slug": "richtig-packen-fuer-eine-woche-skiurlaub",
               "excerpt": "Drei Schichten, ein gutes Paar Handschuhe und weniger, als Sie denken. Unser Skiraum-Team verrät seine Liste.",
               "html": doc(
                   p("Unsere Skiraum-Teams sehen jede Art von Koffer. Wer am wenigsten eingepackt hat, genießt die Woche meist am meisten."),
                   h2("Schichten statt Masse"),
                   p("Eine dünne Basisschicht, eine warme Zwischenschicht und eine wasserdichte Jacke reichen für fast jeden Tag in den Alpen. Nehmen Sie zwei Basisschichten mit, damit eine über Nacht trocknen kann."),
                   h2("Was zu Hause bleiben kann"),
                   p("Schuhtrockner, Helme und Skischränke warten in jedem Corvane-Skiraum. Ski und Schuhe können Sie im Hotel mieten und am Anreiseabend anpassen lassen."),
                   quote("Kalte Hände verderben einen Tag schneller als schlechter Schnee. Investieren Sie in Handschuhe.", "Marco, Skiraum, Corvane Cortina"))},
        "fr": {"title": "Que mettre dans sa valise pour une semaine de ski", "slug": "valise-pour-une-semaine-de-ski",
               "excerpt": "Trois couches, une bonne paire de gants et moins que vous ne le pensez. L'équipe du local à skis partage sa liste.",
               "html": doc(
                   p("Nos équipes du local à skis voient passer toutes sortes de valises. Les clients qui profitent le plus de leur semaine sont souvent ceux qui en ont emporté le moins."),
                   h2("Des couches, pas du volume"),
                   p("Une sous-couche fine, une couche intermédiaire chaude et une veste imperméable suffisent presque tous les jours dans les Alpes. Prévoyez deux sous-couches pour que l'une sèche pendant la nuit."),
                   h2("Ce que vous pouvez laisser chez vous"),
                   p("Sèche-chaussures, casques et casiers à skis vous attendent dans chaque local à skis Corvane. Skis et chaussures se louent à l'hôtel et se règlent le soir de votre arrivée."),
                   quote("Des mains froides gâchent une journée plus vite qu'une mauvaise neige. Investissez dans les gants.", "Marco, local à skis, Corvane Cortina"))},
        "it": {"title": "Come fare la valigia per una settimana sugli sci", "slug": "valigia-per-una-settimana-sugli-sci",
               "excerpt": "Tre strati, un buon paio di guanti e meno di quanto pensi. Il team del deposito sci condivide la sua lista.",
               "html": doc(
                   p("I nostri team del deposito sci vedono ogni tipo di valigia. Chi si gode di più la settimana di solito ha portato meno cose."),
                   h2("Strati, non volume"),
                   p("Uno strato base sottile, uno strato intermedio caldo e una giacca impermeabile bastano per quasi ogni giornata nelle Alpi. Porta due strati base, così uno può asciugarsi durante la notte."),
                   h2("Cosa lasciare a casa"),
                   p("Asciugascarponi, caschi e armadietti per gli sci ti aspettano in ogni deposito sci Corvane. Sci e scarponi si noleggiano in hotel e si regolano la sera dell'arrivo."),
                   quote("Le mani fredde rovinano una giornata più in fretta della neve brutta. Spendi i soldi per i guanti.", "Marco, deposito sci, Corvane Cortina"))},
        "es": {"title": "Cómo hacer la maleta para una semana de esquí", "slug": "maleta-para-una-semana-de-esqui",
               "excerpt": "Tres capas, un buen par de guantes y menos de lo que crees. El equipo del guardaesquís comparte su lista.",
               "html": doc(
                   p("Nuestros equipos del guardaesquís ven todo tipo de maletas. Los huéspedes que más disfrutan de su semana suelen ser los que menos han traído."),
                   h2("Capas, no volumen"),
                   p("Una primera capa fina, una capa intermedia cálida y una chaqueta impermeable bastan para casi cualquier día en los Alpes. Trae dos primeras capas para que una se seque por la noche."),
                   h2("Lo que puedes dejar en casa"),
                   p("Secabotas, cascos y taquillas para esquís te esperan en cada guardaesquís Corvane. Los esquís y las botas se alquilan en el hotel y se ajustan la tarde de tu llegada."),
                   quote("Unas manos frías arruinan un día antes que la mala nieve. Invierte en guantes.", "Marco, guardaesquís, Corvane Cortina"))},
        "nl": {"title": "Inpakken voor een week skiën", "slug": "inpakken-voor-een-week-skien",
               "excerpt": "Drie lagen, één goed paar handschoenen en minder dan u denkt. Ons skiruimteteam deelt zijn lijst.",
               "html": doc(
                   p("Onze skiruimteteams zien elk soort koffer voorbijkomen. De gasten die het meest van hun week genieten, hebben meestal het minst ingepakt."),
                   h2("Lagen, geen volume"),
                   p("Een dunne basislaag, een warme middenlaag en een waterdichte jas volstaan bijna elke dag in de Alpen. Neem twee basislagen mee, zodat er één 's nachts kan drogen."),
                   h2("Wat thuis kan blijven"),
                   p("Schoenendrogers, helmen en skikluisjes staan klaar in elke Corvane-skiruimte. Ski's en schoenen huurt u in het hotel en laat u op de avond van aankomst afstellen."),
                   quote("Koude handen verpesten een dag sneller dan slechte sneeuw. Investeer in handschoenen.", "Marco, skiruimte, Corvane Cortina"))},
    },
})

# 4 — The four o'clock fire ----------------------------------------------------
POSTS.append({
    "key": "fire-at-four", "author": "claire", "category": "stories", "image": "interior-lounge.jpg",
    "date": "2026-09-22 09:00:00", "hotel": "verbier",
    "translations": {
        "en": {"title": "Why we light the fire at four", "slug": "why-we-light-the-fire-at-four",
               "excerpt": "The lifts close, the light turns blue and the lounge fills up. A small ritual that started in Verbier.",
               "html": doc(
                   p("In our first winter in Verbier, the lounge stayed empty until dinner. Guests came back from the slopes and went straight to their rooms."),
                   p("So the night manager started lighting the fire at four, when the lifts close. He put out tea, cake and a pot of hot chocolate. Within a week, the room was full."),
                   h2("A ritual in twelve hotels"),
                   p("Today every Corvane hotel lights its fire at four. The cake changes from hotel to hotel: walnut tart in the Engadin, apple strudel in Tyrol, blueberry tart in Savoie."))},
        "de": {"title": "Warum wir um vier das Feuer anzünden", "slug": "warum-wir-um-vier-das-feuer-anzuenden",
               "excerpt": "Die Lifte schließen, das Licht wird blau und die Lounge füllt sich. Ein kleines Ritual, das in Verbier begann.",
               "html": doc(
                   p("In unserem ersten Winter in Verbier blieb die Lounge bis zum Abendessen leer. Die Gäste kamen von der Piste und gingen direkt auf ihre Zimmer."),
                   p("Also begann der Nachtmanager, um vier Uhr das Feuer anzuzünden, wenn die Lifte schließen. Er stellte Tee, Kuchen und eine Kanne heiße Schokolade hin. Nach einer Woche war der Raum voll."),
                   h2("Ein Ritual in zwölf Hotels"),
                   p("Heute zündet jedes Corvane-Hotel um vier sein Feuer an. Der Kuchen ist von Haus zu Haus verschieden: Nusstorte im Engadin, Apfelstrudel in Tirol, Heidelbeertarte in Savoyen."))},
        "fr": {"title": "Pourquoi nous allumons le feu à 16 heures", "slug": "pourquoi-nous-allumons-le-feu-a-16-heures",
               "excerpt": "Les remontées ferment, la lumière bleuit et le salon se remplit. Un petit rituel né à Verbier.",
               "html": doc(
                   p("Lors de notre premier hiver à Verbier, le salon restait vide jusqu'au dîner. Les clients rentraient des pistes et montaient directement dans leur chambre."),
                   p("Le responsable de nuit a donc commencé à allumer le feu à 16 h, à la fermeture des remontées. Il servait du thé, un gâteau et un pot de chocolat chaud. En une semaine, le salon était plein."),
                   h2("Un rituel dans douze hôtels"),
                   p("Aujourd'hui, chaque hôtel Corvane allume son feu à 16 h. Le gâteau change d'un hôtel à l'autre : tourte aux noix en Engadine, strudel aux pommes au Tyrol, tarte aux myrtilles en Savoie."))},
        "it": {"title": "Perché accendiamo il fuoco alle quattro", "slug": "perche-accendiamo-il-fuoco-alle-quattro",
               "excerpt": "Gli impianti chiudono, la luce diventa blu e il salotto si riempie. Un piccolo rito nato a Verbier.",
               "html": doc(
                   p("Nel nostro primo inverno a Verbier, il salotto restava vuoto fino a cena. Gli ospiti tornavano dalle piste e salivano dritti in camera."),
                   p("Così il responsabile di notte iniziò ad accendere il fuoco alle quattro, quando chiudono gli impianti. Preparava tè, una torta e una caraffa di cioccolata calda. In una settimana il salotto era pieno."),
                   h2("Un rito in dodici hotel"),
                   p("Oggi ogni hotel Corvane accende il fuoco alle quattro. La torta cambia da un hotel all'altro: torta di noci in Engadina, strudel di mele in Tirolo, crostata di mirtilli in Savoia."))},
        "es": {"title": "Por qué encendemos el fuego a las cuatro", "slug": "por-que-encendemos-el-fuego-a-las-cuatro",
               "excerpt": "Cierran los remontes, la luz se vuelve azul y el salón se llena. Un pequeño ritual que empezó en Verbier.",
               "html": doc(
                   p("En nuestro primer invierno en Verbier, el salón se quedaba vacío hasta la cena. Los huéspedes volvían de las pistas y subían directamente a sus habitaciones."),
                   p("Así que el responsable de noche empezó a encender el fuego a las cuatro, cuando cierran los remontes. Sacaba té, un bizcocho y una jarra de chocolate caliente. En una semana, el salón estaba lleno."),
                   h2("Un ritual en doce hoteles"),
                   p("Hoy cada hotel Corvane enciende su fuego a las cuatro. El pastel cambia de un hotel a otro: tarta de nueces en Engadina, strudel de manzana en el Tirol, tarta de arándanos en Saboya."))},
        "nl": {"title": "Waarom we om vier uur het vuur aansteken", "slug": "waarom-we-om-vier-uur-het-vuur-aansteken",
               "excerpt": "De liften sluiten, het licht wordt blauw en de lounge loopt vol. Een klein ritueel dat in Verbier begon.",
               "html": doc(
                   p("In onze eerste winter in Verbier bleef de lounge leeg tot het diner. Gasten kwamen van de piste en gingen meteen naar hun kamer."),
                   p("Dus begon de nachtmanager om vier uur het vuur aan te steken, als de liften sluiten. Hij zette thee, taart en een kan warme chocolademelk klaar. Binnen een week zat de lounge vol."),
                   h2("Een ritueel in twaalf hotels"),
                   p("Nu steekt elk Corvane-hotel om vier uur het vuur aan. De taart verschilt per hotel: notentaart in het Engadin, appelstrudel in Tirol, bosbessentaart in de Savoie."))},
    },
})


def posts():
    return POSTS
