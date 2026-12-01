// Lot tree card (roastery/lot_page.html): the tree stacks above the page below Bootstrap's lg breakpoint, so on a
// narrow screen it starts collapsed behind its "This lot" toggle. Without JavaScript it stays expanded; from lg up
// d-lg-block keeps it visible whatever the collapse state.
(() => {
  const tree = document.getElementById("lot-tree");
  if (!tree || !window.tabler?.Collapse || !window.matchMedia("(max-width: 991.98px)").matches) return;
  window.tabler.Collapse.getOrCreateInstance(tree, { toggle: false }).hide();
})();
