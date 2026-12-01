<?php
/**
 * Custom post type: hotel.
 */

defined( 'ABSPATH' ) || exit;

add_action( 'init', function () {
	register_post_type(
		'hotel',
		array(
			'labels'        => array(
				'name'          => 'Hotels',
				'singular_name' => 'Hotel',
				'add_new_item'  => 'Add new hotel',
				'edit_item'     => 'Edit hotel',
				'all_items'     => 'All hotels',
				'menu_name'     => 'Hotels',
			),
			'public'        => true,
			'has_archive'   => 'hotels',
			'rewrite'       => array( 'slug' => 'hotels', 'with_front' => false ),
			'menu_icon'     => 'dashicons-building',
			'menu_position' => 5,
			'show_in_rest'  => true,
			'supports'      => array( 'title', 'editor', 'thumbnail', 'excerpt', 'custom-fields', 'revisions', 'page-attributes' ),
			'template'      => array(
				array( 'corvane/hero' ),
				array( 'corvane/hotel-facts' ),
				array( 'corvane/text-image' ),
				array( 'corvane/text-image', array( 'flipped' => true ) ),
				array( 'corvane/cta' ),
			),
		)
	);

	// Structured hotel data, used by the hotel grid and the booking bar.
	$hotel_meta = array(
		'town'          => array( 'type' => 'string', 'description' => 'Town (e.g. Zermatt)' ),
		'country'       => array( 'type' => 'string', 'description' => 'Country, in the language of the post' ),
		'altitude'      => array( 'type' => 'integer', 'description' => 'Altitude in metres' ),
		'lift_distance' => array( 'type' => 'integer', 'description' => 'Walking distance to the nearest lift, in metres' ),
		'rooms'         => array( 'type' => 'integer', 'description' => 'Number of rooms' ),
		'season'        => array( 'type' => 'string', 'description' => 'Winter season, formatted for display' ),
		'booking_code'  => array( 'type' => 'string', 'description' => 'Property code in the booking engine' ),
	);
	foreach ( $hotel_meta as $key => $args ) {
		register_post_meta(
			'hotel',
			$key,
			array_merge(
				$args,
				array(
					'single'        => true,
					'show_in_rest'  => true,
					'auth_callback' => fn() => current_user_can( 'edit_posts' ),
				)
			)
		);
	}

	// SEO description on every content type.
	foreach ( array( 'post', 'page', 'hotel' ) as $type ) {
		register_post_meta(
			$type,
			'meta_description',
			array(
				'type'          => 'string',
				'single'        => true,
				'show_in_rest'  => true,
				'auth_callback' => fn() => current_user_can( 'edit_posts' ),
			)
		);
	}
} );

// Hotels archive: all hotels, in menu order.
add_action( 'pre_get_posts', function ( WP_Query $q ) {
	if ( ! is_admin() && $q->is_main_query() && $q->is_post_type_archive( 'hotel' ) ) {
		$q->set( 'posts_per_page', -1 );
		$q->set( 'orderby', array( 'menu_order' => 'ASC', 'title' => 'ASC' ) );
	}
} );

// Show town and country in the admin list.
add_filter( 'manage_hotel_posts_columns', function ( $cols ) {
	$new = array();
	foreach ( $cols as $k => $v ) {
		$new[ $k ] = $v;
		if ( 'title' === $k ) {
			$new['town']  = 'Town';
			$new['rooms'] = 'Rooms';
		}
	}
	return $new;
} );
add_action( 'manage_hotel_posts_custom_column', function ( $col, $post_id ) {
	if ( in_array( $col, array( 'town', 'rooms' ), true ) ) {
		echo esc_html( get_post_meta( $post_id, $col, true ) );
		if ( 'town' === $col ) {
			echo ', ' . esc_html( get_post_meta( $post_id, 'country', true ) );
		}
	}
}, 10, 2 );

// Menu highlighting: WordPress marks the journal (posts page) as the parent of
// every single item, hotels included. Point hotels at the Hotels item instead.
add_filter( 'nav_menu_css_class', function ( $classes, $item ) {
	if ( is_singular( 'hotel' ) || is_post_type_archive( 'hotel' ) ) {
		$classes = array_diff( $classes, array( 'current_page_parent' ) );
		if ( 'post_type_archive' === $item->type && 'hotel' === $item->object ) {
			$classes[] = 'current-menu-item';
		}
	}
	return $classes;
}, 10, 2 );
