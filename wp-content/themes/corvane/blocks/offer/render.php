<?php
/**
 * Offer: seasonal offer panel (spruce, with a lantern hairline frame).
 *
 * @var array $attributes
 */
$a = $attributes;
?>
<section <?php echo corvane_block_wrapper( 'cv-offer-sec' ); ?>>
	<div class="cv-offer">
		<div>
			<?php if ( $a['badge'] ) : ?>
				<span class="cv-offer-badge cv-label"><?php echo esc_html( $a['badge'] ); ?></span>
			<?php endif; ?>
			<h2 class="cv-offer-title"><?php echo esc_html( $a['headline'] ); ?></h2>
		</div>
		<div>
			<div class="cv-offer-terms"><?php echo wp_kses_post( wpautop( $a['terms'] ) ); ?></div>
			<?php echo corvane_button( $a['buttonLabel'], $a['buttonUrl'], 'outline' ); ?>
		</div>
	</div>
</section>
