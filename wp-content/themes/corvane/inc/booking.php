<?php
/**
 * Booking bar and rates page.
 *
 * Corvane is fictional: the booking bar searches a fixed rate card and shows
 * rooms, nights and totals (with the winter offer), but never books anything.
 *
 * Flow (no extra pages in the database):
 *   booking bar (hero block)  →  GET /hotels/?destination=&arrival=&departure=&guests=
 *   → booking-results.php replaces the hotels archive while those params are set
 *   → &room=classic shows the (demo) confirmation.
 */

defined( 'ABSPATH' ) || exit;

/* -------------------------------------------------------------------------
 * Rate card
 * ---------------------------------------------------------------------- */

/** Nightly base rate (Classic room, 2 adults, breakfast) by booking code. */
function corvane_booking_rates(): array {
	return array(
		'CV-ZERMATT'    => 620,
		'CV-VERBIER'    => 540,
		'CV-ST-MORITZ'  => 680,
		'CV-CHAMONIX'   => 410,
		'CV-VAL-DISERE' => 520,
		'CV-COURCHEVEL' => 720,
		'CV-CORTINA'    => 480,
		'CV-COURMAYEUR' => 390,
		'CV-ST-ANTON'   => 450,
		'CV-KITZBUEHEL' => 430,
		'CV-ISCHGL'     => 470,
		'CV-GARMISCH'   => 320,
	);
}

/** Room types: price factor on the base rate, capacity, photo. */
function corvane_booking_rooms(): array {
	return array(
		'classic'  => array( 'factor' => 1.0, 'sleeps' => 2, 'image' => 'interior-room-2.jpg' ),
		'mountain' => array( 'factor' => 1.3, 'sleeps' => 3, 'image' => 'interior-breakfast.jpg' ),
		'suite'    => array( 'factor' => 1.8, 'sleeps' => 4, 'image' => 'interior-lounge.jpg' ),
	);
}

/* -------------------------------------------------------------------------
 * Strings (6 languages)
 * ---------------------------------------------------------------------- */

