<?php
/**
 * Seeds the Corvane Hotels WordPress site from seed/content.json.
 *
 * Run with WP-CLI (see bin/setup.sh):
 *   wp eval-file /seed/seed.php --user=admin
 *
 * Idempotent enough for a demo: it refuses to run twice unless you pass --reset
 * via the CORVANE_RESET=1 environment variable, in which case it deletes the
 * previous Corvane content first.
 */

if ( ! defined( 'WP_CLI' ) ) {
	exit( 'Run with WP-CLI.' );
}

require_once ABSPATH . 'wp-admin/includes/media.php';
require_once ABSPATH . 'wp-admin/includes/file.php';
require_once ABSPATH . 'wp-admin/includes/image.php';

$seed_dir = __DIR__;
$data     = json_decode( file_get_contents( $seed_dir . '/content.json' ), true );
if ( ! $data ) {
	WP_CLI::error( 'Could not read content.json' );
}
if ( ! function_exists( 'PLL' ) || ! function_exists( 'pll_set_post_language' ) ) {
	WP_CLI::error( 'Polylang must be active.' );
}

wp_set_current_user( 1 );
$langs = wp_list_pluck( $data['languages'], 'slug' );

// ---------------------------------------------------------------------------
// 0. Reset (optional) and site options
// ---------------------------------------------------------------------------
if ( get_option( 'corvane_seeded' ) && ! getenv( 'CORVANE_RESET' ) ) {
	WP_CLI::warning( 'Site already seeded. Run with CORVANE_RESET=1 to start again.' );
	return;
}
if ( getenv( 'CORVANE_RESET' ) ) {
	WP_CLI::log( 'Resetting previous content…' );
	foreach ( get_posts( array( 'post_type' => array( 'post', 'page', 'hotel', 'attachment', 'nav_menu_item' ), 'post_status' => 'any', 'numberposts' => -1, 'lang' => '', 'fields' => 'ids' ) ) as $id ) {
		wp_delete_post( $id, true );
	}
	foreach ( wp_get_nav_menus() as $menu ) {
		wp_delete_nav_menu( $menu->term_id );
	}
	foreach ( get_terms( array( 'taxonomy' => 'category', 'hide_empty' => false, 'lang' => '' ) ) as $term ) {
		if ( 'uncategorized' !== $term->slug ) {
			wp_delete_term( $term->term_id, 'category' );
		}
	}
}

update_option( 'blogname', $data['site']['title'] );
update_option( 'blogdescription', $data['site']['tagline'] );
update_option( 'timezone_string', 'Europe/Zurich' );
update_option( 'date_format', 'j F Y' );
update_option( 'time_format', 'H:i' );
update_option( 'start_of_week', 1 );
update_option( 'posts_per_page', 9 );
update_option( 'default_comment_status', 'closed' );
update_option( 'default_ping_status', 'closed' );
update_option( 'blog_public', 0 );
global $wp_rewrite;
$wp_rewrite->set_permalink_structure( '/%postname%/' );

// Default WordPress content.
foreach ( array( 'hello-world', 'sample-page', 'privacy-policy' ) as $slug ) {
	foreach ( get_posts( array( 'name' => $slug, 'post_type' => array( 'post', 'page' ), 'post_status' => 'any', 'numberposts' => 1, 'lang' => '' ) ) as $p ) {
		if ( ! get_post_meta( $p->ID, '_corvane_key', true ) ) {
			wp_delete_post( $p->ID, true );
		}
	}
}
delete_option( 'wp_page_for_privacy_policy' );

