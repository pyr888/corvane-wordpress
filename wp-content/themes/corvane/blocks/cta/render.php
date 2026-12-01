<?php
/**
 * Call to action: one question and the booking button.
 *
 * @var array $attributes
 */
$a = $attributes;
?>
<section <?php echo corvane_block_wrapper( 'cv-cta' ); ?>>
	<div class="cv-cta-inner">
		<div>
			<div class="cv-rule"></div>
			<h2 class="cv-cta-title"><?php echo esc_html( $a['heading'] ); ?></h2>
		</div>
		<?php echo corvane_button( $a['buttonLabel'], $a['buttonUrl'] ?: corvane_hotels_url(), 'solid' ); ?>
	</div>
</section>
