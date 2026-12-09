/**
 * Wassi Towing: keep the quote/call-back forms for real towing requests.
 * Runs on the server inside Elementor Pro's form validation, so it cannot be skipped
 * by turning off JavaScript or posting to admin-ajax directly.
 * Deployed as a Code Snippets snippet (source: wassi-towing/build/form_guard.php).
 */
add_action( 'elementor_pro/forms/validation', function ( $record, $ajax_handler ) {
	$form_name = (string) $record->get_form_settings( 'form_name' );
	if ( strpos( $form_name, 'Quote lead' ) !== 0 ) {
		return; // only our quote / call-back forms
	}
	$fields = $record->get( 'fields' );
	$val = function ( $id ) use ( $fields ) {
		if ( ! isset( $fields[ $id ] ) ) { return ''; }
		$v = $fields[ $id ]['value'];
		return trim( is_array( $v ) ? implode( ' ', $v ) : (string) $v );
	};
	$reject = 'This form is only for towing and roadside requests. For anything else, please email info@wassitowing.ca.';

	// 1. Rate limit: at most 3 submissions per visitor IP every 15 minutes.
	$ip  = isset( $_SERVER['REMOTE_ADDR'] ) ? $_SERVER['REMOTE_ADDR'] : '';
	$key = 'wt_form_rl_' . md5( $ip );
	$hits = (int) get_transient( $key );
	if ( $hits >= 3 ) {
		$ajax_handler->add_error_message( 'Too many requests. Please call (587) 434-1462.' );
		$ajax_handler->add_error( 'phone', 'Please call us instead.' );
		return;
	}
	set_transient( $key, $hits + 1, 15 * MINUTE_IN_SECONDS );

	// 2. Name: letters only (plus space . ' -), 2 to 40 characters. No links, digits or pitches.
	$name = $val( 'name' );
	if ( ! preg_match( "/^[\p{L}][\p{L} .'\-]{1,39}$/u", $name ) || preg_match( '/\s.*\s.*\s.*\s/u', $name ) ) {
		$ajax_handler->add_error( 'name', 'Please enter just your name (letters only).' );
		return;
	}

	// 3. Phone: a real North American number (10 digits, valid area code and exchange).
	$digits = preg_replace( '/\D/', '', $val( 'phone' ) );
	if ( strlen( $digits ) === 11 && $digits[0] === '1' ) { $digits = substr( $digits, 1 ); }
	if ( ! preg_match( '/^[2-9]\d{2}[2-9]\d{6}$/', $digits ) ) {
		$ajax_handler->add_error( 'phone', 'Please enter a 10-digit Canadian or US phone number.' );
		return;
	}

	// 4. Hidden fields must look like what our page writes (stops hand-crafted posts).
	$map = $val( 'maplink' );
	if ( $map !== '' && ! preg_match( '~^https://maps\.google\.com/\?q=-?[0-9.]+,-?[0-9.]+$~', $map ) ) {
		$ajax_handler->add_error_message( $reject );
		$ajax_handler->add_error( 'name', $reject );
		return;
	}
	foreach ( array( 'service', 'details', 'estimate', 'source' ) as $id ) {
		if ( mb_strlen( $val( $id ) ) > 300 ) {
			$ajax_handler->add_error_message( $reject );
			$ajax_handler->add_error( 'name', $reject );
			return;
		}
	}

	// 5. Sales pitches: marketing / web / SEO wording or links anywhere a visitor can type.
	$typed = $name . ' ' . $val( 'details' );
	$pitch = '/\b(seo|search engine|backlinks?|link building|web ?sites?|web ?design|web ?develop\w*|developers?|'
		. 'app develop\w*|wordpress|shopify|wix|digital marketing|marketing|social media|smm|ppc|google ads|'
		. 'facebook ads|adwords|advertis\w*|agency|leads? generation|lead gen|more leads|website traffic|ranking|'
		. 'rank (?:on|your|higher)|first page|page one|outsourc\w*|virtual assistant|freelanc\w*|guest post\w*|'
		. 'sponsor\w*|partnership|collaborat\w*|crypto|bitcoin|forex|investment|business loan|funding|'
		. 'free (?:audit|quote|consultation)|redesign|graphic design|logo design|content writing|copywriting|'
		. 'reviews? management|gmb|google business profile|local citations?)\b/iu';
	if ( preg_match( $pitch, $typed ) || preg_match( '~https?://|www\.|\.(com|net|org|io|co|in|pk|ca)\b~i', $typed ) ) {
		$ajax_handler->add_error_message( $reject );
		$ajax_handler->add_error( 'name', $reject );
		return;
	}
}, 10, 2 );
