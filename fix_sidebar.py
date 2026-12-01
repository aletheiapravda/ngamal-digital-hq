with open("quartz/components/scripts/spa.inline.ts", "r", encoding="utf-8") as f:
    src = f.read()

marker = "// NGAMAL_MENU_START"
if marker in src:
    src = src.split(marker)

addon = """// NGAMAL_MENU_START
function renderNgamalSidebar() {
  const html = '<div class="ngamal-sb-list">' +
    '<a href="/" class="ngamal-sb-link"><span class="ngamal-sb-title">Home</span><span class="ngamal-sb-sub">Beranda utama</span></a>' +
    '<a href="/about" class="ngamal-sb-link"><span class="ngamal-sb-title">About Me</span><span class="ngamal-sb-sub">Profil dan perjalanan</span></a>' +
    '<div class="ngamal-sb-divider"></div>' +
    '<button type="button" class="ngamal-sb-dropdown-btn" aria-expanded="true"><span>EXPLORE</span><svg class="ngamal-sb-chevron" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg></button>' +
    '<div class="ngamal-sb-dropdown-panel">' +
      '<a href="/mindmap/" class="ngamal-sb-link"><span class="ngamal-sb-title">Knowledge Graph</span><span class="ngamal-sb-sub">Jaringan pengetahuan</span></a>' +
      '<a href="/craft/" class="ngamal-sb-link"><span class="ngamal-sb-title">Project Showcase</span><span class="ngamal-sb-sub">Karya dan inovasi</span></a>' +
      '<a href="/mindmap/konsep-second-brain" class="ngamal-sb-link"><span class="ngamal-sb-title">Ideas &amp; Insights</span><span class="ngamal-sb-sub">Gagasan dan pemikiran</span></a>' +
      '<a href="/future-blueprint/" class="ngamal-sb-link"><span class="ngamal-sb-title">Future Blueprint</span><span class="ngamal-sb-sub">Peta jalan pengembangan</span></a>' +
      '<a href="/craft/membangun-taman-digital" class="ngamal-sb-link"><span class="ngamal-sb-title">Digital Notes</span><span class="ngamal-sb-sub">Catatan dan dokumentasi</span></a>' +
    '</div>' +
    '<div class="ngamal-sb-divider"></div>' +
    '<a href="/about#terhubung-dengan-saya" class="ngamal-sb-link"><span class="ngamal-sb-title">Contact</span><span class="ngamal-sb-sub">Hubungi saya</span></a>' +
  '</div>';

  document.querySelectorAll(".explorer-content").forEach(function(el) {
    if (!el.querySelector(".ngamal-sb-list")) {
      el.insertAdjacentHTML("afterbegin", html);
      var btn = el.querySelector(".ngamal-sb-dropdown-btn");
      var panel = el.querySelector(".ngamal-sb-dropdown-panel");
      if (btn && panel) {
        btn.onclick = function(e) {
          e.preventDefault();
          e.stopPropagation();
          var open = btn.getAttribute("aria-expanded") === "true";
          btn.setAttribute("aria-expanded", String(!open));
          panel.classList.toggle("is-collapsed", open);
        };
      }
    }
  });
}
document.addEventListener("nav", renderNgamalSidebar);
window.addEventListener("DOMContentLoaded", renderNgamalSidebar);
renderNgamalSidebar();
"""

with open("quartz/components/scripts/spa.inline.ts", "w", encoding="utf-8") as f:
    f.write(src.strip() + "\n\n" + addon)
print("SUKSES! Script sidebar dipulihkan.")
