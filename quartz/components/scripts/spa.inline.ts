import micromorph from "micromorph"
import { FullSlug, RelativeURL, getFullSlug, normalizeRelativeURLs } from "../../util/path"
import { fetchCanonical } from "./util"

// adapted from `micromorph`
// https://github.com/natemoo-re/micromorph
const NODE_TYPE_ELEMENT = 1
let announcer = document.createElement("route-announcer")
const isElement = (target: EventTarget | null): target is Element =>
  (target as Node)?.nodeType === NODE_TYPE_ELEMENT
const isLocalUrl = (href: string) => {
  try {
    const url = new URL(href)
    if (window.location.origin === url.origin) {
      return true
    }
  } catch (e) {}
  return false
}

const isSamePage = (url: URL): boolean => {
  const sameOrigin = url.origin === window.location.origin
  const samePath = url.pathname === window.location.pathname
  return sameOrigin && samePath
}

const getOpts = ({ target }: Event): { url: URL; scroll?: boolean } | undefined => {
  if (!isElement(target)) return
  if (target.attributes.getNamedItem("target")?.value === "_blank") return
  const a = target.closest("a")
  if (!a) return
  if ("routerIgnore" in a.dataset) return
  const { href } = a
  if (!isLocalUrl(href)) return
  return { url: new URL(href), scroll: "routerNoscroll" in a.dataset ? false : undefined }
}

function notifyNav(url: FullSlug) {
  const event: CustomEventMap["nav"] = new CustomEvent("nav", { detail: { url } })
  document.dispatchEvent(event)
}

const cleanupFns: Set<(...args: any[]) => void> = new Set()
window.addCleanup = (fn) => cleanupFns.add(fn)

function startLoading() {
  document.querySelector(".navigation-progress")?.remove()
  const loadingBar = document.createElement("div")
  loadingBar.className = "navigation-progress"
  loadingBar.style.width = "0"
  document.body.prepend(loadingBar)

  setTimeout(() => {
    loadingBar.style.width = "80%"
  }, 100)
}

function stopLoading() {
  const loadingBar = document.querySelector(".navigation-progress")
  if (loadingBar) {
    loadingBar.remove()
  }
}

// Scroll positions are restored by the router, not the browser (#2674). The browser
// saves an entry's position when `pushState` runs and restores it on Back while the
// *other* page's content is still shown, before the router swaps the page in, so
// positions came out wrong. Each entry keeps its own `scrollY` in `history.state`.
history.scrollRestoration = "manual"
let renderedPath = window.location.pathname
let saveTimer: ReturnType<typeof setTimeout> | undefined

// Each entry the router creates gets a key, so a position that was still waiting to be saved
// when Back or Forward left its entry (history.state is the new entry's by then) is kept here
// and written to the entry when it is shown again.
type EntryState = { key?: string; scrollY?: unknown } | null
const newKey = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 8)
const unsavedScroll = new Map<string, number>()
let shownKey: string | undefined

function entryKey(): string {
  let key = (history.state as EntryState)?.key
  if (typeof key !== "string") {
    key = newKey()
    history.replaceState({ ...(history.state ?? {}), key }, "")
  }
  return key
}

function pushEntry(url: URL) {
  history.pushState({ key: newKey() }, "", url)
  shownKey = entryKey()
}

function saveScroll() {
  clearTimeout(saveTimer)
  saveTimer = undefined
  history.replaceState({ ...(history.state ?? {}), scrollY: window.scrollY }, "")
}

function savedScroll(): number | undefined {
  const key = entryKey()
  const unsaved = unsavedScroll.get(key)
  if (unsaved !== undefined) {
    unsavedScroll.delete(key)
    history.replaceState({ ...(history.state ?? {}), scrollY: unsaved }, "")
    return unsaved
  }
  const y = (history.state as EntryState)?.scrollY
  return typeof y === "number" ? y : undefined
}

/** Scrolls to where the current entry was left, else to its `#heading`, else to the top. */
function restoreScroll() {
  const y = savedScroll()
  if (y !== undefined) {
    window.scrollTo({ top: y, behavior: "instant" })
    return
  }
  const hash = window.location.hash
  const el = hash ? document.getElementById(decodeURIComponent(hash.substring(1))) : null
  if (el) el.scrollIntoView({ behavior: "instant" })
  else window.scrollTo({ top: 0, behavior: "instant" })
}

