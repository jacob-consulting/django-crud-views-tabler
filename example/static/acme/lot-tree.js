// Lot tree card (roastery/lot_page.html): the tree stacks above the page below Bootstrap's lg breakpoint, so on a
// narrow screen it starts collapsed behind its "This lot" toggle. Loaded without `defer` right after the card, so it
// runs before the first paint and before Bootstrap's collapse sees the element: removing `show` here closes the card
// without the collapse animation a `Collapse.hide()` would play on every page load. Bootstrap's data API opens it on
// the first click. Without JavaScript it stays expanded; from lg up d-lg-block keeps it visible whatever the state.
(() => {
  const tree = document.getElementById("lot-tree");
  if (!tree || !window.matchMedia("(max-width: 991.98px)").matches) return;
  tree.classList.remove("show");
  for (const toggle of document.querySelectorAll('[data-bs-target="#lot-tree"]')) {
    toggle.classList.add("collapsed");
    toggle.setAttribute("aria-expanded", "false");
  }
})();
