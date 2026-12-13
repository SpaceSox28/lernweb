import { h, rich } from "../util.js";

export default function tabelle(block) {
  const monoColumns = Array.isArray(block.mono) ? block.mono : block.mono ? [0] : [];
  const head = (block.kopf || []).map((cell) =>
    h("th", { scope: "col" }, cell)
  );
  const rows = (block.zeilen || []).map((row) => {
    const cells = (row || []).map((cell, index) => {
      if (monoColumns.includes(index)) return h("td", { class: "mono-cell" }, h("code", {}, String(cell)));
      return h("td", { html: rich(cell) });
    });
    return h("tr", {}, cells);
  });

  return h(
    "div",
    { class: "blk blk-tabelle" },
    block.titel ? h("div", { class: "blk-label" }, block.titel) : null,
    h("div", { class: "table-wrap" }, h("table", {}, h("thead", {}, h("tr", {}, head)), h("tbody", {}, rows)))
  );
}
