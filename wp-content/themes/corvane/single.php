<?php
/**
 * Journal story.
 */
get_header();
while ( have_posts() ) :
	the_post();
	$cats    = get_the_category();
	$page_id = (int) get_option( 'page_for_posts' );
	if ( $page_id && function_exists( 'pll_get_post' ) ) {
		$page_id = pll_get_post( $page_id ) ?: $page_id;
	}
	?>
	<article class="cv-story">
		<header class="cv-story-head">
			<div class="cv-label cv-muted">
				<?php if ( $cats ) : ?>
					<a href="<?php echo esc_url( get_category_link( $cats[0] ) ); ?>"><?php echo esc_html( $cats[0]->name ); ?></a> ·
				<?php endif; ?>
				<?php echo esc_html( corvane_date() ); ?> · <?php echo esc_html( sprintf( corvane_t( 'min_read' ), corvane_reading_time() ) ); ?>
			</div>
			<h1 class="cv-story-title"><?php the_title(); ?></h1>
			<?php if ( has_excerpt() ) : ?>
				<p class="cv-story-lead"><?php echo esc_html( get_the_excerpt() ); ?></p>
			<?php endif; ?>
			<p class="cv-story-byline cv-label"><?php echo esc_html( corvane_t( 'by' ) . ' ' . get_the_author() ); ?></p>
		</header>
		<?php if ( has_post_thumbnail() ) : ?>
			<figure class="cv-story-media"><?php the_post_thumbnail( 'corvane-hero', array( 'sizes' => '(max-width: 1200px) 100vw, 1104px' ) ); ?></figure>
		<?php endif; ?>
		<div class="cv-prose"><?php the_content(); ?></div>
		<footer class="cv-story-foot">
			<?php
			$tags = get_the_tags();
			if ( $tags ) :
				?>
				<ul class="cv-chips">
					<?php foreach ( $tags as $t ) : ?>
						<li><a class="cv-label" href="<?php echo esc_url( get_tag_link( $t ) ); ?>"><?php echo esc_html( $t->name ); ?></a></li>
					<?php endforeach; ?>
				</ul>
			<?php endif; ?>
			<?php if ( $page_id ) : ?>
				<?php echo corvane_button( corvane_t( 'back_journal' ), get_permalink( $page_id ), 'text' ); ?>
			<?php endif; ?>
		</footer>
	</article>
	<?php
endwhile;
get_footer();
