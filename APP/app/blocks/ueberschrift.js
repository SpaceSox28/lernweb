import { h, rich } from "../util.js";

export default function ueberschrift(block) {
  return h("h3", { class: "blk blk-ueberschrift", html: rich(block.text || block.inhalt || "") });
}