// ---------------------------------------------------------------------------
// 1. Polylang: languages and settings
// ---------------------------------------------------------------------------
$pll = PLL();
foreach ( $data['languages'] as $i => $l ) {
	if ( $pll->model->get_language( $l['slug'] ) ) {
		continue;
	}
	$args   = array(
		'name'       => $l['name'],
		'slug'       => $l['slug'],
		'locale'     => $l['locale'],
		'rtl'        => false,
		'term_group' => $i,
		'flag'       => $l['flag'],
	);
	$result = isset( $pll->model->languages ) && method_exists( $pll->model->languages, 'add' )
		? $pll->model->languages->add( $args )
		: $pll->model->add_language( $args );
	if ( is_wp_error( $result ) ) {
		WP_CLI::error( 'Polylang: ' . $result->get_error_message() );
	}
	WP_CLI::log( "Language added: {$l['name']}" );
}

$pll_options = array(
	'default_lang' => 'en',
	'force_lang'   => 1,       // Language from the directory name: /de/, /fr/…
	'hide_default' => true,    // No /en/ for English.
	'rewrite'      => true,    // /de/ rather than /language/de/.
	'browser'      => false,   // Don't redirect visitors based on their browser.
	'redirect_lang' => true,    // /de/ shows the German home page (no redirect to /de/startseite/).
	'media_support' => false,
	'post_types'   => array( 'hotel' ),
);
foreach ( $pll_options as $key => $value ) {
	$err = $pll->options->set( $key, $value );
	if ( is_wp_error( $err ) && $err->has_errors() ) {
		WP_CLI::warning( "Polylang option $key: " . $err->get_error_message() );
	}
}
$pll->options->save();
$pll->model->clean_languages_cache();

// ---------------------------------------------------------------------------
// 2. Authors
// ---------------------------------------------------------------------------
$authors = array();
foreach ( $data['authors'] as $a ) {
	$user = get_user_by( 'login', $a['login'] );
	$id   = $user ? $user->ID : wp_insert_user(
		array(
			'user_login'   => $a['login'],
			'user_pass'    => wp_generate_password( 24 ),
			'user_email'   => $a['email'],
			'display_name' => $a['name'],
			'first_name'   => $a['first'],
			'last_name'    => $a['last'],
			'nickname'     => $a['name'],
			'description'  => $a['bio'],
			'role'         => $a['role'],
		)
	);
	if ( is_wp_error( $id ) ) {
		WP_CLI::error( $id->get_error_message() );
	}
	$authors[ $a['key'] ] = $id;
}
WP_CLI::log( 'Authors: ' . count( $authors ) );

// ---------------------------------------------------------------------------
// 3. Media library
// ---------------------------------------------------------------------------
$images = array();
foreach ( $data['images'] as $file => $meta ) {
	$src = $seed_dir . '/images/' . $file;
	if ( ! file_exists( $src ) ) {
		WP_CLI::warning( "Missing image $file" );
		continue;
	}
	$tmp = wp_tempnam( $file );
	copy( $src, $tmp );
	$id = media_handle_sideload( array( 'name' => $file, 'tmp_name' => $tmp ), 0, $meta['title'] );
	if ( is_wp_error( $id ) ) {
		WP_CLI::warning( "$file: " . $id->get_error_message() );
		continue;
	}
	update_post_meta( $id, '_wp_attachment_image_alt', $meta['alt'] );
	$images[ $file ] = $id;
}
WP_CLI::log( 'Images: ' . count( $images ) );

// ---------------------------------------------------------------------------
// 4. Categories (one term per language, linked as translations)
// ---------------------------------------------------------------------------
$categories = array();
foreach ( $data['categories'] as $c ) {
	$group = array();
	foreach ( $langs as $lang ) {
		$existing = get_term_by( 'slug', $c['slug'][ $lang ], 'category' );
		$term_id  = $existing ? $existing->term_id : 0;
		if ( ! $term_id ) {
			$t = wp_insert_term( $c['name'][ $lang ], 'category', array( 'slug' => $c['slug'][ $lang ] ) );
			if ( is_wp_error( $t ) ) {
				WP_CLI::error( $t->get_error_message() );
			}
			$term_id = $t['term_id'];
		}
		pll_set_term_language( $term_id, $lang );
		$group[ $lang ] = $term_id;
	}
	pll_save_term_translations( $group );
	$categories[ $c['key'] ] = $group;
}

