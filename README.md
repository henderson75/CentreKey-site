# CentreKey Property Management — Website

Static marketing site for CentreKey, deployed to Cloudflare Pages from this GitHub repo.

**Live domain:** centrekey.com
**Stack:** static HTML/CSS/JS with Cloudflare Pages Functions for the form backend. No build step required to deploy.

---

## Quick reference

| Need to... | Open... |
|---|---|
| Edit homepage | `index.html` |
| Edit a service page | `owners.html`, `realtors.html`, etc. |
| Edit area pages | `areas/*.html` |
| Edit articles | `resources/*.html` |
| Edit French pages | `fr/*.html` |
| Edit styles | `css/styles.css` |
| Edit JS | `js/main.js`, `js/analytics.js` |
| Edit form backend | `functions/api/submit.js` |

---

## Site structure

```
/
├── index.html                  # English homepage
├── owners.html                 # Owner hub
├── realtors.html               # Realtor hub
├── about.html
├── contact.html
├── builders.html               # B2B audience pages
├── developers.html
├── property-managers.html
├── mortgage-agents.html
├── tenants.html                # Tenants FAQ
├── testimonials.html           # Owner testimonials
├── careers.html
├── privacy.html
├── terms.html
├── accessibility.html
├── 404.html
│
├── areas/
│   ├── index.html
│   ├── toronto.html
│   ├── etobicoke.html
│   ├── north-york.html
│   ├── scarborough.html
│   ├── mississauga.html
│   ├── oakville.html
│   ├── markham.html
│   ├── brampton.html
│   └── vaughan.html
│
├── resources/
│   ├── index.html
│   └── *.html                  # 19 resource articles
│
├── fr/                         # French translations
│   ├── index.html
│   ├── owners.html
│   ├── realtors.html
│   ├── about.html
│   └── contact.html
│
├── css/styles.css
├── js/
│   ├── main.js
│   └── analytics.js
│
├── images/
│   ├── centrekey-logo.jpeg
│   ├── og-share.png
│   └── photos/                 # (created by fetch-images script)
│
├── functions/
│   └── api/submit.js           # Form handler
│
├── scripts/
│   ├── fetch-images.mjs        # One-time image self-hosting
│   ├── _shared.py              # Page-shell helpers
│   ├── build-areas.py
│   ├── build-articles.py
│   ├── build-fr.py
│   ├── build-misc.py
│   └── phase2-migrate.py       # Accessibility/analytics migration
│
├── robots.txt
├── sitemap.xml
├── _headers                    # Cloudflare security/cache headers
└── README.md
```

---

## Deployment to Cloudflare Pages

### First-time setup

1. Push this repo to GitHub.
2. In Cloudflare dashboard → **Workers & Pages** → **Create application** → **Pages** → **Connect to Git** → select the repo.
3. Build settings:
   - **Framework preset:** None
   - **Build command:** *(leave blank)*
   - **Build output directory:** `/`
4. **Production branch:** `main`
5. Click **Save and Deploy**.

After the first deploy, configure the items below.

### Environment variables (form backend)

Set these in **Pages → your project → Settings → Environment variables**:

| Variable | Where to get it | Example |
|---|---|---|
| `RESEND_API_KEY` | Sign up at resend.com, create an API key | `re_xxxxxxxxx` |
| `FROM_EMAIL` | A verified sender on your Resend domain | `forms@centrekey.com` |
| `TO_EMAIL` | Where leads should be delivered | `hello@centrekey.com` |

**To verify the sender:** add a domain in Resend (e.g. `centrekey.com`), copy the DNS records they give you, paste them into Cloudflare DNS, and click verify in Resend. Takes 5-15 minutes.

### Optional: KV backup for form leads

1. **Workers & Pages → KV → Create namespace** named `LEADS_KV`
2. **Pages → Settings → Functions → KV namespace bindings → Add binding**
   - Variable name: `LEADS_KV`
   - KV namespace: `LEADS_KV`

The form handler will write a backup record to KV on every successful submission.

### Analytics tokens

Open `js/analytics.js` and replace:

```js
const GA4_MEASUREMENT_ID  = 'G-XXXXXXXXXX';
const CF_WEB_ANALYTICS    = 'YOUR_CF_BEACON_TOKEN';
```

- **GA4 ID** from analytics.google.com → Admin → Data Streams → web stream → Measurement ID.
- **Cloudflare Web Analytics token** from Cloudflare dashboard → Analytics & Logs → Web Analytics → Add a site, copy the snippet's `data-cf-beacon` token.

### Custom domain

Pages → Custom domains → Set up a custom domain → enter `centrekey.com` (and `www.centrekey.com`). Cloudflare provisions SSL automatically.

---

## One-time image self-hosting

The site loads marketing imagery from `image.pollinations.ai` (an AI image generator). Before launch, run this once locally:

```bash
node scripts/fetch-images.mjs
```

The script:
1. Scans every HTML file for `pollinations.ai` URLs (~35 unique images).
2. Downloads each to `images/photos/` with a stable filename.
3. Rewrites every `<img src=...>` to point at the local copy.

