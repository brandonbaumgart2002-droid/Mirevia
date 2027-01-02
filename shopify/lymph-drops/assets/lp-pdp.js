/* Mirevia Pet – long-form product page behaviour */
(() => {
  const formatMoney = (cents, format) => {
    const value = (cents / 100).toFixed(2);
    const [whole, dec] = value.split('.');
    const withCommas = whole.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    return (format || '${{amount}}')
      .replace(/\{\{\s*amount_no_decimals\s*\}\}/, withCommas)
      .replace(/\{\{\s*amount_with_comma_separator\s*\}\}/, `${whole.replace(/\B(?=(\d{3})+(?!\d))/g, '.')},${dec}`)
      .replace(/\{\{\s*amount\s*\}\}/, `${withCommas}.${dec}`);
  };

  const initProduct = (root) => {
    const dataEl = root.querySelector('[data-lp-json]');
    if (!dataEl) return;
    const data = JSON.parse(dataEl.textContent);
    const variants = data.variants || [];
    const idInput = root.querySelector('[data-lp-variant-id]');
    const form = root.querySelector('[data-lp-form]');
    const addButtons = document.querySelectorAll(`[data-lp-add="${root.id}"]`);
    const priceEls = document.querySelectorAll(`[data-lp-price="${root.id}"]`);
    const wasEl = root.querySelector('[data-lp-was]');
    const saveEl = root.querySelector('[data-lp-save]');
    const errorEl = root.querySelector('[data-lp-error]');

    const update = (variant) => {
      if (!variant) return;
      idInput.value = variant.id;
      priceEls.forEach((el) => { el.textContent = formatMoney(variant.price, data.moneyFormat); });
      const onSale = variant.compare_at_price && variant.compare_at_price > variant.price;
      if (wasEl) {
        wasEl.hidden = !onSale;
        wasEl.textContent = onSale ? formatMoney(variant.compare_at_price, data.moneyFormat) : '';
      }
      if (saveEl) {
        saveEl.hidden = !onSale;
        if (onSale) {
          const pct = Math.round(((variant.compare_at_price - variant.price) / variant.compare_at_price) * 100);
          saveEl.textContent = saveEl.dataset.template.replace('[percent]', `${pct}%`).replace('[amount]', formatMoney(variant.compare_at_price - variant.price, data.moneyFormat));
        }
      }
      addButtons.forEach((btn) => {
        btn.disabled = !variant.available;
        const label = btn.querySelector('[data-lp-add-label]');
        if (label) label.textContent = variant.available ? btn.dataset.label : btn.dataset.soldout;
      });
      const url = new URL(window.location.href);
      url.searchParams.set('variant', variant.id);
      window.history.replaceState({}, '', url.toString());
    };

    const checkedTier = () => root.querySelector('[data-lp-tier]:checked');
    const syncGifts = () => {
      const t = checkedTier();
      const idx = t ? Number(t.dataset.tierIndex) || 1 : 1;
      root.querySelectorAll('[data-lp-gift-min]').forEach((g) => {
        const min = Number(g.dataset.lpGiftMin) || 1;
        const locked = min > idx;
        g.classList.toggle('is-locked', locked);
        const s = g.querySelector('.lp-gift__status');
        if (s) s.textContent = locked ? `Unlocks with bundle ${min}` : 'Included free';
      });
    };
    syncGifts();

    // Bundle images: shown over the gallery when a bundle is picked
    const bundleBox = root.querySelector('[data-lp-bundle]');
    if (bundleBox) {
      const hideBundle = () => { bundleBox.hidden = true; };
      const showBundle = (i) => {
        let found = false;
        bundleBox.querySelectorAll('[data-lp-bundle-n]').forEach((el) => {
          const on = el.dataset.lpBundleN === String(i);
          el.hidden = !on;
          if (on) found = true;
        });
        bundleBox.hidden = !found;
        if (!found) {
          const tr = root.querySelector('[data-lp-track]');
          const first = tr && tr.querySelector('.lp-gallery__slide');
          if (tr && first) tr.scrollTo({ left: first.offsetLeft - tr.offsetLeft, behavior: 'smooth' });
        }
      };
      root.querySelectorAll('[data-lp-tier]').forEach((input) => {
        input.addEventListener('change', () => showBundle(Number(input.dataset.tierIndex) || 1));
      });
      root.querySelectorAll('[data-lp-thumb]').forEach((t) => t.addEventListener('click', hideBundle));
      const closeBtn = bundleBox.querySelector('[data-lp-bundle-close]');
      if (closeBtn) closeBtn.addEventListener('click', hideBundle);
      let startX = null;
      bundleBox.addEventListener('touchstart', (e) => { startX = e.touches[0].clientX; }, { passive: true });
      bundleBox.addEventListener('touchmove', (e) => {
        if (startX !== null && Math.abs(e.touches[0].clientX - startX) > 40) { startX = null; hideBundle(); }
      }, { passive: true });
    }

    root.querySelectorAll('[data-lp-tier]').forEach((input) => {
      input.addEventListener('change', () => {
        update(variants.find((v) => String(v.id) === input.value));
        syncGifts();
      });
    });

    // Gallery thumbnails
    const track = root.querySelector('[data-lp-track]');
    const thumbs = root.querySelectorAll('[data-lp-thumb]');
    thumbs.forEach((thumb) => {
      thumb.addEventListener('click', () => {
        const slide = root.querySelector(`#${thumb.getAttribute('aria-controls')}`);
        if (slide && track) track.scrollTo({ left: slide.offsetLeft - track.offsetLeft, behavior: 'smooth' });
      });
    });
    if (track && thumbs.length) {
      const io = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          thumbs.forEach((t) => {
            const active = t.getAttribute('aria-controls') === entry.target.id;
            t.classList.toggle('is-active', active);
            if (active) t.setAttribute('aria-current', 'true'); else t.removeAttribute('aria-current');
          });
        });
      }, { root: track, threshold: 0.6 });
      track.querySelectorAll('.lp-gallery__slide').forEach((s) => io.observe(s));
    }

    // Add to cart
    if (form) {
      form.addEventListener('submit', async (event) => {
        event.preventDefault();
        if (errorEl) errorEl.hidden = true;
        addButtons.forEach((b) => { b.disabled = true; b.setAttribute('aria-busy', 'true'); });
        try {
          const root_url = (window.Shopify && window.Shopify.routes && window.Shopify.routes.root) || '/';
          const fd = new FormData(form);
          const tier = checkedTier();
          const gifts = tier && tier.dataset.gifts ? tier.dataset.gifts.split(',').filter(Boolean) : [];
          const headers = { Accept: 'application/json' };
          let body = fd;
          if (gifts.length) {
            const items = [{ id: Number(fd.get('id')), quantity: Number(fd.get('quantity')) || 1 }];
            gifts.forEach((g) => items.push({ id: Number(g), quantity: 1, properties: { _gift: 'Free bundle gift' } }));
            body = JSON.stringify({ items });
            headers['Content-Type'] = 'application/json';
          }
          const res = await fetch(`${root_url}cart/add.js`, { method: 'POST', headers, body });
          const json = await res.json();
          if (!res.ok) throw new Error(json.description || json.message || 'Could not add to cart.');
          document.dispatchEvent(new CustomEvent('lp:added', { detail: json }));
          window.location.href = root.dataset.afterAdd === 'checkout' ? `${root_url}checkout` : `${root_url}cart`;
        } catch (err) {
          if (errorEl) { errorEl.textContent = err.message; errorEl.hidden = false; }
          addButtons.forEach((b) => { b.disabled = false; b.removeAttribute('aria-busy'); });
        }
      });
    }

    // Sticky add-to-cart bar
    const sticky = document.querySelector(`[data-lp-sticky="${root.id}"]`);
    const anchor = root.querySelector('[data-lp-buy-anchor]');
    if (sticky && anchor) {
      const footer = document.querySelector('footer, .shopify-section-group-footer-group');
      let pastBuy = false;
      let atFooter = false;
      const render = () => {
        const show = pastBuy && !atFooter;
        sticky.classList.toggle('is-visible', show);
        sticky.setAttribute('aria-hidden', show ? 'false' : 'true');
        sticky.querySelectorAll('button, a').forEach((el) => { el.tabIndex = show ? 0 : -1; });
      };
      new IntersectionObserver(([e]) => {
        pastBuy = !e.isIntersecting && e.boundingClientRect.top < 0;
        render();
      }).observe(anchor);
      if (footer) new IntersectionObserver(([e]) => { atFooter = e.isIntersecting; render(); }).observe(footer);
      render();
    }
  };

  const boot = () => document.querySelectorAll('[data-lp-product]').forEach(initProduct);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
  document.addEventListener('shopify:section:load', boot);
})();
