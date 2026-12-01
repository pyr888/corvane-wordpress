<?php
/**
 * Journal story card.
 *
 * @var array $args { post: WP_Post }
 */
$p    = $args['post'];
$cats = get_the_category( $p->ID );
?>
<li class="cv-card cv-card-post">
	<a class="cv-card-link" href="<?php echo esc_url( get_permalink( $p ) ); ?>">
		<div class="cv-card-media">
			<?php echo get_the_post_thumbnail( $p, 'corvane-card', array( 'sizes' => '(max-width: 900px) 100vw, 400px' ) ); ?>
		</div>
		<div class="cv-card-body">
			<div class="cv-label cv-muted">
				<?php echo esc_html( ( $cats ? $cats[0]->name . ' · ' : '' ) . corvane_date( $p ) ); ?>
			</div>
			<h3 class="cv-card-title"><?php echo esc_html( get_the_title( $p ) ); ?></h3>
			<p class="cv-card-excerpt"><?php echo esc_html( get_the_excerpt( $p ) ); ?></p>
		</div>
	</a>
</li>
