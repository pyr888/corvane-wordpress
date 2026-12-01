<?php
/**
 * Latest journal stories in the current language.
 *
 * @var array $attributes
 */
$a     = $attributes;
$args  = array(
	'post_type'           => 'post',
	'posts_per_page'      => max( 1, (int) $a['count'] ),
	'ignore_sticky_posts' => true,
	'no_found_rows'       => true,
);
if ( function_exists( 'pll_current_language' ) ) {
	$args['lang'] = corvane_lang();
}
$posts = get_posts( $args );
if ( ! $posts ) {
	return;
}
$journal_url = get_option( 'page_for_posts' ) ? get_permalink( function_exists( 'pll_get_post' ) ? ( pll_get_post( get_option( 'page_for_posts' ) ) ?: get_option( 'page_for_posts' ) ) : get_option( 'page_for_posts' ) ) : '';
?>
<section <?php echo corvane_block_wrapper( 'cv-grid-sec cv-latest' ); ?>>
	<header class="cv-sec-head cv-sec-head-row">
		<div>
			<?php if ( $a['eyebrow'] ) : ?>
				<div class="cv-label"><?php echo esc_html( $a['eyebrow'] ); ?></div>
			<?php endif; ?>
			<h2 class="cv-sec-title"><?php echo esc_html( $a['heading'] ?: corvane_t( 'journal' ) ); ?></h2>
		</div>
		<?php echo $journal_url ? corvane_button( corvane_t( 'journal' ), $journal_url, 'text' ) : ''; ?>
	</header>
	<ul class="cv-grid" style="--cv-grid-cols:<?php echo (int) min( 3, count( $posts ) ); ?>">
		<?php foreach ( $posts as $p ) : ?>
			<?php get_template_part( 'template-parts/post-card', null, array( 'post' => $p ) ); ?>
		<?php endforeach; ?>
	</ul>
</section>
