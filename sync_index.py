import glob, os, re

STATUS_MAP = {
    "evergreen": "🌳 Evergreen",
    "budding": "🌿 Budding",
    "seedling": "🌱 Seedling",
}

def get_meta(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    fm_match = re.match(r"^---\s*\n([\s\S]*?)\n---", text)
    if not fm_match:
        return os.path.basename(filepath), "", ""
    fm = fm_match.group(1)
    title_m = re.search(r'^title:\s*["\']?(.*?)["\']?\s*$', fm, re.M)
    title = title_m.group(1) if title_m else os.path.basename(filepath)
    
    status_label = ""
    for tag, label in STATUS_MAP.items():
        if re.search(rf"-\s*{tag}\b", fm):
            status_label = label
            break

    url_m = re.search(r"\[[^\]]+\]\((https?://[^\)]+)\)", text)
    live_url = url_m.group(1) if url_m else ""
    return title, status_label, live_url

def update_folder_index(folder, heading, intro):
    files = sorted(glob.glob(f"content/{folder}/*.md"))
    items = []
    for fp in files:
        if fp.endswith("index.md"):
            continue
        slug = os.path.splitext(os.path.basename(fp))[0]
        title, status, url = get_meta(fp)
        line = f"- [[{folder}/{slug}|{title}]]"
        if status:
            line += f" *({status})*"
        if url:
            line += f" — [Live Demo]({url})"
        items.append(line)

    index_path = f"content/{folder}/index.md"
    title_cap = {"craft": "Project Showcase", "mindmap": "Knowledge Graph", "future-blueprint": "Future Blueprint"}.get(folder, folder.title())
    body = f"---\ntitle: {title_cap}\n---\n\n{intro}\n\n### {heading}\n" + "\n".join(items) + "\n"
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(body)
    print(f"Tersinkronisasi: {index_path} ({len(items)} item)")

update_folder_index(
    "craft",
    "Proyek & Eksplorasi Utama",
    "Daftar karya, aplikasi yang sedang dibangun, serta dokumentasi rekayasa di balik layar."
)
update_folder_index(
    "mindmap",
    "Catatan & Konsep Aktif",
    "Jaringan catatan belajar, model mental, dan fragmen ide yang saling terhubung."
)

update_folder_index(
    "future-blueprint",
    "Cetak Biru & Peta Jalan Utama",
    "Peta jalan, visi jangka panjang, dan rancangan arsitektur sistem yang sedang disiapkan untuk masa depan."
)
import kg_gen; kg_gen.generate_knowledge_graph_json()
