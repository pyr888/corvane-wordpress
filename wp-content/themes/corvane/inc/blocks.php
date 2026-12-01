<?php
/**
 * Corvane page sections, registered as dynamic Gutenberg blocks.
 *
 * Each block lives in /blocks/<name>/ with a block.json and a render.php.
 * Content is stored as block attributes in post_content, e.g.
 * <!-- wp:corvane/hero {"eyebrow":"Zermatt · Switzerland","title":"Corvane Zermatt",...} /-->
 */

defined( 'ABSPATH' ) || exit;

const CORVANE_BLOCKS = array( 'hero', 'hotel-facts', 'offer', 'text-image', 'cta', 'hotel-grid', 'latest-posts' );

add_action( 'init', function () {
	wp_register_script(
		'corvane-blocks-editor',
		CORVANE_URI . '/assets/js/editor.js',
		array( 'wp-blocks', 'wp-element', 'wp-block-editor', 'wp-components', 'wp-server-side-render', 'wp-i18n', 'wp-data' ),
		CORVANE_VERSION,
		true
	);

	foreach ( CORVANE_BLOCKS as $name ) {
		register_block_type( CORVANE_DIR . '/blocks/' . $name );
	}
} );

// Own category in the block inserter.
add_filter( 'block_categories_all', function ( $categories ) {
	array_unshift( $categories, array( 'slug' => 'corvane', 'title' => 'Corvane sections' ) );
	return $categories;
} );

// Only Corvane sections on hotels and pages; core text blocks stay available for the journal.
add_filter( 'allowed_block_types_all', function ( $allowed, $context ) {
	$post = $context->post ?? null;
	if ( ! $post ) {
		return $allowed;
	}
	$corvane = array_map( fn( $n ) => 'corvane/' . $n, CORVANE_BLOCKS );
	$text    = array( 'core/paragraph', 'core/heading', 'core/list', 'core/list-item', 'core/quote', 'core/image', 'core/separator' );
	if ( 'hotel' === $post->post_type ) {
		return array_values( array_diff( $corvane, array( 'corvane/hotel-grid', 'corvane/latest-posts' ) ) );
	}
	if ( 'page' === $post->post_type ) {
		return array_merge( $corvane, $text );
	}
	return $text;
}, 10, 2 );

// Front-end styles in the editor iframe too.
add_action( 'enqueue_block_assets', function () {
	if ( is_admin() ) {
		wp_enqueue_style( 'corvane-tokens', CORVANE_URI . '/assets/css/tokens.css', array(), CORVANE_VERSION );
		wp_enqueue_style( 'corvane-site', CORVANE_URI . '/assets/css/site.css', array( 'corvane-tokens' ), CORVANE_VERSION );
		wp_enqueue_style( 'corvane-editor', CORVANE_URI . '/assets/css/editor.css', array( 'corvane-site' ), CORVANE_VERSION );
	}
} );

/** Wrapper attributes for a section block (keeps anchors and custom classes). */
function corvane_block_wrapper( string $class, array $extra = array() ): string {
	return get_block_wrapper_attributes( array_merge( array( 'class' => $class ), $extra ) );
}
