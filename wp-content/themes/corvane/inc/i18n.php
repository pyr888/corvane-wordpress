<?php
/**
 * Interface strings for the six site languages.
 *
 * Editorial content lives in posts and blocks (translated with Polylang).
 * These are the fixed labels baked into the theme templates.
 */

defined( 'ABSPATH' ) || exit;

/** Current language slug (en, de, fr, it, es, nl). Falls back to en without Polylang. */
function corvane_lang(): string {
	if ( function_exists( 'pll_current_language' ) ) {
		$lang = pll_current_language( 'slug' );
		if ( ! $lang && is_singular() && function_exists( 'pll_get_post_language' ) ) {
			$lang = pll_get_post_language( get_queried_object_id() );
		}
		if ( $lang ) {
			return $lang;
		}
	}
	return 'en';
}

function corvane_strings(): array {
	static $strings = null;
	if ( null !== $strings ) {
		return $strings;
	}
	$strings = array(
		'book'             => array( 'en' => 'Book', 'de' => 'Buchen', 'fr' => 'Réserver', 'it' => 'Prenota', 'es' => 'Reservar', 'nl' => 'Boeken' ),
		'destination'      => array( 'en' => 'Destination', 'de' => 'Reiseziel', 'fr' => 'Destination', 'it' => 'Destinazione', 'es' => 'Destino', 'nl' => 'Bestemming' ),
		'dates'            => array( 'en' => 'Arrival — Departure', 'de' => 'Anreise — Abreise', 'fr' => 'Arrivée — Départ', 'it' => 'Arrivo — Partenza', 'es' => 'Llegada — Salida', 'nl' => 'Aankomst — Vertrek' ),
		'guests'           => array( 'en' => 'Guests', 'de' => 'Gäste', 'fr' => 'Personnes', 'it' => 'Ospiti', 'es' => 'Huéspedes', 'nl' => 'Gasten' ),
		'dates_value'      => array( 'en' => '12 Jan — 17 Jan', 'de' => '12. Jan. — 17. Jan.', 'fr' => '12 janv. — 17 janv.', 'it' => '12 gen. — 17 gen.', 'es' => '12 ene. — 17 ene.', 'nl' => '12 jan. — 17 jan.' ),
		'guests_value'     => array( 'en' => '2 adults', 'de' => '2 Erwachsene', 'fr' => '2 adultes', 'it' => '2 adulti', 'es' => '2 adultos', 'nl' => '2 volwassenen' ),
		'any_hotel'        => array( 'en' => 'All 12 hotels', 'de' => 'Alle 12 Hotels', 'fr' => 'Les 12 hôtels', 'it' => 'Tutti i 12 hotel', 'es' => 'Los 12 hoteles', 'nl' => 'Alle 12 hotels' ),
		'check_rates'      => array( 'en' => 'Check rates', 'de' => 'Preise prüfen', 'fr' => 'Voir les tarifs', 'it' => 'Vedi le tariffe', 'es' => 'Ver tarifas', 'nl' => 'Bekijk tarieven' ),
		'altitude'         => array( 'en' => 'Altitude', 'de' => 'Höhe', 'fr' => 'Altitude', 'it' => 'Altitudine', 'es' => 'Altitud', 'nl' => 'Hoogte' ),
		'to_lift'          => array( 'en' => 'To the lift', 'de' => 'Zum Lift', 'fr' => 'Jusqu\'aux remontées', 'it' => 'Agli impianti', 'es' => 'Hasta el remonte', 'nl' => 'Tot de lift' ),
		'rooms'            => array( 'en' => 'Rooms', 'de' => 'Zimmer', 'fr' => 'Chambres', 'it' => 'Camere', 'es' => 'Habitaciones', 'nl' => 'Kamers' ),
		'season'           => array( 'en' => 'Season', 'de' => 'Saison', 'fr' => 'Saison', 'it' => 'Stagione', 'es' => 'Temporada', 'nl' => 'Seizoen' ),
		'view_hotel'       => array( 'en' => 'View the hotel', 'de' => 'Zum Hotel', 'fr' => 'Voir l\'hôtel', 'it' => 'Scopri l\'hotel', 'es' => 'Ver el hotel', 'nl' => 'Bekijk het hotel' ),
		'read_more'        => array( 'en' => 'Read the story', 'de' => 'Weiterlesen', 'fr' => 'Lire l\'article', 'it' => 'Leggi l\'articolo', 'es' => 'Leer el artículo', 'nl' => 'Lees verder' ),
		'journal'          => array( 'en' => 'Journal', 'de' => 'Journal', 'fr' => 'Journal', 'it' => 'Journal', 'es' => 'Diario', 'nl' => 'Journaal' ),
		'by'               => array( 'en' => 'By', 'de' => 'Von', 'fr' => 'Par', 'it' => 'Di', 'es' => 'Por', 'nl' => 'Door' ),
		'min_read'         => array( 'en' => '%d min read', 'de' => '%d Min. Lesezeit', 'fr' => '%d min de lecture', 'it' => '%d min di lettura', 'es' => '%d min de lectura', 'nl' => '%d min lezen' ),
		'older'            => array( 'en' => 'Older stories', 'de' => 'Ältere Beiträge', 'fr' => 'Articles précédents', 'it' => 'Articoli precedenti', 'es' => 'Artículos anteriores', 'nl' => 'Oudere verhalen' ),
		'newer'            => array( 'en' => 'Newer stories', 'de' => 'Neuere Beiträge', 'fr' => 'Articles suivants', 'it' => 'Articoli successivi', 'es' => 'Artículos siguientes', 'nl' => 'Nieuwere verhalen' ),
		'back_journal'     => array( 'en' => 'Back to the journal', 'de' => 'Zurück zum Journal', 'fr' => 'Retour au journal', 'it' => 'Torna al journal', 'es' => 'Volver al diario', 'nl' => 'Terug naar het journaal' ),
		'hotels_eyebrow'   => array( 'en' => 'The Alps', 'de' => 'Die Alpen', 'fr' => 'Les Alpes', 'it' => 'Le Alpi', 'es' => 'Los Alpes', 'nl' => 'De Alpen' ),
		'hotels_title'     => array( 'en' => 'Our twelve ski hotels', 'de' => 'Unsere zwölf Skihotels', 'fr' => 'Nos douze hôtels de ski', 'it' => 'I nostri dodici hotel sulla neve', 'es' => 'Nuestros doce hoteles de esquí', 'nl' => 'Onze twaalf skihotels' ),
		'hotels_lead'      => array(
			'en' => 'Five countries, one way of doing things: close to the lift, quiet in the evening, breakfast before the first gondola.',
			'de' => 'Fünf Länder, eine Haltung: nah am Lift, ruhig am Abend, Frühstück vor der ersten Gondel.',
			'fr' => 'Cinq pays, une même façon de recevoir : près des remontées, calme le soir, petit-déjeuner avant la première télécabine.',
			'it' => 'Cinque paesi, un solo stile: vicino agli impianti, tranquilli la sera, colazione prima della prima cabinovia.',
			'es' => 'Cinco países, una sola manera de hacer las cosas: cerca del remonte, tranquilos por la noche, desayuno antes de la primera góndola.',
			'nl' => 'Vijf landen, één manier van werken: dicht bij de lift, rustig in de avond, ontbijt voor de eerste gondel.',
		),
		'not_found_title'  => array( 'en' => 'This page has melted away', 'de' => 'Diese Seite ist geschmolzen', 'fr' => 'Cette page a fondu', 'it' => 'Questa pagina si è sciolta', 'es' => 'Esta página se ha derretido', 'nl' => 'Deze pagina is gesmolten' ),
		'not_found_lead'   => array( 'en' => 'The link may be old. Start again from the home page.', 'de' => 'Der Link ist vielleicht veraltet. Beginnen Sie auf der Startseite.', 'fr' => 'Le lien est peut-être ancien. Repartez de la page d\'accueil.', 'it' => 'Il link potrebbe essere vecchio. Riparti dalla home page.', 'es' => 'Puede que el enlace sea antiguo. Vuelve a la página de inicio.', 'nl' => 'De link is misschien verouderd. Begin opnieuw op de homepage.' ),
		'home'             => array( 'en' => 'Home page', 'de' => 'Startseite', 'fr' => 'Accueil', 'it' => 'Home page', 'es' => 'Inicio', 'nl' => 'Homepage' ),
		'footer_tagline'   => array(
			'en' => 'Twelve ski hotels across the Alps, close to the lift and quiet in the evening.',
			'de' => 'Zwölf Skihotels in den Alpen, nah am Lift und ruhig am Abend.',
			'fr' => 'Douze hôtels de ski dans les Alpes, près des remontées et calmes le soir.',
			'it' => 'Dodici hotel sulla neve nelle Alpi, vicini agli impianti e tranquilli la sera.',
			'es' => 'Doce hoteles de esquí en los Alpes, cerca del remonte y tranquilos por la noche.',
			'nl' => 'Twaalf skihotels in de Alpen, dicht bij de lift en rustig in de avond.',
		),
		'footer_hotels'    => array( 'en' => 'Hotels', 'de' => 'Hotels', 'fr' => 'Hôtels', 'it' => 'Hotel', 'es' => 'Hoteles', 'nl' => 'Hotels' ),
		'footer_contact'   => array( 'en' => 'Reservations', 'de' => 'Reservierungen', 'fr' => 'Réservations', 'it' => 'Prenotazioni', 'es' => 'Reservas', 'nl' => 'Reserveringen' ),
		'footer_company'   => array( 'en' => 'Corvane', 'de' => 'Corvane', 'fr' => 'Corvane', 'it' => 'Corvane', 'es' => 'Corvane', 'nl' => 'Corvane' ),
		'phone_hours'      => array( 'en' => 'Every day, 8:00 – 20:00 CET', 'de' => 'Täglich, 8:00 – 20:00 MEZ', 'fr' => 'Tous les jours, 8 h – 20 h (HEC)', 'it' => 'Tutti i giorni, 8:00 – 20:00 CET', 'es' => 'Todos los días, 8:00 – 20:00 CET', 'nl' => 'Elke dag, 8.00 – 20.00 uur CET' ),
		'rights'           => array( 'en' => 'All rights reserved.', 'de' => 'Alle Rechte vorbehalten.', 'fr' => 'Tous droits réservés.', 'it' => 'Tutti i diritti riservati.', 'es' => 'Todos los derechos reservados.', 'nl' => 'Alle rechten voorbehouden.' ),
		'language'         => array( 'en' => 'Language', 'de' => 'Sprache', 'fr' => 'Langue', 'it' => 'Lingua', 'es' => 'Idioma', 'nl' => 'Taal' ),
		'menu'             => array( 'en' => 'Menu', 'de' => 'Menü', 'fr' => 'Menu', 'it' => 'Menu', 'es' => 'Menú', 'nl' => 'Menu' ),
		'skip'             => array( 'en' => 'Skip to content', 'de' => 'Zum Inhalt springen', 'fr' => 'Aller au contenu', 'it' => 'Vai al contenuto', 'es' => 'Ir al contenido', 'nl' => 'Naar de inhoud' ),
	);
	return $strings;
}

/** Translated interface string. */
function corvane_t( string $key, ?string $lang = null ): string {
	$lang    = $lang ?: corvane_lang();
	$strings = corvane_strings();
	if ( ! isset( $strings[ $key ] ) ) {
		return $key;
	}
	return $strings[ $key ][ $lang ] ?? $strings[ $key ]['en'];
}

/** Echo an escaped interface string. */
function corvane_e( string $key ): void {
	echo esc_html( corvane_t( $key ) );
}
