/* Lymphur cart upgrade button (snippets/lymphur-cart-upgrade.liquid). Delegated, because the drawer's markup is replaced on every cart change. */
document.addEventListener('click', function (e) {
  var btn = e.target.closest && e.target.closest('#CartDrawer .lyu__btn');
  if (!btn || btn.getAttribute('aria-busy') === 'true') return;
  btn.setAttribute('aria-busy', 'true');
  var updates = {};
  updates[btn.dataset.from] = 0;
  updates[btn.dataset.to] = parseInt(btn.dataset.qty, 10) || 1;
  fetch('/cart/update.js', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify({ updates: updates, sections: 'cart-drawer,cart-icon-bubble', sections_url: window.location.pathname })
  })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (state) {
      var drawer = document.querySelector('cart-drawer');
      if (drawer && state.sections && typeof drawer.renderContents === 'function') drawer.renderContents(state);
      else window.location.reload();
    })
    .catch(function () { btn.removeAttribute('aria-busy'); });
});
