<?php
/**
 * REST API: language data for hotels, pages and posts.
 *
 * Polylang (free) doesn't expose languages over REST, so the theme adds:
 * - a `lang` field and a `translations` map ({ "de": 123, "fr": 456 … }) on each document
 * - a `?lang=xx` filter on collection endpoints
 */

defined( 'ABSPATH' ) || exit;

add_action( 'rest_api_init', function () {
	if ( ! function_exists( 'pll_get_post_language' ) ) {
		return;
	}
	foreach ( array( 'hotel', 'page', 'post' ) as $type ) {
		register_rest_field(
			$type,
			'lang',
			array(
				'get_callback' => fn( $obj ) => pll_get_post_language( $obj['id'] ),
				'schema'       => array( 'type' => 'string', 'description' => 'Language slug (Polylang)' ),
			)
		);
		register_rest_field(
			$type,
			'translations',
			array(
				'get_callback' => fn( $obj ) => (object) pll_get_post_translations( $obj['id'] ),
				'schema'       => array( 'type' => 'object', 'description' => 'Post IDs of each translation, by language' ),
			)
		);
		add_filter(
			"rest_{$type}_query",
			function ( $args, $request ) {
				$lang = $request->get_param( 'lang' );
				$args['lang'] = $lang ? sanitize_key( $lang ) : ''; // '' = all languages
				return $args;
			},
			10,
			2
		);
	}
	register_rest_field(
		'category',
		'lang',
		array( 'get_callback' => fn( $obj ) => pll_get_term_language( $obj['id'] ) )
	);
} );