// ---------------------------------------------------------------------------
// 5. Documents: create everything first (so permalinks exist), content second.
// ---------------------------------------------------------------------------
$docs = array(); // [type][key][lang] => post ID

$create = function ( string $type, array $item, string $lang, array $t ) use ( &$docs, $images, $authors, $categories ) {
	$postarr = array(
		'post_type'    => $type,
		'post_status'  => 'publish',
		'post_title'   => $t['title'],
		'post_name'    => $t['slug'],
		'post_excerpt' => $t['excerpt'] ?? '',
		'post_content' => '',
		'menu_order'   => $item['order'] ?? 0,
		'post_author'  => isset( $item['author'] ) ? $authors[ $item['author'] ] : 1,
	);
	if ( ! empty( $item['date'] ) ) {
		$postarr['post_date'] = $item['date'];
	}
	$id = wp_insert_post( $postarr, true );
	if ( is_wp_error( $id ) ) {
		WP_CLI::error( "$type {$item['key']} ($lang): " . $id->get_error_message() );
	}
	pll_set_post_language( $id, $lang );
	update_post_meta( $id, '_corvane_key', $item['key'] );

	if ( ! empty( $item['image'] ) && isset( $images[ $item['image'] ] ) ) {
		set_post_thumbnail( $id, $images[ $item['image'] ] );
	}
	foreach ( ( $item['meta'] ?? array() ) as $k => $v ) {
		update_post_meta( $id, $k, $v );
	}
	foreach ( ( $t['meta'] ?? array() ) as $k => $v ) {
		update_post_meta( $id, $k, $v );
	}
	if ( 'post' === $type && ! empty( $item['category'] ) ) {
		wp_set_post_categories( $id, array( $categories[ $item['category'] ][ $lang ] ) );
	}
	$docs[ $type ][ $item['key'] ][ $lang ] = $id;
	return $id;
};

foreach ( array( 'hotel' => 'hotels', 'page' => 'pages', 'post' => 'posts' ) as $type => $key ) {
	foreach ( $data[ $key ] as $item ) {
		foreach ( $langs as $lang ) {
			$create( $type, $item, $lang, $item['translations'][ $lang ] );
		}
		pll_save_post_translations( $docs[ $type ][ $item['key'] ] );
	}
	WP_CLI::log( ucfirst( $key ) . ': ' . count( $data[ $key ] ) . ' × ' . count( $langs ) . ' languages' );
}

// Front page and posts page (Polylang picks the translations).
update_option( 'show_on_front', 'page' );
update_option( 'page_on_front', $docs['page']['home']['en'] );
update_option( 'page_for_posts', $docs['page']['journal']['en'] );

flush_rewrite_rules( false );
$pll->model->clean_languages_cache();

// URL helpers, per language.
$home_url = function ( string $lang ) {
	return 'en' === $lang ? home_url( '/' ) : home_url( '/' . $lang . '/' );
};
$resolve  = function ( string $value, string $lang ) use ( &$docs, $home_url ) {
	if ( '@hotels' === $value ) {
		return $home_url( $lang ) . 'hotels/';
	}
	if ( preg_match( '/^@(page|hotel|post):([a-z0-9-]+)(#.*)?$/', $value, $m ) ) {
		$id = $docs[ $m[1] ][ $m[2] ][ $lang ] ?? 0;
		return $id ? get_permalink( $id ) . ( $m[3] ?? '' ) : '';
	}
	return $value;
};

