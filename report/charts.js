/* Minimal SVG chart helpers for the Phase 9 report. Colors come from CSS custom properties. */
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const el = (tag, attrs, parent) => {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  };
  const fmt = (v, d = 1) => (Math.abs(v) >= 1000 ? v.toExponential(2) : Number(v).toFixed(d));

  function ticks(lo, hi, n, log) {
    if (log) {
      const out = [];
      for (let p = Math.floor(Math.log10(lo)); p <= Math.ceil(Math.log10(hi)); p++) {
        const v = Math.pow(10, p);
        if (v >= lo * 0.999 && v <= hi * 1.001) out.push(v);
      }
      return out;
    }
    const step0 = (hi - lo) / n;
    const mag = Math.pow(10, Math.floor(Math.log10(step0)));
    const step = [1, 2, 2.5, 5, 10].map((m) => m * mag).find((s) => s >= step0) || step0;
    const out = [];
    for (let v = Math.ceil(lo / step) * step; v <= hi + 1e-9; v += step) out.push(+v.toFixed(10));
    return out;
  }

  let tip;
  function tooltip() {
    if (!tip) {
      tip = document.createElement("div");
      tip.className = "viz-tip";
      tip.hidden = true;
      document.body.appendChild(tip);
    }
    return tip;
  }
  function showTip(html, evt) {
    const t = tooltip();
    t.innerHTML = html;
    t.hidden = false;
    const pad = 12;
    let x = evt.clientX + pad, y = evt.clientY + pad;
    const r = t.getBoundingClientRect();
    if (x + r.width > window.innerWidth - 8) x = evt.clientX - r.width - pad;
    if (y + r.height > window.innerHeight - 8) y = evt.clientY - r.height - pad;
    t.style.left = x + "px";
    t.style.top = y + "px";
  }
  const hideTip = () => { if (tip) tip.hidden = true; };

  /**
   * spec: {w,h, x:{label,min,max,log}, y:{label,min,max,log}, series:[{name, color, x[], y[],
   *        err?, kind:'line'|'dots'|'dash', width?}], refLines?:[{x?|y?, label}], xfmt, yfmt}
   */
  function plot(container, spec) {
    const W = spec.w || 640, H = spec.h || 360;
    const m = { l: 56, r: 16, t: 14, b: 44 };
    const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": spec.aria || "chart", class: "viz" });
    container.appendChild(svg);
    const X = spec.x, Y = spec.y;
    const sx = (v) => m.l + (X.log ? (Math.log10(v) - Math.log10(X.min)) / (Math.log10(X.max) - Math.log10(X.min))
                                   : (v - X.min) / (X.max - X.min)) * (W - m.l - m.r);
    const sy = (v) => H - m.b - (Y.log ? (Math.log10(v) - Math.log10(Y.min)) / (Math.log10(Y.max) - Math.log10(Y.min))
                                      : (v - Y.min) / (Y.max - Y.min)) * (H - m.t - m.b);
    const g = el("g", {}, svg);
    for (const v of ticks(Y.min, Y.max, 5, Y.log)) {
      el("line", { x1: m.l, x2: W - m.r, y1: sy(v), y2: sy(v), class: "grid" }, g);
      const t = el("text", { x: m.l - 8, y: sy(v) + 4, class: "tick", "text-anchor": "end" }, g);
      t.textContent = spec.yfmt ? spec.yfmt(v) : (Y.log ? v : fmt(v, v % 1 ? 1 : 0));
    }
    for (const v of ticks(X.min, X.max, 6, X.log)) {
      const t = el("text", { x: sx(v), y: H - m.b + 18, class: "tick", "text-anchor": "middle" }, g);
      t.textContent = spec.xfmt ? spec.xfmt(v) : (X.log ? v : fmt(v, v % 1 ? 1 : 0));
    }
    el("line", { x1: m.l, x2: W - m.r, y1: H - m.b, y2: H - m.b, class: "axis" }, g);
    const xl = el("text", { x: (m.l + W - m.r) / 2, y: H - 6, class: "axlabel", "text-anchor": "middle" }, g);
    xl.textContent = X.label;
    const yl = el("text", { x: 14, y: (m.t + H - m.b) / 2, class: "axlabel", "text-anchor": "middle",
                             transform: `rotate(-90 14 ${(m.t + H - m.b) / 2})` }, g);
    yl.textContent = Y.label;

    for (const rl of spec.refLines || []) {
      if (rl.y !== undefined) {
        el("line", { x1: m.l, x2: W - m.r, y1: sy(rl.y), y2: sy(rl.y), class: "ref" }, g);
        const t = el("text", { x: W - m.r - 4, y: sy(rl.y) - 5, class: "reflabel", "text-anchor": "end" }, g);
        t.textContent = rl.label;
      }
      if (rl.x !== undefined) {
        el("line", { x1: sx(rl.x), x2: sx(rl.x), y1: m.t, y2: H - m.b, class: "ref" }, g);
        const t = el("text", { x: sx(rl.x) + 4, y: m.t + 10, class: "reflabel" }, g);
        t.textContent = rl.label;
      }
    }

    const clip = (v, a) => Math.max(a.min, Math.min(a.max, v));
    for (const s of spec.series) {
      const pts = s.x.map((xv, i) => [xv, s.y[i]]).filter((p) => isFinite(p[1]) && p[1] !== null &&
        (!Y.log || p[1] > 0) && (!X.log || p[0] > 0));
      if (s.kind === "dots") {
        for (let i = 0; i < pts.length; i++) {
          const [xv, yv] = pts[i];
          if (s.err) {
            const e = s.err[s.x.indexOf(xv)];
            el("line", { x1: sx(xv), x2: sx(xv), y1: sy(clip(yv - e, Y)), y2: sy(clip(yv + e, Y)),
                         stroke: s.color, class: "errbar" }, g);
          }
          el("circle", { cx: sx(clip(xv, X)), cy: sy(clip(yv, Y)), r: s.r || 3, fill: s.color, class: "dot" }, g);
        }
      } else {
        const inr = pts.filter((p) => p[1] >= Y.min && p[1] <= Y.max && p[0] >= X.min && p[0] <= X.max);
        const d = inr.map((p, i) => (i ? "L" : "M") + sx(clip(p[0], X)).toFixed(1) + " " + sy(clip(p[1], Y)).toFixed(1)).join("");
        el("path", { d, fill: "none", stroke: s.color, "stroke-width": s.width || 2,
                     "stroke-dasharray": s.kind === "dash" ? "5 4" : "none", class: "ln" }, g);
      }
    }

    // hover: nearest x (crosshair) for line charts, nearest point for scatter
    const hit = el("rect", { x: m.l, y: m.t, width: W - m.l - m.r, height: H - m.t - m.b, fill: "transparent" }, svg);
    const cross = el("line", { y1: m.t, y2: H - m.b, class: "cross", visibility: "hidden" }, svg);
    hit.addEventListener("mousemove", (evt) => {
      const pt = svg.createSVGPoint(); pt.x = evt.clientX; pt.y = evt.clientY;
      const p = pt.matrixTransform(svg.getScreenCTM().inverse());
      if (spec.scatterHover) {
        let best = null, bd = 1e9;
        for (const s of spec.series) {
          if (s.kind !== "dots") continue;
          s.x.forEach((xv, i) => {
            const d = Math.hypot(sx(xv) - p.x, sy(s.y[i]) - p.y);
            if (d < bd) { bd = d; best = { s, i }; }
          });
        }
        if (best && bd < 24) showTip(spec.scatterHover(best.s, best.i), evt); else hideTip();
        return;
      }
      const base = spec.series[0];
      let bi = 0, bd = 1e9;
      base.x.forEach((xv, i) => { const d = Math.abs(sx(xv) - p.x); if (d < bd) { bd = d; bi = i; } });
      const xv = base.x[bi];
      cross.setAttribute("x1", sx(xv)); cross.setAttribute("x2", sx(xv)); cross.setAttribute("visibility", "visible");
      let html = `<b>${X.label.split(" [")[0]} ${fmt(xv, 2)}</b>`;
      for (const s of spec.series) {
        const j = s.x.indexOf(xv);
        if (j < 0 || !isFinite(s.y[j])) continue;
        html += `<div><i style="background:${s.color}"></i>${s.name}: ${fmt(s.y[j], 1)}${s.err ? " ± " + fmt(s.err[j], 1) : ""}</div>`;
      }
      showTip(html, evt);
    });
    hit.addEventListener("mouseleave", () => { hideTip(); cross.setAttribute("visibility", "hidden"); });
    return svg;
  }

  function legend(container, series) {
    const d = document.createElement("div");
    d.className = "legend";
    for (const s of series) {
      const span = document.createElement("span");
      span.innerHTML = `<i class="${s.kind || "line"}" style="--c:${s.color}"></i>${s.name}`;
      d.appendChild(span);
    }
    container.appendChild(d);
  }

  /** Horizontal bars with optional error bars. rows:[{label, value, err?, color, note?}] */
  function hbars(container, rows, opts) {
    const W = opts.w || 640, rowH = 30, m = { l: opts.left || 190, r: 70, t: 8, b: 34 };
    const H = m.t + m.b + rows.length * rowH;
    const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, class: "viz", role: "img", "aria-label": opts.aria || "bar chart" });
    container.appendChild(svg);
    const lo = opts.min, hi = opts.max;
    const sx = (v) => m.l + (v - lo) / (hi - lo) * (W - m.l - m.r);
    for (const v of ticks(lo, hi, 5)) {
      el("line", { x1: sx(v), x2: sx(v), y1: m.t, y2: H - m.b, class: "grid" }, svg);
      const t = el("text", { x: sx(v), y: H - m.b + 16, class: "tick", "text-anchor": "middle" }, svg);
      t.textContent = opts.tfmt ? opts.tfmt(v) : fmt(v, v % 1 ? 1 : 0);
    }
    const xl = el("text", { x: (m.l + W - m.r) / 2, y: H - 4, class: "axlabel", "text-anchor": "middle" }, svg);
    xl.textContent = opts.label;
    if (lo < 0) el("line", { x1: sx(0), x2: sx(0), y1: m.t, y2: H - m.b, class: "axis" }, svg);
    rows.forEach((r, i) => {
      const y = m.t + i * rowH + 6, h = rowH - 12;
      const lab = el("text", { x: m.l - 10, y: y + h / 2 + 4, class: "barlabel", "text-anchor": "end" }, svg);
      lab.textContent = r.label;
      const x0 = sx(Math.max(lo, Math.min(0, r.value))), x1 = sx(Math.min(hi, Math.max(0, r.value)));
      const x0c = lo > 0 ? sx(lo) : x0;
      const rect = el("rect", { x: Math.min(x0c, x1), y, width: Math.max(Math.abs(x1 - x0c), 1), height: h, rx: 3,
                                fill: r.color, class: "bar" }, svg);
      if (r.err) {
        el("line", { x1: sx(Math.max(lo, r.value - r.err)), x2: sx(Math.min(hi, r.value + r.err)), y1: y + h / 2, y2: y + h / 2,
                     class: "barerr" }, svg);
      }
      const vt = el("text", { x: Math.max(x1, sx(Math.min(hi, r.value + (r.err || 0)))) + 6, y: y + h / 2 + 4, class: "barval" }, svg);
      vt.textContent = r.text || fmt(r.value, opts.digits ?? 2);
      rect.addEventListener("mousemove", (e) => showTip(`<b>${r.label}</b><div>${r.note || vt.textContent}</div>`, e));
      rect.addEventListener("mouseleave", hideTip);
    });
  }

  window.Viz = { plot, legend, hbars };
})();
