<?php
/**
 * Hotels archive (/hotels/, /de/hotels/ …).
 */
get_header();
?>
<section class="cv-page-band">
	<div class="cv-page-band-inner">
		<div class="cv-label cv-muted"><?php corvane_e( 'hotels_eyebrow' ); ?></div>
		<h1 class="cv-page-title"><?php corvane_e( 'hotels_title' ); ?></h1>
		<p class="cv-page-lead"><?php corvane_e( 'hotels_lead' ); ?></p>
	</div>
</section>
<section class="cv-grid-sec">
	<ul class="cv-grid" style="--cv-grid-cols:3">
		<?php
		while ( have_posts() ) :
			the_post();
			get_template_part( 'template-parts/hotel-card', null, array( 'post' => get_post() ) );
		endwhile;
		?>
	</ul>
</section>
<?php
get_footer();
