"""Build French versions of the priority pages: owners, realtors, about, contact.

These mirror the English page structure but with full Canadian French content
and href adjustments so navigation stays inside /fr/ for translated pages and
falls back to English for untranslated ones (with the FR toggle highlighted).
"""
import os, sys

FR_ROOT = '../'  # FR pages are in /fr/, so root is one level up
FR_DIR = os.path.dirname(os.path.abspath(__file__)) + '/../fr'
FR_DIR = os.path.normpath(FR_DIR)
os.makedirs(FR_DIR, exist_ok=True)

JSONLD_FR = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":["Organization","RealEstateAgent","ProfessionalService"],"@id":"https://centrekey.com/#org","name":"CentreKey Gestion immobili\u00e8re","alternateName":"CentreKey","url":"https://centrekey.com/fr/","logo":"https://centrekey.com/images/centrekey-logo.jpeg","image":"https://centrekey.com/images/og-share.png","description":"Gestion locative moderne pour copropri\u00e9t\u00e9s du Grand Toronto.","telephone":"+1-416-555-0000","email":"hello@centrekey.com","address":{"@type":"PostalAddress","addressLocality":"Toronto","addressRegion":"ON","addressCountry":"CA"}}
</script>'''


def fr_head(title, description, fr_filename, en_path, extra=''):
    canonical_fr = f'https://centrekey.com/fr/{fr_filename}'
    canonical_en = f'https://centrekey.com/{en_path}'
    return f'''<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — CentreKey</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#0A0A0A">
  <link rel="canonical" href="{canonical_fr}">

  <meta property="og:title" content="{title} — CentreKey">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="https://centrekey.com/images/og-share.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical_fr}">
  <meta property="og:locale" content="fr_CA">
  <meta property="og:locale:alternate" content="en_CA">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="https://centrekey.com/images/og-share.png">

  <link rel="alternate" hreflang="fr-ca" href="{canonical_fr}">
  <link rel="alternate" hreflang="en-ca" href="{canonical_en}">
  <link rel="alternate" hreflang="x-default" href="{canonical_en}">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300;9..144,400;9..144,500&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">

  <link rel="stylesheet" href="../css/styles.css">
  <link rel="icon" type="image/jpeg" href="../images/centrekey-logo.jpeg">
  <script src="../js/analytics.js" defer></script>

  {JSONLD_FR}
{extra}
</head>'''


def fr_header(active='', en_path=''):
    nav_items = [
        ('owners',   'Propri\u00e9taires', 'owners.html', '../owners.html'),
        ('realtors', 'Courtiers',          'realtors.html', '../realtors.html'),
        ('areas',    'Secteurs',           None, '../areas/index.html'),
        ('resources','Ressources',         None, '../resources/index.html'),
        ('about',    '\u00c0 propos',      'about.html', '../about.html'),
    ]
    nav_html = ''
    for k, label, fr_url, en_fallback in nav_items:
        href = fr_url if fr_url else en_fallback
        active_cls = ' class="is-active"' if k == active else ''
        nav_html += f'\n          <li><a href="{href}"{active_cls}>{label}</a></li>'

    return f'''<header class="site-header">
    <div class="header-inner">
      <a href="index.html" class="brand" aria-label="CentreKey accueil">
        <img src="../images/centrekey-logo.jpeg" alt="CentreKey" class="brand-logo">
      </a>
      <nav aria-label="Principale">
        <ul class="primary-nav">{nav_html}
        </ul>
      </nav>
      <div class="header-cta">
        <a href="contact.html" class="btn btn--outline">Contact</a>
        <a href="owners.html#evaluation" class="btn btn--accent">\u00c9valuation gratuite</a>
        <div class="lang-switch" role="group" aria-label="Langue">
          <a href="../{en_path}" class="lang-link" hreflang="en">EN</a>
          <a href="#" class="lang-link is-active" aria-current="true" hreflang="fr">FR</a>
        </div>
      </div>
      <button class="menu-toggle" aria-label="Ouvrir le menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>'''


