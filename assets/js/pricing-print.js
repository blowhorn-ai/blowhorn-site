// Printing /pricing/ includes every FAQ answer (issue #1587): closed
// <details> content does not render in print, and print CSS cannot reveal
// it, so open the items for the print pass and close again afterwards the
// ones that were closed. The screen view is untouched outside printing.
(function () {
  var details = Array.prototype.slice.call(
    document.querySelectorAll('.pricing-page .agent-faq details')
  );
  if (!details.length) return;

  var closed = [];
  window.addEventListener('beforeprint', function () {
    if (closed.length) return;
    closed = details.filter(function (item) { return !item.open; });
    closed.forEach(function (item) { item.open = true; });
  });
  window.addEventListener('afterprint', function () {
    closed.forEach(function (item) { item.open = false; });
    closed = [];
  });
})();
