import { h, rich } from "../util.js";

export default function schritte(block) {
  const items = (block.schritte || []).map((schritt, i) => {
    const title = typeof schritt === "string" ? "" : schritt.t || schritt.titel || "";
    const detail = typeof schritt === "string" ? schritt : schritt.d || schritt.detail || "";
    return h(
      "li",
      {},
      h("span", { class: "step-nr", "aria-hidden": "true" }, String(i + 1)),
      h(
        "div",
        { class: "step-body" },
        title ? h("div", { class: "step-title", html: rich(title) }) : null,
        detail ? h("div", { class: "step-text", html: rich(detail) }) : null
      )
    );
  });

  return h(
    "div",
    { class: "blk blk-schritte" },
    block.titel ? h("div", { class: "blk-label" }, block.titel) : null,
    h("ol", { class: "steps" }, items)
  );
}
