/* Corvane Hotels — language menu and mobile navigation. */
(function () {
	var menu = document.querySelector('.cv-lang-menu');
	if (menu) {
		var trigger = menu.querySelector('.cv-lang-trigger');
		var list = menu.querySelector('.cv-lang-list');
		var setOpen = function (open) {
			menu.classList.toggle('is-open', open);
			trigger.setAttribute('aria-expanded', open ? 'true' : 'false');
			list.hidden = !open;
		};
		trigger.addEventListener('click', function (e) {
			e.stopPropagation();
			setOpen(list.hidden);
		});
		document.addEventListener('click', function (e) {
			if (!menu.contains(e.target)) setOpen(false);
		});
		document.addEventListener('keydown', function (e) {
			if (e.key === 'Escape') { setOpen(false); trigger.focus(); }
		});
	}

	var toggle = document.querySelector('.cv-menu-toggle');
	var nav = document.getElementById('cv-primary-nav');
	if (toggle && nav) {
		toggle.addEventListener('click', function () {
			var open = !nav.classList.contains('is-open');
			nav.classList.toggle('is-open', open);
			toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
		});
	}
})();
