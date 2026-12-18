/* OrbitDemo — the small runtime every live component demo uses.
   OrbitDemo.mount(id, {
     props:   [{name, values:[…], default}            // a Figma variant property → a row of chips (a select above 6 values)
               {name, type:'boolean', default}         // a Figma boolean property → a switch
               {name, type:'text', default}            // a Figma text property → a text input
               {name, type:'number', min, max, step, default}],
     drawn:   state => true | false,                   // optional: is this combination drawn in Figma?
     variant: state => 'Size=Medium, State=Default',   // optional: the Figma variant name; default joins the variant props
     render:  (state, api) => '<html string>',         // the component for this state, styled by the demo's own CSS
     after:   (stage, state, api) => {},               // optional: wire the component's own interactions
   })
   api.set({Prop: value}) updates state, the controls and re-renders. api.state is the current state. */
window.OrbitDemo = (function () {
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  function mount(id, cfg) {
    const root = document.getElementById(id); if (!root) return;
    const stage = root.querySelector('.demo-stage'), bar = root.querySelector('.demo-bar'), ctl = root.querySelector('.demo-controls');
    const state = {}; (cfg.props || []).forEach(p => state[p.name] = p.default !== undefined ? p.default : (p.values ? p.values[0] : p.type === 'boolean' ? false : ''));
    const api = { state, esc, set(patch, opts) { Object.assign(state, patch); if (!opts || !opts.keepControls) controls(); draw(); } };
    const visible = p => !p.when || p.when(state);
    function controls() {
      ctl.innerHTML = (cfg.props || []).filter(visible).map(p => {
        const lab = `<span class="lab">${esc(p.label || p.name)}</span>`;
        if (p.values && p.values.length > 6) return lab + `<select data-p="${esc(p.name)}">${p.values.map(v => `<option${v === state[p.name] ? ' selected' : ''}>${esc(v)}</option>`).join('')}</select>`;
        if (p.values) return lab + `<div class="demo-seg">${p.values.map(v => `<button type="button" data-p="${esc(p.name)}" data-v="${esc(v)}" aria-pressed="${v === state[p.name]}">${esc(v)}</button>`).join('')}</div>`;
        if (p.type === 'boolean') return lab + `<button type="button" class="demo-tog" role="switch" data-p="${esc(p.name)}" aria-checked="${!!state[p.name]}" aria-label="${esc(p.name)}"></button>`;
        if (p.type === 'number') return lab + `<input type="range" data-p="${esc(p.name)}" min="${p.min || 0}" max="${p.max || 100}" step="${p.step || 1}" value="${state[p.name]}">`;
        return lab + `<input type="text" data-p="${esc(p.name)}" value="${esc(state[p.name])}">`;
      }).join('');
      ctl.style.display = ctl.innerHTML ? '' : 'none';
    }
    function draw() {
      stage.innerHTML = cfg.render(state, api);
      const name = cfg.variant ? cfg.variant(state) : (cfg.props || []).filter(p => p.values && visible(p)).map(p => `${p.name}=${state[p.name]}`).join(', ');
      const ok = cfg.drawn ? cfg.drawn(state) : true;
      bar.innerHTML = `<code>${esc(name)}</code>` + (ok ? '' : '<span class="undrawn">Not drawn in Figma</span>');
      if (cfg.after) cfg.after(stage, state, api);
    }
    ctl.addEventListener('click', e => {
      const b = e.target.closest('button[data-p]'); if (!b) return;
      const p = b.dataset.p; api.set({ [p]: b.classList.contains('demo-tog') ? !state[p] : b.dataset.v });
    });
    ctl.addEventListener('input', e => {
      const el = e.target.closest('[data-p]'); if (!el || el.tagName === 'BUTTON') return;
      const def = (cfg.props || []).find(p => p.name === el.dataset.p);
      state[el.dataset.p] = def && def.type === 'number' ? Number(el.value) : el.value;
      if (el.tagName === 'SELECT') controls(); draw();
    });
    controls(); draw();
    return api;
  }
  return { mount, esc };
})();
