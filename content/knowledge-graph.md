---
title: "Knowledge Graph: Peta Jaringan Pengetahuan"
---

Peta jaringan interaktif di bawah ini memetakan **seluruh simpul artikel dan relasi keterhubungannya** secara otomatis. Klik simpul untuk membaca catatan, seret untuk menata posisi, atau saring berdasarkan kategori.

<div id="ngamal-kg-wrapper">
  <div id="ngamal-kg-toolbar">
    <button class="kg-filter active" data-cat="ALL">Semua Simpul</button>
    <button class="kg-filter" data-cat="Project Showcase">Project Showcase</button>
    <button class="kg-filter" data-cat="Ideas & Insights">Ideas &amp; Insights</button>
    <button class="kg-filter" data-cat="Future Blueprint">Future Blueprint</button>
    <button class="kg-filter" data-cat="Digital Notes">Digital Notes</button>
  </div>
  <div id="ngamal-kg-stage">
    <svg id="ngamal-kg-svg" viewBox="0 0 960 580" preserveAspectRatio="xMidYMid meet"></svg>
    <div id="ngamal-kg-tooltip"></div>
  </div>
  <div id="ngamal-kg-footer">
    <span id="ngamal-kg-stats">Memuat jaringan...</span>
    <span>Klik simpul untuk buka artikel · Seret untuk menggeser</span>
  </div>
</div>

<script>
(function(){
  const svg = document.getElementById("ngamal-kg-svg"), tip = document.getElementById("ngamal-kg-tooltip"), stats = document.getElementById("ngamal-kg-stats");
  if (!svg) return;
  fetch("/assets/knowledge-graph-data.json?v=" + Date.now()).then(r => r.json()).then(data => {
    const W = 960, H = 580;
    const nodes = data.nodes.map((n, i) => {
      const a = (i / Math.max(1, data.nodes.length)) * Math.PI * 2;
      const rad = n.id === "index" ? 0 : 160 + (i % 3) * 55;
      return { ...n, x: W/2 + Math.cos(a)*rad, y: H/2 + Math.sin(a)*rad };
    });
    const byId = Object.fromEntries(nodes.map(n => [n.id, n]));
    const links = data.links.map(l => ({ ...l, s: byId[l.source], t: byId[l.target] })).filter(l => l.s && l.t);
    stats.textContent = `${nodes.length} Simpul Artikel · ${links.length} Garis Relasi`;
    for (let st = 0; st < 200; st++) {
      for (let i = 0; i < nodes.length; i++) for (let j = i + 1; j < nodes.length; j++) {
        const a = nodes[i], b = nodes[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1;
        if (d < 145) { const f = (145 - d) * 0.045; if (a.id !== "index") { a.x -= (dx/d)*f; a.y -= (dy/d)*f; } if (b.id !== "index") { b.x += (dx/d)*f; b.y += (dy/d)*f; } }
      }
      for (const l of links) {
        const dx = l.t.x - l.s.x, dy = l.t.y - l.s.y, d = Math.hypot(dx, dy) || 1, f = (d - 170) * 0.015;
        if (l.s.id !== "index") { l.s.x += (dx/d)*f; l.s.y += (dy/d)*f; }
        if (l.t.id !== "index") { l.t.x -= (dx/d)*f; l.t.y -= (dy/d)*f; }
      }
      for (const n of nodes) { n.x = Math.max(100, Math.min(W - 100, n.x)); n.y = Math.max(40, Math.min(H - 40, n.y)); }
    }
    const ns = "http://www.w3.org/2000/svg";
    svg.innerHTML = `<defs><marker id="kg-arr" viewBox="0 0 10 10" refX="25" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="rgba(148,163,184,0.65)"/></marker></defs>`;
    const lLayer = document.createElementNS(ns, "g"), nLayer = document.createElementNS(ns, "g");
    svg.appendChild(lLayer); svg.appendChild(nLayer);
    const lEls = links.map(l => {
      const line = document.createElementNS(ns, "line");
      line.setAttribute("stroke", "rgba(148,163,184,0.4)"); line.setAttribute("stroke-width", "1.4"); line.setAttribute("marker-end", "url(#kg-arr)");
      const lbl = document.createElementNS(ns, "text");
      lbl.setAttribute("fill", "#94a3b8"); lbl.setAttribute("font-size", "9"); lbl.setAttribute("text-anchor", "middle"); lbl.textContent = l.label;
      lLayer.appendChild(line); lLayer.appendChild(lbl);
      return { l, line, lbl };
    });
    let cat = "ALL", drag = null;
    const nEls = nodes.map(n => {
      const g = document.createElementNS(ns, "g"); g.style.cursor = "pointer";
      const w = Math.min(190, Math.max(110, n.label.length * 5.5 + 22));
      const rect = document.createElementNS(ns, "rect");
      rect.setAttribute("x", -w/2); rect.setAttribute("y", -14); rect.setAttribute("width", w); rect.setAttribute("height", 28); rect.setAttribute("rx", 14);
      rect.setAttribute("fill", "#0f172a"); rect.setAttribute("stroke", n.color); rect.setAttribute("stroke-width", n.id === "index" ? "2.4" : "1.5");
      const txt = document.createElementNS(ns, "text");
      txt.setAttribute("fill", "#f8fafc"); txt.setAttribute("font-size", "10"); txt.setAttribute("text-anchor", "middle"); txt.setAttribute("dominant-baseline", "central"); txt.textContent = n.label;
      g.appendChild(rect); g.appendChild(txt); nLayer.appendChild(g);
      g.onmouseenter = () => { tip.style.display = "block"; tip.innerHTML = `<strong>${n.title}</strong><br/><small>${n.category} · Klik untuk buka</small>`; };
      g.onmouseleave = () => { tip.style.display = "none"; };
      g.onmousedown = e => { drag = { n, moved: false, sx: e.clientX, sy: e.clientY }; };
      g.onclick = () => { if (!drag || !drag.moved) window.location.href = n.url; };
      return { n, g };
    });
    window.onmousemove = e => {
      if (!drag) return;
      const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
      const p = pt.matrixTransform(svg.getScreenCTM().inverse());
      if (Math.hypot(e.clientX - drag.sx, e.clientY - drag.sy) > 4) drag.moved = true;
      drag.n.x = Math.max(95, Math.min(W - 95, p.x)); drag.n.y = Math.max(28, Math.min(H - 28, p.y));
      draw();
    };
    window.onmouseup = () => { drag = null; };
    function draw() {
      lEls.forEach(({ l, line, lbl }) => {
        const vis = cat === "ALL" || l.s.category === cat || l.t.category === cat;
        line.style.opacity = vis ? "1" : "0.1"; lbl.style.opacity = vis ? "0.9" : "0.08";
        line.setAttribute("x1", l.s.x); line.setAttribute("y1", l.s.y); line.setAttribute("x2", l.t.x); line.setAttribute("y2", l.t.y);
        lbl.setAttribute("x", (l.s.x + l.t.x)/2); lbl.setAttribute("y", (l.s.y + l.t.y)/2 - 4);
      });
      nEls.forEach(({ n, g }) => {
        const vis = cat === "ALL" || n.category === cat || n.id === "index";
        g.style.opacity = vis ? "1" : "0.16"; g.setAttribute("transform", `translate(${n.x}, ${n.y})`);
      });
    }
    document.querySelectorAll(".kg-filter").forEach(b => b.onclick = () => {
      document.querySelectorAll(".kg-filter").forEach(x => x.classList.remove("active"));
      b.classList.add("active"); cat = b.dataset.cat; draw();
    });
    draw();
  });
})();
</script>
