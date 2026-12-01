<?php
/**
 * Text and image: portrait photo beside eyebrow, heading, body and a text button.
 *
 * @var array $attributes
 */
$a = $attributes;
?>
<section <?php echo corvane_block_wrapper( 'cv-ti' . ( $a['flipped'] ? ' is-flipped' : '' ) ); ?>>
	<div class="cv-ti-media">
		<?php echo corvane_image( $a['imageId'], 'corvane-portrait', array( 'alt' => $a['imageAlt'], 'sizes' => '(max-width: 900px) 100vw, 552px' ) ); ?>
	</div>
	<div class="cv-ti-copy">
		<?php if ( $a['eyebrow'] ) : ?>
			<div class="cv-label"><?php echo esc_html( $a['eyebrow'] ); ?></div>
		<?php endif; ?>
		<h2 class="cv-ti-title"><?php echo esc_html( $a['heading'] ); ?></h2>
		<div class="cv-ti-body"><?php echo wp_kses_post( wpautop( $a['body'] ) ); ?></div>
		<?php echo corvane_button( $a['buttonLabel'], $a['buttonUrl'], 'text' ); ?>
	</div>
</section>