function corvane_bt( string $key ): string {
	static $s = null;
	if ( null === $s ) {
		$s = array(
			'availability'  => array( 'en' => 'Availability', 'de' => 'Verfügbarkeit', 'fr' => 'Disponibilités', 'it' => 'Disponibilità', 'es' => 'Disponibilidad', 'nl' => 'Beschikbaarheid' ),
			'all_hotels'    => array( 'en' => 'All our hotels', 'de' => 'Alle unsere Hotels', 'fr' => 'Tous nos hôtels', 'it' => 'Tutti i nostri hotel', 'es' => 'Todos nuestros hoteles', 'nl' => 'Al onze hotels' ),
			'night'         => array( 'en' => '%d night', 'de' => '%d Nacht', 'fr' => '%d nuit', 'it' => '%d notte', 'es' => '%d noche', 'nl' => '%d nacht' ),
			'nights'        => array( 'en' => '%d nights', 'de' => '%d Nächte', 'fr' => '%d nuits', 'it' => '%d notti', 'es' => '%d noches', 'nl' => '%d nachten' ),
			'adult'         => array( 'en' => '%d adult', 'de' => '%d Erwachsener', 'fr' => '%d adulte', 'it' => '%d adulto', 'es' => '%d adulto', 'nl' => '%d volwassene' ),
			'adults'        => array( 'en' => '%d adults', 'de' => '%d Erwachsene', 'fr' => '%d adultes', 'it' => '%d adulti', 'es' => '%d adultos', 'nl' => '%d volwassenen' ),
			'per_night'     => array( 'en' => 'per night', 'de' => 'pro Nacht', 'fr' => 'par nuit', 'it' => 'a notte', 'es' => 'por noche', 'nl' => 'per nacht' ),
			'total'         => array( 'en' => 'Total for your stay', 'de' => 'Gesamtpreis', 'fr' => 'Total du séjour', 'it' => 'Totale del soggiorno', 'es' => 'Total de la estancia', 'nl' => 'Totaal voor uw verblijf' ),
			'from'          => array( 'en' => 'From', 'de' => 'Ab', 'fr' => 'À partir de', 'it' => 'Da', 'es' => 'Desde', 'nl' => 'Vanaf' ),
			'breakfast'     => array( 'en' => 'Breakfast included', 'de' => 'Frühstück inklusive', 'fr' => 'Petit-déjeuner inclus', 'it' => 'Colazione inclusa', 'es' => 'Desayuno incluido', 'nl' => 'Ontbijt inbegrepen' ),
			'book_room'     => array( 'en' => 'Book this room', 'de' => 'Dieses Zimmer buchen', 'fr' => 'Réserver cette chambre', 'it' => 'Prenota questa camera', 'es' => 'Reservar esta habitación', 'nl' => 'Boek deze kamer' ),
			'see_rooms'     => array( 'en' => 'See the rooms', 'de' => 'Zimmer ansehen', 'fr' => 'Voir les chambres', 'it' => 'Vedi le camere', 'es' => 'Ver las habitaciones', 'nl' => 'Bekijk de kamers' ),
			'sleeps'        => array( 'en' => 'Up to %d guests', 'de' => 'Bis zu %d Gäste', 'fr' => 'Jusqu\'à %d personnes', 'it' => 'Fino a %d ospiti', 'es' => 'Hasta %d huéspedes', 'nl' => 'Tot %d gasten' ),
			'too_many'      => array( 'en' => 'Not available for %d guests', 'de' => 'Nicht verfügbar für %d Gäste', 'fr' => 'Indisponible pour %d personnes', 'it' => 'Non disponibile per %d ospiti', 'es' => 'No disponible para %d huéspedes', 'nl' => 'Niet beschikbaar voor %d gasten' ),
			'err_order'     => array( 'en' => 'Please choose a departure date after your arrival date.', 'de' => 'Bitte wählen Sie ein Abreisedatum nach dem Anreisedatum.', 'fr' => 'Choisissez une date de départ postérieure à la date d\'arrivée.', 'it' => 'Scegli una data di partenza successiva all\'arrivo.', 'es' => 'Elige una fecha de salida posterior a la llegada.', 'nl' => 'Kies een vertrekdatum na uw aankomstdatum.' ),
			'err_past'      => array( 'en' => 'Your arrival date is in the past.', 'de' => 'Ihr Anreisedatum liegt in der Vergangenheit.', 'fr' => 'Votre date d\'arrivée est déjà passée.', 'it' => 'La data di arrivo è già passata.', 'es' => 'Tu fecha de llegada ya ha pasado.', 'nl' => 'Uw aankomstdatum ligt in het verleden.' ),
			'err_long'      => array( 'en' => 'Online, you can book up to 21 nights. For longer stays, please contact us.', 'de' => 'Online buchbar sind bis zu 21 Nächte. Für längere Aufenthalte kontaktieren Sie uns bitte.', 'fr' => 'En ligne, vous pouvez réserver jusqu\'à 21 nuits. Pour un séjour plus long, contactez-nous.', 'it' => 'Online puoi prenotare fino a 21 notti. Per soggiorni più lunghi, contattaci.', 'es' => 'Online puedes reservar hasta 21 noches. Para estancias más largas, contáctanos.', 'nl' => 'Online kunt u tot 21 nachten boeken. Neem voor langere verblijven contact met ons op.' ),
			'err_season'    => array( 'en' => 'Our ski hotels are open from 5 December to 12 April. Please choose dates within the season.', 'de' => 'Unsere Skihotels sind vom 5. Dezember bis 12. April geöffnet. Bitte wählen Sie Daten in der Saison.', 'fr' => 'Nos hôtels de ski sont ouverts du 5 décembre au 12 avril. Choisissez des dates pendant la saison.', 'it' => 'I nostri hotel sono aperti dal 5 dicembre al 12 aprile. Scegli date all\'interno della stagione.', 'es' => 'Nuestros hoteles de esquí abren del 5 de diciembre al 12 de abril. Elige fechas dentro de la temporada.', 'nl' => 'Onze skihotels zijn open van 5 december tot 12 april. Kies data binnen het seizoen.' ),
			'offer_badge'   => array( 'en' => 'Winter offer', 'de' => 'Winterangebot', 'fr' => 'Offre d\'hiver', 'it' => 'Offerta invernale', 'es' => 'Oferta de invierno', 'nl' => 'Winteraanbieding' ),
			'offer_applied' => array( 'en' => 'Winter offer: you pay for %1$d of %2$d nights.', 'de' => 'Winterangebot: Sie bezahlen %1$d von %2$d Nächten.', 'fr' => 'Offre d\'hiver : vous payez %1$d nuits sur %2$d.', 'it' => 'Offerta invernale: paghi %1$d notti su %2$d.', 'es' => 'Oferta de invierno: pagas %1$d de %2$d noches.', 'nl' => 'Winteraanbieding: u betaalt %1$d van de %2$d nachten.' ),
			'offer_hint'    => array( 'en' => 'Winter offer: book by 15 December, stay five nights or more between 5 January and 29 March, and one night in five is free.', 'de' => 'Winterangebot: Bis 15. Dezember buchen, zwischen 5. Januar und 29. März fünf Nächte oder länger bleiben – jede fünfte Nacht ist gratis.', 'fr' => 'Offre d\'hiver : réservez avant le 15 décembre, restez au moins cinq nuits entre le 5 janvier et le 29 mars, et une nuit sur cinq est offerte.', 'it' => 'Offerta invernale: prenota entro il 15 dicembre, soggiorna almeno cinque notti tra il 5 gennaio e il 29 marzo e una notte su cinque è gratis.', 'es' => 'Oferta de invierno: reserva antes del 15 de diciembre, quédate cinco noches o más entre el 5 de enero y el 29 de marzo, y una de cada cinco es gratis.', 'nl' => 'Winteraanbieding: boek vóór 15 december, verblijf vijf nachten of langer tussen 5 januari en 29 maart, en elke vijfde nacht is gratis.' ),
			'demo_title'    => array( 'en' => 'This is where your booking would be confirmed', 'de' => 'Hier würde Ihre Buchung bestätigt', 'fr' => 'C\'est ici que votre réservation serait confirmée', 'it' => 'Qui la tua prenotazione verrebbe confermata', 'es' => 'Aquí se confirmaría tu reserva', 'nl' => 'Hier zou uw boeking worden bevestigd' ),
			'demo_body'     => array( 'en' => 'Corvane Hotels is a demonstration website. No booking has been made and nothing has been charged.', 'de' => 'Corvane Hotels ist eine Demo-Website. Es wurde keine Buchung vorgenommen und nichts berechnet.', 'fr' => 'Corvane Hotels est un site de démonstration. Aucune réservation n\'a été effectuée et rien n\'a été débité.', 'it' => 'Corvane Hotels è un sito dimostrativo. Nessuna prenotazione è stata effettuata e non è stato addebitato nulla.', 'es' => 'Corvane Hotels es un sitio de demostración. No se ha hecho ninguna reserva ni se ha cobrado nada.', 'nl' => 'Corvane Hotels is een demowebsite. Er is niets geboekt en niets in rekening gebracht.' ),
			'review_title'  => array( 'en' => 'Review your stay', 'de' => 'Ihr Aufenthalt im Überblick', 'fr' => 'Vérifiez votre séjour', 'it' => 'Controlla il tuo soggiorno', 'es' => 'Revisa tu estancia', 'nl' => 'Controleer uw verblijf' ),
			'review_body'   => array( 'en' => 'Check the details, then confirm your booking.', 'de' => 'Prüfen Sie die Angaben und bestätigen Sie Ihre Buchung.', 'fr' => 'Vérifiez les détails, puis confirmez votre réservation.', 'it' => 'Controlla i dettagli, poi conferma la prenotazione.', 'es' => 'Revisa los detalles y confirma tu reserva.', 'nl' => 'Controleer de gegevens en bevestig daarna uw boeking.' ),
			'thanks_title'  => array( 'en' => 'Thank you, see you on the first lift', 'de' => 'Vielen Dank, wir sehen uns am ersten Lift', 'fr' => 'Merci, rendez-vous sur la première remontée', 'it' => 'Grazie, ci vediamo sul primo impianto', 'es' => 'Gracias, nos vemos en el primer remonte', 'nl' => 'Dank u wel, tot bij de eerste lift' ),
			'thanks_body'   => array( 'en' => 'Your booking request has been received. Corvane Hotels is a demonstration website, so nothing has been booked or charged.', 'de' => 'Ihre Buchungsanfrage ist eingegangen. Corvane Hotels ist eine Demo-Website: Es wurde nichts gebucht und nichts berechnet.', 'fr' => 'Votre demande de réservation a bien été reçue. Corvane Hotels est un site de démonstration : rien n\'a été réservé ni débité.', 'it' => 'La tua richiesta di prenotazione è stata ricevuta. Corvane Hotels è un sito dimostrativo: non è stato prenotato né addebitato nulla.', 'es' => 'Hemos recibido tu solicitud de reserva. Corvane Hotels es un sitio de demostración: no se ha reservado ni cobrado nada.', 'nl' => 'Uw boekingsaanvraag is ontvangen. Corvane Hotels is een demowebsite: er is niets geboekt of in rekening gebracht.' ),
			'reference'     => array( 'en' => 'Reference', 'de' => 'Referenz', 'fr' => 'Référence', 'it' => 'Riferimento', 'es' => 'Referencia', 'nl' => 'Referentie' ),
			'back_home'     => array( 'en' => 'Back to the home page', 'de' => 'Zur Startseite', 'fr' => 'Retour à l\'accueil', 'it' => 'Torna alla home page', 'es' => 'Volver al inicio', 'nl' => 'Terug naar de homepage' ),
			'your_stay'     => array( 'en' => 'Your stay', 'de' => 'Ihr Aufenthalt', 'fr' => 'Votre séjour', 'it' => 'Il tuo soggiorno', 'es' => 'Tu estancia', 'nl' => 'Uw verblijf' ),
			'back'          => array( 'en' => 'Back to the rooms', 'de' => 'Zurück zu den Zimmern', 'fr' => 'Retour aux chambres', 'it' => 'Torna alle camere', 'es' => 'Volver a las habitaciones', 'nl' => 'Terug naar de kamers' ),
			'room_classic'  => array( 'en' => 'Classic room', 'de' => 'Classic-Zimmer', 'fr' => 'Chambre Classique', 'it' => 'Camera Classic', 'es' => 'Habitación Classic', 'nl' => 'Classic kamer' ),
			'room_mountain' => array( 'en' => 'Mountain view room', 'de' => 'Zimmer mit Bergblick', 'fr' => 'Chambre vue montagne', 'it' => 'Camera vista montagna', 'es' => 'Habitación con vistas a la montaña', 'nl' => 'Kamer met bergzicht' ),
			'room_suite'    => array( 'en' => 'Junior suite', 'de' => 'Junior-Suite', 'fr' => 'Junior suite', 'it' => 'Junior suite', 'es' => 'Junior suite', 'nl' => 'Juniorsuite' ),
			'desc_classic'  => array( 'en' => 'Larch floor, wool blankets and a view of the village. 24 m².', 'de' => 'Lärchenboden, Wolldecken und Blick aufs Dorf. 24 m².', 'fr' => 'Parquet en mélèze, couvertures en laine et vue sur le village. 24 m².', 'it' => 'Pavimento in larice, coperte di lana e vista sul paese. 24 m².', 'es' => 'Suelo de alerce, mantas de lana y vistas al pueblo. 24 m².', 'nl' => 'Lariksvloer, wollen dekens en uitzicht op het dorp. 24 m².' ),
			'desc_mountain' => array( 'en' => 'A larger room with a window onto the slopes and a reading chair. 32 m².', 'de' => 'Größeres Zimmer mit Fenster zur Piste und Lesesessel. 32 m².', 'fr' => 'Une chambre plus grande, avec une fenêtre sur les pistes et un fauteuil de lecture. 32 m².', 'it' => 'Una camera più ampia, con finestra sulle piste e poltrona da lettura. 32 m².', 'es' => 'Una habitación más amplia, con ventana a las pistas y sillón de lectura. 32 m².', 'nl' => 'Een grotere kamer met een raam op de pistes en een leesstoel. 32 m².' ),
			'desc_suite'    => array( 'en' => 'A separate sitting area with a fireplace, for families or long stays. 48 m².', 'de' => 'Separater Wohnbereich mit Kamin, für Familien oder lange Aufenthalte. 48 m².', 'fr' => 'Un coin salon séparé avec cheminée, pour les familles ou les longs séjours. 48 m².', 'it' => 'Un salotto separato con camino, per famiglie o soggiorni lunghi. 48 m².', 'es' => 'Una zona de estar independiente con chimenea, para familias o estancias largas. 48 m².', 'nl' => 'Een aparte zithoek met open haard, voor gezinnen of lange verblijven. 48 m².' ),
		);
	}
	$lang = corvane_lang();
	return $s[ $key ][ $lang ] ?? $s[ $key ]['en'] ?? $key;
}

