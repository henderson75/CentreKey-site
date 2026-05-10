"""Shared page shell helpers — used by all build scripts.

Provides head(), header(), drawer(), footer(), page_shell() that emit
consistent structural HTML with all Phase 2 markers (skip link,
analytics, JSON-LD, OG meta, hreflang, language switcher, honeypot
support, accessibility landmarks).
"""
import os, json

ROOT = os.path.dirname(os.path.abspath(__file__)) + '/..'
ROOT = os.path.normpath(ROOT)

JSONLD = '''<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[{"@type":["Organization","RealEstateAgent","ProfessionalService"],"@id":"https://centrekey.com/#org","name":"CentreKey Property Management","alternateName":"CentreKey","url":"https://centrekey.com/","logo":"https://centrekey.com/images/centrekey-logo.jpeg","image":"https://centrekey.com/images/og-share.png","description":"Modern, technology-led condo property management for the GTA.","telephone":"+1-416-555-0000","email":"hello@centrekey.com","areaServed":[{"@type":"City","name":"Toronto"},{"@type":"City","name":"Etobicoke"},{"@type":"City","name":"North York"},{"@type":"City","name":"Scarborough"},{"@type":"City","name":"Mississauga"},{"@type":"City","name":"Oakville"},{"@type":"City","name":"Markham"},{"@type":"City","name":"Vaughan"},{"@type":"City","name":"Brampton"}],"address":{"@type":"PostalAddress","addressLocality":"Toronto","addressRegion":"ON","addressCountry":"CA"}}]}
</script>'''


def head(title, description, page_path, root='', extra_head=''):
    """Generate <head> section. page_path is relative to project root, e.g. 'areas/markham.html'"""
    canonical = f'https://centrekey.com/{page_path}'
    return f'''<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — CentreKey Property Management</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#0A0A0A">
  <link rel="canonical" href="{canonical}">

  <meta property="og:title" content="{title} — CentreKey">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="https://centrekey.com/images/og-share.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="en_CA">
  <meta property="og:locale:alternate" content="fr_CA">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="https://centrekey.com/images/og-share.png">

  <link rel="alternate" hreflang="en-ca" href="{canonical}">
  <link rel="alternate" hreflang="fr-ca" href="https://centrekey.com/fr/index.html">
  <link rel="alternate" hreflang="x-default" href="{canonical}">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300;9..144,400;9..144,500&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">

  <link rel="stylesheet" href="{root}css/styles.css">
  <link rel="icon" type="image/jpeg" href="{root}images/centrekey-logo.jpeg">
  <script src="{root}js/analytics.js" defer></script>

  {JSONLD}
{extra_head}
</head>'''


def header(active='', root='', fr_path='fr/index.html'):
    """Generate sticky site header with primary nav. active = 'owners'|'realtors'|'areas'|'resources'|'about'|'' """
    nav_items = [
        ('owners',    'For Owners',    f'{root}owners.html'),
        ('realtors',  'For Realtors',  f'{root}realtors.html'),
        ('areas',     'Areas',         f'{root}areas/index.html'),
        ('resources', 'Resources',     f'{root}resources/index.html'),
        ('about',     'About',         f'{root}about.html'),
    ]
    nav_html = '\n          '.join(
        f'<li><a href="{href}"{" class=\"is-active\"" if k == active else ""}>{label}</a></li>'
        for k, label, href in nav_items
    )
    return f'''<header class="site-header">
    <div class="header-inner">
      <a href="{root}index.html" class="brand" aria-label="CentreKey home">
        <img src="{root}images/centrekey-logo.jpeg" alt="CentreKey" class="brand-logo">
      </a>
      <nav aria-label="Primary">
        <ul class="primary-nav">
          {nav_html}
        </ul>
      </nav>
      <div class="header-cta">
        <a href="{root}contact.html" class="btn btn--outline">Contact</a>
        <a href="{root}owners.html#evaluation" class="btn btn--accent">Free Evaluation</a>
        <div class="lang-switch" role="group" aria-label="Language">
          <a href="#" class="lang-link is-active" aria-current="true" hreflang="en">EN</a>
          <a href="{root}{fr_path}" class="lang-link" hreflang="fr">FR</a>
        </div>
      </div>
      <button class="menu-toggle" aria-label="Open menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>'''


