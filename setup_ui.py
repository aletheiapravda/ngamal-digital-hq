with open("quartz/styles/custom.scss", "r", encoding="utf-8") as f:
    css = f.read()

marker = "/* NGAMAL_UI_START */"
if marker in css:
    css = css.split(marker)[0]

ui_css = """/* NGAMAL_UI_START */
.reader-mode,
button.reader-mode,
[data-slug] .reader-mode {
  display: none !important;
}

/* Sejajarkan Pencarian - ID/EN - Gelap/Terang dalam satu baris di atas Home */
.sidebar.left .search,
.sidebar.left .darkmode,
.ngamal-lang-toggle {
  display: inline-flex !important;
  align-items: center !important;
  vertical-align: middle !important;
}

.sidebar.left .flex-component {
  display: flex !important;
  flex-direction: row !important;
  align-items: center !important;
  justify-content: space-between !important;
  gap: 0.4rem !important;
  width: 100% !important;
}

.sidebar.left .search {
  flex: 1 !important;
  min-width: 0 !important;
}

.ngamal-lang-toggle {
  padding: 0.35rem 0.55rem !important;
  border-radius: 8px !important;
  border: 1px solid rgba(128, 128, 128, 0.28) !important;
  background: transparent !important;
  color: var(--dark) !important;
  font-size: 0.75rem !important;
  font-weight: 700 !important;
  letter-spacing: 0.04em !important;
  cursor: pointer !important;
  white-space: nowrap !important;
  transition: background-color 0.15s ease !important;
}

.ngamal-lang-toggle:hover {
  background-color: rgba(128, 128, 128, 0.12) !important;
}
"""

with open("quartz/styles/custom.scss", "w", encoding="utf-8") as f:
    f.write(css.strip() + "\n\n" + ui_css)

with open("quartz/components/scripts/spa.inline.ts", "r", encoding="utf-8") as f:
    ts = f.read()