def fr_drawer(en_path=''):
    return f'''<div class="mobile-drawer" aria-hidden="true">
    <ul>
      <li><a href="owners.html">Propri\u00e9taires</a></li>
      <li><a href="realtors.html">Courtiers</a></li>
      <li><a href="../areas/index.html">Secteurs</a></li>
      <li><a href="../resources/index.html">Ressources</a></li>
      <li><a href="about.html">\u00c0 propos</a></li>
      <li><a href="contact.html">Contact</a></li>
    </ul>
    <div class="header-cta">
      <a href="owners.html#evaluation" class="btn btn--accent btn--lg">\u00c9valuation gratuite</a>
    </div>
    <div class="lang-switch" role="group" aria-label="Langue">
      <a href="../{en_path}" class="lang-link" hreflang="en">EN</a>
      <a href="#" class="lang-link is-active" aria-current="true" hreflang="fr">FR</a>
    </div>
  </div>'''


def fr_footer():
    return '''<footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <img src="../images/centrekey-logo.jpeg" alt="CentreKey">
          <p class="footer-tagline">Gestion locative moderne pour copropri\u00e9t\u00e9s du GT \u2014 pens\u00e9e selon vos rendements.</p>
          <address class="footer-contact" style="font-style: normal;">
            Toronto, Ontario<br>
            <a href="tel:+14165550000">(416) 555&#8209;0000</a><br>
            <a href="mailto:hello@centrekey.com">hello@centrekey.com</a>
          </address>
        </div>
        <div class="footer-col">
          <h4>Propri\u00e9taires</h4>
          <ul>
            <li><a href="owners.html">P\u00f4le propri\u00e9taire</a></li>
            <li><a href="owners.html#evaluation">\u00c9valuation gratuite</a></li>
            <li><a href="contact.html">Service \u00e0 la client\u00e8le</a></li>
            <li><a href="../testimonials.html">T\u00e9moignages</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Soci\u00e9t\u00e9</h4>
          <ul>
            <li><a href="about.html">\u00c0 propos</a></li>
            <li><a href="realtors.html">Courtiers</a></li>
            <li><a href="../areas/index.html">Secteurs desservis</a></li>
            <li><a href="../resources/index.html">Ressources</a></li>
            <li><a href="../careers.html">Carri\u00e8res</a></li>
            <li><a href="contact.html">Contact</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>L\u00e9gal</h4>
          <ul>
            <li><a href="../privacy.html">Confidentialit\u00e9</a></li>
            <li><a href="../terms.html">Conditions d'utilisation</a></li>
            <li><a href="../accessibility.html">Accessibilit\u00e9</a></li>
            <li><a href="../tenants.html">Locataires</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>\u00a9 2026 CentreKey Property Management Inc. Tous droits r\u00e9serv\u00e9s.</span>
        <ul class="footer-bottom-links">
          <li><a href="../privacy.html">Confidentialit\u00e9</a></li>
          <li><a href="../terms.html">Conditions</a></li>
          <li><a href="../accessibility.html">Accessibilit\u00e9</a></li>
        </ul>
      </div>
    </div>
  </footer>'''


def fr_page(title, description, fr_filename, en_path, body, active='', extra_head=''):
    return f'''<!DOCTYPE html>
<html lang="fr">
{fr_head(title, description, fr_filename, en_path, extra=extra_head)}
<body>
  <a href="#main" class="skip-link">Aller au contenu principal</a>

  {fr_header(active=active, en_path=en_path)}

  {fr_drawer(en_path=en_path)}

  <main id="main" tabindex="-1">
{body}
  </main>

  {fr_footer()}

  <script src="../js/main.js"></script>
</body>
</html>
'''


def write(filename, html):
    path = os.path.join(FR_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'  ✓ fr/{filename}')


# ============== FR/OWNERS ==============

