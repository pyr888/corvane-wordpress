<?php
/**
 * Rates page: shown in place of the hotels archive when the booking bar is used.
 * Corvane is fictional — prices are a fixed rate card and nothing is booked.
 */
$req    = corvane_booking_request();
$hotels = corvane_booking_hotels();
$rooms  = corvane_booking_rooms();
$hotel  = $req && $req['hotel'] ? $hotels[ $req['hotel'] ] : null;

get_header();
?>
<section class="cv-bk-band">
	<div class="cv-bk-band-inner">
		<div class="cv-label cv-muted"><?php echo esc_html( corvane_bt( 'availability' ) ); ?></div>
		<h1 class="cv-page-title"><?php echo esc_html( $hotel ? $hotel['title'] : corvane_bt( 'all_hotels' ) ); ?></h1>
		<?php if ( $req && ! $req['error'] ) : ?>
			<p class="cv-bk-summary">
				<?php
				echo esc_html(
					corvane_booking_date( $req['arrival'] ) . ' — ' . corvane_booking_date( $req['departure'] )
					. ' · ' . corvane_bt_count( 'night', 'nights', $req['nights'] )
					. ' · ' . corvane_bt_count( 'adult', 'adults', $req['guests'] )
				);
				?>
			</p>
		<?php else : ?>
			<div class="cv-bk-summary"></div>
		<?php endif; ?>
		<?php echo corvane_booking_form( '', $req ); // phpcs:ignore WordPress.Security.EscapeOutput ?>
	</div>
</section>

