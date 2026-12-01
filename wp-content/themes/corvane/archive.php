<?php
/**
 * Category and other archives (same layout as the journal).
 */
get_header();
$page_id = (int) get_option( 'page_for_posts' );
if ( $page_id && function_exists( 'pll_get_post' ) ) {
	$page_id = pll_get_post( $page_id ) ?: $page_id;
}
?>
<section class="cv-page-band">
	<div class="cv-page-band-inner">
		<div class="cv-label cv-muted"><a href="<?php echo esc_url( $page_id ? get_permalink( $page_id ) : home_url( '/' ) ); ?>"><?php corvane_e( 'journal' ); ?></a></div>
		<h1 class="cv-page-title"><?php echo esc_html( single_term_title( '', false ) ?: corvane_t( 'journal' ) ); ?></h1>
		<?php if ( term_description() ) : ?>
			<div class="cv-page-lead"><?php echo wp_kses_post( term_description() ); ?></div>
		<?php endif; ?>
		<?php
		$cats = get_categories( array( 'hide_empty' => true ) );
		if ( $cats ) :
			?>
			<ul class="cv-chips">
				<?php foreach ( $cats as $c ) : ?>
					<li><a class="cv-label" href="<?php echo esc_url( get_category_link( $c ) ); ?>"><?php echo esc_html( $c->name ); ?></a></li>
				<?php endforeach; ?>
			</ul>
		<?php endif; ?>
	</div>
</section>
<section class="cv-grid-sec">
	<ul class="cv-grid" style="--cv-grid-cols:3">
		<?php
		while ( have_posts() ) :
			the_post();
			get_template_part( 'template-parts/post-card', null, array( 'post' => get_post() ) );
		endwhile;
		?>
	</ul>
	<nav class="cv-pager cv-label">
		<?php
		previous_posts_link( corvane_t( 'newer' ) );
		next_posts_link( corvane_t( 'older' ) );
		?>
	</nav>
</section>
<?php
get_footer();