def build_owners():
    body = '''
    <section class="hero hero--light">
      <div class="hero-content">
        <span class="eyebrow reveal" style="color: var(--accent);">Pour propri\u00e9taires</span>
        <h1 class="display-lg reveal reveal-delay-1" style="color: var(--ink);">Votre condo,<br>g\u00e9r\u00e9 selon <em>vos rendements.</em></h1>
        <p class="hero-sub reveal reveal-delay-2" style="color: var(--graphite); max-width: 60ch;">Six services int\u00e9gr\u00e9s, une \u00e9quipe imputable, une transparence totale. CentreKey g\u00e8re votre condo en location avec le m\u00eame s\u00e9rieux que si nous le d\u00e9tenions nous-m\u00eames.</p>
        <div class="hero-actions reveal reveal-delay-3">
          <a href="#evaluation" class="btn btn--accent btn--lg">Obtenir une \u00e9valuation gratuite <span class="btn-arrow" aria-hidden="true">→</span></a>
          <a href="#services" class="btn btn--ghost btn--lg">Comment nous travaillons</a>
        </div>
      </div>
    </section>

    <section class="trust-bar">
      <div class="container">
        <div class="trust-grid">
          <div class="reveal"><div class="trust-num">0 $</div><div class="trust-label">Aucuns frais d'ouverture</div></div>
          <div class="reveal reveal-delay-1"><div class="trust-num">&lt; 24 h</div><div class="trust-label">D\u00e9lai de r\u00e9ponse moyen</div></div>
          <div class="reveal reveal-delay-2"><div class="trust-num">100 %</div><div class="trust-label">Acc\u00e8s parajuridique interne</div></div>
          <div class="reveal reveal-delay-3"><div class="trust-num">365</div><div class="trust-label">Jours de couverture par ann\u00e9e</div></div>
        </div>
      </div>
    </section>

    <section id="services">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Ce que nous faisons</span>
          <h2 class="display-md">Gestion locative compl\u00e8te.<br>Pens\u00e9e selon la r\u00e9alit\u00e9 des propri\u00e9taires d'aujourd'hui.</h2>
          <p class="lead">S'autog\u00e9rer en 2026, c'est un emploi \u00e0 temps partiel \u2014 fuites \u00e0 2 h du matin, dossiers \u00e0 la CLI, avis du syndicat de copropri\u00e9t\u00e9, calculs de plafonnement de loyer. Nous absorbons tout cela.</p>
        </div>
        <div class="services-grid reveal">
          <article class="service-card"><div class="service-num">— 01</div><h3>Marketing et location</h3><p>Photographie professionnelle, exposition MLS et marketing cibl\u00e9 pour attirer des locataires qualifi\u00e9s. Nous fixons un loyer align\u00e9 sur le march\u00e9 et r\u00e9duisons les jours de vacance.</p></article>
          <article class="service-card"><div class="service-num">— 02</div><h3>V\u00e9rification des locataires</h3><p>V\u00e9rifications de cr\u00e9dit multibureaux, validation d'emploi et de revenu, r\u00e9f\u00e9rences d'anciens propri\u00e9taires. Le locataire dans votre unit\u00e9 d\u00e9termine presque tout.</p></article>
          <article class="service-card"><div class="service-num">— 03</div><h3>Perception des loyers et reddition</h3><p>Perception automatis\u00e9e, suivi des arri\u00e9r\u00e9s en temps r\u00e9el, \u00e9tats mensuels et reddition fiscale pr\u00eate pour fin d'ann\u00e9e. Vous voyez ce que nous voyons.</p></article>
          <article class="service-card"><div class="service-num">— 04</div><h3>Entretien et r\u00e9parations</h3><p>R\u00e9seau de gens de m\u00e9tier valid\u00e9s pour tout. R\u00e9ponse d'urgence 24/7. Bons de travail document\u00e9s par photos. Seuils d'autorisation pr\u00e9approuv\u00e9s.</p></article>
          <article class="service-card"><div class="service-num">— 05</div><h3>Soutien juridique et parajuridique</h3><p>R\u00e9daction du bail standard ontarien, gestion des avis N1/N4/N12, et repr\u00e9sentation \u00e0 la CLI au besoin. Votre couche de conformit\u00e9 \u2014 sans honoraires de retenue.</p></article>
          <article class="service-card"><div class="service-num">— 06</div><h3>Portail propri\u00e9taire et analyses</h3><p>Connectez-vous \u00e0 tout moment pour voir vos finances en direct, journaux d'entretien, documents de bail et rapports de performance trimestriels.</p></article>
        </div>
      </div>
    </section>

    <section id="evaluation" class="bg-paper">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">\u00c9valuation gratuite</span>
          <h2 class="display-md">Voyez ce que votre condo<br>pourrait rapporter.</h2>
          <p class="lead">Nous mod\u00e9lisons le loyer en fonction des comparables actifs du sous-march\u00e9 et vous renvoyons une fourchette pr\u00e9cise dans un d\u00e9lai d'un jour ouvrable. Gratuit. Sans engagement.</p>
        </div>
        <form class="form reveal" data-form="evaluation">
            <div class="sr-only" aria-hidden="true">
              <label for="company-fr-eval">Soci\u00e9t\u00e9 (ne pas remplir)</label>
              <input id="company-fr-eval" type="text" name="company" tabindex="-1" autocomplete="off">
            </div>
          <div class="form-row">
            <div class="form-field"><label for="fr-eval-name">Nom complet</label><input id="fr-eval-name" name="name" type="text" required></div>
            <div class="form-field"><label for="fr-eval-email">Adresse courriel</label><input id="fr-eval-email" name="email" type="email" required></div>
          </div>
          <div class="form-row">
            <div class="form-field"><label for="fr-eval-phone">T\u00e9l\u00e9phone</label><input id="fr-eval-phone" name="phone" type="tel"></div>
            <div class="form-field"><label for="fr-eval-address">Adresse de l'unit\u00e9</label><input id="fr-eval-address" name="address" type="text" required></div>
          </div>
          <div class="form-field"><label for="fr-eval-message">Renseignements suppl\u00e9mentaires (facultatif)</label><textarea id="fr-eval-message" name="message" rows="4"></textarea></div>
          <button type="submit" class="btn btn--accent btn--lg">Demander mon \u00e9valuation <span class="btn-arrow" aria-hidden="true">→</span></button>
          <div class="form-status" role="status" aria-live="polite"></div>
        </form>
      </div>
    </section>
'''
    html = fr_page('Pour propri\u00e9taires',
                   "Gestion locative compl\u00e8te pour propri\u00e9taires de condos du Grand Toronto. \u00c9valuation gratuite, marketing professionnel, conformit\u00e9 RTA, et reddition transparente.",
                   'owners.html', 'owners.html', body, active='owners')
    write('owners.html', html)


