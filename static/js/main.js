/* ================================================================
   INKWELL — Main JS
   Vanilla JS only — no dependencies required.
================================================================ */

(function () {
  'use strict';

  /* ── 1. BACK TO TOP ────────────────────────────────────────── */
  const btt = document.getElementById('back-to-top');
  if (btt) {
    const toggleBtt = () => {
      btt.classList.toggle('visible', window.scrollY > 400);
    };
    window.addEventListener('scroll', toggleBtt, { passive: true });
    btt.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
    toggleBtt();
  }

  /* ── 2. NAVBAR SEARCH TOGGLE ───────────────────────────────── */
  const searchToggle = document.getElementById('nav-search-toggle');
  const searchBar    = document.getElementById('nav-search-bar');
  const searchClose  = document.getElementById('nav-search-close');
  const searchInput  = document.getElementById('nav-search-input');

  if (searchToggle && searchBar) {
    searchToggle.addEventListener('click', () => {
      const isHidden = searchBar.hasAttribute('hidden');
      if (isHidden) {
        searchBar.removeAttribute('hidden');
        searchToggle.setAttribute('aria-expanded', 'true');
        requestAnimationFrame(() => searchInput && searchInput.focus());
      } else {
        closeSearch();
      }
    });
  }

  if (searchClose) {
    searchClose.addEventListener('click', closeSearch);
  }

  function closeSearch() {
    if (!searchBar) return;
    searchBar.setAttribute('hidden', '');
    searchToggle && searchToggle.setAttribute('aria-expanded', 'false');
    searchToggle && searchToggle.focus();
  }

  // Close on Escape
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && searchBar && !searchBar.hasAttribute('hidden')) {
      closeSearch();
    }
  });

  /* ── 3. COPY LINK BUTTON (article detail) ──────────────────── */
  const copyBtn = document.getElementById('copy-link-btn');
  if (copyBtn) {
    copyBtn.addEventListener('click', async () => {
      const url = copyBtn.dataset.url
        ? window.location.origin + copyBtn.dataset.url
        : window.location.href;
      try {
        await navigator.clipboard.writeText(url);
        copyBtn.classList.add('copied');
        const icon = copyBtn.querySelector('i');
        if (icon) {
          icon.className = 'bi bi-check-lg';
        }
        setTimeout(() => {
          copyBtn.classList.remove('copied');
          if (icon) icon.className = 'bi bi-link-45deg';
        }, 2000);
      } catch (err) {
        // Fallback for older browsers
        const ta = document.createElement('textarea');
        ta.value = url;
        ta.style.cssText = 'position:absolute;left:-9999px';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        document.body.removeChild(ta);
      }
    });
  }

  /* ── 4. ANIMATE ON SCROLL (intersection observer) ─────────── */
  const animateEls = document.querySelectorAll('.post-card, .post-list-card, .sidebar-widget');
  if (animateEls.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08, rootMargin: '0px 0px -40px 0px' }
    );
    animateEls.forEach((el, i) => {
      el.style.opacity = '0';
      el.style.transform = 'translateY(20px)';
      el.style.transition = `opacity .55s ease ${i * 0.06}s, transform .55s ease ${i * 0.06}s`;
      io.observe(el);
    });
  }

  /* ── 5. NAVBAR SCROLL SHADOW ───────────────────────────────── */
  const header = document.querySelector('.site-header');
  if (header) {
    const updateHeader = () => {
      header.style.boxShadow = window.scrollY > 10
        ? '0 2px 20px rgba(26,18,9,.12)'
        : '0 2px 16px rgba(26,18,9,.08)';
    };
    window.addEventListener('scroll', updateHeader, { passive: true });
    updateHeader();
  }

  /* ── 6. SMOOTH ANCHOR SCROLLING ────────────────────────────── */
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener('click', (e) => {
      const id = anchor.getAttribute('href').slice(1);
      const target = document.getElementById(id);
      if (!target) return;
      e.preventDefault();
      const navHeight = header ? header.offsetHeight : 80;
      const top = target.getBoundingClientRect().top + window.scrollY - navHeight - 16;
      window.scrollTo({ top, behavior: 'smooth' });
    });
  });

  /* ── 7. ACTIVE NAV LINK HIGHLIGHT (fallback) ───────────────── */
  // Django's template already handles active state via url_name check,
  // but this JS fallback covers edge cases where request is unavailable.
  try {
    const path   = window.location.pathname;
    const navLinks = document.querySelectorAll('#main-nav .nav-link');
    navLinks.forEach((link) => {
      const href = link.getAttribute('href');
      if (href && href !== '/' && path.startsWith(href)) {
        link.classList.add('active');
        link.setAttribute('aria-current', 'page');
      }
    });
  } catch (_) {}

  /* ── 8. NEWSLETTER FORMS (client-side validation feedback) ─── */
  document.querySelectorAll('.footer-newsletter-form, .sidebar-newsletter-form').forEach((form) => {
    form.addEventListener('submit', (e) => {
      const emailInput = form.querySelector('input[type="email"]');
      if (!emailInput || !emailInput.value.trim()) {
        e.preventDefault();
        emailInput && emailInput.focus();
        return;
      }
      // The form will POST to Django when the action attribute is set.
      // Currently no action is set, so prevent default to avoid 404.
      if (!form.getAttribute('action')) {
        e.preventDefault();
        const btn = form.querySelector('button[type="submit"], .newsletter-btn');
        if (btn) {
          const orig = btn.innerHTML;
          btn.innerHTML = 'Thanks! <i class="bi bi-check-lg"></i>';
          btn.disabled = true;
          setTimeout(() => { btn.innerHTML = orig; btn.disabled = false; }, 3000);
        }
      }
    });
  });

})();
