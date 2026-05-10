/**
 * CentreKey analytics — GA4 + Cloudflare Web Analytics
 * ----------------------------------------------------
 * Drop a single <script src="js/analytics.js" defer></script>
 * (or with the right relative path) into the <head> of every page.
 *
 * Both tools run side-by-side: GA4 for behaviour analysis
 * (events, funnels, conversions), Cloudflare for fast, privacy-
 * friendly traffic and performance reporting.
 *
 * To configure: replace the two placeholder tokens below.
 */

(function () {
  'use strict';

  // ============================================================
  //  CONFIGURATION — REPLACE THESE TWO VALUES
  // ============================================================
  const GA4_MEASUREMENT_ID  = 'G-XXXXXXXXXX';     // <-- your GA4 Measurement ID
  const CF_WEB_ANALYTICS    = 'YOUR_CF_BEACON_TOKEN'; // <-- your Cloudflare Web Analytics beacon token
  // ============================================================

  // Don't run analytics on local file:// previews
  if (location.protocol === 'file:') return;

  // ---- GA4 (gtag) ----
  if (GA4_MEASUREMENT_ID && !GA4_MEASUREMENT_ID.includes('XXXXX')) {
    const gaScript = document.createElement('script');
    gaScript.async = true;
    gaScript.src = `https://www.googletagmanager.com/gtag/js?id=${GA4_MEASUREMENT_ID}`;
    document.head.appendChild(gaScript);

    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    gtag('js', new Date());
    gtag('config', GA4_MEASUREMENT_ID, {
      anonymize_ip: true,
      // Respect Do Not Track
      send_page_view: !navigator.doNotTrack,
    });
  }

  // ---- Cloudflare Web Analytics ----
  if (CF_WEB_ANALYTICS && !CF_WEB_ANALYTICS.includes('YOUR_')) {
    const cfScript = document.createElement('script');
    cfScript.defer = true;
    cfScript.src = 'https://static.cloudflareinsights.com/beacon.min.js';
    cfScript.setAttribute('data-cf-beacon', JSON.stringify({ token: CF_WEB_ANALYTICS }));
    document.head.appendChild(cfScript);
  }

  // ---- Custom event helpers ----
  // Use anywhere with: window.ck.track('eventName', { ... })
  window.ck = window.ck || {
    track(name, params = {}) {
      if (window.gtag) window.gtag('event', name, params);
      // (Cloudflare Web Analytics is auto-tracked; no manual events needed)
    },
  };

  // Auto-track form submissions and lead-CTA clicks
  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('form[data-form]').forEach((f) => {
      f.addEventListener('submit', () => {
        window.ck.track('form_submit', { form_type: f.dataset.form || 'unknown' });
      });
    });
    document.querySelectorAll('a[href*="#evaluation"], a[href*="#refer"]').forEach((a) => {
      a.addEventListener('click', () => {
        window.ck.track('lead_cta_click', { destination: a.getAttribute('href') });
      });
    });
  });
})();
