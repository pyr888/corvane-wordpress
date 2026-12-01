<?php
/**
 * Hotel grid: every hotel in the current language.
 *
 * @var array $attributes
 */
$a    = $attributes;
$args = array(
	'post_type'      => 'hotel',
	'posts_per_page' => -1,
	'orderby'        => array( 'menu_order' => 'ASC', 'title' => 'ASC' ),
	'no_found_rows'  => true,
);
if ( function_exists( 'pll_current_language' ) ) {
	$args['lang'] = corvane_lang();
}
$hotels = get_posts( $args );
?>
<section <?php echo corvane_block_wrapper( 'cv-grid-sec' ); ?>>
	<?php if ( $a['heading'] ) : ?>
		<header class="cv-sec-head">
			<?php if ( $a['eyebrow'] ) : ?>
				<div class="cv-label"><?php echo esc_html( $a['eyebrow'] ); ?></div>
			<?php endif; ?>
			<h2 class="cv-sec-title"><?php echo esc_html( $a['heading'] ); ?></h2>
			<?php if ( $a['lead'] ) : ?>
				<p class="cv-sec-lead"><?php echo esc_html( $a['lead'] ); ?></p>
			<?php endif; ?>
		</header>
	<?php endif; ?>
	<ul class="cv-grid" style="--cv-grid-cols:<?php echo (int) max( 2, min( 4, $a['columns'] ) ); ?>">
		<?php foreach ( $hotels as $hotel ) : ?>
			<?php get_template_part( 'template-parts/hotel-card', null, array( 'post' => $hotel ) ); ?>
		<?php endforeach; ?>
	</ul>
</section>
