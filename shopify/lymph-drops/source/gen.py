import json, html
P=json.load(open('paths.json'))
Z=[(1,'Muzzle & face','Submandibular nodes, under the jaw','#6cc5c9'),
(2,'Forehead & ears','Parotid node, below the ear','#cfcf63'),
(3,'Neck, shoulders & upper back','Dorsal superficial cervical nodes, in front of the shoulder','#e8a18f'),
(4,'Chest, ribs & mid-back','Axillary nodes, in the armpit','#82c777'),
(5,'Lower back & hips','Medial iliac nodes, inside the pelvis','#7bbde0'),
(6,'Tail','Lateral sacral nodes, at the tail base','#8fd4b8'),
(7,'Back of the thigh','Hypogastric nodes, inside the pelvis','#d98bc9'),
(8,'Lower hind leg & paw','Popliteal node, behind the knee','#e8878a'),
(9,'Belly, groin & inner thigh','Superficial inguinal nodes, in the groin','#ece07a'),
(10,'Throat, chest front & front leg','Ventral superficial cervical nodes, low on the neck','#c27bcd')]
e=lambda s: html.escape(s, quote=True)
paths='\n'.join(f'        <path class="lp-map__zone" data-zone="{n}" d="{P[str(n)]}"><title>{e(a)}</title></path>' for n,a,_,_ in Z)
btns='\n'.join(f'''      <button type="button" class="lp-map__item disable-global-button-styling" data-zone-btn="{n}" data-area="{e(a)}" data-node="{e(nd)}" aria-pressed="false" style="--c: {c};">
        <span class="lp-map__num">{n}</span>
        <span class="lp-map__txt"><strong>{e(a)}</strong><span>{e(nd)}</span></span>
      </button>''' for n,a,nd,c in Z)
