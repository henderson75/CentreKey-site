#!/usr/bin/env python3
"""
phase2-migrate.py — One-shot upgrade of all existing CentreKey HTML files
to Phase 2 standards. Run from the project root.

Adds to every page:
  - Skip-to-content link
  - <main id="main"> wrapper
  - Language switcher (EN/FR) in header CTAs and mobile drawer
  - Analytics script tag (GA4 + Cloudflare)
  - Schema.org JSON-LD (Organization + RealEstateAgent)
  - Open Graph image meta tag
  - hreflang alternate links
  - Form honeypot fields

Idempotent: safe to run multiple times. Uses string-marker checks
to avoid double-insertion.
"""

import os, re, sys, glob

ROOT = os.path.dirname(os.path.abspath(__file__)) + '/..'
ROOT = os.path.normpath(ROOT)

# -------- Templates / snippets --------

# Schema.org JSON-LD — same on every page (organization-level)
JSONLD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": ["Organization", "RealEstateAgent", "ProfessionalService"],
      "@id": "https://centrekey.com/#org",
      "name": "CentreKey Property Management",
      "alternateName": "CentreKey",
      "url": "https://centrekey.com/",
      "logo": "https://centrekey.com/images/centrekey-logo.jpeg",
      "image": "https://centrekey.com/images/og-share.png",
      "description": "Modern, technology-led condo property management for the GTA. Tenant placement, rent collection, maintenance, paralegal compliance, and full transparency reporting.",
      "telephone": "+1-416-555-0000",
      "email": "hello@centrekey.com",
      "areaServed": [
        { "@type": "City", "name": "Toronto" },
        { "@type": "City", "name": "Etobicoke" },
        { "@type": "City", "name": "North York" },
        { "@type": "City", "name": "Scarborough" },
        { "@type": "City", "name": "Mississauga" },
        { "@type": "City", "name": "Oakville" },
        { "@type": "City", "name": "Markham" },
        { "@type": "City", "name": "Vaughan" },
        { "@type": "City", "name": "Brampton" }
      ],
      "address": {
        "@type": "PostalAddress",
        "addressLocality": "Toronto",
        "addressRegion": "ON",
        "addressCountry": "CA"
      },
      "knowsAbout": [
        "Condo property management",
        "Residential Tenancies Act compliance",
        "Tenant screening",
        "Rental income optimization",
        "Landlord and Tenant Board"
      ],
      "sameAs": []
    },
    {
      "@type": "WebSite",
      "@id": "https://centrekey.com/#website",
      "url": "https://centrekey.com/",
      "name": "CentreKey",
      "publisher": { "@id": "https://centrekey.com/#org" },
      "inLanguage": ["en-CA", "fr-CA"]
    }
  ]
}
</script>'''

# Open Graph image — universal across pages
OG_META = '''<meta property="og:image" content="https://centrekey.com/images/og-share.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="en_CA">
  <meta property="og:locale:alternate" content="fr_CA">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="https://centrekey.com/images/og-share.png">'''

# hreflang alternate links — page-specific path inserted per file
HREFLANG_TPL = '''<link rel="alternate" hreflang="en-ca" href="https://centrekey.com/{en_path}">
  <link rel="alternate" hreflang="fr-ca" href="https://centrekey.com/{fr_path}">
  <link rel="alternate" hreflang="x-default" href="https://centrekey.com/{en_path}">'''

# Skip link — first thing inside <body>
SKIP_LINK = '<a href="#main" class="skip-link">Skip to main content</a>'

# Language switcher — desktop, in header-cta div
LANG_SWITCH_DESKTOP = '''<div class="lang-switch" role="group" aria-label="Language">
          <a href="{en_url}" class="lang-link is-active" aria-current="true" hreflang="en">EN</a>
          <a href="{fr_url}" class="lang-link" hreflang="fr">FR</a>
        </div>'''

# Language switcher — mobile drawer version (separate so styles can differ)
LANG_SWITCH_MOBILE = '''<div class="lang-switch" role="group" aria-label="Language">
        <a href="{en_url}" class="lang-link is-active" aria-current="true" hreflang="en">EN</a>
        <a href="{fr_url}" class="lang-link" hreflang="fr">FR</a>
      </div>'''


def relpath_to_root(file_path):
    """How many ../ to get from this file's dir to project root."""
    rel = os.path.relpath(file_path, ROOT)
    depth = rel.count(os.sep)
    return '../' * depth if depth else ''


def page_paths(file_path):
    """Return the en/fr paths used by this page, for hreflang and lang switcher.
    en_path is relative to project root (e.g. 'owners.html' or 'areas/toronto.html').
    fr_path is the corresponding French version path.
    """
    rel = os.path.relpath(file_path, ROOT).replace(os.sep, '/')
    en_path = rel
    # For now, only the homepage has a dedicated FR version; everything else
    # routes to /fr/ where users get the homepage in French and can navigate.
    if rel == 'index.html':
        fr_path = 'fr/index.html'
    elif rel.startswith('fr/'):
        fr_path = rel
        en_path = rel[3:]
    else:
        fr_path = 'fr/index.html'  # untranslated pages route to FR home
    return en_path, fr_path


def lang_switch_urls(file_path):
    """Build href values relative to the file's location."""
    rel = os.path.relpath(file_path, ROOT).replace(os.sep, '/')
    to_root = relpath_to_root(file_path)
    if rel == 'index.html':
        return '#', f'{to_root}fr/index.html'
    if rel.startswith('fr/'):
        # FR page — EN button goes to root, FR button is current
        return f'../{rel[3:]}' if rel != 'fr/index.html' else '../index.html', '#'
    # All other EN pages: EN is current, FR button → root /fr/
    return '#', f'{to_root}fr/index.html'


def patch_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content
    rel_to_root = relpath_to_root(file_path)
    en_path, fr_path = page_paths(file_path)
    en_url, fr_url = lang_switch_urls(file_path)
    is_french = file_path.replace(os.sep, '/').rsplit('/', 2)[-2] == 'fr'

    # ---- 1. <html lang> ----
    if is_french:
        content = re.sub(r'<html lang="en">', '<html lang="fr">', content)

    # ---- 2. Add Open Graph image meta + hreflang in <head> ----
    # Insert just before </head>, only if not already present
    if 'og-share.png' not in content:
        hreflang_block = HREFLANG_TPL.format(en_path=en_path, fr_path=fr_path)
        head_addons = f'\n  {OG_META}\n  {hreflang_block}\n  {JSONLD}\n'
        # Place before <link rel="stylesheet" ... styles.css> for clean ordering
        # Or just before </head>
        content = content.replace('</head>', f'{head_addons}\n</head>', 1)

    # ---- 3. Add analytics script in <head> (after main.js doesn't exist yet, add before </head>) ----
    if 'analytics.js' not in content:
        analytics_tag = f'  <script src="{rel_to_root}js/analytics.js" defer></script>\n'
        content = content.replace('</head>', f'{analytics_tag}</head>', 1)

    # ---- 4. Skip link as first child of <body> ----
    if 'class="skip-link"' not in content:
        content = re.sub(
            r'(<body[^>]*>)',
            r'\1\n  ' + SKIP_LINK,
            content, count=1
        )

    # ---- 5. Add <main id="main"> wrapper ----
    # Strategy: open <main> right after the closing </div> of mobile-drawer,
    # close it right before <footer class="site-footer">
    if '<main id="main"' not in content:
        # Open <main>: after the mobile-drawer closing div
        # The mobile-drawer ends with `</div>\n\n  <!-- ============` or similar.
        # Find the LAST </div> of the mobile-drawer block. It's followed by content sections.
        # The mobile-drawer always has the pattern:
        #   <div class="mobile-drawer" ...> ... </div>
        # We need to insert <main id="main" tabindex="-1"> right after that closing div.
        drawer_pattern = re.compile(
            r'(<div class="mobile-drawer"[^>]*>.*?</div>)',
            re.DOTALL
        )
        match = drawer_pattern.search(content)
        if match:
            content = content[:match.end()] + '\n\n  <main id="main" tabindex="-1">' + content[match.end():]

        # Close </main> right before <footer
        content = re.sub(
            r'(\s*<!-- =+ FOOTER =+ -->\s*<footer class="site-footer">)',
            r'\n  </main>\n\1',
            content, count=1
        )
        # Fallback: if no footer comment, just before <footer
        if '</main>' not in content:
            content = content.replace('<footer class="site-footer">', '</main>\n\n  <footer class="site-footer">', 1)

    # ---- 6. Add language switcher to header-cta and mobile-drawer ----
    if 'class="lang-switch"' not in content:
        # Desktop: in the header-inner > .header-cta div, append after the "Free Evaluation" / accent button
        ls_desktop = LANG_SWITCH_DESKTOP.format(en_url=en_url, fr_url=fr_url)
        ls_mobile  = LANG_SWITCH_MOBILE.format(en_url=en_url, fr_url=fr_url)

        # Find the FIRST .header-cta block (in the site-header) and insert before its closing </div>
        # Use regex with a non-greedy match for the first occurrence
        header_cta_pattern = re.compile(
            r'(<div class="header-cta">[^<]*(?:<a[^<]*<[^>]+>[^<]*)*?[^<]*<a[^>]*class="btn btn--accent"[^>]*>[^<]*(?:<[^>]+>[^<]*)*?</a>)',
            re.DOTALL
        )
        match = header_cta_pattern.search(content)
        if match:
            insertion = match.group(1) + '\n        ' + ls_desktop
            content = content[:match.start()] + insertion + content[match.end():]
        else:
            # Simpler fallback: find header-cta div and insert at end
            content = re.sub(
                r'(<div class="header-cta">[\s\S]*?)(</div>\s*<button class="menu-toggle")',
                r'\1' + ls_desktop + r'\n      \2',
                content, count=1
            )

        # Mobile drawer: append after its .header-cta div
        # The drawer's header-cta is the SECOND occurrence of "header-cta" class
        # Find the mobile-drawer block and add lang-switch inside it
        drawer_pattern = re.compile(
            r'(<div class="mobile-drawer"[^>]*>[\s\S]*?<div class="header-cta">[\s\S]*?</div>)',
            re.DOTALL
        )
        match = drawer_pattern.search(content)
        if match:
            content = content[:match.end()] + '\n      ' + ls_mobile + content[match.end():]

    # ---- 7. Add honeypot field to all forms ----
    if 'name="company"' not in content and 'class="form"' in content:
        # Insert hidden honeypot right after every <form> opening
        content = re.sub(
            r'(<form class="form"[^>]*data-form[^>]*>)',
            r'''\1
            <div class="sr-only" aria-hidden="true">
              <label for="company-{form_id}">Company (do not fill)</label>
              <input id="company-{form_id}" type="text" name="company" tabindex="-1" autocomplete="off">
            </div>'''.replace('{form_id}', 'hp'),
            content
        )

    if content != original:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False


def main():
    pages = []
    for ext in ['*.html', '*/*.html']:
        pages.extend(glob.glob(os.path.join(ROOT, ext)))

    # Filter to ones we want to migrate (skip 404, fr/, etc. — actually include them)
    pages = sorted(set(p for p in pages if os.path.isfile(p)))

    print(f'Found {len(pages)} HTML files to migrate.\n')
    modified = 0
    for p in pages:
        rel = os.path.relpath(p, ROOT)
        if patch_file(p):
            print(f'  ✓ {rel}')
            modified += 1
        else:
            print(f'  · {rel} (already migrated, skipped)')

    print(f'\nMigrated {modified} files.')


if __name__ == '__main__':
    main()
