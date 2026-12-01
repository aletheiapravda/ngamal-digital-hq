function renderNgamalMenu() {
  document.querySelectorAll(".explorer-content").forEach(el => {
    if (!el.querySelector(".ngamal-sb-list")) {
      el.insertAdjacentHTML("afterbegin", `<div class="ngamal-sb-list"><a href="/" class="ngamal-sb-link"><span class="ngamal-sb-title">Home</span><span class="ngamal-sb-sub">Beranda utama</span></a><a href="/about" class="ngamal-sb-link"><span class="ngamal-sb-title">About Me</span><span class="ngamal-sb-sub">Profil dan perjalanan</span></a><div class="ngamal-sb-divider"></div><div class="ngamal-sb-section">EXPLORE</div><a href="/mindmap/" class="ngamal-sb-link"><span class="ngamal-sb-title">Knowledge Graph</span><span class="ngamal-sb-sub">Jaringan pengetahuan</span></a><a href="/craft/" class="ngamal-sb-link"><span class="ngamal-sb-title">Project Showcase</span><span class="ngamal-sb-sub">Karya dan inovasi</span></a><a href="/mindmap/konsep-second-brain" class="ngamal-sb-link"><span class="ngamal-sb-title">Ideas & Insights</span><span class="ngamal-sb-sub">Gagasan dan pemikiran</span></a><a href="/future-blueprint/" class="ngamal-sb-link"><span class="ngamal-sb-title">Future Blueprint</span><span class="ngamal-sb-sub">Peta jalan pengembangan</span></a><a href="/craft/membangun-taman-digital" class="ngamal-sb-link"><span class="ngamal-sb-title">Digital Notes</span><span class="ngamal-sb-sub">Catatan dan dokumentasi</span></a><div class="ngamal-sb-divider"></div><a href="/about#terhubung-dengan-saya" class="ngamal-sb-link"><span class="ngamal-sb-title">Contact</span><span class="ngamal-sb-sub">Hubungi saya</span></a></div>`);
    }
  });
}
document.addEventListener("nav", renderNgamalMenu);
window.addEventListener("DOMContentLoaded", renderNgamalMenu);
renderNgamalMenu();