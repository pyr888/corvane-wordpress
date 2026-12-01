<?php
/**
 * Hotel card (grid item).
 *
 * @var array $args { post: WP_Post }
 */
$hotel = $args['post'];
$meta  = corvane_hotel_meta( $hotel->ID );
?>
<li class="cv-card">
	<a class="cv-card-link" href="<?php echo esc_url( get_permalink( $hotel ) ); ?>">
		<div class="cv-card-media">
			<?php echo get_the_post_thumbnail( $hotel, 'corvane-card', array( 'sizes' => '(max-width: 900px) 100vw, 400px' ) ); ?>
		</div>
		<div class="cv-card-body">
			<div class="cv-label cv-muted"><?php echo esc_html( $meta['town'] . ' · ' . $meta['country'] ); ?></div>
			<h3 class="cv-card-title"><?php echo esc_html( get_the_title( $hotel ) ); ?></h3>
			<p class="cv-card-meta">
				<?php
				echo esc_html(
					sprintf(
						'%s %s · %s %s · %s %s',
						corvane_t( 'altitude' ),
						number_format_i18n( (int) $meta['altitude'] ) . ' m',
						corvane_t( 'to_lift' ),
						(int) $meta['lift_distance'] . ' m',
						(int) $meta['rooms'],
						mb_strtolower( corvane_t( 'rooms' ) )
					)
				);
				?>
			</p>
		</div>
	</a>
</li>