let isNavigating = false
let p: DOMParser
async function _navigate(url: URL, isBack: boolean = false) {
  isNavigating = true
  startLoading()
  p = p || new DOMParser()
  // Where the page really came from: a redirect (e.g. `folder` → `folder/`, or an alias page's
  // canonical link) changes the base its relative links resolve against, and the address bar
  // should show it too. fetch() drops the #hash, so keep the requested one.
  let finalUrl = url
  // A page fetched ahead (prefetch.inline.ts) is shown at once; one still loading is awaited.
  const prefetched = await window.quartzPrefetch?.load(url)
  if (prefetched && prefetched.text === undefined) {
    // not a page (e.g. a file served without an extension): let the browser open it
    window.location.assign(url)
    return
  }
  if (prefetched) {
    finalUrl = new URL(prefetched.url)
    finalUrl.hash = url.hash
  }
  const contents = prefetched
    ? prefetched.text
    : await fetchCanonical(url)
        .then((res) => {
          if (res.url) {
            finalUrl = new URL(res.url)
            finalUrl.hash = url.hash
          }
          const contentType = res.headers.get("content-type")
          if (contentType?.startsWith("text/html")) {
            return res.text()
          } else {
            window.location.assign(url)
          }
        })
        .catch(() => {
          window.location.assign(url)
        })

  if (!contents) return

  // Keep the position of the page being left, for Back. (On Back, the entry has
  // already changed: what's on screen belongs to another entry.)
  if (!isBack) saveScroll()

  // notify about to nav
  const event: CustomEventMap["prenav"] = new CustomEvent("prenav", { detail: {} })
  document.dispatchEvent(event)

  // cleanup old
  cleanupFns.forEach((fn) => fn())
  cleanupFns.clear()

  const html = p.parseFromString(contents, "text/html")
  normalizeRelativeURLs(html, finalUrl)

  let title = html.querySelector("title")?.textContent
  if (title) {
    document.title = title
  } else {
    const h1 = document.querySelector("h1")
    title = h1?.innerText ?? h1?.textContent ?? url.pathname
  }
  if (announcer.textContent !== title) {
    announcer.textContent = title
  }
  announcer.dataset.persist = ""
  html.body.appendChild(announcer)

  document.querySelector(".navigation-progress")?.remove()
  micromorph(document.body, html.body)

  // scroll into place and add history
  if (isBack) {
    restoreScroll()
  } else if (url.hash) {
    const el = document.getElementById(decodeURIComponent(url.hash.substring(1)))
    el?.scrollIntoView()
  } else {
    window.scrollTo({ top: 0 })
  }

  // now, patch head, re-executing scripts
  const elementsToRemove = document.head.querySelectorAll(":not([data-persist])")
  elementsToRemove.forEach((el) => el.remove())
  const elementsToAdd = html.head.querySelectorAll(":not([data-persist])")
  elementsToAdd.forEach((el) => document.head.appendChild(el))

  // delay setting the url until now
  // at this point everything is loaded so changing the url should resolve to the correct addresses
  if (!isBack) {
    pushEntry(finalUrl)
  }
  renderedPath = window.location.pathname

  notifyNav(getFullSlug(window))
  delete announcer.dataset.persist
}

async function navigate(url: URL, isBack: boolean = false) {
  if (isNavigating) return
  isNavigating = true
  try {
    await _navigate(url, isBack)
  } catch (e) {
    console.error(e)
    window.location.assign(url)
  } finally {
    stopLoading()
    isNavigating = false
  }
}

window.spaNavigate = navigate

