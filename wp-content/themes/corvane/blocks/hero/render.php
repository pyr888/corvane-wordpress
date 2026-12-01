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
			<form class="cv-bar" role="search" action="<?php echo esc_url( corvane_hotels_url() ); ?>" aria-label="<?php echo esc_attr( corvane_t( 'check_rates' ) ); ?>">
				<div class="cv-bar-field">
					<span class="cv-label"><?php corvane_e( 'destination' ); ?></span>
					<span class="cv-bar-value"><?php echo esc_html( $a['destination'] ?: corvane_t( 'any_hotel' ) ); ?></span>
				</div>
				<div class="cv-bar-field">
					<span class="cv-label"><?php corvane_e( 'dates' ); ?></span>
					<span class="cv-bar-value"><?php corvane_e( 'dates_value' ); ?></span>
				</div>
				<div class="cv-bar-field">
					<span class="cv-label"><?php corvane_e( 'guests' ); ?></span>
					<span class="cv-bar-value"><?php corvane_e( 'guests_value' ); ?></span>
				</div>
				<button type="submit" class="cv-btn cv-btn-solid"><?php corvane_e( 'check_rates' ); ?></button>
			</form>
		</div>
	<?php endif; ?>
</div>
