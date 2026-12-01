<?php
get_header();
?>
<section class="cv-page-band cv-404">
	<div class="cv-page-band-inner">
		<div class="cv-label cv-muted">404</div>
		<h1 class="cv-page-title"><?php corvane_e( 'not_found_title' ); ?></h1>
		<p class="cv-page-lead"><?php corvane_e( 'not_found_lead' ); ?></p>
		<?php echo corvane_button( corvane_t( 'home' ), function_exists( 'pll_home_url' ) ? pll_home_url() : home_url( '/' ), 'solid' ); ?>
	</div>
</section>
<?php
get_footer();
