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
    <div id="ngamal-kg-zoom-controls" aria-label="Kontrol zoom peta">
      <button type="button" class="kg-zoom" data-zoom="in" aria-label="Zoom In" title="Zoom In">+</button>
      <button type="button" class="kg-zoom" data-zoom="out" aria-label="Zoom Out" title="Zoom Out">−</button>
      <button type="button" class="kg-zoom kg-reset" data-zoom="reset" aria-label="Reset tampilan" title="Reset">Reset</button>
    </div>
    <svg id="ngamal-kg-svg" viewBox="0 0 1280 860" preserveAspectRatio="xMidYMid meet"></svg>
    <div id="ngamal-kg-tooltip"></div>
  </div>
  <div id="ngamal-kg-footer">
    <span id="ngamal-kg-stats">Memuat jaringan...</span>
    <span>Klik simpul untuk buka artikel · Seret simpul/kanvas · Gulir untuk zoom</span>
  </div>
</div>

<script>
(function(){
  const svg = document.getElementById("ngamal-kg-svg"), tip = document.getElementById("ngamal-kg-tooltip"), stats = document.getElementById("ngamal-kg-stats");
  if (!svg) return;
  fetch("/assets/knowledge-graph-data.json?v=" + Date.now()).then(r => r.json()).then(data => {
    const W = 1280, H = 860, MIN_ZOOM = 0.55, MAX_ZOOM = 2.5;
    const nodes = data.nodes.map((n, i) => {
      const a = (i / Math.max(1, data.nodes.length)) * Math.PI * 2;
      const rad = n.id === "index" ? 0 : 260 + (i % 3) * 75;
      return { ...n, x: W/2 + Math.cos(a)*rad, y: H/2 + Math.sin(a)*rad };
    });
    const byId = Object.fromEntries(nodes.map(n => [n.id, n]));
    const links = data.links.map(l => ({ ...l, s: byId[l.source], t: byId[l.target] })).filter(l => l.s && l.t);
    const neighbors = new Map(nodes.map(n => [n.id, new Set()]));
    links.forEach(l => { neighbors.get(l.s.id).add(l.t.id); neighbors.get(l.t.id).add(l.s.id); });
    stats.textContent = `${nodes.length} Simpul Artikel · ${links.length} Garis Relasi`;
    for (let st = 0; st < 360; st++) {
      for (let i = 0; i < nodes.length; i++) for (let j = i + 1; j < nodes.length; j++) {
        const a = nodes[i], b = nodes[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1;
        if (d < 235) { const f = (235 - d) * 0.075; if (a.id !== "index") { a.x -= (dx/d)*f; a.y -= (dy/d)*f; } if (b.id !== "index") { b.x += (dx/d)*f; b.y += (dy/d)*f; } }
      }
      for (const l of links) {
        const dx = l.t.x - l.s.x, dy = l.t.y - l.s.y, d = Math.hypot(dx, dy) || 1, f = (d - 270) * 0.006;
        if (l.s.id !== "index") { l.s.x += (dx/d)*f; l.s.y += (dy/d)*f; }
        if (l.t.id !== "index") { l.t.x -= (dx/d)*f; l.t.y -= (dy/d)*f; }
      }
      for (let i = 0; i < nodes.length; i++) for (let j = i + 1; j < nodes.length; j++) {
        const a = nodes[i], b = nodes[j], dx = b.x - a.x, dy = b.y - a.y;
        const aw = Math.min(190, Math.max(110, a.label.length * 5.5 + 22));
        const bw = Math.min(190, Math.max(110, b.label.length * 5.5 + 22));
        const overlapX = (aw + bw) / 2 + 18 - Math.abs(dx), overlapY = 34 - Math.abs(dy);
        if (overlapX > 0 && overlapY > 0) {
          if (overlapX < overlapY) {
            const force = overlapX * 0.6, direction = Math.sign(dx) || (i % 2 ? 1 : -1);
            if (a.id !== "index") a.x -= direction * force;
            if (b.id !== "index") b.x += direction * force;
          } else {
            const force = overlapY * 0.6, direction = Math.sign(dy) || (i % 2 ? 1 : -1);
            if (a.id !== "index") a.y -= direction * force;
            if (b.id !== "index") b.y += direction * force;
          }
        }
      }
      for (const n of nodes) { n.x = Math.max(110, Math.min(W - 110, n.x)); n.y = Math.max(45, Math.min(H - 45, n.y)); }
    }
    const ns = "http://www.w3.org/2000/svg";
    const defs = document.createElementNS(ns, "defs"), glow = document.createElementNS(ns, "filter");
    glow.setAttribute("id", "kg-glow"); glow.setAttribute("x", "-80%"); glow.setAttribute("y", "-80%"); glow.setAttribute("width", "260%"); glow.setAttribute("height", "260%");
    const blur = document.createElementNS(ns, "feGaussianBlur"); blur.setAttribute("stdDeviation", "3"); blur.setAttribute("result", "blur");
    const merge = document.createElementNS(ns, "feMerge");
    ["blur", "SourceGraphic"].forEach(input => { const node = document.createElementNS(ns, "feMergeNode"); node.setAttribute("in", input); merge.appendChild(node); });
    glow.appendChild(blur); glow.appendChild(merge); defs.appendChild(glow); svg.appendChild(defs);
    const viewport = document.createElementNS(ns, "g"), lLayer = document.createElementNS(ns, "g"), nLayer = document.createElementNS(ns, "g");
    viewport.appendChild(lLayer); viewport.appendChild(nLayer); svg.appendChild(viewport);
    const lEls = links.map((l, i) => {
      const path = document.createElementNS(ns, "path");
      path.classList.add("kg-link");
      path.setAttribute("fill", "none"); path.setAttribute("stroke", l.s.color || l.t.color || "#94a3b8");
      path.setAttribute("stroke-width", "1.6"); path.setAttribute("stroke-linecap", "round");
      path.setAttribute("filter", "url(#kg-glow)");
      lLayer.appendChild(path);
      return { l, path, bend: i % 2 ? 18 : -18 };
    });
    let cat = "ALL", nodeDrag = null, panDrag = null, hovered = null, suppressClick = false;
    let zoom = 1, panX = 0, panY = 0;
    function updateViewport() { viewport.setAttribute("transform", `translate(${panX} ${panY}) scale(${zoom})`); }
    function pointInSvg(clientX, clientY) {
      const pt = svg.createSVGPoint(); pt.x = clientX; pt.y = clientY;
      return pt.matrixTransform(svg.getScreenCTM().inverse());
    }
    const nEls = nodes.map(n => {
      const g = document.createElementNS(ns, "g"); g.classList.add("kg-node");
      const w = Math.min(190, Math.max(110, n.label.length * 5.5 + 22));
      const rect = document.createElementNS(ns, "rect");
      rect.classList.add("kg-node-pill");
      rect.setAttribute("x", -w/2); rect.setAttribute("y", -14); rect.setAttribute("width", w); rect.setAttribute("height", 28); rect.setAttribute("rx", 14);
      rect.setAttribute("stroke", n.color); rect.setAttribute("stroke-width", n.id === "index" ? "2.4" : "1.5");
      const txt = document.createElementNS(ns, "text");
      txt.classList.add("kg-node-label");
      txt.setAttribute("font-size", "10"); txt.setAttribute("text-anchor", "middle"); txt.setAttribute("dominant-baseline", "central"); txt.textContent = n.label;
      g.appendChild(rect); g.appendChild(txt); nLayer.appendChild(g);
      g.onmouseenter = () => {
        hovered = n; tip.replaceChildren();
        const title = document.createElement("strong"), detail = document.createElement("small");
        title.textContent = n.title; detail.textContent = `${n.category} · Klik untuk buka`;
        tip.append(title, document.createElement("br"), detail); tip.style.display = "block"; draw();
      };
      g.onmouseleave = () => { hovered = null; tip.style.display = "none"; draw(); };
      g.onpointerdown = e => {
        e.stopPropagation();
        if (e.button !== 0) return;
        nodeDrag = { n, moved: false, sx: e.clientX, sy: e.clientY };
      };
      g.onclick = e => {
        e.stopPropagation();
        if (suppressClick) { suppressClick = false; return; }
        window.location.href = n.url;
      };
      return { n, g, rect };
    });
    svg.addEventListener("pointerdown", e => {
      if (e.button !== 0 || e.target.closest("g") && e.target.closest("g").parentNode === nLayer) return;
      const p = pointInSvg(e.clientX, e.clientY);
      panDrag = { x: p.x, y: p.y };
      svg.classList.add("is-panning");
    });
    window.addEventListener("pointermove", e => {
      if (nodeDrag) {
        const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
        const p = pt.matrixTransform(nLayer.getScreenCTM().inverse());
        if (Math.hypot(e.clientX - nodeDrag.sx, e.clientY - nodeDrag.sy) > 4) nodeDrag.moved = true;
        nodeDrag.n.x = Math.max(110, Math.min(W - 110, p.x)); nodeDrag.n.y = Math.max(45, Math.min(H - 45, p.y));
        draw();
      } else if (panDrag) {
        const p = pointInSvg(e.clientX, e.clientY);
        panX += p.x - panDrag.x; panY += p.y - panDrag.y;
        panDrag.x = p.x; panDrag.y = p.y; updateViewport();
      }
    });
    window.addEventListener("pointerup", () => {
      if (nodeDrag && nodeDrag.moved) suppressClick = true;
      nodeDrag = null; panDrag = null; svg.classList.remove("is-panning");
    });
    function zoomAt(factor, clientX, clientY) {
      const p = pointInSvg(clientX, clientY), next = Math.max(MIN_ZOOM, Math.min(MAX_ZOOM, zoom * factor));
      panX += p.x * (zoom - next);
      panY += p.y * (zoom - next);
      zoom = next; updateViewport();
    }
    svg.addEventListener("wheel", e => {
      e.preventDefault(); zoomAt(e.deltaY < 0 ? 1.12 : 1 / 1.12, e.clientX, e.clientY);
    }, { passive: false });
    document.querySelectorAll("#ngamal-kg-zoom-controls [data-zoom]").forEach(b => b.onclick = () => {
      if (b.dataset.zoom === "reset") { zoom = 1; panX = 0; panY = 0; updateViewport(); return; }
      const rect = svg.getBoundingClientRect();
      zoomAt(b.dataset.zoom === "in" ? 1.2 : 1 / 1.2, rect.left + rect.width / 2, rect.top + rect.height / 2);
    });
    function draw() {
      lEls.forEach(({ l, path, bend }) => {
        const vis = cat === "ALL" || l.s.category === cat || l.t.category === cat;
        const related = hovered && (l.s.id === hovered.id || l.t.id === hovered.id);
        const dx = l.t.x - l.s.x, dy = l.t.y - l.s.y, d = Math.hypot(dx, dy) || 1;
        const cx = (l.s.x + l.t.x) / 2 - (dy / d) * bend, cy = (l.s.y + l.t.y) / 2 + (dx / d) * bend;
        path.setAttribute("d", `M ${l.s.x} ${l.s.y} Q ${cx} ${cy} ${l.t.x} ${l.t.y}`);
        path.style.opacity = hovered ? (related ? "1" : "0.08") : (vis ? "0.56" : "0.08");
        path.style.strokeWidth = related ? "2.8" : "1.6";
      });
      nEls.forEach(({ n, g, rect }) => {
        const vis = cat === "ALL" || n.category === cat || n.id === "index";
        const lit = hovered && (n.id === hovered.id || neighbors.get(hovered.id).has(n.id));
        g.style.opacity = hovered ? (lit ? "1" : "0.14") : (vis ? "1" : "0.16");
        rect.style.filter = lit ? `drop-shadow(0 0 7px ${n.color})` : "";
        g.setAttribute("transform", `translate(${n.x}, ${n.y})`);
      });
    }
    document.querySelectorAll(".kg-filter").forEach(b => b.onclick = () => {
      document.querySelectorAll(".kg-filter").forEach(x => x.classList.remove("active"));
      b.classList.add("active"); cat = b.dataset.cat; draw();
    });
    updateViewport(); draw();
  }).catch(error => {
    stats.textContent = "Gagal memuat jaringan.";
    console.error("Gagal memuat data Knowledge Graph:", error);
  });
})();
</script>
