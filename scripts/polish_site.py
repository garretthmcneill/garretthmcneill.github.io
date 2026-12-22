from pathlib import Path
import re

SITE_DIR = Path("_site")

POLISH_CSS = """
/* THEORISE-POLISH-START */
:root {
  --site-accent-page: #b87f14 !important;
  --global-theme-color: #b87f14 !important;
  --global-hover-color: #8f600b !important;
  --ninja-accent-color: #b87f14 !important;
  --ninja-selected-background: rgba(246, 196, 83, 0.2) !important;
}
html,
body {
  font-size: 1.08rem !important;
  line-height: 1.68 !important;
}
body .container,
header .container,
nav.navbar .container,
footer .container {
  max-width: 1180px !important;
  width: min(94vw, 1180px) !important;
}
nav.navbar .navbar-brand,
header .navbar-brand,
a.navbar-brand {
  display: inline-flex !important;
  align-items: center !important;
  gap: 0.45rem !important;
  font-size: 1.42rem !important;
  line-height: 1 !important;
  font-weight: 700 !important;
  letter-spacing: -0.02em !important;
  color: #7c351e !important;
}
nav.navbar .navbar-brand svg,
nav.navbar .navbar-brand img,
header .navbar-brand svg,
header .navbar-brand img {
  height: 1.65rem !important;
  width: auto !important;
}
blockquote,
.blockquote {
  border-left-color: #7c351e !important;
}
a,
.post-title a,
.news tr a {
  color: #7c351e;
}
a:hover,
.post-title a:hover,
.news tr a:hover {
  color: #b87f14;
}
.post p,
.post article p,
.post li,
.news td,
.cv li,
.cv p {
  font-size: 1.08rem !important;
  line-height: 1.68 !important;
}
.post h1,
.post .post-title {
  font-size: clamp(2.05rem, 2.8vw, 2.5rem) !important;
  line-height: 1.18 !important;
}
.post h2,
.news h2,
.publications h2,
.repositories h2 {
  font-size: 1.45rem !important;
  line-height: 1.3 !important;
}
.post-list h1,
.post-list h2,
.post-list h3,
.post-list .post-title,
.post-list .post-title a,
.projects .card-title {
  font-size: 1.25rem !important;
  line-height: 1.3 !important;
}
.hero-cta-row,
.post .btn-row,
.about .btn-row {
  display: flex !important;
  flex-wrap: wrap !important;
  align-items: center !important;
  gap: 0.9rem !important;
  margin: 0.75rem 0 2rem !important;
}
.hero-cta-row .btn,
.hero-cta-row a.btn,
.hero-cta-row a,
.cv .btn,
.cv a[href$=".pdf"] {
  font-size: 1.08rem !important;
  line-height: 1.2 !important;
  font-weight: 600 !important;
  padding: 0.72rem 1.4rem !important;
  border-radius: 7px !important;
  min-height: 2.85rem !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  text-decoration: none !important;
}
.hero-cta-row > a:first-child,
.hero-cta-row .btn-primary,
.hero-cta-row a[href*="cv"],
.cv .btn,
.cv a[href$=".pdf"] {
  background-color: #7c351e !important;
  border: 1.5px solid #7c351e !important;
  color: #f6c453 !important;
}
.hero-cta-row > a:first-child:hover,
.hero-cta-row .btn-primary:hover,
.hero-cta-row a[href*="cv"]:hover {
  background-color: #632815 !important;
  border-color: #632815 !important;
  color: #ffe08a !important;
}
.hero-cta-row > a:not(:first-child):not(.btn-primary),
.hero-cta-row .btn:not(.btn-primary),
.hero-cta-row a.btn:not(.btn-primary) {
  background-color: #fffdf9 !important;
  border: 1.5px solid #b87f14 !important;
  color: #8f600b !important;
}
.hero-cta-row > a:not(:first-child):not(.btn-primary):hover,
.hero-cta-row .btn:not(.btn-primary):hover {
  background-color: rgba(246, 196, 83, 0.16) !important;
  border-color: #8f600b !important;
}
.projects .row,
.projects .grid {
  display: grid !important;
  grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)) !important;
  gap: 1.15rem !important;
  align-items: stretch !important;
}
.projects .card {
  height: 100% !important;
  display: flex !important;
  flex-direction: row !important;
  border: 1px solid rgba(184, 127, 20, 0.22) !important;
  border-left: 4px solid #b87f14 !important;
  border-radius: 0 8px 8px 0 !important;
  background: #fffdf9 !important;
}
.bookshelf figure > div:last-child,
.bookshelf figure > span:last-child,
.bookshelf [class*="ribbon"],
.bookshelf [class*="status"],
.bookshelf .abbr .badge,
.publications .abbr .badge,
.badge.badge-pill {
  background: #7c351e !important;
  background-color: #7c351e !important;
  color: #f6c453 !important;
  border-color: #7c351e !important;
}
.social,
.contact-icons,
.social-icons {
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 0.9rem !important;
  flex-wrap: wrap !important;
}
.social a,
.contact-icons a,
.social-icons a {
  color: #7c351e !important;
  fill: #7c351e !important;
}
.social a:hover,
.contact-icons a:hover,
.social-icons a:hover {
  color: #b87f14 !important;
  fill: #b87f14 !important;
}
#search-toggle kbd,
.search-toggle kbd,
[data-ninja-key] kbd,
.shortcut-badge {
  display: none !important;
}
a.cta-primary,
.btn.cta-primary,
main a[href$=".pdf"],
.hero-cta-row a[href*="cv" i],
.hero-cta-row p > a:first-child {
  background-color: #7c351e !important;
  border: 1.5px solid #7c351e !important;
  color: #f6c453 !important;
}
.header-bar,
.post .post-header,
.blog .post-header {
  text-align: left !important;
  border-left: 3px solid #b87f14 !important;
  padding-left: 0.9rem !important;
}
.header-bar h1,
.header-bar p,
.post .post-header h1,
.post .post-header p {
  text-align: left !important;
}
/* THEORISE-POLISH-END */
"""

