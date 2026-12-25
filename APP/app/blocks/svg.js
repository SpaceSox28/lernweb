import { h, rich } from "../util.js";

export default function svg(block) {
  const figure = h(
    "figure",
    { class: "blk blk-svg" },
    h("div", { class: "svg-canvas", html: block.svg || "" })
  );
  if (block.titel || block.text) {
    figure.append(
      h(
        "figcaption",
        {},
        block.titel ? h("strong", {}, block.titel) : null,
        block.text ? h("span", { html: rich(block.text) }) : null
      )
    );
  }
  return figure;
}
