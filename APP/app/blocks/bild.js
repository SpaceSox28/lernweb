import { h, rich } from "../util.js";

export default function bild(block) {
  const img = h("img", {
    src: block.src || "",
    alt: block.alt || "",
    loading: "lazy",
  });
  const figure = h("figure", { class: "blk blk-bild" }, img);
  if (block.text) figure.append(h("figcaption", { html: rich(block.text) }));
  return figure;
}
