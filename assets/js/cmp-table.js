/* Maximize, Full screen and note tooltips for every internal table
   (layouts/_partials/cmp-tools.html, on every internal page; the public docs
   load this bundle without the dialog, so nothing runs there). Behaviors:
   - Note tooltips: status cells keep only their symbol; the note that the
     CSV keeps in a "<provider> notes" column (or the caveat after an em
     dash in the cell) rides on the symbol in data-note and shows here on
     hover or keyboard focus, positioned clear of the table's scroll
     regions. Inside the expanded dialog the tooltip moves into the
     dialog so it paints in the dialog's top layer.
   - Raw HTML tables: the templates put a Maximize button (cmp-bar.html)
     above the tables they render. A table written as HTML, in a page's
     Markdown or in a standalone report, gets the same block here.
   - Maximize: a block's Maximize button clones its table region into the
     dialog; the dialog's own button toggles full screen. */
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState !== 'loading') {
      fn();
    } else {
      document.addEventListener('DOMContentLoaded', fn);
    }
  }

  ready(function () {
    var tip = document.getElementById('cmp-tip');
    var dialog = document.getElementById('cmp-dialog');
    if (!tip || !dialog) {
      return;
    }
    var body = dialog.querySelector('.cmp-dialog-body');
    var current = null;

    function show(el) {
      var note = el.getAttribute('data-note');
      if (!note) {
        return;
      }
      current = el;
      var host = document.body;
      if (document.fullscreenElement && document.fullscreenElement.contains(el)) {
        host = document.fullscreenElement;
      } else if (dialog.open && dialog.contains(el)) {
        host = dialog;
      }
      if (tip.parentNode !== host) {
        host.appendChild(tip);
      }
      tip.textContent = note;
      tip.hidden = false;
      var r = el.getBoundingClientRect();
      var x = r.left + r.width / 2 - tip.offsetWidth / 2;
      x = Math.min(Math.max(8, x), window.innerWidth - tip.offsetWidth - 8);
      var y = r.top - tip.offsetHeight - 10;
      if (y < 8) {
        y = r.bottom + 10;
      }
      tip.style.left = x + 'px';
      tip.style.top = y + 'px';
    }

    function hide() {
      tip.hidden = true;
      current = null;
    }

    function notedTarget(node) {
      return node && node.closest ? node.closest('[data-note]') : null;
    }

    document.addEventListener('mouseover', function (e) {
      var el = notedTarget(e.target);
      if (el) {
        if (el !== current) {
          show(el);
        }
      } else if (current) {
        hide();
      }
    });
    document.addEventListener('mouseout', function (e) {
      if (current && !current.contains(e.relatedTarget) && notedTarget(e.relatedTarget) !== current) {
        hide();
      }
    });
    document.addEventListener('focusin', function (e) {
      var el = notedTarget(e.target);
      if (el) {
        show(el);
      }
    });
    document.addEventListener('focusout', function () {
      hide();
    });
    document.addEventListener('scroll', hide, true);
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        hide();
      }
    });

    // The scroll box a raw table already sits in (a <div> holding nothing
    // else), or a new one around the table.
    function regionFor(table) {
      var parent = table.parentElement;
      if (parent.tagName === 'DIV' && parent.children.length === 1) {
        return parent;
      }
      var region = document.createElement('div');
      region.className = 'table-scroll';
      region.tabIndex = 0;
      region.setAttribute('role', 'group');
      region.setAttribute('aria-label', 'Table');
      parent.insertBefore(region, table);
      region.appendChild(table);
      return region;
    }

    // The same bar as layouts/_partials/cmp-bar.html.
    function addMaximize(table) {
      var region = regionFor(table);
      var block = document.createElement('div');
      block.setAttribute('data-cmp-block', '');
      region.parentNode.insertBefore(block, region);
      region.setAttribute('data-cmp-region', '');
      var bar = document.createElement('div');
      bar.className = 'cmp-bar';
      var button = document.createElement('button');
      button.type = 'button';
      button.className = 'cmp-btn';
      button.setAttribute('data-cmp-maximize', '');
      button.setAttribute('aria-label', 'Maximize the table');
      button.textContent = 'Maximize';
      bar.appendChild(button);
      block.appendChild(bar);
      block.appendChild(region);
      // A page's own CSS may hide the region (the asset catalog's grid
      // view does); the button goes and comes back with it.
      new ResizeObserver(function () {
        bar.style.display = region.getClientRects().length ? '' : 'none';
      }).observe(region);
    }

    document.querySelectorAll('table').forEach(function (table) {
      if (!table.closest('[data-cmp-region]') && !table.parentElement.closest('table')) {
        addMaximize(table);
      }
    });

    // A copy of the region for the dialog: without the rows the page's
    // filters hide, without ids (they would repeat the page's), and inside
    // empty copies of the classed boxes around it, so CSS scoped to them
    // still applies.
    function copyOf(region) {
      var copy = region.cloneNode(true);
      var rows = region.querySelectorAll('tr');
      copy.querySelectorAll('tr').forEach(function (row, i) {
        if (!rows[i].getClientRects().length) {
          row.remove();
        }
      });
      copy.removeAttribute('id');
      copy.querySelectorAll('[id]').forEach(function (el) {
        el.removeAttribute('id');
      });
      // The image lightbox opens under the dialog, so it stays off here.
      copy.querySelectorAll('img').forEach(function (img) {
        img.setAttribute('data-modal', 'false');
      });
      if (region.closest('.docs-page')) {
        for (var box = region.parentElement; !box.matches('.docs-page'); box = box.parentElement) {
          if (box.matches('div[class], section[class]')) {
            var scope = box.cloneNode(false);
            scope.removeAttribute('id');
            scope.setAttribute('data-cmp-scope', '');
            scope.appendChild(copy);
            copy = scope;
          }
        }
      }
      return copy;
    }

    document.addEventListener('click', function (e) {
      var maxBtn = e.target.closest ? e.target.closest('[data-cmp-maximize]') : null;
      if (maxBtn) {
        var block = maxBtn.closest('[data-cmp-block]');
        var region = block ? block.querySelector('[data-cmp-region]') : null;
        if (region && dialog.showModal) {
          body.innerHTML = '';
          body.appendChild(copyOf(region));
          hide();
          dialog.showModal();
        }
        return;
      }
      if (e.target.closest && e.target.closest('[data-cmp-close]')) {
        dialog.close();
        return;
      }
      // A link to a place on this page (a feature's own anchor, a report's
      // assumption) leaves the dialog, so the reader sees where it lands.
      if (dialog.open && e.target.closest && e.target.closest('.cmp-dialog-body a[href^="#"]')) {
        dialog.close();
        return;
      }
      if (e.target.closest && e.target.closest('[data-cmp-fs]')) {
        // Full screen targets the dialog's inner wrapper: a <dialog>
        // itself is not a valid full-screen element in Chrome.
        var inner = document.getElementById('cmp-dialog-inner');
        if (document.fullscreenElement) {
          document.exitFullscreen();
        } else if (inner && inner.requestFullscreen) {
          inner.requestFullscreen();
        }
      }
    });
    dialog.addEventListener('click', function (e) {
      if (e.target === dialog) {
        dialog.close();
      }
    });
    dialog.addEventListener('close', function () {
      body.innerHTML = '';
      hide();
      if (document.fullscreenElement) {
        document.exitFullscreen();
      }
    });
  });
})();
