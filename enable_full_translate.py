with open("quartz/styles/custom.scss", "r", encoding="utf-8") as f:
    css = f.read()

hide_gt_css = """
/* Sembunyikan banner/widget bawaan Google Translate agar tampilan tetap bersih */
.goog-te-banner-frame.skiptranslate,
iframe.skiptranslate,
.VIpgJd-ZVi9od-ORHb-OEVmcd,
#goog-gt-tt,
.goog-te-balloon-frame,
#google_translate_element {
  display: none !important;
}
body {
  top: 0px !important;
  position: static !important;
}
font {
  background-color: transparent !important;
  box-shadow: none !important;
}
"""

if "goog-te-banner-frame" not in css:
    with open("quartz/styles/custom.scss", "w", encoding="utf-8") as f:
        f.write(css.strip() + "\n\n" + hide_gt_css)

with open("quartz/components/scripts/spa.inline.ts", "r", encoding="utf-8") as f:
    ts = f.read()

marker = "// NGAMAL_UI_SCRIPT"
if marker in ts:
    ts = ts.split(marker)[0]

full_script = """// NGAMAL_UI_SCRIPT
(function() {
  function getLang() {
    const match = document.cookie.match(/googtrans=\/id\/(en|id)/);
    if (match) return match[1];
    return localStorage.getItem("ngamal-lang") || "id";
  }

  function setTranslateCookie(lang) {
    const val = lang === "en" ? "/id/en" : "/id/id";
    document.cookie = "googtrans=" + val + "; path=/";
    document.cookie = "googtrans=" + val + "; path=/; domain=" + location.hostname;
    localStorage.setItem("ngamal-lang", lang);
  }

  function triggerGoogleTranslate(lang) {
    const select = document.querySelector("select.goog-te-combo") as HTMLSelectElement | null;
    if (select) {
      select.value = lang;
      select.dispatchEvent(new Event("change"));
      return true;
    }
    return false;
  }

  function loadGoogleTranslateEngine() {
    if (!document.getElementById("google_translate_element")) {
      const div = document.createElement("div");
      div.id = "google_translate_element";
      div.style.display = "none";
      document.body.appendChild(div);
    }
    if (!(window as any).googleTranslateElementInit) {
      (window as any).googleTranslateElementInit = function() {
        new (window as any).google.translate.TranslateElement(
          { pageLanguage: "id", includedLanguages: "en,id", autoDisplay: false },
          "google_translate_element"
        );
        const current = getLang();
        if (current === "en") {
          setTimeout(() => triggerGoogleTranslate("en"), 400);
        }
      };
      const s = document.createElement("script");
      s.src = "https://google.com";
      s.async = true;
      document.body.appendChild(s);
    }
  }

  function updateButtonLabel(lang: string) {
    document.querySelectorAll(".ngamal-lang-toggle").forEach(btn => {
      btn.textContent = lang === "en" ? "EN / ID" : "ID / EN";
      btn.setAttribute("title", lang === "en" ? "English Active (Click for Bahasa Indonesia)" : "Bahasa Indonesia Aktif (Klik untuk English)");
    });
  }

  function initNgamalUI() {
    loadGoogleTranslateEngine();
    const lang = getLang();

    document.querySelectorAll(".sidebar.left .darkmode").forEach(dm => {
      if (dm.parentElement && !dm.parentElement.querySelector(".ngamal-lang-toggle")) {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "ngamal-lang-toggle";
        btn.textContent = lang === "en" ? "EN / ID" : "ID / EN";
        btn.addEventListener("click", (e) => {
          e.preventDefault();
          e.stopPropagation();
          const next = getLang() === "id" ? "en" : "id";
          setTranslateCookie(next);
          updateButtonLabel(next);
          if (!triggerGoogleTranslate(next)) {
            location.reload();
          }
        });
        dm.parentElement.insertBefore(btn, dm);
      }
    });

    const html = `
    <div class="ngamal-sb-list">
      <a href="/" class="ngamal-sb-link"><span class="ngamal-sb-title">Home</span><span class="ngamal-sb-sub">Beranda utama</span></a>
      <a href="/about" class="ngamal-sb-link"><span class="ngamal-sb-title">About Me</span><span class="ngamal-sb-sub">Profil dan perjalanan</span></a>
      <div class="ngamal-sb-divider"></div>
      <button type="button" class="ngamal-sb-dropdown-btn" aria-expanded="true">
        <span>EXPLORE</span>
        <svg class="ngamal-sb-chevron" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
      </button>
      <div class="ngamal-sb-dropdown-panel">
        <a href="/mindmap/" class="ngamal-sb-link"><span class="ngamal-sb-title">Knowledge Graph</span><span class="ngamal-sb-sub">Jaringan pengetahuan</span></a>
        <a href="/craft/" class="ngamal-sb-link"><span class="ngamal-sb-title">Project Showcase</span><span class="ngamal-sb-sub">Karya dan inovasi</span></a>
        <a href="/mindmap/konsep-second-brain" class="ngamal-sb-link"><span class="ngamal-sb-title">Ideas &amp; Insights</span><span class="ngamal-sb-sub">Gagasan dan pemikiran</span></a>
        <a href="/future-blueprint/" class="ngamal-sb-link"><span class="ngamal-sb-title">Future Blueprint</span><span class="ngamal-sb-sub">Peta jalan pengembangan</span></a>
        <a href="/craft/membangun-taman-digital" class="ngamal-sb-link"><span class="ngamal-sb-title">Digital Notes</span><span class="ngamal-sb-sub">Catatan dan dokumentasi</span></a>
      </div>
      <div class="ngamal-sb-divider"></div>
      <a href="/about#terhubung-dengan-saya" class="ngamal-sb-link"><span class="ngamal-sb-title">Contact</span><span class="ngamal-sb-sub">Hubungi saya</span></a>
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

    updateButtonLabel(lang);
    if (lang === "en") {
      setTimeout(() => triggerGoogleTranslate("en"), 350);
    }
  }

  document.addEventListener("nav", initNgamalUI);
  window.addEventListener("DOMContentLoaded", initNgamalUI);
  setTimeout(initNgamalUI, 150);
})();
"""

with open("quartz/components/scripts/spa.inline.ts", "w", encoding="utf-8") as f:
    f.write(ts.strip() + "\n\n" + full_script)
print("SUKSES! Terjemahan penuh seluruh halaman (ID <-> EN) telah aktif.")