POLISH_SCRIPT = """
<script>
(function () {
  function scrubSearchHint() {
    document.querySelectorAll('header, nav, #search-toggle, .search-toggle, [data-ninja-key]').forEach(function (root) {
      root.querySelectorAll('kbd, .kbd, .shortcut, .search-shortcut, span').forEach(function (el) {
        if (/^\\s*ctrl\\s*\\+?\\s*k\\s*$/i.test(el.textContent || '')) {
          el.remove();
        }
      });
    });
  }
  scrubSearchHint();
  new MutationObserver(scrubSearchHint).observe(document.documentElement, { childList: true, subtree: true });
})();
</script>
"""


def polish_css() -> int:
    css_files = [p for p in SITE_DIR.rglob("*.css") if p.name != "theorise-polish.css"]
    patched = 0
    for css_file in css_files:
        if css_file.name == "main.css" or "main" in css_file.stem:
            text = css_file.read_text(encoding="utf-8", errors="ignore")
            text = re.sub(r"/\* THEORISE-POLISH-START \*/.*?/\* THEORISE-POLISH-END \*/", "", text, flags=re.S)
            css_file.write_text(text.rstrip() + "\n" + POLISH_CSS.strip() + "\n", encoding="utf-8")
            patched += 1

    fallback_css = SITE_DIR / "assets" / "css" / "theorise-polish.css"
    fallback_css.parent.mkdir(parents=True, exist_ok=True)
    fallback_css.write_text(POLISH_CSS.strip() + "\n", encoding="utf-8")
    return patched


def polish_html() -> int:
    favicon_tag = '<link rel="icon" type="image/svg+xml" href="/assets/img/favicon.svg">'
    style_tag = f'<style id="theorise-polish">\n{POLISH_CSS.strip()}\n</style>'
    updated_count = 0

    for html_file in SITE_DIR.rglob("*.html"):
        text = html_file.read_text(encoding="utf-8", errors="ignore")
        updated = re.sub(
            r'(<(?:button|a|span)[^>]*(?:search-toggle|nav-link)[^>]*>)(.*?)(</(?:button|a|span)>)',
            lambda m: m.group(1) + re.sub(r'(?i)<[^>]*>\s*ctrl\s*\+?\s*k\s*</[^>]*>|\bctrl\s*\+?\s*k\b', "", m.group(2)) + m.group(3),
            text,
            flags=re.S,
        )
        if "/assets/img/favicon.svg" not in updated and "</head>" in updated:
            updated = updated.replace("</head>", f"  {favicon_tag}\n</head>", 1)

        updated = re.sub(r'<style id="theorise-polish">.*?</style>\s*', "", updated, flags=re.S)
        if "</head>" in updated:
            updated = updated.replace("</head>", f"{style_tag}\n</head>", 1)

        updated = re.sub(
            r'(<(?:a|button)\b)([^>]*>)([\s\S]*?Read\s+the\s+CV[\s\S]*?)(</(?:a|button)>)',
            lambda m: (
                m.group(1)
                + (re.sub(r'class="([^"]*)"', r'class="\1 cta-primary"', m.group(2), count=1) if 'class="' in m.group(2) else ' class="cta-primary"' + m.group(2))
                + m.group(3)
                + m.group(4)
            ),
            updated,
            flags=re.I,
        )
        if "scrubSearchHint" not in updated and "</body>" in updated:
            updated = updated.replace("</body>", POLISH_SCRIPT.strip() + "\n</body>", 1)
        if updated != text:
            html_file.write_text(updated, encoding="utf-8")
            updated_count += 1
    return updated_count


def main() -> None:
    if not SITE_DIR.exists():
        raise SystemExit("_site directory not found; run Jekyll build first.")
    css_count = polish_css()
    html_count = polish_html()
    style_hits = sum(
        1 for p in SITE_DIR.rglob("*.html")
        if 'id="theorise-polish"' in p.read_text(encoding="utf-8", errors="ignore")
    )
    fallback_size = (SITE_DIR / "assets" / "css" / "theorise-polish.css").stat().st_size
    print(f"[polish_site] Patched {css_count} CSS bundle(s), {html_count} HTML file(s), inline_tags={style_hits}, fallback_bytes={fallback_size}.")


if __name__ == "__main__":
    main()