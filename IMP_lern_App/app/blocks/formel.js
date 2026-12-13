import { h, rich } from "../util.js";

export default function formel(block) {
  return h(
    "div",
    { class: "blk blk-formel" },
    h("div", { class: "formel-main", html: rich(block.formel || block.inhalt || "") }),
    block.hinweis ? h("div", { class: "formel-hint", html: rich(block.hinweis) }) : null
  );
}
