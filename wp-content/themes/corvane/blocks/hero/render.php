<?php
/**
 * Hero: full-width photo, eyebrow, title, lead and the booking bar.
 *
 * @var array $attributes
 */
$a = $attributes;
?>
<div <?php echo corvane_block_wrapper( 'cv-hero-wrap' . ( empty( $a['showBookingBar'] ) ? ' no-bar' : '' ) ); ?>>
	<section class="cv-hero">
		<div class="cv-hero-media">
			<?php
			echo corvane_image(
				$a['imageId'],
				'corvane-hero',
				array(
					'alt'           => $a['imageAlt'],
					'loading'       => 'eager',
					'fetchpriority' => 'high',
					'sizes'         => '100vw',
				)
			);
			?>
			<div class="cv-hero-shade"></div>
		</div>
		<div class="cv-hero-copy">
			<?php if ( $a['eyebrow'] ) : ?>
				<div class="cv-label"><?php echo esc_html( $a['eyebrow'] ); ?></div>
			<?php endif; ?>
			<h1 class="cv-hero-title"><?php echo esc_html( $a['title'] ); ?></h1>
			<?php if ( $a['lead'] ) : ?>
				<p class="cv-hero-lead"><?php echo esc_html( $a['lead'] ); ?></p>
			<?php endif; ?>
		</div>
	</section>
	<?php if ( ! empty( $a['showBookingBar'] ) ) : ?>
		<div class="cv-hero-bar">
			<?php echo corvane_booking_form( (string) $a['destination'] ); // phpcs:ignore WordPress.Security.EscapeOutput ?>
		</div>
	<?php endif; ?>
</div>
