<?php
/**
 * Corvane Hotels theme.
 *
 * - Custom post type `hotel` with structured meta (town, country, altitude…)
 * - Page sections as dynamic Gutenberg blocks (see /blocks)
 * - Multilingual with Polylang (en, de, fr, it, es, nl)
 */

defined( 'ABSPATH' ) || exit;

define( 'CORVANE_VERSION', '2.4.1' );
define( 'CORVANE_DIR', get_template_directory() );
define( 'CORVANE_URI', get_template_directory_uri() );

require CORVANE_DIR . '/inc/i18n.php';
require CORVANE_DIR . '/inc/helpers.php';
require CORVANE_DIR . '/inc/post-types.php';
require CORVANE_DIR . '/inc/blocks.php';
require CORVANE_DIR . '/inc/rest.php';
require CORVANE_DIR . '/inc/booking.php';

add_action( 'after_setup_theme', function () {
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'html5', array( 'search-form', 'gallery', 'caption', 'style', 'script' ) );
	add_theme_support( 'editor-styles' );
	add_theme_support( 'align-wide' );
	add_theme_support( 'responsive-embeds' );
	add_editor_style( array( 'assets/css/tokens.css', 'assets/css/site.css', 'assets/css/editor.css' ) );

	add_image_size( 'corvane-hero', 2400, 1350, true );
	add_image_size( 'corvane-portrait', 960, 1200, true );
	add_image_size( 'corvane-card', 800, 600, true );

	register_nav_menus(
		array(
			'primary' => __( 'Main navigation', 'corvane' ),
			'footer'  => __( 'Footer links', 'corvane' ),
		)
	);
} );

add_action( 'wp_enqueue_scripts', function () {
	wp_enqueue_style( 'corvane-tokens', CORVANE_URI . '/assets/css/tokens.css', array(), CORVANE_VERSION );
	wp_enqueue_style( 'corvane-site', CORVANE_URI . '/assets/css/site.css', array( 'corvane-tokens' ), CORVANE_VERSION );
	wp_enqueue_script( 'corvane-site', CORVANE_URI . '/assets/js/site.js', array(), CORVANE_VERSION, array( 'in_footer' => true, 'strategy' => 'defer' ) );
} );

// Preload the two fonts used above the fold.
add_action( 'wp_head', function () {
	foreach ( array( 'cormorant-garamond-latin-500-normal', 'jost-latin-500-normal' ) as $font ) {
		printf( '<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' . "\n", esc_url( CORVANE_URI . '/assets/fonts/' . $font . '.woff2' ) );
	}
	printf( '<link rel="icon" href="%s" type="image/svg+xml">' . "\n", esc_url( CORVANE_URI . '/assets/logo/corvane-monogram.svg' ) );
}, 1 );

// Meta description: excerpt if set, otherwise the site tagline.
add_action( 'wp_head', function () {
	$desc = '';
	if ( is_singular() ) {
		$desc = get_post_meta( get_the_ID(), 'meta_description', true ) ?: get_the_excerpt();
	}
	if ( ! $desc ) {
		$desc = get_bloginfo( 'description' );
	}
	if ( $desc ) {
		printf( '<meta name="description" content="%s">' . "\n", esc_attr( wp_strip_all_tags( $desc ) ) );
	}
}, 2 );

add_filter( 'excerpt_length', fn() => 28 );
add_filter( 'excerpt_more', fn() => '…' );

// Body class for the current language (handy for type tweaks, e.g. long German words).
add_filter( 'body_class', function ( $classes ) {
	$classes[] = 'lang-' . corvane_lang();
	return $classes;
} );
