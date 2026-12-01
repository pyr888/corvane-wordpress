<?php
/**
 * Single hotel: a stack of Corvane section blocks.
 */
get_header();
while ( have_posts() ) :
	the_post();
	the_content();
endwhile;
get_footer();
