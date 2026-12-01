import glob, re

MENU_JSX = '''<div class="ngamal-sidebar-menu">
  <a href="/" class="ngamal-sb-item"><span class="ngamal-sb-left"><svg xmlns="http://w3.org" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg><span>Home</span></span><span class="ngamal-sb-desc">Beranda utama</span></a>
  <a href="/about" class="ngamal-sb-item"><span class="ngamal-sb-left"><svg xmlns="http://w3.org" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg><span>About Me</span></span><span class="ngamal-sb-desc">Profil &amp; perjalanan</span></a>
  <div class="ngamal-sb-divider"></div>
  <div class="ngamal-sb-label">EXPLORE</div>
  <a href="/mindmap/" class="ngamal-sb-item"><span class="ngamal-sb-left"><svg xmlns="http://w3.org" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/></svg><span>Knowledge Graph</span></span><span class="ngamal-sb-desc">Jaringan ilmu</span></a>
  <a href="/craft/" class="ngamal-sb-item"><span class="ngamal-sb-left"><svg xmlns="http://w3.org" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/></svg><span>Project Showcase</span></span><span class="ngamal-sb-desc">Karya &amp; inovasi</span></a>
  <a href="/mindmap/konsep-second-brain" class="ngamal-sb-item"><span class="ngamal-sb-left"><svg xmlns="http://w3.org" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/></svg><span>Ideas &amp; Insights</span></span><span class="ngamal-sb-desc">Gagasan</span></a>
  <a href="/future-blueprint/" class="ngamal-sb-item"><span class="ngamal-sb-left"><svg xmlns="http://w3.org" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/></svg><span>Future Blueprint</span></span><span class="ngamal-sb-desc">Peta jalan</span></a>
  <a href="/craft/membangun-taman-digital" class="ngamal-sb-item"><span class="ngamal-sb-left"><svg xmlns="http://w3.org" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"/></svg><span>Digital Notes</span></span><span class="ngamal-sb-desc">Dokumentasi</span></a>
  <div class="ngamal-sb-divider"></div>
  <a href="/about#terhubung-dengan-saya" class="ngamal-sb-item"><span class="ngamal-sb-left"><svg xmlns="http://w3.org" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg><span>Contact</span></span><span class="ngamal-sb-desc">Hubungi saya</span></a>
</div>'''

for path in glob.glob("public/**/*.html", recursive=True):
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()
    if "explorer-content" in html and "ngamal-sidebar-menu" not in html:
        html = html.replace('<div class="explorer-content"', f'<div class="explorer-content">{MENU_JSX}<div style="display:none"')
        # Tutup div tersembunyi sebelum penutup explorer-content
        html = re.sub(r'(<ul class="explorer-ul"[\s\S]*?</ul>)', r'\1</div>', html, count=1)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
print("SUKSES! Menu sidebar Command-List terpasang di seluruh halaman HTML.")
