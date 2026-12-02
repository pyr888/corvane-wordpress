<?php
/**
 * Adds the legacy journal: 30 articles (53 documents) from seed/blog.json.
 *
 *   wp eval-file /seed/seed-blog.php --user=admin
 *
 * Runs once (option corvane_blog_seeded). Safe to call on every boot.
 * Set CORVANE_BLOG_RESET=1 to delete these articles and add them again.
 */

if ( ! defined( 'WP_CLI' ) ) {
	exit( 'Run with WP-CLI.' );
}
if ( ! function_exists( 'pll_set_post_language' ) ) {
	WP_CLI::warning( 'Polylang is not active: skipping the journal.' );
	return;
}

global $wpdb;
$data = json_decode( file_get_contents( __DIR__ . '/blog.json' ), true );
if ( ! $data ) {
	WP_CLI::error( 'Could not read blog.json' );
}

if ( getenv( 'CORVANE_BLOG_RESET' ) ) {
	$ids = $wpdb->get_col( "SELECT post_id FROM {$wpdb->postmeta} WHERE meta_key = '_corvane_blog_key'" );
	foreach ( $ids as $id ) {
		wp_delete_post( (int) $id, true );
	}
	delete_option( 'corvane_blog_seeded' );
	WP_CLI::log( 'Journal reset: ' . count( $ids ) . ' documents deleted.' );
}
if ( get_option( 'corvane_blog_seeded' ) ) {
	WP_CLI::log( 'Journal already seeded.' );
	return;
}

wp_set_current_user( 1 );

// Authors ---------------------------------------------------------------------
$authors = array();
foreach ( array( 'tomas' => 'tomas.ferreira', 'hanna' => 'hanna.vogel', 'claire' => 'claire.dubois' ) as $key => $login ) {
	$u = get_user_by( 'login', $login );
	$authors[ $key ] = $u ? $u->ID : 1;
}
foreach ( $data['authors'] as $a ) {
	if ( 'admin' === $a['key'] ) {
		$authors['admin'] = 1;
		continue;
	}
	$u  = get_user_by( 'login', $a['login'] );
	$id = $u ? $u->ID : wp_insert_user(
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
	$authors[ $a['key'] ] = is_wp_error( $id ) ? 1 : $id;
}

// Images ----------------------------------------------------------------------
$image_id = function ( string $file ) use ( $wpdb ): int {
	static $cache = array();
	if ( ! isset( $cache[ $file ] ) ) {
		$cache[ $file ] = (int) $wpdb->get_var(
			$wpdb->prepare( "SELECT post_id FROM {$wpdb->postmeta} WHERE meta_key = '_wp_attached_file' AND meta_value LIKE %s ORDER BY post_id LIMIT 1", '%' . $wpdb->esc_like( $file ) )
		);
	}
	return $cache[ $file ];
};

// Terms -------------------------------------------------------------------------
$term = function ( string $taxonomy, string $name, string $slug, string $lang ): int {
	$found = term_exists( $slug, $taxonomy );
	if ( $found ) {
		return (int) $found['term_id'];
	}
	$t = wp_insert_term( $name, $taxonomy, array( 'slug' => $slug ) );
	if ( is_wp_error( $t ) ) {
		$existing = $t->get_error_data( 'term_exists' );
		return $existing ? (int) $existing : 0;
	}
	pll_set_term_language( $t['term_id'], $lang );
	return (int) $t['term_id'];
};

// Posts -------------------------------------------------------------------------
$count = 0;
foreach ( $data['posts'] as $item ) {
	$group = array();
	foreach ( $item['tr'] as $lang => $t ) {
		$content = preg_replace_callback(
			'/%%IMG(ID|URL):([^%]+)%%/',
			function ( $m ) use ( $image_id ) {
				$id = $image_id( $m[2] );
				return 'ID' === $m[1] ? (string) $id : (string) wp_get_attachment_image_url( $id, 'large' );
			},
			$t['body']
		);
		$status = 'trash' === $item['status'] ? 'publish' : $item['status'];
		$postarr = array(
			'post_type'    => 'post',
			'post_status'  => $status,
			'post_title'   => $t['title'],
			'post_content' => wp_slash( $content ),
			'post_excerpt' => $t['excerpt'] ?? '',
			'post_author'  => $authors[ $item['author'] ] ?? 1,
			'post_date'    => $item['date'],
		);
		if ( ! empty( $t['slug'] ) ) {
			$postarr['post_name'] = $t['slug'];
		}
		$id = wp_insert_post( $postarr, true );
		if ( is_wp_error( $id ) ) {
			WP_CLI::warning( "{$item['key']} ($lang): " . $id->get_error_message() );
			continue;
		}
		pll_set_post_language( $id, $lang );
		update_post_meta( $id, '_corvane_blog_key', $item['key'] );

		$cat_ids = array();
		foreach ( ( $item['cats'][ $lang ] ?? array() ) as $ck ) {
			list( $name, $slug ) = $data['categories'][ $ck ];
			$cat_ids[]           = $term( 'category', $name, $slug, $lang );
		}
		if ( $cat_ids ) {
			wp_set_post_categories( $id, array_filter( $cat_ids ) );
		}
		$tag_ids = array();
		foreach ( ( $item['tags'][ $lang ] ?? array() ) as $tag ) {
			$slug      = sanitize_title( $tag ) . ( 'en' === $lang ? '' : '-' . $lang );
			$tag_ids[] = $term( 'post_tag', $tag, $slug, $lang );
		}
		if ( $tag_ids ) {
			wp_set_post_terms( $id, array_filter( $tag_ids ), 'post_tag' );
		}
		if ( ! empty( $item['image'] ) && $image_id( $item['image'] ) ) {
			set_post_thumbnail( $id, $image_id( $item['image'] ) );
		}
		foreach ( ( $item['meta'] ?? array() ) as $k => $v ) {
			update_post_meta( $id, $k, $v );
		}
		if ( 'en' === $lang || 1 === count( $item['tr'] ) ) {
			if ( ! empty( $item['sticky'] ) ) {
				stick_post( $id );
			}
			foreach ( ( $item['comments'] ?? array() ) as $i => $c ) {
				wp_insert_comment(
					array(
						'comment_post_ID'      => $id,
						'comment_author'       => $c[0],
						'comment_author_email' => $c[1],
						'comment_content'      => $c[2],
						'comment_approved'     => $c[3],
						'comment_date'         => gmdate( 'Y-m-d H:i:s', strtotime( $item['date'] ) + DAY_IN_SECONDS * ( $i + 1 ) ),
					)
				);
			}
		}
		if ( 'trash' === $item['status'] ) {
			wp_trash_post( $id );
		}
		$group[ $lang ] = $id;
		$count++;
	}
	if ( count( $group ) > 1 && ( $item['link_translations'] ?? true ) ) {
		pll_save_post_translations( $group );
	}
}

update_option( 'corvane_blog_seeded', gmdate( 'c' ) );
WP_CLI::success( "Journal: {$count} documents added (" . count( $data['posts'] ) . ' articles).' );
