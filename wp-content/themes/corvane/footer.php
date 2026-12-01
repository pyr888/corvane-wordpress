</main>
<footer class="cv-footer">
	<div class="cv-footer-inner">
		<div class="cv-footer-brand">
			<?php echo corvane_logo( 'wordmark', 56 ); ?>
			<p><?php corvane_e( 'footer_tagline' ); ?></p>
		</div>
		<div class="cv-footer-col">
			<div class="cv-label cv-footer-head"><?php corvane_e( 'footer_hotels' ); ?></div>
			<ul class="cv-footer-hotels">
				<?php
				$args = array( 'post_type' => 'hotel', 'posts_per_page' => -1, 'orderby' => 'menu_order', 'order' => 'ASC', 'no_found_rows' => true );
				if ( function_exists( 'pll_current_language' ) ) {
					$args['lang'] = corvane_lang();
				}
				foreach ( get_posts( $args ) as $h ) {
					printf( '<li><a href="%s">%s</a></li>', esc_url( get_permalink( $h ) ), esc_html( get_post_meta( $h->ID, 'town', true ) ?: get_the_title( $h ) ) );
				}
				?>
			</ul>
		</div>
		<div class="cv-footer-col">
			<div class="cv-label cv-footer-head"><?php corvane_e( 'footer_contact' ); ?></div>
			<p>
				<a href="tel:+41445550142">+41 44 555 01 42</a><br>
				<a href="mailto:reservations@corvane-hotels.example">reservations@corvane-hotels.example</a><br>
				<span class="cv-footer-dim"><?php corvane_e( 'phone_hours' ); ?></span>
			</p>
			<p class="cv-footer-dim">Corvane Hotels AG<br>Seefeldstrasse 88<br>8008 Zürich</p>
		</div>
		<div class="cv-footer-col">
			<div class="cv-label cv-footer-head"><?php corvane_e( 'footer_company' ); ?></div>
			<?php
			wp_nav_menu(
				array(
					'theme_location' => 'footer',
					'container'      => false,
					'menu_class'     => 'cv-footer-links',
					'depth'          => 1,
					'fallback_cb'    => false,
				)
			);
			?>
		</div>
	</div>
	<div class="cv-footer-base">
		<span>© <?php echo esc_html( gmdate( 'Y' ) ); ?> Corvane Hotels AG. <?php corvane_e( 'rights' ); ?></span>
		<ul class="cv-footer-langs">
			<?php foreach ( corvane_languages() as $l ) : ?>
				<li><a class="cv-label<?php echo $l['current'] ? ' is-current' : ''; ?>" href="<?php echo esc_url( $l['url'] ); ?>" hreflang="<?php echo esc_attr( $l['slug'] ); ?>"><?php echo esc_html( strtoupper( $l['slug'] ) ); ?></a></li>
			<?php endforeach; ?>
		</ul>
	</div>
</footer>
<?php wp_footer(); ?>
</body>
</html>