js_addon = """
// NGAMAL_UI_SCRIPT
(function() {
  const dict = {
    id: {
      search: "Cari",
      home: "Home", homeSub: "Beranda utama",
      about: "About Me", aboutSub: "Profil dan perjalanan",
      kg: "Knowledge Graph", kgSub: "Jaringan pengetahuan",
      proj: "Project Showcase", projSub: "Karya dan inovasi",
      ideas: "Ideas & Insights", ideasSub: "Gagasan dan pemikiran",
      bp: "Future Blueprint", bpSub: "Peta jalan pengembangan",
      notes: "Digital Notes", notesSub: "Catatan dan dokumentasi",
      contact: "Contact", contactSub: "Hubungi saya"
    },
    en: {
      search: "Search",
      home: "Home", homeSub: "Main dashboard",
      about: "About Me", aboutSub: "Profile & journey",
      kg: "Knowledge Graph", kgSub: "Knowledge network",
      proj: "Project Showcase", projSub: "Works & innovations",
      ideas: "Ideas & Insights", ideasSub: "Thoughts & reflections",
      bp: "Future Blueprint", bpSub: "Development roadmap",
      notes: "Digital Notes", notesSub: "Notes & documentation",
      contact: "Contact", contactSub: "Get in touch"
    }
  };

  function getLang() {
    return localStorage.getItem("ngamal-lang") || "id";
  }

  function applyLang(lang) {
    const t = dict[lang] || dict.id;
    document.querySelectorAll(".ngamal-lang-toggle").forEach(btn => {
      btn.textContent = lang === "id" ? "ID / EN" : "EN / ID";
      btn.title = lang === "id" ? "Bahasa Indonesia (Klik untuk English)" : "English (Click for Bahasa Indonesia)";
    });
    document.querySelectorAll(".search-button p").forEach(p => { p.textContent = t.search; });
    const map = {
      "home": [t.home, t.homeSub],
      "about": [t.about, t.aboutSub],
      "kg": [t.kg, t.kgSub],
      "proj": [t.proj, t.projSub],
      "ideas": [t.ideas, t.ideasSub],
      "bp": [t.bp, t.bpSub],
      "notes": [t.notes, t.notesSub],
      "contact": [t.contact, t.contactSub]
    };
    Object.keys(map).forEach(k => {
      document.querySelectorAll('[data-ngamal-key="' + k + '"] .ngamal-sb-title').forEach(el => el.textContent = map[k][0]);
      document.querySelectorAll('[data-ngamal-key="' + k + '"] .ngamal-sb-sub').forEach(el => el.textContent = map[k][1]);
    });
  }

  function initNgamalUI() {
    const lang = getLang();
    const t = dict[lang] || dict.id;

    // 1. Sisipkan tombol ID / EN sejajar di antara Pencarian dan Gelap/Terang
    document.querySelectorAll(".sidebar.left .darkmode").forEach(dm => {
      if (!dm.parentElement.querySelector(".ngamal-lang-toggle")) {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "ngamal-lang-toggle";
        btn.textContent = lang === "id" ? "ID / EN" : "EN / ID";
        btn.addEventListener("click", (e) => {
          e.preventDefault();
          e.stopPropagation();
          const next = getLang() === "id" ? "en" : "id";
          localStorage.setItem("ngamal-lang", next);
          applyLang(next);
        });
        dm.parentElement.insertBefore(btn, dm);
      }
    });

    // 2. Render Menu Sidebar Dropdown EXPLORE
    const html = `
    <div class="ngamal-sb-list">
      <a href="/" data-ngamal-key="home" class="ngamal-sb-link"><span class="ngamal-sb-title">${t.home}</span><span class="ngamal-sb-sub">${t.homeSub}</span></a>
      <a href="/about" data-ngamal-key="about" class="ngamal-sb-link"><span class="ngamal-sb-title">${t.about}</span><span class="ngamal-sb-sub">${t.aboutSub}</span></a>
      <div class="ngamal-sb-divider"></div>
      <button type="button" class="ngamal-sb-dropdown-btn" aria-expanded="true">
        <span>EXPLORE</span>
        <svg class="ngamal-sb-chevron" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
      </button>
      <div class="ngamal-sb-dropdown-panel">
        <a href="/mindmap/" data-ngamal-key="kg" class="ngamal-sb-link"><span class="ngamal-sb-title">${t.kg}</span><span class="ngamal-sb-sub">${t.kgSub}</span></a>
        <a href="/craft/" data-ngamal-key="proj" class="ngamal-sb-link"><span class="ngamal-sb-title">${t.proj}</span><span class="ngamal-sb-sub">${t.projSub}</span></a>
        <a href="/mindmap/konsep-second-brain" data-ngamal-key="ideas" class="ngamal-sb-link"><span class="ngamal-sb-title">${t.ideas}</span><span class="ngamal-sb-sub">${t.ideasSub}</span></a>
        <a href="/future-blueprint/" data-ngamal-key="bp" class="ngamal-sb-link"><span class="ngamal-sb-title">${t.bp}</span><span class="ngamal-sb-sub">${t.bpSub}</span></a>
        <a href="/craft/membangun-taman-digital" data-ngamal-key="notes" class="ngamal-sb-link"><span class="ngamal-sb-title">${t.notes}</span><span class="ngamal-sb-sub">${t.notesSub}</span></a>
      </div>
      <div class="ngamal-sb-divider"></div>
      <a href="/about#terhubung-dengan-saya" data-ngamal-key="contact" class="ngamal-sb-link"><span class="ngamal-sb-title">${t.contact}</span><span class="ngamal-sb-sub">${t.contactSub}</span></a>
    </div>`;

    document.querySelectorAll(".explorer-content").forEach(el => {
      if (!el.querySelector(".ngamal-sb-list")) {
        el.insertAdjacentHTML("afterbegin", html);
        const btn = el.querySelector(".ngamal-sb-dropdown-btn");
        const panel = el.querySelector(".ngamal-sb-dropdown-panel");
        if (btn && panel) {
          btn.addEventListener("click", (e) => {
            e.preventDefault();
            e.stopPropagation();
            const isOpen = btn.getAttribute("aria-expanded") === "true";
            btn.setAttribute("aria-expanded", String(!isOpen));
            panel.classList.toggle("is-collapsed", isOpen);
          });
        }
      }
    });

    applyLang(lang);
  }

  document.addEventListener("nav", initNgamalUI);
  window.addEventListener("DOMContentLoaded", initNgamalUI);
  setTimeout(initNgamalUI, 100);
})();
"""

with open("quartz/components/scripts/spa.inline.ts", "w", encoding="utf-8") as f:
    f.write(ts.strip() + "\n" + js_addon)
print("SUKSES! Pencarian, Darkmode, tombol ID/EN, dan Dropdown EXPLORE terpasang.")