def drawer(root='', fr_path='fr/index.html'):
    """Mobile drawer."""
    return f'''<div class="mobile-drawer" aria-hidden="true">
    <ul>
      <li><a href="{root}owners.html">For Owners</a></li>
      <li><a href="{root}realtors.html">For Realtors</a></li>
      <li><a href="{root}areas/index.html">Areas</a></li>
      <li><a href="{root}resources/index.html">Resources</a></li>
      <li><a href="{root}about.html">About</a></li>
      <li><a href="{root}contact.html">Contact</a></li>
    </ul>
    <div class="header-cta">
      <a href="{root}owners.html#evaluation" class="btn btn--accent btn--lg">Free Evaluation</a>
    </div>
    <div class="lang-switch" role="group" aria-label="Language">
      <a href="#" class="lang-link is-active" aria-current="true" hreflang="en">EN</a>
      <a href="{root}{fr_path}" class="lang-link" hreflang="fr">FR</a>
    </div>
  </div>'''


def footer(root=''):
    return f'''<footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <img src="{root}images/centrekey-logo.jpeg" alt="CentreKey">
          <p class="footer-tagline">Modern condo property management for the GTA — built around your returns.</p>
          <address class="footer-contact" style="font-style: normal;">
            Toronto, Ontario<br>
            <a href="tel:+14165550000">(416) 555&#8209;0000</a><br>
            <a href="mailto:hello@centrekey.com">hello@centrekey.com</a>
          </address>
        </div>
        <div class="footer-col">
          <h4>For Owners</h4>
          <ul>
            <li><a href="{root}owners.html">Owner Hub</a></li>
            <li><a href="{root}owners.html#evaluation">Free Evaluation</a></li>
            <li><a href="{root}owners.html#paralegal">From the Paralegal Desk</a></li>
            <li><a href="{root}contact.html">Customer Service</a></li>
            <li><a href="{root}testimonials.html">Owner Testimonials</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Company</h4>
          <ul>
            <li><a href="{root}about.html">About</a></li>
            <li><a href="{root}realtors.html">Realtors</a></li>
            <li><a href="{root}areas/index.html">Service Areas</a></li>
            <li><a href="{root}resources/index.html">Resources</a></li>
            <li><a href="{root}careers.html">Careers</a></li>
            <li><a href="{root}contact.html">Contact</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Legal</h4>
          <ul>
            <li><a href="{root}privacy.html">Privacy Policy</a></li>
            <li><a href="{root}terms.html">Terms of Use</a></li>
            <li><a href="{root}accessibility.html">Accessibility</a></li>
            <li><a href="{root}tenants.html">For Tenants</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 CentreKey Property Management Inc. All rights reserved.</span>
        <ul class="footer-bottom-links">
          <li><a href="{root}privacy.html">Privacy Policy</a></li>
          <li><a href="{root}terms.html">Terms of Use</a></li>
          <li><a href="{root}accessibility.html">Accessibility</a></li>
        </ul>
      </div>
    </div>
  </footer>'''


def page_shell(title, description, page_path, body, active='', extra_head='', extra_styles=''):
    """Wraps everything together. page_path is e.g. 'areas/markham.html'.
    Computes root prefix based on page_path depth."""
    depth = page_path.count('/')
    root = '../' * depth
    main_js_path = f'{root}js/main.js'

    if extra_styles:
        extra_head = f'<style>\n{extra_styles}\n  </style>\n{extra_head}'

    return f'''<!DOCTYPE html>
<html lang="en">
{head(title, description, page_path, root=root, extra_head=extra_head)}
<body>
  <a href="#main" class="skip-link">Skip to main content</a>

  {header(active=active, root=root)}

  {drawer(root=root)}

  <main id="main" tabindex="-1">
{body}
  </main>

  {footer(root=root)}

  <script src="{main_js_path}"></script>
</body>
</html>
'''


def write_page(page_path, content):
    """Write content to project-root-relative path."""
    full = os.path.join(ROOT, page_path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)
    return full