<section class="cv-bk-sec">
	<?php if ( $req['error'] ) : ?>
		<p class="cv-bk-note is-error" role="alert"><?php echo esc_html( $req['error'] ); ?></p>

	<?php elseif ( $hotel && $req['room'] ) : ?>
		<?php
		$room  = $req['room'];
		$price = corvane_booking_price( $hotel, $room, $req );
		?>
		<div class="cv-bk-confirm">
			<div class="cv-label"><?php echo esc_html( $req['confirmed'] ? corvane_bt( 'reference' ) . ' ' . corvane_booking_reference( $hotel, $req ) : corvane_bt( 'your_stay' ) ); ?></div>
			<h2><?php echo esc_html( corvane_bt( $req['confirmed'] ? 'thanks_title' : 'review_title' ) ); ?></h2>
			<dl>
				<div><dt class="cv-label"><?php corvane_e( 'destination' ); ?></dt><dd><?php echo esc_html( $hotel['title'] ); ?></dd></div>
				<div><dt class="cv-label"><?php corvane_e( 'dates' ); ?></dt><dd><?php echo esc_html( corvane_booking_date( $req['arrival'] ) . ' — ' . corvane_booking_date( $req['departure'] ) ); ?></dd></div>
				<div><dt class="cv-label"><?php corvane_e( 'rooms' ); ?></dt><dd><?php echo esc_html( corvane_bt( 'room_' . $room ) . ' · ' . corvane_bt_count( 'adult', 'adults', $req['guests'] ) ); ?></dd></div>
				<div><dt class="cv-label"><?php echo esc_html( corvane_bt( 'total' ) ); ?></dt><dd><?php echo esc_html( corvane_booking_money( $price['total'], $hotel['currency'] ) ); ?></dd></div>
			</dl>
			<?php if ( $req['confirmed'] ) : ?>
				<p><?php echo esc_html( corvane_bt( 'thanks_body' ) ); ?></p>
				<?php echo corvane_button( corvane_bt( 'back_home' ), function_exists( 'pll_home_url' ) ? pll_home_url() : home_url( '/' ), 'outline' ); // phpcs:ignore ?>
			<?php else : ?>
				<p><?php echo esc_html( corvane_bt( 'review_body' ) ); ?></p>
				<div class="cv-bk-actions">
					<?php echo corvane_button( corvane_t( 'book' ), corvane_booking_url( $req, array( 'room' => $room, 'confirm' => 1 ) ), 'outline', 'cv-bk-book' ); // phpcs:ignore ?>
					<?php echo corvane_button( corvane_bt( 'back' ), corvane_booking_url( $req ), 'text' ); // phpcs:ignore ?>
				</div>
			<?php endif; ?>
		</div>

	<?php elseif ( $hotel ) : ?>
		<?php if ( $req['offer'] ) : ?>
			<p class="cv-bk-note"><?php echo esc_html( sprintf( corvane_bt( 'offer_applied' ), $req['nights'] - $req['offer'], $req['nights'] ) ); ?></p>
		<?php else : ?>
			<p class="cv-bk-note"><?php echo esc_html( corvane_bt( 'offer_hint' ) ); ?></p>
		<?php endif; ?>
		<ul class="cv-bk-list">
			<?php
			foreach ( $rooms as $key => $room ) :
				$price     = corvane_booking_price( $hotel, $key, $req );
				$available = $req['guests'] <= $room['sleeps'];
				?>
				<li class="cv-bk-item<?php echo $available ? '' : ' is-unavailable'; ?>">
					<div class="cv-bk-media"><?php echo corvane_image( corvane_booking_image_id( $room['image'] ), 'corvane-card', array( 'sizes' => '(max-width: 900px) 100vw, 280px', 'alt' => '' ) ); // phpcs:ignore ?></div>
					<div>
						<h2 class="cv-bk-title"><?php echo esc_html( corvane_bt( 'room_' . $key ) ); ?></h2>
						<p class="cv-bk-desc"><?php echo esc_html( corvane_bt( 'desc_' . $key ) ); ?></p>
						<ul class="cv-bk-tags cv-label">
							<li><?php echo esc_html( sprintf( corvane_bt( 'sleeps' ), $room['sleeps'] ) ); ?></li>
							<li><?php echo esc_html( corvane_bt( 'breakfast' ) ); ?></li>
						</ul>
					</div>
					<div class="cv-bk-price">
						<?php if ( $req['offer'] ) : ?>
							<span class="cv-bk-offer cv-label"><?php echo esc_html( corvane_bt( 'offer_badge' ) ); ?></span>
						<?php endif; ?>
						<div class="cv-bk-night"><?php echo esc_html( corvane_booking_money( $price['per_night'], $hotel['currency'] ) ); ?></div>
						<div class="cv-label cv-muted"><?php echo esc_html( corvane_bt( 'per_night' ) ); ?></div>
						<p class="cv-bk-total">
							<?php echo esc_html( corvane_bt( 'total' ) ); ?>:
							<?php if ( $req['offer'] ) : ?>
								<s><?php echo esc_html( corvane_booking_money( $price['full'], $hotel['currency'] ) ); ?></s>
							<?php endif; ?>
							<strong><?php echo esc_html( corvane_booking_money( $price['total'], $hotel['currency'] ) ); ?></strong>
						</p>
						<?php
						if ( $available ) {
							echo corvane_button( corvane_bt( 'book_room' ), corvane_booking_url( $req, array( 'room' => $key ) ), 'solid' ); // phpcs:ignore
						} else {
							echo '<span class="cv-label">' . esc_html( sprintf( corvane_bt( 'too_many' ), $req['guests'] ) ) . '</span>';
						}
						?>
					</div>
				</li>
			<?php endforeach; ?>
		</ul>

	<?php else : ?>
		<?php if ( $req['offer'] ) : ?>
			<p class="cv-bk-note"><?php echo esc_html( sprintf( corvane_bt( 'offer_applied' ), $req['nights'] - $req['offer'], $req['nights'] ) ); ?></p>
		<?php endif; ?>
		<ul class="cv-bk-list">
			<?php
			foreach ( $hotels as $id => $h ) :
				$price = corvane_booking_price( $h, 'classic', $req );
				$meta  = corvane_hotel_meta( $id );
				?>
				<li class="cv-bk-item">
					<div class="cv-bk-media"><?php echo get_the_post_thumbnail( $id, 'corvane-card', array( 'sizes' => '(max-width: 900px) 100vw, 280px' ) ); ?></div>
					<div>
						<div class="cv-label cv-muted"><?php echo esc_html( $meta['town'] . ' · ' . $meta['country'] ); ?></div>
						<h2 class="cv-bk-title"><a href="<?php echo esc_url( get_permalink( $id ) ); ?>"><?php echo esc_html( $h['title'] ); ?></a></h2>
						<p class="cv-bk-desc"><?php echo esc_html( get_the_excerpt( $id ) ); ?></p>
					</div>
					<div class="cv-bk-price">
						<div class="cv-label cv-muted"><?php echo esc_html( corvane_bt( 'from' ) ); ?></div>
						<div class="cv-bk-night"><?php echo esc_html( corvane_booking_money( $price['per_night'], $h['currency'] ) ); ?></div>
						<div class="cv-label cv-muted"><?php echo esc_html( corvane_bt( 'per_night' ) ); ?></div>
						<p class="cv-bk-total"><?php echo esc_html( corvane_bt( 'total' ) ); ?>: <strong><?php echo esc_html( corvane_booking_money( $price['total'], $h['currency'] ) ); ?></strong></p>
						<?php echo corvane_button( corvane_bt( 'see_rooms' ), corvane_booking_url( array_merge( $req, array( 'hotel' => $id ) ) ), 'outline' ); // phpcs:ignore ?>
					</div>
				</li>
			<?php endforeach; ?>
		</ul>
	<?php endif; ?>
</section>
<?php
get_footer();
