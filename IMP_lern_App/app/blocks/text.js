import { h, rich } from "../util.js";

export default function text(block) {
  return h("div", { class: "blk blk-text", html: rich(block.inhalt || "") });
}