function corvane_bt_count( string $singular, string $plural, int $n ): string {
	return sprintf( corvane_bt( 1 === $n ? $singular : $plural ), $n );
}

/** "12 Jan" in each language's short format. */
function corvane_booking_date( DateTimeImmutable $d ): string {
	$months = array(
		'en' => array( 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec' ),
		'de' => array( 'Jan.', 'Feb.', 'März', 'Apr.', 'Mai', 'Juni', 'Juli', 'Aug.', 'Sept.', 'Okt.', 'Nov.', 'Dez.' ),
		'fr' => array( 'janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.' ),
		'it' => array( 'gen.', 'feb.', 'mar.', 'apr.', 'mag.', 'giu.', 'lug.', 'ago.', 'set.', 'ott.', 'nov.', 'dic.' ),
		'es' => array( 'ene.', 'feb.', 'mar.', 'abr.', 'may.', 'jun.', 'jul.', 'ago.', 'sept.', 'oct.', 'nov.', 'dic.' ),
		'nl' => array( 'jan.', 'feb.', 'mrt.', 'apr.', 'mei', 'jun.', 'jul.', 'aug.', 'sep.', 'okt.', 'nov.', 'dec.' ),
	);
	$lang = corvane_lang();
	$m    = ( $months[ $lang ] ?? $months['en'] )[ (int) $d->format( 'n' ) - 1 ];
	return ( 'de' === $lang ? $d->format( 'j' ) . '. ' : $d->format( 'j' ) . ' ' ) . $m;
}

/** Price with the language's separators: CHF 1,240 / 1.240 € / 1 240 €. */
function corvane_booking_money( float $amount, string $currency ): string {
	$lang   = corvane_lang();
	$seps   = array( 'en' => ',', 'fr' => "\u{202F}", 'de' => '.', 'it' => '.', 'es' => '.', 'nl' => '.' );
	$num    = number_format( round( $amount ), 0, '', $seps[ $lang ] ?? ',' );
	$symbol = 'EUR' === $currency ? '€' : 'CHF';
	if ( 'en' === $lang ) {
		return 'EUR' === $currency ? '€' . $num : 'CHF ' . $num;
	}
	if ( 'nl' === $lang ) {
		return $symbol . ' ' . $num;
	}
	return $num . "\u{00A0}" . $symbol;
}

/* -------------------------------------------------------------------------
 * Data helpers
 * ---------------------------------------------------------------------- */

/** Hotels in the current language: [ id => [ title, code, rate, currency ] ]. */
function corvane_booking_hotels(): array {
	static $hotels = null;
	if ( null !== $hotels ) {
		return $hotels;
	}
	$args = array( 'post_type' => 'hotel', 'posts_per_page' => -1, 'orderby' => 'menu_order', 'order' => 'ASC', 'no_found_rows' => true );
	if ( function_exists( 'pll_current_language' ) ) {
		$args['lang'] = corvane_lang();
	}
	$rates  = corvane_booking_rates();
	$hotels = array();
	foreach ( get_posts( $args ) as $p ) {
		$code              = (string) get_post_meta( $p->ID, 'booking_code', true );
		$swiss             = in_array( $code, array( 'CV-ZERMATT', 'CV-VERBIER', 'CV-ST-MORITZ' ), true );
		$hotels[ $p->ID ] = array(
			'title'    => get_the_title( $p ),
			'code'     => $code,
			'rate'     => $rates[ $code ] ?? 450,
			'currency' => $swiss ? 'CHF' : 'EUR',
		);
	}
	return $hotels;
}

/** Attachment ID of a seeded photo, by file name. */
function corvane_booking_image_id( string $file ): int {
	static $cache = array();
	if ( ! isset( $cache[ $file ] ) ) {
		global $wpdb;
		$cache[ $file ] = (int) $wpdb->get_var(
			$wpdb->prepare(
				"SELECT post_id FROM {$wpdb->postmeta} WHERE meta_key = '_wp_attached_file' AND meta_value LIKE %s ORDER BY post_id ASC LIMIT 1",
				'%' . $wpdb->esc_like( $file )
			)
		);
	}
	return $cache[ $file ];
}

/** Default stay: 12 → 17 January of the coming season. */
function corvane_booking_default_dates(): array {
	$today = new DateTimeImmutable( 'today', wp_timezone() );
	$year  = (int) $today->format( 'Y' );
	$start = new DateTimeImmutable( $year . '-01-12', wp_timezone() );
	if ( $today >= $start ) {
		$start = $start->modify( '+1 year' );
	}
	return array( $start, $start->modify( '+5 days' ) );
}

/** Parsed and validated request, or null when no search was made. */
function corvane_booking_request(): ?array {
	if ( empty( $_GET['arrival'] ) || empty( $_GET['departure'] ) ) { // phpcs:ignore WordPress.Security.NonceVerification
		return null;
	}
	// phpcs:disable WordPress.Security.NonceVerification
	$tz        = wp_timezone();
	$arrival   = DateTimeImmutable::createFromFormat( '!Y-m-d', sanitize_text_field( wp_unslash( $_GET['arrival'] ) ), $tz );
	$departure = DateTimeImmutable::createFromFormat( '!Y-m-d', sanitize_text_field( wp_unslash( $_GET['departure'] ) ), $tz );
	$hotel     = isset( $_GET['destination'] ) ? absint( $_GET['destination'] ) : 0;
	$guests    = isset( $_GET['guests'] ) ? max( 1, min( 4, absint( $_GET['guests'] ) ) ) : 2;
	$room      = isset( $_GET['room'] ) ? sanitize_key( $_GET['room'] ) : '';
	$confirmed = ! empty( $_GET['confirm'] );
	// phpcs:enable

	$hotels = corvane_booking_hotels();
	if ( $hotel && ! isset( $hotels[ $hotel ] ) && function_exists( 'pll_get_post' ) ) {
		$hotel = (int) pll_get_post( $hotel, corvane_lang() ); // hotel ID from another language
	}
	if ( ! isset( $hotels[ $hotel ] ) ) {
		$hotel = 0;
	}

	$req = array(
		'hotel'     => $hotel,
		'arrival'   => $arrival,
		'departure' => $departure,
		'guests'    => $guests,
		'room'      => isset( corvane_booking_rooms()[ $room ] ) ? $room : '',
		'confirmed' => $confirmed,
		'nights'    => 0,
		'error'     => '',
		'offer'     => 0, // free nights
	);

	if ( ! $arrival || ! $departure || $departure <= $arrival ) {
		$req['error'] = corvane_bt( 'err_order' );
		return $req;
	}
	$today = new DateTimeImmutable( 'today', $tz );
	if ( $arrival < $today ) {
		$req['error'] = corvane_bt( 'err_past' );
		return $req;
	}
	$nights        = (int) $arrival->diff( $departure )->days;
	$req['nights'] = $nights;
	if ( $nights > 21 ) {
		$req['error'] = corvane_bt( 'err_long' );
		return $req;
	}

	// Season: 5 December → 12 April.
	$y            = (int) $arrival->format( 'Y' );
	$season_start = (int) $arrival->format( 'n' ) >= 12 ? $y : $y - 1;
	$open         = new DateTimeImmutable( $season_start . '-12-05', $tz );
	$close        = new DateTimeImmutable( ( $season_start + 1 ) . '-04-12', $tz );
	if ( $arrival < $open || $departure > $close ) {
		$req['error'] = corvane_bt( 'err_season' );
		return $req;
	}

	// Winter offer: booked by 15 Dec, stay within 5 Jan – 29 Mar, one night in five free.
	$book_by    = new DateTimeImmutable( $season_start . '-12-15', $tz );
	$offer_from = new DateTimeImmutable( ( $season_start + 1 ) . '-01-05', $tz );
	$offer_to   = new DateTimeImmutable( ( $season_start + 1 ) . '-03-29', $tz );
	if ( $today <= $book_by && $arrival >= $offer_from && $departure <= $offer_to && $nights >= 5 ) {
		$req['offer'] = intdiv( $nights, 5 );
	}
	return $req;
}

/** Price of one room for the request. */
function corvane_booking_price( array $hotel, string $room, array $req ): array {
	$rooms     = corvane_booking_rooms();
	$per_night = round( $hotel['rate'] * $rooms[ $room ]['factor'] / 10 ) * 10;
	$paid      = $req['nights'] - $req['offer'];
	return array(
		'per_night' => $per_night,
		'full'      => $per_night * $req['nights'],
		'total'     => $per_night * $paid,
		'paid'      => $paid,
	);
}

/** Demo booking reference, stable for the same search: CV-ZERMATT-0112-7F3A. */
function corvane_booking_reference( array $hotel, array $req ): string {
	$hash = strtoupper( substr( md5( $hotel['code'] . $req['arrival']->format( 'Ymd' ) . $req['departure']->format( 'Ymd' ) . $req['room'] . $req['guests'] ), 0, 4 ) );
	return $hotel['code'] . '-' . $req['arrival']->format( 'md' ) . '-' . $hash;
}

/** URL of the rates page with the given request parameters. */
function corvane_booking_url( array $req, array $extra = array() ): string {
	$args = array(
		'destination' => $req['hotel'] ?: '',
		'arrival'   => $req['arrival'] ? $req['arrival']->format( 'Y-m-d' ) : '',
		'departure' => $req['departure'] ? $req['departure']->format( 'Y-m-d' ) : '',
		'guests'    => $req['guests'],
	);
	return add_query_arg( array_merge( $args, $extra ), corvane_hotels_url() );
}

/* -------------------------------------------------------------------------
 * Booking bar (used by the hero block and the rates page)
 * ---------------------------------------------------------------------- */

function corvane_booking_form( string $destination = '', ?array $req = null ): string {
	$hotels   = corvane_booking_hotels();
	$selected = 0;
	if ( $req ) {
		$selected = $req['hotel'];
	} elseif ( is_singular( 'hotel' ) ) {
		$selected = get_queried_object_id();
	} elseif ( $destination ) {
		foreach ( $hotels as $id => $h ) {
			if ( $h['title'] === $destination ) {
				$selected = $id;
			}
		}
	}
	list( $d_arr, $d_dep ) = corvane_booking_default_dates();
	$arrival   = $req && $req['arrival'] ? $req['arrival'] : $d_arr;
	$departure = $req && $req['departure'] ? $req['departure'] : $d_dep;
	$guests    = $req ? $req['guests'] : 2;
	$today     = ( new DateTimeImmutable( 'today', wp_timezone() ) )->format( 'Y-m-d' );
	$uid       = wp_unique_id( 'cv-bar-' );
	$parts     = array_map( 'trim', explode( '—', corvane_t( 'dates' ) ) );

	ob_start();
	?>
	<form class="cv-bar" role="search" method="get" action="<?php echo esc_url( corvane_hotels_url() ); ?>" aria-label="<?php echo esc_attr( corvane_t( 'check_rates' ) ); ?>">
		<label class="cv-bar-field" for="<?php echo esc_attr( $uid ); ?>-hotel">
			<span class="cv-label"><?php corvane_e( 'destination' ); ?></span>
			<select class="cv-bar-input" id="<?php echo esc_attr( $uid ); ?>-hotel" name="destination">
				<option value=""><?php corvane_e( 'any_hotel' ); ?></option>
				<?php foreach ( $hotels as $id => $h ) : ?>
					<option value="<?php echo (int) $id; ?>"<?php selected( $selected, $id ); ?>><?php echo esc_html( $h['title'] ); ?></option>
				<?php endforeach; ?>
			</select>
		</label>
		<div class="cv-bar-field">
			<span class="cv-label"><?php corvane_e( 'dates' ); ?></span>
			<span class="cv-bar-dates">
				<input class="cv-bar-input" type="date" name="arrival" required min="<?php echo esc_attr( $today ); ?>" value="<?php echo esc_attr( $arrival->format( 'Y-m-d' ) ); ?>" aria-label="<?php echo esc_attr( $parts[0] ); ?>">
				<span aria-hidden="true">—</span>
				<input class="cv-bar-input" type="date" name="departure" required min="<?php echo esc_attr( $today ); ?>" value="<?php echo esc_attr( $departure->format( 'Y-m-d' ) ); ?>" aria-label="<?php echo esc_attr( $parts[1] ?? $parts[0] ); ?>">
			</span>
		</div>
		<label class="cv-bar-field" for="<?php echo esc_attr( $uid ); ?>-guests">
			<span class="cv-label"><?php corvane_e( 'guests' ); ?></span>
			<select class="cv-bar-input" id="<?php echo esc_attr( $uid ); ?>-guests" name="guests">
				<?php for ( $n = 1; $n <= 4; $n++ ) : ?>
					<option value="<?php echo (int) $n; ?>"<?php selected( $guests, $n ); ?>><?php echo esc_html( corvane_bt_count( 'adult', 'adults', $n ) ); ?></option>
				<?php endfor; ?>
			</select>
		</label>
		<button type="submit" class="cv-btn cv-btn-solid"><?php corvane_e( 'check_rates' ); ?></button>
	</form>
	<?php
	return (string) ob_get_clean();
}

/* -------------------------------------------------------------------------
 * Routing, styles and script
 * ---------------------------------------------------------------------- */

// The hotels archive becomes the rates page when a search is made.
add_filter( 'template_include', function ( $template ) {
	if ( is_post_type_archive( 'hotel' ) && isset( $_GET['arrival'] ) ) { // phpcs:ignore WordPress.Security.NonceVerification
		return CORVANE_DIR . '/booking-results.php';
	}
	return $template;
} );

// Rates pages are personal searches: keep them out of search engines and caches.
add_action( 'wp', function () {
	if ( is_post_type_archive( 'hotel' ) && isset( $_GET['arrival'] ) ) { // phpcs:ignore WordPress.Security.NonceVerification
		nocache_headers();
		add_filter( 'wp_robots', 'wp_robots_no_robots' );
	}
} );

add_action( 'wp_enqueue_scripts', function () {
	$css = <<<'CSS'
.cv-bar-field { cursor: pointer; }
.cv-bar-input { width: 100%; min-width: 0; margin: 0; padding: 0; border: 0; border-radius: 0; background: transparent; color: var(--ink); font-family: var(--font-serif); font-size: 22px; line-height: 28px; font-weight: 500; -webkit-appearance: none; appearance: none; cursor: pointer; }
select.cv-bar-input { padding-right: 18px; background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6'%3E%3Cpath d='M1 1l4 4 4-4' fill='none' stroke='%231B2227' stroke-width='1.2'/%3E%3C/svg%3E"); background-repeat: no-repeat; background-position: right 2px center; text-overflow: ellipsis; }
.cv-bar-input:focus-visible { outline: 1px solid var(--focus); outline-offset: 3px; }
.cv-bar-input::-webkit-calendar-picker-indicator { opacity: .45; cursor: pointer; }
.cv-bar-dates { display: flex; align-items: center; gap: var(--space-2); font-family: var(--font-serif); font-size: 22px; }
.cv-bar-dates .cv-bar-input { width: auto; flex: 1 1 0; }
.cv-bar-field:focus-within { background: var(--snow); }
.cv-bk-band { background: var(--surface-raised); border-bottom: 1px solid var(--line); }
.cv-bk-band-inner { max-width: var(--column); margin: 0 auto; padding: var(--space-8) var(--gutter) var(--space-7); }
.cv-bk-band .cv-page-title { font-size: 48px; line-height: 54px; }
.cv-bk-summary { margin: var(--space-4) 0 var(--space-6); font-size: 19px; line-height: 30px; }
.cv-bk-band .cv-bar { box-shadow: none; border: 1px solid var(--line); }
.cv-bk-sec { max-width: var(--column); margin: 0 auto; padding: var(--space-8) var(--gutter) var(--space-9); }
.cv-bk-note { margin: 0 0 var(--space-6); padding: var(--space-4) var(--space-5); border-left: 1px solid var(--lantern); background: var(--surface-raised); }
.cv-bk-note.is-error { border-left-color: var(--ink); }
.cv-bk-list { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--line); }
.cv-bk-item { display: grid; grid-template-columns: 280px 1fr auto; gap: var(--space-7); align-items: center; padding: var(--space-6) 0; border-bottom: 1px solid var(--line); }
.cv-bk-item.is-unavailable { opacity: .55; }
.cv-bk-media { aspect-ratio: 4 / 3; background: var(--glacier); overflow: hidden; }
.cv-bk-media img { width: 100%; height: 100%; object-fit: cover; display: block; }
.cv-bk-title { font-family: var(--font-serif); font-weight: 500; font-size: 30px; line-height: 36px; margin: var(--space-2) 0 var(--space-2); }
.cv-bk-desc { margin: 0; color: var(--ink-muted); }
.cv-bk-tags { display: flex; flex-wrap: wrap; gap: var(--space-4); margin: var(--space-4) 0 0; padding: 0; list-style: none; color: var(--ink-muted); }
.cv-bk-price { text-align: right; min-width: 220px; }
.cv-bk-night { font-family: var(--font-serif); font-size: 32px; line-height: 36px; font-weight: 500; }
.cv-bk-total { margin: var(--space-2) 0 var(--space-4); color: var(--ink-muted); }
.cv-bk-total s { margin-right: var(--space-2); }
.cv-bk-total strong { color: var(--ink); font-weight: 500; }
.cv-bk-offer { display: inline-block; margin-bottom: var(--space-3); background: var(--lantern); color: var(--on-lantern); padding: 4px var(--space-2); border-radius: var(--radius-sm); }
.cv-bk-confirm { position: relative; background: var(--spruce); color: var(--on-spruce); padding: var(--space-8); }
.cv-bk-confirm::before { content: ""; position: absolute; inset: var(--space-4); border: 1px solid var(--lantern); pointer-events: none; }
.cv-bk-confirm h2 { font-family: var(--font-serif); font-weight: 500; font-size: 40px; line-height: 46px; margin: var(--space-3) 0 var(--space-5); }
.cv-bk-confirm dl { display: grid; grid-template-columns: repeat(4, 1fr); gap: var(--space-5); margin: 0 0 var(--space-6); padding: var(--space-5) 0; border-top: 1px solid rgba(247,244,239,.25); border-bottom: 1px solid rgba(247,244,239,.25); }
.cv-bk-confirm dt { opacity: .75; }
.cv-bk-confirm dd { margin: var(--space-1) 0 0; font-family: var(--font-serif); font-size: 24px; line-height: 30px; }
.cv-bk-confirm .cv-btn { border-color: var(--on-spruce); color: var(--on-spruce); position: relative; }
.cv-bk-confirm .cv-btn:hover { background: var(--on-spruce); color: var(--spruce); }
.cv-bk-actions { display: flex; align-items: center; gap: var(--space-6); flex-wrap: wrap; position: relative; }
.cv-bk-confirm .cv-bk-book { background: var(--on-spruce); color: var(--spruce); min-width: 200px; }
.cv-bk-confirm .cv-bk-book:hover { background: transparent; color: var(--on-spruce); }
.cv-bk-confirm .cv-btn-text { border-bottom-color: currentColor; }
.cv-bk-confirm .cv-btn-text:hover { background: none; color: var(--on-spruce); opacity: .75; }
@media (max-width: 900px) {
	.cv-bk-item { grid-template-columns: 1fr; gap: var(--space-4); }
	.cv-bk-price { text-align: left; }
	.cv-bk-confirm { padding: var(--space-7) var(--space-6); }
	.cv-bk-confirm dl { grid-template-columns: 1fr 1fr; }
}
CSS;
	wp_add_inline_style( 'corvane-site', $css );

	$js = <<<'JS'
document.querySelectorAll('form.cv-bar').forEach(function (form) {
	var a = form.querySelector('[name=arrival]'), d = form.querySelector('[name=departure]');
	if (!a || !d) return;
	var iso = function (dt) { return dt.toISOString().slice(0, 10); };
	var sync = function () {
		if (!a.value) return;
		var next = new Date(a.value + 'T00:00:00Z'); next.setUTCDate(next.getUTCDate() + 1);
		d.min = iso(next);
		if (!d.value || d.value <= a.value) { var five = new Date(a.value + 'T00:00:00Z'); five.setUTCDate(five.getUTCDate() + 5); d.value = iso(five); }
	};
	a.addEventListener('change', sync); sync();
	form.querySelectorAll('.cv-bar-field').forEach(function (f) {
		f.addEventListener('click', function (e) {
			var input = f.querySelector('input[type=date]');
			if (input && e.target === f && input.showPicker) { try { input.showPicker(); } catch (err) {} }
		});
	});
});
JS;
	wp_add_inline_script( 'corvane-site', $js );
}, 20 );