liq=f'''{{{{ 'lp-pdp.css' | asset_url | stylesheet_tag }}}}
{{%- comment -%}}
  Interactive lymph drainage map. Figure: Suami et al. 2013, PLoS ONE, CC BY 4.0 (keep the credit line).
  The zone shapes are traced from that figure, so only use it with that image.
{{%- endcomment -%}}
<section class="lp lp--{{{{ section.settings.tone }}}} lp-map" id="lp-map-{{{{ section.id }}}}" style="--lp-pad-top: {{{{ section.settings.pad_top }}}}px; --lp-pad-bottom: {{{{ section.settings.pad_bottom }}}}px;">
  <div class="lp-wrap">
    <div class="lp-head">
      {{%- if section.settings.heading != blank -%}}<h2 class="lp-h2">{{{{ section.settings.heading | escape }}}}</h2>{{%- endif -%}}
      {{%- if section.settings.text != blank -%}}<p class="lp-lede">{{{{ section.settings.text | escape }}}}</p>{{%- endif -%}}
    </div>
    <div class="lp-map__card">
      <p class="lp-map__status" aria-live="polite"><span data-map-status>{{{{ section.settings.prompt | escape }}}}</span></p>
      <svg class="lp-map__svg" viewBox="0 0 1305 769" role="img" aria-label="Diagram of a dog's body split into 10 lymph drainage zones">
        {{%- if section.settings.image != blank -%}}
          <image href="{{{{ section.settings.image | image_url: width: 1400 }}}}" x="0" y="0" width="1305" height="769" preserveAspectRatio="xMidYMid meet"></image>
        {{%- endif -%}}
{paths}
        <path class="lp-map__outline" d="" aria-hidden="true"></path>
      </svg>
      <p class="lp-map__credit">Figure: Suami H, Yamashita S, Soto-Miranda MA, Chang DW. Lymphatic Territories (Lymphosomes) in a Canine. <em>PLoS ONE</em> 2013;8(7):e69222. <a href="https://doi.org/10.1371/journal.pone.0069222" target="_blank" rel="noopener">doi.org/10.1371/journal.pone.0069222</a>. Licensed <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>. Interactive zones added by Mirevia.</p>
    </div>
    <div class="lp-map__legend">
{btns}
    </div>
  </div>
</section>
<script>
(function () {{
  var root = document.getElementById('lp-map-{{{{ section.id }}}}');
  if (!root || root.dataset.ready) return;
  root.dataset.ready = '1';
  var status = root.querySelector('[data-map-status]');
  var prompt = status.textContent;
  var zones = root.querySelectorAll('.lp-map__zone');
  var btns = root.querySelectorAll('[data-zone-btn]');
  var outline = root.querySelector('.lp-map__outline');
  var locked = null;
  function el(tag, cls, text) {{ var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }}
  function show(n) {{
    root.classList.toggle('is-active', !!n);
    zones.forEach(function (z) {{ z.classList.toggle('is-on', z.getAttribute('data-zone') === n); }});
    btns.forEach(function (b) {{ var on = b.getAttribute('data-zone-btn') === n; b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); }});
    status.textContent = '';
    if (!n) {{ status.textContent = prompt; outline.setAttribute('d', ''); return; }}
    var b = root.querySelector('[data-zone-btn="' + n + '"]');
    var z = root.querySelector('.lp-map__zone[data-zone="' + n + '"]');
    outline.setAttribute('d', z ? z.getAttribute('d') : '');
    var num = el('span', 'lp-map__num', n); num.style.setProperty('--c', b.style.getPropertyValue('--c'));
    status.appendChild(num);
    status.appendChild(el('strong', 'lp-map__area', b.getAttribute('data-area')));
    status.appendChild(el('span', 'lp-map__arrow', '\\u2192'));
    status.appendChild(el('span', 'lp-map__node', b.getAttribute('data-node')));
  }}
  function toggle(n) {{ locked = locked === n ? null : n; show(locked); }}
  zones.forEach(function (z) {{
    var n = z.getAttribute('data-zone');
    z.addEventListener('pointerenter', function (ev) {{ if (ev.pointerType === 'mouse') show(n); }});
    z.addEventListener('click', function () {{ toggle(n); }});
  }});
  root.querySelector('.lp-map__svg').addEventListener('pointerleave', function (ev) {{ if (ev.pointerType === 'mouse') show(locked); }});
  btns.forEach(function (b) {{
    var n = b.getAttribute('data-zone-btn');
    b.addEventListener('mouseenter', function () {{ show(n); }});
    b.addEventListener('mouseleave', function () {{ show(locked); }});
    b.addEventListener('focus', function () {{ show(n); }});
    b.addEventListener('blur', function () {{ show(locked); }});
    b.addEventListener('click', function () {{ toggle(n); }});
  }});
}})();
</script>
{{% schema %}}
{{
  "name": "Lymph drops – drain map",
  "class": "lp-section",
  "settings": [
    {{ "type": "image_picker", "id": "image", "label": "Figure", "info": "Use the Suami et al. 2013 lymphosome figure. The zones are traced from it." }},
    {{ "type": "text", "id": "heading", "label": "Heading", "default": "Your dog drains lymph through 10 zones. Here's the map." }},
    {{ "type": "textarea", "id": "text", "label": "Text", "default": "Researchers traced how lymph from a dog's skin flows to 10 groups of lymph nodes. Hover or tap a zone to see where it drains." }},
    {{ "type": "text", "id": "prompt", "label": "Prompt above the figure", "default": "Hover or tap a zone to explore" }},
    {{ "type": "select", "id": "tone", "label": "Background", "default": "cream", "options": [
      {{ "value": "cream", "label": "Cream" }}, {{ "value": "white", "label": "White" }}, {{ "value": "sage", "label": "Sage" }}
    ] }},
    {{ "type": "range", "id": "pad_top", "label": "Top spacing", "min": 0, "max": 160, "step": 8, "unit": "px", "default": 88 }},
    {{ "type": "range", "id": "pad_bottom", "label": "Bottom spacing", "min": 0, "max": 160, "step": 8, "unit": "px", "default": 88 }}
  ],
  "presets": [{{ "name": "Lymph drops – drain map" }}]
}}
{{% endschema %}}
'''
open('/home/user/Mirevia/shopify/lymph-drops/sections/lp-lymph-map.liquid','w').write(liq)
print(len(liq))
