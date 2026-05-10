/* CentreKey — interactive behaviors
   Sticky header, mobile drawer, scroll reveals, form tabs */

(function () {
  'use strict';

  // ----- Header scroll state -----
  const header = document.querySelector('.site-header');
  if (header) {
    const onScroll = () => {
      header.classList.toggle('is-scrolled', window.scrollY > 8);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // ----- Mobile drawer -----
  const toggle = document.querySelector('.menu-toggle');
  const drawer = document.querySelector('.mobile-drawer');
  if (toggle && drawer) {
    toggle.addEventListener('click', () => {
      const open = drawer.classList.toggle('is-open');
      toggle.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', open);
      document.body.style.overflow = open ? 'hidden' : '';
    });

    // Close on link click
    drawer.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        drawer.classList.remove('is-open');
        toggle.classList.remove('is-open');
        document.body.style.overflow = '';
      });
    });
  }

  // ----- Reveal on scroll -----
  if ('IntersectionObserver' in window) {
    const reveals = document.querySelectorAll('.reveal');
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

    reveals.forEach((el) => io.observe(el));
  } else {
    // Fallback: just show everything
    document.querySelectorAll('.reveal').forEach((el) => el.classList.add('is-visible'));
  }

  // ----- Form tabs (Contact page) -----
  const tabContainers = document.querySelectorAll('[data-tabs]');
  tabContainers.forEach((container) => {
    const tabs = container.querySelectorAll('.form-tab');
    const panes = container.querySelectorAll('.form-pane');
    tabs.forEach((tab) => {
      tab.addEventListener('click', () => {
        const target = tab.dataset.target;
        tabs.forEach((t) => t.classList.toggle('is-active', t === tab));
        panes.forEach((p) => p.classList.toggle('is-active', p.id === target));
      });
    });
  });

  // ----- Form submission to Cloudflare Pages Function /api/submit -----
  document.querySelectorAll('form[data-form]').forEach((form) => {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const status = form.querySelector('.form-status');
      const submitBtn = form.querySelector('button[type="submit"]');
      const originalLabel = submitBtn ? submitBtn.innerHTML : '';

      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.innerHTML = 'Sending…';
      }
      if (status) status.textContent = '';

      // Collect form data + form type
      const data = Object.fromEntries(new FormData(form).entries());
      data.formType = form.dataset.form || 'general';
      data.pageUrl = window.location.href;

      try {
        const resp = await fetch('/api/submit', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(data),
        });
        const json = await resp.json().catch(() => ({}));

        if (resp.ok && json.ok) {
          if (status) {
            status.textContent = json.message || 'Thank you — your message has been received. A member of the CentreKey team will be in touch within one business day.';
            status.style.color = 'var(--accent)';
          }
          form.reset();
        } else {
          if (status) {
            status.textContent = (json && json.error) || 'Something went wrong. Please email us at hello@centrekey.com.';
            status.style.color = 'var(--accent)';
          }
        }
      } catch (err) {
        if (status) {
          status.textContent = 'Network error. Please email hello@centrekey.com directly.';
          status.style.color = 'var(--accent)';
        }
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.innerHTML = originalLabel;
        }
      }
    });
  });

  // ----- Smooth-scroll anchor offset for sticky header -----
  document.querySelectorAll('a[href^="#"]').forEach((a) => {
    a.addEventListener('click', (e) => {
      const id = a.getAttribute('href');
      if (id.length < 2) return;
      const target = document.querySelector(id);
      if (!target) return;
      e.preventDefault();
      const headerOffset = parseInt(getComputedStyle(document.documentElement).getPropertyValue('--header-h'), 10) || 88;
      const top = target.getBoundingClientRect().top + window.scrollY - headerOffset - 8;
      window.scrollTo({ top, behavior: 'smooth' });
    });
  });
})();
