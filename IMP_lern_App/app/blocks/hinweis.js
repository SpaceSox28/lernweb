import { h, rich } from "../util.js";

const ARTEN = {
  merke: { icon: "🧠", titel: "Merke" },
  achtung: { icon: "⚠️", titel: "Achtung" },
  tipp: { icon: "💡", titel: "Tipp" },
  info: { icon: "ℹ️", titel: "Info" },
  fehler: { icon: "🛑", titel: "Typischer Fehler" },
};

export default function hinweis(block) {
  const art = ARTEN[block.art] ? block.art : "merke";
  const meta = ARTEN[art];
  const body = block.punkte?.length
    ? h("ul", { class: "callout-list" }, block.punkte.map((punkt) => h("li", { html: rich(punkt) })))
    : h("div", { class: "callout-text", html: rich(block.inhalt || "") });

  return h(
    "aside",
    { class: `blk callout art-${art}` },
    h(
      "div",
      { class: "callout-head" },
      h("span", { class: "callout-icon", "aria-hidden": "true" }, meta.icon),
      h("strong", {}, block.titel || meta.titel)
    ),
    body
  );
}
