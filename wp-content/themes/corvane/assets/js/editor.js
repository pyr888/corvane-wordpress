/**
 * Corvane sections — block editor UI.
 *
 * All Corvane blocks are dynamic (rendered by PHP). In the editor each one shows
 * a live server-side preview, with its fields in the sidebar. No build step.
 */
(function (wp) {
	var el = wp.element.createElement;
	var Fragment = wp.element.Fragment;
	var be = wp.blockEditor;
	var c = wp.components;
	var ServerSideRender = wp.serverSideRender;

	var LONG_TEXT = ['lead', 'body', 'terms'];
	var LABELS = {
		eyebrow: 'Eyebrow', title: 'Title', lead: 'Lead', heading: 'Heading', body: 'Body',
		badge: 'Badge', headline: 'Headline', terms: 'Terms', buttonLabel: 'Button label', buttonUrl: 'Button link',
		imageAlt: 'Image alt text', destination: 'Booking bar destination', showBookingBar: 'Show booking bar',
		flipped: 'Image on the right', columns: 'Columns', count: 'Number of stories'
	};

	function ImageField(props) {
		var id = props.value;
		var media = wp.data.useSelect(function (select) {
			return id ? select('core').getMedia(id) : null;
		}, [id]);
		return el(be.MediaUploadCheck, null,
			el(be.MediaUpload, {
				allowedTypes: ['image'],
				value: id,
				onSelect: function (m) { props.onChange(m.id, m.alt); },
				render: function (o) {
					return el('div', { style: { marginBottom: '16px' } },
						el('p', { style: { margin: '0 0 8px', fontWeight: 500 } }, 'Image'),
						media && media.source_url ? el('img', { src: media.source_url, style: { width: '100%', height: 'auto', display: 'block', marginBottom: '8px' } }) : null,
						el(c.Button, { variant: 'secondary', onClick: o.open }, id ? 'Replace image' : 'Choose image'),
						id ? el(c.Button, { variant: 'link', isDestructive: true, onClick: function () { props.onChange(0, ''); }, style: { marginLeft: '8px' } }, 'Remove') : null
					);
				}
			}));
	}

	function FactsField(props) {
		var items = props.value || [];
		var update = function (i, key, val) {
			var next = items.map(function (it, j) { return j === i ? Object.assign({}, it, (function () { var o = {}; o[key] = val; return o; })()) : it; });
			props.onChange(next);
		};
		return el('div', null,
			items.map(function (it, i) {
				return el('div', { key: i, className: 'corvane-facts-row' },
					el(c.TextControl, { label: 'Label', value: it.label || '', onChange: function (v) { update(i, 'label', v); }, __nextHasNoMarginBottom: true }),
					el(c.TextControl, { label: 'Value', value: it.value || '', onChange: function (v) { update(i, 'value', v); }, __nextHasNoMarginBottom: true }),
					el(c.Button, { icon: 'no-alt', label: 'Remove', onClick: function () { props.onChange(items.filter(function (_, j) { return j !== i; })); } })
				);
			}),
			el(c.Button, { variant: 'secondary', onClick: function () { props.onChange(items.concat([{ label: '', value: '' }])); } }, 'Add fact')
		);
	}

	function fieldsFor(name, attributes, attrs, setAttributes) {
		var out = [];
		Object.keys(attributes).forEach(function (key) {
			var def = attributes[key];
			if (['lock', 'metadata', 'className', 'anchor', 'style'].indexOf(key) !== -1) return;
			if (key === 'imageAlt') return; // handled with the image
			var label = LABELS[key] || key;
			var set = function (v) { var o = {}; o[key] = v; setAttributes(o); };

			if (key === 'imageId') {
				out.push(el(ImageField, {
					key: key, value: attrs.imageId,
					onChange: function (id, alt) { setAttributes({ imageId: id, imageAlt: alt || attrs.imageAlt || '' }); }
				}));
				out.push(el(c.TextControl, { key: 'imageAlt', label: LABELS.imageAlt, value: attrs.imageAlt || '', onChange: function (v) { setAttributes({ imageAlt: v }); } }));
			} else if (key === 'items') {
				out.push(el(FactsField, { key: key, value: attrs.items, onChange: set }));
			} else if (def.type === 'boolean') {
				out.push(el(c.ToggleControl, { key: key, label: label, checked: !!attrs[key], onChange: set }));
			} else if (def.type === 'integer' || def.type === 'number') {
				out.push(el(c.RangeControl, { key: key, label: label, value: attrs[key], onChange: set, min: 1, max: key === 'count' ? 9 : 4 }));
			} else if (LONG_TEXT.indexOf(key) !== -1) {
				out.push(el(c.TextareaControl, { key: key, label: label, value: attrs[key] || '', onChange: set, rows: 5 }));
			} else if (key === 'buttonUrl') {
				out.push(el('div', { key: key, style: { marginBottom: '16px' } },
					el('p', { style: { margin: '0 0 8px', fontWeight: 500 } }, label),
					el(be.URLInput, { value: attrs[key] || '', onChange: set, __nextHasNoMarginBottom: true })));
			} else {
				out.push(el(c.TextControl, { key: key, label: label, value: attrs[key] || '', onChange: set }));
			}
		});
		return out;
	}

	var NAMES = ['hero', 'hotel-facts', 'offer', 'text-image', 'cta', 'hotel-grid', 'latest-posts'];

	// Metadata (title, attributes…) comes from block.json, bootstrapped by WordPress.
	NAMES.forEach(function (short) {
		var name = 'corvane/' + short;
		wp.blocks.registerBlockType(name, {
			edit: function (props) {
				var type = wp.blocks.getBlockType(name);
				var blockProps = be.useBlockProps();
				return el(Fragment, null,
					el(be.InspectorControls, null,
						el(c.PanelBody, { title: 'Content', initialOpen: true },
							fieldsFor(name, type.attributes, props.attributes, props.setAttributes))),
					el('div', blockProps,
						el(ServerSideRender, {
							block: name,
							attributes: props.attributes,
							EmptyResponsePlaceholder: function () {
								return el('div', { className: 'corvane-placeholder' }, el('strong', null, type.title), 'Fill in the fields in the sidebar.');
							}
						})));
			},
			save: function () { return null; }
		});
	});
})(window.wp);
