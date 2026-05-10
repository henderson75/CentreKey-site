/**
 * CentreKey form-submission handler — Cloudflare Pages Function
 * ---------------------------------------------------------------
 * Accepts POST from any form on the site, validates input, sends
 * an email via Resend, and logs the lead to KV for backup.
 *
 * Endpoint: /api/submit
 *
 * Required Cloudflare environment variables (set in dashboard):
 *   RESEND_API_KEY  — your Resend API key (https://resend.com)
 *   FROM_EMAIL      — verified sending address (e.g. forms@centrekey.com)
 *   TO_EMAIL        — where to deliver leads (e.g. hello@centrekey.com)
 *
 * Optional KV namespace (set in dashboard):
 *   LEADS_KV        — bind a KV namespace named LEADS_KV for backup storage
 */

export async function onRequestPost(context) {
  const { request, env } = context;

  // ---- CORS / headers ----
  const cors = {
    'Access-Control-Allow-Origin': new URL(request.url).origin,
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Content-Type': 'application/json',
  };

  try {
    // ---- Parse body ----
    const ct = request.headers.get('content-type') || '';
    let data;
    if (ct.includes('application/json')) {
      data = await request.json();
    } else if (ct.includes('form')) {
      const form = await request.formData();
      data = Object.fromEntries(form.entries());
    } else {
      return json({ ok: false, error: 'Unsupported content type' }, 415, cors);
    }

    // ---- Honeypot (silently drop bots) ----
    if (data.company || data._gotcha) {
      return json({ ok: true }, 200, cors); // pretend success, drop on floor
    }

    // ---- Required fields ----
    const formType = (data.formType || 'general').toString().slice(0, 32);
    const email = (data.email || '').toString().trim().toLowerCase();
    if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      return json({ ok: false, error: 'Valid email required' }, 400, cors);
    }

    // ---- Sanitize all string fields, cap lengths ----
    const clean = {};
    for (const [k, v] of Object.entries(data)) {
      if (typeof v === 'string') clean[k] = v.slice(0, 2000);
    }

    // ---- Build subject/body for email ----
    const subjectMap = {
      evaluation: 'New Free Evaluation Request',
      owner:      'New Owner Inquiry',
      realtor:    'New Realtor Referral',
      general:    'New General Inquiry',
      partner:    'New Partner Inquiry',
    };
    const subject = subjectMap[formType] || `New ${formType} submission`;

    const lines = Object.entries(clean)
      .filter(([k]) => !['_gotcha', 'company'].includes(k))
      .map(([k, v]) => `${k}: ${v}`)
      .join('\n');

    const userAgent = request.headers.get('user-agent') || 'unknown';
    const ip = request.headers.get('cf-connecting-ip') || 'unknown';
    const timestamp = new Date().toISOString();

    const body = `${lines}\n\n— Submitted ${timestamp}\n   IP: ${ip}\n   UA: ${userAgent}`;

    // ---- Send via Resend ----
    if (env.RESEND_API_KEY && env.FROM_EMAIL && env.TO_EMAIL) {
      const r = await fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${env.RESEND_API_KEY}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          from: env.FROM_EMAIL,
          to: env.TO_EMAIL,
          reply_to: email,
          subject: `[CentreKey] ${subject}`,
          text: body,
        }),
      });
      if (!r.ok) {
        console.error('Resend error', await r.text());
      }
    } else {
      console.warn('Email envs missing — skipping send. Set RESEND_API_KEY, FROM_EMAIL, TO_EMAIL.');
    }

    // ---- KV backup (optional) ----
    if (env.LEADS_KV) {
      const key = `${timestamp}-${formType}-${crypto.randomUUID().slice(0, 8)}`;
      await env.LEADS_KV.put(key, JSON.stringify({ ...clean, ip, userAgent }));
    }

    return json({ ok: true, message: 'Thanks — we\'ll be in touch within one business day.' }, 200, cors);
  } catch (err) {
    console.error('Submit handler error', err);
    return json({ ok: false, error: 'Server error' }, 500, cors);
  }
}

export async function onRequestOptions({ request }) {
  return new Response(null, {
    status: 204,
    headers: {
      'Access-Control-Allow-Origin': new URL(request.url).origin,
      'Access-Control-Allow-Methods': 'POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
    },
  });
}

function json(payload, status, headers) {
  return new Response(JSON.stringify(payload), { status, headers });
}
