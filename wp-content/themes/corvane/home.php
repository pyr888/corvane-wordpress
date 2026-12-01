<?php
/**
 * Journal index (the posts page).
 */
get_header();
$page_id = (int) get_option( 'page_for_posts' );
if ( $page_id && function_exists( 'pll_get_post' ) ) {
	$page_id = pll_get_post( $page_id ) ?: $page_id;
}
?>
<section class="cv-page-band">
	<div class="cv-page-band-inner">
		<div class="cv-label cv-muted">Corvane</div>
		<h1 class="cv-page-title"><?php echo esc_html( $page_id ? get_the_title( $page_id ) : corvane_t( 'journal' ) ); ?></h1>
		<?php if ( $page_id && has_excerpt( $page_id ) ) : ?>
			<p class="cv-page-lead"><?php echo esc_html( get_the_excerpt( $page_id ) ); ?></p>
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