# ============== FR/REALTORS ==============

def build_realtors():
    body = '''
    <section class="hero hero--light">
      <div class="hero-content">
        <span class="eyebrow reveal" style="color: var(--accent);">Pour courtiers</span>
        <h1 class="display-lg reveal reveal-delay-1" style="color: var(--ink);">R\u00e9f\u00e9rez en confiance.<br><em>Conservez le client \u00e0 vie.</em></h1>
        <p class="hero-sub reveal reveal-delay-2" style="color: var(--graphite); max-width: 60ch;">CentreKey prot\u00e8ge votre relation, vous retourne les pistes de location et maintient la performance du portefeuille de votre client \u2014 pour qu'il continue d'acheter avec vous.</p>
        <div class="hero-actions reveal reveal-delay-3">
          <a href="#refer" class="btn btn--accent btn--lg">R\u00e9f\u00e9rer un client <span class="btn-arrow" aria-hidden="true">→</span></a>
          <a href="#how" class="btn btn--ghost btn--lg">Comment cela fonctionne</a>
        </div>
      </div>
    </section>

    <section id="how">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Comment nous travaillons avec vous</span>
          <h2 class="display-md">Trois engagements simples.</h2>
        </div>
        <div class="services-grid reveal">
          <article class="service-card"><div class="service-num">— 01</div><h3>Protection de la r\u00e9f\u00e9rence</h3><p>Vous nous envoyez le client. Nous notons la r\u00e9f\u00e9rence par \u00e9crit et confirmons. Quand votre client revend ou rach\u00e8te, vous \u00eates le premier appel.</p></article>
          <article class="service-card"><div class="service-num">— 02</div><h3>Pistes de location retourn\u00e9es</h3><p>Quand notre processus d\u00e9tecte un locataire potentiel acheteur, nous vous renvoyons la piste \u2014 pas \u00e0 un courtier interne, pas \u00e0 un partenaire pr\u00e9f\u00e9r\u00e9.</p></article>
          <article class="service-card"><div class="service-num">— 03</div><h3>Performance du portefeuille</h3><p>Nous maintenons les unit\u00e9s de votre client en performance op\u00e9rationnelle. Un premier placement r\u00e9ussi est le meilleur indicateur du deuxi\u00e8me achat.</p></article>
        </div>
      </div>
    </section>

    <section id="refer" class="bg-paper">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">R\u00e9f\u00e9rer un client</span>
          <h2 class="display-md">Court formulaire, suivi rapide.</h2>
          <p class="lead">Envoyez-nous le contact \u2014 nous vous confirmons la r\u00e9f\u00e9rence et planifions une conversation avec votre client dans le m\u00eame jour ouvrable.</p>
        </div>
        <form class="form reveal" data-form="realtor">
            <div class="sr-only" aria-hidden="true">
              <label for="company-fr-refer">Soci\u00e9t\u00e9 (ne pas remplir)</label>
              <input id="company-fr-refer" type="text" name="company" tabindex="-1" autocomplete="off">
            </div>
          <div class="form-row">
            <div class="form-field"><label for="fr-r-name">Votre nom</label><input id="fr-r-name" name="name" type="text" required></div>
            <div class="form-field"><label for="fr-r-brokerage">Maison de courtage</label><input id="fr-r-brokerage" name="brokerage" type="text" required></div>
          </div>
          <div class="form-row">
            <div class="form-field"><label for="fr-r-email">Votre courriel</label><input id="fr-r-email" name="email" type="email" required></div>
            <div class="form-field"><label for="fr-r-phone">Votre t\u00e9l\u00e9phone</label><input id="fr-r-phone" name="phone" type="tel"></div>
          </div>
          <div class="form-field"><label for="fr-r-client">Nom et coordonn\u00e9es du client</label><textarea id="fr-r-client" name="message" rows="5" placeholder="Nom, courriel, t\u00e9l\u00e9phone, adresse de l'unit\u00e9 si connue, contexte" required></textarea></div>
          <button type="submit" class="btn btn--accent btn--lg">Envoyer la r\u00e9f\u00e9rence <span class="btn-arrow" aria-hidden="true">→</span></button>
          <div class="form-status" role="status" aria-live="polite"></div>
        </form>
      </div>
    </section>
'''
    html = fr_page('Pour courtiers',
                   "Programme de partenariat pour courtiers immobiliers : protection de r\u00e9f\u00e9rence, pistes retourn\u00e9es, et gestion locative qui pr\u00e9serve la relation client.",
                   'realtors.html', 'realtors.html', body, active='realtors')
    write('realtors.html', html)


