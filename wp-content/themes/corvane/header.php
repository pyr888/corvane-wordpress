<!doctype html>
<html <?php language_attributes(); ?>>
<head>
	<meta charset="<?php bloginfo( 'charset' ); ?>">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="cv-skip cv-label" href="#main"><?php corvane_e( 'skip' ); ?></a>
<header class="cv-header">
	<div class="cv-header-inner">
		<button type="button" class="cv-menu-toggle cv-label" aria-expanded="false" aria-controls="cv-primary-nav"><?php corvane_e( 'menu' ); ?></button>
		<nav id="cv-primary-nav" class="cv-header-nav cv-label" aria-label="Main">
			<?php
			wp_nav_menu(
				array(
					'theme_location' => 'primary',
					'container'      => false,
					'menu_class'     => 'cv-nav-list',
					'depth'          => 1,
					'fallback_cb'    => false,
				)
			);
			?>
		</nav>
		<a class="cv-header-logo" href="<?php echo esc_url( function_exists( 'pll_home_url' ) ? pll_home_url() : home_url( '/' ) ); ?>" aria-label="Corvane Hotels">
			<?php echo corvane_logo( 'wordmark', 52 ); ?>
		</a>
		<div class="cv-header-right">
			<?php
			$langs   = corvane_languages();
			$current = array_values( array_filter( $langs, fn( $l ) => $l['current'] ) )[0] ?? $langs[0];
			?>
			<div class="cv-lang-menu">
				<button type="button" class="cv-lang-trigger cv-label" aria-haspopup="true" aria-expanded="false" aria-label="<?php echo esc_attr( corvane_t( 'language' ) . ': ' . $current['name'] ); ?>">
					<?php echo esc_html( strtoupper( $current['slug'] ) ); ?>
					<svg class="cv-lang-chev" width="10" height="6" viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>
				</button>
				<ul class="cv-lang-list" hidden>
					<?php foreach ( $langs as $l ) : ?>
						<li>
							<a class="cv-lang-item<?php echo $l['current'] ? ' is-current' : ''; ?>" href="<?php echo esc_url( $l['url'] ); ?>" hreflang="<?php echo esc_attr( $l['slug'] ); ?>" lang="<?php echo esc_attr( $l['slug'] ); ?>"<?php echo $l['current'] ? ' aria-current="true"' : ''; ?>>
								<span class="cv-label"><?php echo esc_html( strtoupper( $l['slug'] ) ); ?></span>
								<span class="cv-lang-name"><?php echo esc_html( $l['name'] ); ?></span>
							</a>
						</li>
					<?php endforeach; ?>
				</ul>
			</div>
			<?php echo corvane_button( corvane_t( 'book' ), corvane_hotels_url(), 'solid', 'cv-header-book' ); ?>
		</div>
	</div>
</header>
<main id="main" class="cv-main">
