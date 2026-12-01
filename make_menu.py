menu = [
    ("LINK", "Home", "Beranda utama", "/"),
    ("LINK", "About Me", "Profil dan perjalanan", "/about"),
    ("DIV", "", "", ""),
    ("SEC", "EXPLORE", "", ""),
    ("LINK", "Knowledge Graph", "Jaringan pengetahuan", "/mindmap/"),
    ("LINK", "Project Showcase", "Karya dan inovasi", "/craft/"),
    ("LINK", "Ideas & Insights", "Gagasan dan pemikiran", "/mindmap/konsep-second-brain"),
    ("LINK", "Future Blueprint", "Peta jalan pengembangan", "/future-blueprint/"),
    ("LINK", "Digital Notes", "Catatan dan dokumentasi", "/craft/membangun-taman-digital"),
    ("DIV", "", "", ""),
    ("LINK", "Contact", "Hubungi saya", "/about#terhubung-dengan-saya"),
]

html = '<div class="ngamal-sb-list">'
for kind, title, sub, href in menu:
    if kind == "DIV":
        html += '<div class="ngamal-sb-divider"></div>'
    elif kind == "SEC":
        html += f'<div class="ngamal-sb-section">{title}</div>'
    else:
        sub_tag = f'<span class="ngamal-sb-sub">{sub}</span>' if sub else ''
        html += f'<a href="{href}" class="ngamal-sb-link"><span class="ngamal-sb-title">{title}</span>{sub_tag}</a>'
html += '</div>'

js = f'''function renderNgamalMenu() {{
  document.querySelectorAll(".explorer-content").forEach(el => {{
    if (!el.querySelector(".ngamal-sb-list")) {{
      el.insertAdjacentHTML("afterbegin", `{html}`);
    }}
  }});
}}
document.addEventListener("nav", renderNgamalMenu);
window.addEventListener("DOMContentLoaded", renderNgamalMenu);
renderNgamalMenu();'''

with open("quartz/static/sidebar-menu.js", "w", encoding="utf-8") as f:
    f.write(js)
print("SUKSES! Menu sidebar baru siap.")
