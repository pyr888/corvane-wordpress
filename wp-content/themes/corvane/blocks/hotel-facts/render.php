<?php
/**
 * Hotel facts: label/value pairs between hairlines.
 *
 * @var array $attributes
 */
$items = array_filter( (array) $attributes['items'], fn( $i ) => ! empty( $i['label'] ) || ! empty( $i['value'] ) );
if ( ! $items ) {
	return;
}
?>
<section <?php echo corvane_block_wrapper( 'cv-facts' ); ?>>
	<dl class="cv-facts-row" style="--cv-cols:<?php echo (int) count( $items ); ?>">
		<?php foreach ( $items as $item ) : ?>
			<div class="cv-fact">
				<dt class="cv-label"><?php echo esc_html( $item['label'] ?? '' ); ?></dt>
				<dd class="cv-fact-value"><?php echo esc_html( $item['value'] ?? '' ); ?></dd>
			</div>
		<?php endforeach; ?>
	</dl>
</section>