Then commit `images/photos/` and the modified HTML files. Site is then 100% self-hosted. Idempotent — safe to re-run.

---

## Local development

```bash
# Option 1 — Python's stdlib
python3 -m http.server 8080

# Option 2 — wrangler (matches production: runs Functions locally)
npx wrangler pages dev .
```

For the form backend to work locally, use wrangler with a `.dev.vars` file:

```
RESEND_API_KEY=re_xxxxx
FROM_EMAIL=forms@centrekey.com
TO_EMAIL=you@example.com
```

---

## Accessibility (AODA / WCAG 2.1 AA)

Built to meet WCAG 2.1 Level AA. Key features:

- Skip-to-content link on every page (visible on keyboard focus)
- Semantic landmarks: every page has `<header>`, `<nav>`, `<main>`, `<footer>`
- Visible focus rings on every interactive element (3px red outline)
- Heading hierarchy never skips levels
- Form labels on every field; honeypot is hidden via `.sr-only`
- `prefers-reduced-motion` respected
- Alt text on every meaningful image
- Body text contrast 4.78:1 (exceeds 4.5:1 requirement)

Statement at `/accessibility.html` — adjust contact info and review the legal language with counsel before launch.

---

## Languages

EN (default) and Canadian French at `/fr/`. Toggle (EN | FR) in:
- Desktop header (≥1280px)
- Mobile drawer

`hreflang` tags tell Google to serve the right language by location/preference.

To add a translated page:

1. Copy the English page to `fr/` with the same name.
2. Translate visible text. Keep all HTML structure intact.
3. Update `<html lang="fr">` and `hreflang` references.
4. Update internal nav hrefs to French equivalents where they exist.
5. Add to `sitemap.xml` with `xhtml:link` alternate.

---

## Form backend (`functions/api/submit.js`)

Every form has `data-form="..."` and POSTs to `/api/submit`. The handler:

1. Accepts JSON or form-encoded bodies.
2. Drops bot submissions silently if the `company` honeypot is filled.
3. Validates email format.
4. Sends email via Resend.
5. Stores a backup record in `LEADS_KV` (if bound).
6. Returns `{ ok: true, message: "..." }` on success.

Form types currently in use:

| `data-form` value | Subject |
|---|---|
| `evaluation` | New Free Evaluation Request |
| `owner` | New Owner Inquiry |
| `realtor` | New Realtor Referral |
| `general` | New General Inquiry |
| `partner` | New Partner Inquiry |

---

## SEO checklist

- [x] `robots.txt` (blocks AI training crawlers — adjust to taste)
- [x] `sitemap.xml` with FR alternates
- [x] Schema.org JSON-LD on every page (Organization + RealEstateAgent + ProfessionalService)
- [x] Open Graph + Twitter card meta on every page
- [x] `hreflang` for EN/FR
- [ ] **Submit `sitemap.xml` to Google Search Console after launch**
- [ ] **Submit to Bing Webmaster Tools**
- [ ] Verify domain in Google Business Profile for local SEO

---

## Pre-launch checklist

- [ ] Replace `(416) 555-0000` with real phone everywhere
- [ ] Replace `hello@centrekey.com` with real email everywhere  
- [ ] Replace placeholder team names (ABC/EFB/GHI/JKL) on `about.html`
- [ ] Replace AI-generated team headshots with real photos
- [ ] Run `node scripts/fetch-images.mjs` to self-host all marketing imagery
- [ ] Set `RESEND_API_KEY`, `FROM_EMAIL`, `TO_EMAIL` env vars in Cloudflare
- [ ] (Optional) Bind `LEADS_KV` namespace
- [ ] Set GA4 ID and Cloudflare beacon token in `js/analytics.js`
- [ ] Have legal review `privacy.html`, `terms.html`, `accessibility.html`
- [ ] Submit `sitemap.xml` to Google Search Console
- [ ] Test forms in production
- [ ] Verify mobile drawer, scroll reveals, language toggle on real devices

---

## What's built

**Phase 1 — Foundation pages:** Homepage, Owners, Realtors, About, Contact, Areas hub, Resources hub, sample area + article templates.

**Phase 2 — Infrastructure & compliance:** Cloudflare Pages Function form backend, self-hosted image migration script, GA4 + Cloudflare Web Analytics, robots.txt, sitemap.xml, OG share image, Schema.org JSON-LD, AODA/WCAG 2.1 AA accessibility, French language toggle, Privacy/Terms/Accessibility/404 pages, Cloudflare `_headers` with CSP and cache rules.

**Phase 3 — Content:** 9 area pages (Toronto + 8 GTA municipalities), 19 resource articles across 5 categories, 4 B2B audience pages (Builders, Developers, Property Managers, Mortgage Agents), Tenants FAQ, Owner Testimonials, Careers, 5 French priority pages.

**Total:** 52 pages, 1 design system, full backend + analytics + accessibility.

---

© 2026 CentreKey Property Management Inc.
