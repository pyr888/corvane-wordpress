<?php
/**
 * Template helpers.
 */

defined( 'ABSPATH' ) || exit;

/** Inline Corvane wordmark or monogram, drawn in currentColor. */
function corvane_logo( string $variant = 'wordmark', int $height = 44 ): string {
	static $cache = array();
	$file = 'wordmark' === $variant ? 'wordmark-inline.svg' : 'corvane-monogram.svg';
	if ( ! isset( $cache[ $file ] ) ) {
		$svg = file_get_contents( CORVANE_DIR . '/assets/logo/' . $file ); // phpcs:ignore WordPress.WP.AlternativeFunctions
		if ( 'monogram' === $variant ) {
			$svg = str_replace( array( '#1B2227', ' xmlns="http://www.w3.org/2000/svg"' ), array( 'currentColor', '' ), $svg );
		}
		$cache[ $file ] = $svg;
	}
	return sprintf( '<span class="cv-logo" style="height:%dpx">%s</span>', $height, $cache[ $file ] );
}

/** URL of the hotels archive in the current language. */
function corvane_hotels_url(): string {
	$url = get_post_type_archive_link( 'hotel' );
	return $url ?: home_url( '/' );
}

/** Image tag for an attachment, with sensible defaults. */
function corvane_image( $attachment_id, string $size = 'large', array $attr = array() ): string {
	$attachment_id = (int) $attachment_id;
	if ( ! $attachment_id ) {
		return '';
	}
	return wp_get_attachment_image( $attachment_id, $size, false, $attr );
}

/** Rough reading time in minutes. */
function corvane_reading_time( $post = null ): int {
	$words = str_word_count( wp_strip_all_tags( get_post_field( 'post_content', $post ) ) );
	return max( 1, (int) ceil( $words / 200 ) );
}

/** Localised date, e.g. "12 January" / "12. Januar". */
function corvane_date( $post = null ): string {
	return get_the_date( 'de' === corvane_lang() ? 'j. F Y' : 'j F Y', $post );
}

/** Button markup matching the design system. */
function corvane_button( string $label, string $url = '', string $variant = 'outline', string $extra = '' ): string {
	if ( '' === $label ) {
		return '';
	}
	$class = trim( 'cv-btn cv-btn-' . $variant . ' ' . $extra );
	if ( $url ) {
		return sprintf( '<a class="%s" href="%s">%s</a>', esc_attr( $class ), esc_url( $url ), esc_html( $label ) );
	}
	return sprintf( '<button type="button" class="%s">%s</button>', esc_attr( $class ), esc_html( $label ) );
}

/** Languages for the switcher: [ slug, name, url, current ]. */
function corvane_languages(): array {
	if ( ! function_exists( 'pll_the_languages' ) ) {
		return array( array( 'slug' => 'en', 'name' => 'English', 'url' => home_url( '/' ), 'current' => true ) );
	}
	$raw = pll_the_languages( array( 'raw' => 1, 'hide_if_no_translation' => 0, 'hide_current' => 0 ) );
	$out = array();
	foreach ( (array) $raw as $l ) {
		$out[] = array(
			'slug'    => $l['slug'],
			'name'    => $l['name'],
			'url'     => $l['url'],
			'current' => ! empty( $l['current_lang'] ),
		);
	}
	return $out;
}

/** Hotel meta with defaults. */
function corvane_hotel_meta( int $post_id ): array {
	$keys = array( 'town', 'country', 'altitude', 'lift_distance', 'rooms', 'season' );
	$meta = array();
	foreach ( $keys as $key ) {
		$meta[ $key ] = (string) get_post_meta( $post_id, $key, true );
	}
	return $meta;
}
