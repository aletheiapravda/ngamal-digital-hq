import glob, json, os, re

def generate_knowledge_graph_json():
    nodes, links, slug_map = [], [], {}
    cat_meta = {
        "index": ("Root", "#10b981"),
        "about": ("Profil", "#14b8a6"),
        "contact": ("Profil", "#14b8a6"),
        "craft": ("Project Showcase", "#22c55e"),
        "mindmap": ("Ideas & Insights", "#f59e0b"),
        "future-blueprint": ("Future Blueprint", "#38bdf8"),
        "notes": ("Digital Notes", "#c084fc"),
    }
    for path in sorted(glob.glob("content/**/*.md", recursive=True)):
        rel = os.path.relpath(path, "content").replace("\\", "/")
        if rel.endswith("/index.md") or rel == "knowledge-graph.md":
            continue
        slug = rel[:-3]
        folder = slug.split("/")[0] if "/" in slug else slug
        cat_label, color = cat_meta.get(folder, ("Catatan", "#94a3b8"))
        txt = open(path, encoding="utf-8").read()
        m = re.search(r'^title:\s*["\x27]?(.*?)["\x27]?\s*$', txt, re.M)
        title = m.group(1).strip() if m else os.path.basename(slug)
        label = title[:42] + "..." if len(title) > 45 else title
        node = {"id": slug, "title": title, "label": label, "category": cat_label, "color": color, "url": "/" + slug}
        nodes.append(node)
        slug_map[slug] = node

    seen = set()
    for path in sorted(glob.glob("content/**/*.md", recursive=True)):
        rel = os.path.relpath(path, "content").replace("\\", "/")
        if rel.endswith("/index.md") or rel == "knowledge-graph.md":
            continue
        src = rel[:-3]
        txt = open(path, encoding="utf-8").read()
        for m in re.finditer(r"\[\[([^\]|#]+)", txt):
            tgt = m.group(1).strip()
            if tgt in slug_map and tgt != src and (src, tgt) not in seen:
                seen.add((src, tgt))
                lbl = "Arah Integrasi" if tgt.startswith("future-blueprint/") else ("Teknis & Refleksi" if tgt.startswith("notes/") else ("Gagasan Payung" if tgt.startswith("mindmap/") else "Terkait"))
                links.append({"source": src, "target": tgt, "label": lbl})
        if src != "index" and not any(e[0] == src for e in seen):
            hub = "mindmap/ekosistem-digital-pelayanan-sosial" if "mindmap/ekosistem-digital-pelayanan-sosial" in slug_map else "index"
            if hub in slug_map and hub != src:
                seen.add((src, hub))
                links.append({"source": src, "target": hub, "label": "Mewadahi"})

    os.makedirs("content/assets", exist_ok=True)
    open("content/assets/knowledge-graph-data.json", "w", encoding="utf-8").write(json.dumps({"nodes": nodes, "links": links}, ensure_ascii=False, indent=2))
    print(f"LANGKAH 1 SUKSES: {len(nodes)} simpul, {len(links)} relasi.")

if __name__ == "__main__":
    generate_knowledge_graph_json()