// Section blocks → serialized block markup.
$to_blocks = function ( array $blocks, string $lang ) use ( $images, $resolve ) {
	$out = array();
	foreach ( $blocks as $b ) {
		$attrs = $b['attrs'];
		if ( isset( $attrs['image'] ) ) {
			$attrs = array( 'imageId' => $images[ $attrs['image'] ] ?? 0 ) + $attrs;
			unset( $attrs['image'] );
			// Keep imageId next to imageAlt for readability.
		}
		foreach ( $attrs as $k => $v ) {
			if ( is_string( $v ) && str_starts_with( $v, '@' ) ) {
				$attrs[ $k ] = $resolve( $v, $lang );
			}
		}
		$out[] = serialize_block(
			array(
				'blockName'    => $b['name'],
				'attrs'        => $attrs,
				'innerBlocks'  => array(),
				'innerHTML'    => '',
				'innerContent' => array(),
			)
		);
	}
	return implode( "\n\n", $out );
};

foreach ( array( 'hotel' => 'hotels', 'page' => 'pages', 'post' => 'posts' ) as $type => $key ) {
	foreach ( $data[ $key ] as $item ) {
		foreach ( $langs as $lang ) {
			$t       = $item['translations'][ $lang ];
			$content = isset( $t['blocks'] ) ? $to_blocks( $t['blocks'], $lang ) : ( $t['html'] ?? '' );
			wp_update_post(
				array(
					'ID'           => $docs[ $type ][ $item['key'] ][ $lang ],
					'post_content' => wp_slash( $content ), // wp_update_post() unslashes: keep JSON escapes (\n) intact.
				)
			);
		}
	}
}
WP_CLI::log( 'Content written.' );

// ---------------------------------------------------------------------------
// 6. Menus, one per language and location, assigned through Polylang
// ---------------------------------------------------------------------------
$nav_menus = array();
foreach ( $data['menus'] as $location => $items ) {
	foreach ( $langs as $lang ) {
		$name    = ( 'primary' === $location ? 'Main' : 'Footer' ) . ' (' . strtoupper( $lang ) . ')';
		$menu_id = wp_create_nav_menu( $name );
		if ( is_wp_error( $menu_id ) ) {
			$menu_id = wp_get_nav_menu_object( $name )->term_id;
		}
		foreach ( $items as $pos => $mi ) {
			if ( 'hotels' === $mi['type'] ) {
				wp_update_nav_menu_item(
					$menu_id,
					0,
					array(
						'menu-item-title'    => $mi['label'][ $lang ],
						'menu-item-type'     => 'post_type_archive',
						'menu-item-object'   => 'hotel',
						'menu-item-url'      => $home_url( $lang ) . 'hotels/',
						'menu-item-status'   => 'publish',
						'menu-item-position' => $pos + 1,
					)
				);
			} else {
				$page_id = $docs['page'][ $mi['key'] ][ $lang ];
				wp_update_nav_menu_item(
					$menu_id,
					0,
					array(
						'menu-item-object-id' => $page_id,
						'menu-item-object'    => 'page',
						'menu-item-type'      => 'post_type',
						'menu-item-status'    => 'publish',
						'menu-item-position'  => $pos + 1,
					)
				);
			}
		}
		$nav_menus[ $location ][ $lang ] = $menu_id;
	}
}
$theme = get_stylesheet();
$err   = $pll->options->set( 'nav_menus', array( $theme => $nav_menus ) );
if ( is_wp_error( $err ) && $err->has_errors() ) {
	WP_CLI::warning( 'Polylang nav menus: ' . $err->get_error_message() );
}
$pll->options->save();
set_theme_mod( 'nav_menu_locations', array( 'primary' => $nav_menus['primary']['en'], 'footer' => $nav_menus['footer']['en'] ) );
WP_CLI::log( 'Menus: ' . count( $nav_menus ) . ' locations × ' . count( $langs ) . ' languages' );

// Polylang caches each language's URLs; rebuild them now that permalinks are on.
delete_transient( 'pll_languages_list' );
$pll->model->clean_languages_cache();
flush_rewrite_rules( false );
update_option( 'corvane_seeded', gmdate( 'c' ) );
WP_CLI::success( 'Corvane Hotels is ready.' );