function createRouter() {
  if (typeof window !== "undefined") {
    window.addEventListener("click", async (event) => {
      const { url } = getOpts(event) ?? {}
      // dont hijack behaviour, just let browser act normally
      if (!url || event.ctrlKey || event.metaKey) return
      event.preventDefault()

      if (isSamePage(url) && url.hash) {
        // Save where the reader was, then add the entry, then jump: Back returns here.
        saveScroll()
        pushEntry(url)
        const el = document.getElementById(decodeURIComponent(url.hash.substring(1)))
        el?.scrollIntoView()
        return
      }

      navigate(url, false)
    })

    window.addEventListener("popstate", () => {
      // Whatever is pending belongs to the entry just left: keep it for when it's shown again.
      if (saveTimer !== undefined && shownKey !== undefined) {
        unsavedScroll.set(shownKey, window.scrollY)
      }
      clearTimeout(saveTimer)
      saveTimer = undefined
      shownKey = entryKey()
      // Back or Forward between headings of the page on screen: only scroll.
      if (window.location.pathname === renderedPath) {
        restoreScroll()
        return
      }
      navigate(new URL(window.location.toString()), true)
    })

    // Record the position as the reader scrolls, so that Forward (and Back to an
    // entry left without a link) also lands where the reader was.
    window.addEventListener(
      "scroll",
      () => {
        if (isNavigating) return
        clearTimeout(saveTimer)
        saveTimer = setTimeout(() => {
          if (!isNavigating) saveScroll()
        }, 150)
      },
      { passive: true },
    )
    // A reload or a return from another site: the browser no longer restores it.
    window.addEventListener("pagehide", () => {
      if (!isNavigating) saveScroll()
    })
    shownKey = entryKey()
    if (savedScroll() !== undefined) restoreScroll()
  }

  return new (class Router {
    go(pathname: RelativeURL) {
      const url = new URL(pathname, window.location.toString())
      return navigate(url, false)
    }

    back() {
      return window.history.back()
    }

    forward() {
      return window.history.forward()
    }
  })()
}

createRouter()
notifyNav(getFullSlug(window))

if (!customElements.get("route-announcer")) {
  const attrs = {
    "aria-live": "assertive",
    "aria-atomic": "true",
    style:
      "position: absolute; left: 0; top: 0; clip: rect(0 0 0 0); clip-path: inset(50%); overflow: hidden; white-space: nowrap; width: 1px; height: 1px",
  }

  customElements.define(
    "route-announcer",
    class RouteAnnouncer extends HTMLElement {
      constructor() {
        super()
      }
      connectedCallback() {
        for (const [key, value] of Object.entries(attrs)) {
          this.setAttribute(key, value)
        }
      }
    },
  )
}

// Render menu navigasi kustom Ngamal's Digital Garden di dalam Explorer
function injectNgamalExplorerMenu() {
  const menuHTML = `
  <div class="ngamal-sb-list">
    <a href="/" class="ngamal-sb-link"><span class="ngamal-sb-title">Home</span><span class="ngamal-sb-sub">Beranda utama</span></a>
    <a href="/about" class="ngamal-sb-link"><span class="ngamal-sb-title">About Me</span><span class="ngamal-sb-sub">Profil dan perjalanan</span></a>
    <div class="ngamal-sb-divider"></div>
    <div class="ngamal-sb-section">EXPLORE</div>
    <a href="/mindmap/" class="ngamal-sb-link"><span class="ngamal-sb-title">Knowledge Graph</span><span class="ngamal-sb-sub">Jaringan pengetahuan</span></a>
    <a href="/craft/" class="ngamal-sb-link"><span class="ngamal-sb-title">Project Showcase</span><span class="ngamal-sb-sub">Karya dan inovasi</span></a>
    <a href="/mindmap/konsep-second-brain" class="ngamal-sb-link"><span class="ngamal-sb-title">Ideas &amp; Insights</span><span class="ngamal-sb-sub">Gagasan dan pemikiran</span></a>
    <a href="/future-blueprint/" class="ngamal-sb-link"><span class="ngamal-sb-title">Future Blueprint</span><span class="ngamal-sb-sub">Peta jalan pengembangan</span></a>
    <a href="/craft/membangun-taman-digital" class="ngamal-sb-link"><span class="ngamal-sb-title">Digital Notes</span><span class="ngamal-sb-sub">Catatan dan dokumentasi</span></a>
    <div class="ngamal-sb-divider"></div>
    <a href="/about#terhubung-dengan-saya" class="ngamal-sb-link"><span class="ngamal-sb-title">Contact</span><span class="ngamal-sb-sub">Hubungi saya</span></a>
  </div>`;

  document.querySelectorAll(".explorer-content").forEach((el) => {
    if (!el.querySelector(".ngamal-sb-list")) {
      el.insertAdjacentHTML("afterbegin", menuHTML);
    }
  });
}

document.addEventListener("nav", injectNgamalExplorerMenu);
window.addEventListener("DOMContentLoaded", injectNgamalExplorerMenu);
setTimeout(injectNgamalExplorerMenu, 150);

// NGAMAL_UI_SCRIPT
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
