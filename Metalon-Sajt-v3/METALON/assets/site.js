/* METALON — navigation, galleries, materials and inquiry form. */
(function () {
  'use strict';

  var EMAIL = 'boban.petrovic@bulevar-company.rs';
  var PHONE = '+381648260465';

  function ready() {
    var reducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var all = function (selector, scope) { return Array.from((scope || document).querySelectorAll(selector)); };
    var one = function (selector, scope) { return (scope || document).querySelector(selector); };
    var announce = function (element, message) { if (element) element.textContent = message; };

    // Mobile navigation remains ordinary, accessible links without JavaScript.
    var menuButton = one('[data-menu-toggle]');
    var navigation = one('#site-nav');
    function closeMenu() {
      if (!menuButton || !navigation) return;
      menuButton.setAttribute('aria-expanded', 'false');
      navigation.classList.remove('is-open');
      document.body.classList.remove('menu-open');
    }
    if (menuButton && navigation) {
      menuButton.setAttribute('aria-controls', navigation.id);
      closeMenu();
      menuButton.addEventListener('click', function () {
        var opening = menuButton.getAttribute('aria-expanded') !== 'true';
        menuButton.setAttribute('aria-expanded', String(opening));
        navigation.classList.toggle('is-open', opening);
        document.body.classList.toggle('menu-open', opening);
      });
      navigation.addEventListener('click', function (event) {
        if (event.target.closest('a')) closeMenu();
      });
      document.addEventListener('click', function (event) {
        if (!navigation.contains(event.target) && !menuButton.contains(event.target)) closeMenu();
      });
      document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
          closeMenu();
          menuButton.focus();
        }
      });
      window.addEventListener('resize', function () {
        if (window.getComputedStyle(menuButton).display === 'none') closeMenu();
      }, { passive: true });
    }

    // Gallery filters only affect project figures, never the full-image files.
    var filterButtons = all('[data-filter]');
    var galleryFigures = all('figure[data-category]');
    filterButtons.forEach(function (button) {
      button.addEventListener('click', function () {
        var category = button.getAttribute('data-filter');
        filterButtons.forEach(function (item) {
          item.setAttribute('aria-pressed', String(item === button));
          item.classList.toggle('is-active', item === button);
        });
        galleryFigures.forEach(function (figure) {
          figure.hidden = category !== 'all' && figure.getAttribute('data-category') !== category;
        });
      });
    });

    // Native dialog gives modal focus containment and Escape handling.
    var lightbox = one('#lightbox');
    var lightboxImage = one('#lightbox-image');
    var lightboxTitle = one('#lightbox-title');
    var lightboxCaption = one('#lightbox-caption');
    var lightboxCount = one('#lightbox-count');
    var galleryLinks = all('a[data-lightbox]');
    var activeImages = [];
    var activeImageIndex = 0;
    var returnFocus = null;
    if (lightbox && lightboxImage && typeof lightbox.showModal === 'function') {
      var previousButtons = all('[data-lightbox-prev]', lightbox);
      var nextButtons = all('[data-lightbox-next]', lightbox);
      function showImage(index) {
        if (!activeImages.length) return;
        activeImageIndex = (index + activeImages.length) % activeImages.length;
        var link = activeImages[activeImageIndex];
        var thumbnail = one('img', link);
        var title = link.getAttribute('data-title') || (thumbnail && thumbnail.alt) || 'Galerija METALON';
        lightboxImage.src = link.href;
        lightboxImage.alt = (thumbnail && thumbnail.alt) || title;
        announce(lightboxTitle, title);
        announce(lightboxCaption, link.getAttribute('data-caption') || '');
        announce(lightboxCount, (activeImageIndex + 1) + ' / ' + activeImages.length);
        previousButtons.concat(nextButtons).forEach(function (button) {
          button.disabled = activeImages.length < 2;
        });
      }
      galleryLinks.forEach(function (link) {
        link.addEventListener('click', function (event) {
          // Modified clicks retain the browser's normal download/new-tab behavior.
          if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button > 0) return;
          event.preventDefault();
          activeImages = galleryLinks.filter(function (item) { return !item.closest('[hidden]'); });
          var index = activeImages.indexOf(link);
          if (index < 0) return;
          returnFocus = link;
          showImage(index);
          closeMenu();
          if (!lightbox.open) lightbox.showModal();
          document.body.classList.add('lightbox-open');
        });
      });
      all('[data-lightbox-close]', lightbox).forEach(function (button) {
        button.addEventListener('click', function () { lightbox.close(); });
      });
      previousButtons.forEach(function (button) {
        button.addEventListener('click', function () { showImage(activeImageIndex - 1); });
      });
      nextButtons.forEach(function (button) {
        button.addEventListener('click', function () { showImage(activeImageIndex + 1); });
      });
      lightbox.addEventListener('keydown', function (event) {
        if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
          event.preventDefault();
          showImage(activeImageIndex + (event.key === 'ArrowLeft' ? -1 : 1));
        }
      });
      lightbox.addEventListener('click', function (event) {
        if (event.target !== lightbox) return;
        var bounds = lightbox.getBoundingClientRect();
        if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) {
          lightbox.close();
        }
      });
      lightbox.addEventListener('close', function () {
        document.body.classList.remove('lightbox-open');
        if (returnFocus && returnFocus.isConnected && !returnFocus.closest('[hidden]')) returnFocus.focus();
      });
    }

    // WAI-ARIA horizontal tabs, with automatic activation on arrow-key focus.
    var materialTabs = all('[data-material-tab]');
    var materialPanels = all('[data-material-panel]');
    function selectMaterial(tab, moveFocus) {
      if (!tab) return;
      var material = tab.getAttribute('data-material-tab');
      materialTabs.forEach(function (item) {
        var selected = item === tab;
        item.setAttribute('aria-selected', String(selected));
        item.tabIndex = selected ? 0 : -1;
        item.classList.toggle('is-active', selected);
      });
      materialPanels.forEach(function (panel) {
        panel.hidden = panel.getAttribute('data-material-panel') !== material;
      });
      if (moveFocus) tab.focus();
    }
    if (materialTabs.length) {
      selectMaterial(materialTabs.find(function (tab) { return tab.getAttribute('aria-selected') === 'true'; }) || materialTabs[0], false);
      materialTabs.forEach(function (tab, index) {
        tab.addEventListener('click', function () { selectMaterial(tab, false); });
        tab.addEventListener('keydown', function (event) {
          var target;
          if (event.key === 'ArrowRight') target = (index + 1) % materialTabs.length;
          if (event.key === 'ArrowLeft') target = (index - 1 + materialTabs.length) % materialTabs.length;
          if (event.key === 'Home') target = 0;
          if (event.key === 'End') target = materialTabs.length - 1;
          if (target !== undefined) {
            event.preventDefault();
            selectMaterial(materialTabs[target], true);
          }
        });
      });
    }

    async function copyText(text) {
      if (navigator.clipboard && window.isSecureContext) {
        try { await navigator.clipboard.writeText(text); return true; } catch (error) { /* Local fallback below. */ }
      }
      var focused = document.activeElement;
      var temporary = document.createElement('textarea');
      temporary.value = text;
      temporary.setAttribute('readonly', '');
      temporary.style.cssText = 'position:fixed;left:-9999px;top:0;opacity:0;';
      document.body.appendChild(temporary);
      temporary.select();
      temporary.setSelectionRange(0, temporary.value.length);
      var copied = false;
      try { copied = document.execCommand('copy'); } catch (error) { copied = false; }
      temporary.remove();
      if (focused && typeof focused.focus === 'function') focused.focus({ preventScroll: true });
      return copied;
    }
    var copyStatus = one('#copy-status');
    all('[data-copy-email], [data-copy-phone]').forEach(function (button) {
      button.addEventListener('click', async function () {
        var isEmail = button.hasAttribute('data-copy-email');
        var success = await copyText(isEmail ? EMAIL : PHONE);
        announce(copyStatus, success ? (isEmail ? 'E-mail adresa je kopirana.' : 'Broj telefona je kopiran.') : 'Kopiranje nije uspelo. Označite kontakt i kopirajte ga ručno.');
      });
    });

    // The form prepares a message locally. Sending stays in the visitor's mail app.
    var form = one('#inquiry-form');
    var preview = one('#inquiry-preview');
    var inquiryText = one('#inquiry-text');
    var mailtoLink = one('#inquiry-mailto');
    var inquiryStatus = one('#inquiry-status');
    if (form && preview && inquiryText && mailtoLink) {
      function field(name) { return form.elements.namedItem(name); }
      function value(name) {
        var input = field(name);
        return input && typeof input.value === 'string' ? input.value.trim() : '';
      }
      function displayValue(name) {
        var input = field(name);
        if (!input || !value(name)) return '';
        if (input.tagName === 'SELECT') return input.options[input.selectedIndex].text.trim();
        return value(name);
      }
      ['name', 'email', 'message'].forEach(function (name) {
        var input = field(name);
        if (input) input.required = true;
      });
      try {
        var parameters = new URLSearchParams(window.location.search);
        ['service', 'material'].forEach(function (name) {
          var input = field(name);
          var parameter = parameters.get(name);
          if (!input || !parameter) return;
          if (input.tagName === 'SELECT') {
            var option = Array.from(input.options).find(function (item) {
              return item.value === parameter || item.text.trim().toLowerCase() === parameter.trim().toLowerCase();
            });
            if (option) input.value = option.value;
          } else if (typeof input.value === 'string') {
            input.value = parameter.slice(0, 120);
          }
        });
      } catch (error) { /* Query-string enhancement is optional. */ }
      form.addEventListener('submit', function (event) {
        event.preventDefault();
        ['name', 'email', 'message'].forEach(function (name) {
          var input = field(name);
          if (input && typeof input.value === 'string') input.value = input.value.trim();
        });
        if (!form.reportValidity()) return;
        var lines = ['Poštovani,', '', 'Molim vas za procenu izrade i ponudu.', ''];
        var fields = [
          ['name', 'Ime i prezime'], ['company', 'Firma'], ['email', 'E-mail'],
          ['phone', 'Telefon'], ['service', 'Usluga'], ['material', 'Materijal'],
          ['thickness', 'Debljina lima (mm)'], ['quantity', 'Količina']
        ];
        fields.forEach(function (item) {
          var content = displayValue(item[0]);
          if (content) lines.push(item[1] + ': ' + content);
        });
        lines.push('', 'Opis projekta:', value('message'), '', 'Srdačan pozdrav,', value('name'));
        var body = lines.join('\n');
        var subject = 'Upit za ponudu — METALON' + (displayValue('service') ? ' — ' + displayValue('service') : '');
        inquiryText.textContent = body;
        mailtoLink.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
        preview.hidden = false;
        announce(inquiryStatus, 'Upit je spreman za slanje.');
        preview.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth', block: 'nearest' });
        mailtoLink.focus({ preventScroll: true });
      });
      mailtoLink.addEventListener('click', function () {
        announce(inquiryStatus, 'Dodajte crtež u poruku i pošaljite upit.');
      });
      all('[data-copy-inquiry]').forEach(function (button) {
        button.addEventListener('click', async function () {
          if (!inquiryText.textContent.trim()) return;
          var success = await copyText(inquiryText.textContent);
          announce(inquiryStatus, success ? 'Tekst upita je kopiran. Nalepite ga u poruku za ' + EMAIL + '.' : 'Kopiranje nije uspelo. Označite pripremljeni tekst i kopirajte ga ručno.');
        });
      });
    }

    var header = one('.site-header');
    if (header) {
      var updateHeader = function () { header.classList.toggle('scrolled', window.scrollY > 16); };
      updateHeader();
      window.addEventListener('scroll', updateHeader, { passive: true });
    }

    // Content is visible unless the browser supports the optional reveal effect.
    if (!reducedMotion && 'IntersectionObserver' in window) {
      var observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.remove('reveal-ready');
            entry.target.classList.add('is-revealed');
            observer.unobserve(entry.target);
          }
        });
      }, { threshold: 0.08 });
      all('[data-reveal]').forEach(function (element) {
        element.classList.add('reveal-ready');
        observer.observe(element);
      });
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready, { once: true });
  else ready();
})();
