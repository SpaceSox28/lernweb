import { h, rich } from "../util.js";

export default function liste(block) {
  const items = (block.punkte || []).map((punkt) =>
    h("li", { html: rich(typeof punkt === "string" ? punkt : punkt.text || "") })
  );
  return h("div", { class: "blk blk-liste" }, h(block.geordnet ? "ol" : "ul", {}, items));
}
