<?php
/**
 * Pages. Section-built pages (home) render their blocks edge to edge;
 * text pages (legal, contact) get a title band and a reading column.
 */
get_header();
while ( have_posts() ) :
	the_post();
	if ( has_block( 'corvane/hero' ) ) :
		the_content();
	else :
		?>
		<article class="cv-page">
			<header class="cv-page-head">
				<div class="cv-rule"></div>
				<h1 class="cv-page-title"><?php the_title(); ?></h1>
				<?php if ( has_excerpt() ) : ?>
					<p class="cv-page-lead"><?php echo esc_html( get_the_excerpt() ); ?></p>
				<?php endif; ?>
			</header>
			<div class="cv-prose"><?php the_content(); ?></div>
		</article>
		<?php
	endif;
endwhile;
get_footer();