# ============== FR/ABOUT ==============

def build_about():
    body = '''
    <section class="hero hero--light">
      <div class="hero-content">
        <span class="eyebrow reveal" style="color: var(--accent);">\u00c0 propos</span>
        <h1 class="display-lg reveal reveal-delay-1" style="color: var(--ink);">Une firme de gestion locative<br><em>fond\u00e9e par des v\u00e9t\u00e9rans</em><br>de l'industrie torontoise du condo.</h1>
        <p class="hero-sub reveal reveal-delay-2" style="color: var(--graphite); max-width: 60ch;">CentreKey a \u00e9t\u00e9 fond\u00e9e parce que la gestion locative traditionnelle ne suffisait plus pour les propri\u00e9taires de condos d'aujourd'hui. Nous combinons l'expertise op\u00e9rationnelle de v\u00e9t\u00e9rans de l'industrie avec une plateforme technologique moderne, une reddition transparente, et une obsession pour les rendements de nos propri\u00e9taires.</p>
      </div>
    </section>

    <section>
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Notre approche</span>
          <h2 class="display-md">Trois principes qui nous d\u00e9finissent.</h2>
        </div>
        <div class="services-grid reveal">
          <article class="service-card"><div class="service-num">— 01</div><h3>Sp\u00e9cialiste, pas g\u00e9n\u00e9raliste</h3><p>Nous nous concentrons exclusivement sur les copropri\u00e9t\u00e9s du Grand Toronto. Pas de maisons unifamiliales, pas de propri\u00e9t\u00e9s commerciales, pas de march\u00e9s hors GT. La sp\u00e9cialisation produit l'expertise.</p></article>
          <article class="service-card"><div class="service-num">— 02</div><h3>Transparence radicale</h3><p>Chaque dollar entrant et sortant. Chaque bon de travail document\u00e9 par photos. Chaque communication avec le locataire archiv\u00e9e. Vous voyez ce que nous voyons \u2014 toujours.</p></article>
          <article class="service-card"><div class="service-num">— 03</div><h3>Align\u00e9 sur le rendement</h3><p>Nous traitons chaque unit\u00e9 comme si c'\u00e9tait notre propre placement. Quand les chiffres pointent dans une direction et la r\u00e9ponse facile dans une autre, nous disons la v\u00e9rit\u00e9 aux propri\u00e9taires.</p></article>
        </div>
      </div>
    </section>

    <section class="bg-paper">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Notre \u00e9quipe</span>
          <h2 class="display-md">Une \u00e9quipe restreinte, soigneusement choisie.</h2>
          <p class="lead">CentreKey est volontairement petite. Nous recrutons s\u00e9lectivement, payons au-dessus du march\u00e9, et investissons dans la formation continue. Le r\u00e9sultat : moins de personnes, mieux pay\u00e9es, qui font un meilleur travail.</p>
          <p style="margin-top: 1.5rem;"><a href="../careers.html" class="btn btn--ghost">Voir les postes ouverts</a></p>
        </div>
      </div>
    </section>

    <section style="background: var(--ink); color: var(--white);">
      <div class="container">
        <div class="cta-panel-inner">
          <div>
            <span class="eyebrow">Travailler avec nous</span>
            <h2 style="color: var(--white); font-size: clamp(2rem, 4vw, 3.5rem); font-weight: 300; letter-spacing: -0.025em; margin-top: 1rem;">Pr\u00eat \u00e0 voir si nous sommes le bon partenaire?</h2>
            <p style="color: rgba(255,255,255,0.75); font-size: 1.125rem; line-height: 1.55; max-width: 56ch; margin-top: 1.5rem;">Une conversation de quinze minutes, sans pression de vente, suffit habituellement \u00e0 d\u00e9terminer si CentreKey convient \u00e0 votre situation.</p>
          </div>
          <div class="cta-panel-actions">
            <a href="contact.html" class="btn btn--accent btn--lg">Nous contacter <span class="btn-arrow" aria-hidden="true">→</span></a>
          </div>
        </div>
      </div>
    </section>
'''
    html = fr_page('\u00c0 propos',
                   "CentreKey est une firme de gestion locative torontoise sp\u00e9cialis\u00e9e en copropri\u00e9t\u00e9s, fond\u00e9e par des v\u00e9t\u00e9rans de l'industrie. Sp\u00e9cialiste, transparente, align\u00e9e sur le rendement.",
                   'about.html', 'about.html', body, active='about')
    write('about.html', html)


