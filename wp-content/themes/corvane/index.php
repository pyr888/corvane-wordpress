<?php
/**
 * Fallback template.
 */
get_header();
?>
<div class="cv-page">
	<div class="cv-prose">
		<?php
		while ( have_posts() ) :
			the_post();
			the_title( '<h2><a href="' . esc_url( get_permalink() ) . '">', '</a></h2>' );
			the_excerpt();
		endwhile;
		?>
	</div>
</div>
<?php
get_footer();