# ============== FR/CONTACT ==============

def build_contact():
    body = '''
    <section class="hero hero--light">
      <div class="hero-content">
        <span class="eyebrow reveal" style="color: var(--accent);">Contact</span>
        <h1 class="display-lg reveal reveal-delay-1" style="color: var(--ink);">Parlons de votre unit\u00e9.</h1>
        <p class="hero-sub reveal reveal-delay-2" style="color: var(--graphite); max-width: 60ch;">Quinze minutes au t\u00e9l\u00e9phone, un courriel d\u00e9taill\u00e9, ou ce formulaire \u2014 choisissez ce qui vous convient. Nous r\u00e9pondons typiquement dans un d\u00e9lai d'un jour ouvrable.</p>
      </div>
    </section>

    <section>
      <div class="container">
        <div class="contact-grid reveal" style="display: grid; grid-template-columns: 1fr 1fr; gap: 4rem;">
          <div>
            <h2 class="display-sm">Coordonn\u00e9es directes.</h2>
            <p style="margin-top: 1.5rem;"><strong>Bureau g\u00e9n\u00e9ral</strong><br><a href="tel:+14165550000">(416) 555-0000</a><br><a href="mailto:hello@centrekey.com">hello@centrekey.com</a></p>
            <p style="margin-top: 1.5rem;"><strong>Locataires actuels</strong><br><a href="mailto:tenants@centrekey.com">tenants@centrekey.com</a><br>Urgences 24/7 : <a href="tel:+14165550000">(416) 555-0000</a></p>
            <p style="margin-top: 1.5rem;"><strong>Carri\u00e8res</strong><br><a href="mailto:careers@centrekey.com">careers@centrekey.com</a></p>
            <p style="margin-top: 1.5rem;"><strong>Confidentialit\u00e9</strong><br><a href="mailto:privacy@centrekey.com">privacy@centrekey.com</a></p>
            <p style="margin-top: 1.5rem;"><strong>Adresse</strong><br>Toronto, Ontario, Canada</p>
          </div>
          <div>
            <h2 class="display-sm">Envoyer un message.</h2>
            <form class="form" data-form="general" style="margin-top: 1.5rem;">
                <div class="sr-only" aria-hidden="true">
                  <label for="company-fr-contact">Soci\u00e9t\u00e9 (ne pas remplir)</label>
                  <input id="company-fr-contact" type="text" name="company" tabindex="-1" autocomplete="off">
                </div>
              <div class="form-field"><label for="fr-c-name">Nom complet</label><input id="fr-c-name" name="name" type="text" required></div>
              <div class="form-field"><label for="fr-c-email">Adresse courriel</label><input id="fr-c-email" name="email" type="email" required></div>
              <div class="form-field"><label for="fr-c-phone">T\u00e9l\u00e9phone (facultatif)</label><input id="fr-c-phone" name="phone" type="tel"></div>
              <div class="form-field"><label for="fr-c-message">Votre message</label><textarea id="fr-c-message" name="message" rows="5" required></textarea></div>
              <button type="submit" class="btn btn--accent btn--lg">Envoyer le message <span class="btn-arrow" aria-hidden="true">→</span></button>
              <div class="form-status" role="status" aria-live="polite"></div>
            </form>
          </div>
        </div>
      </div>
    </section>
'''
    html = fr_page('Contact',
                   "Contactez CentreKey \u2014 \u00e9valuations gratuites, demandes propri\u00e9taires, soutien locataire, partenariats et carri\u00e8res. R\u00e9ponse dans un jour ouvrable.",
                   'contact.html', 'contact.html', body)
    write('contact.html', html)


def main():
    build_owners()
    build_realtors()
    build_about()
    build_contact()


if __name__ == '__main__':
    main()
