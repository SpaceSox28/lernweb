/* Block-Registry: neue Anzeige-Bausteine hier registrieren. */

import text from "./text.js";
import liste from "./liste.js";
import tabelle from "./tabelle.js";
import code from "./code.js";
import hinweis from "./hinweis.js";
import schritte from "./schritte.js";
import formel from "./formel.js";
import ueberschrift from "./ueberschrift.js";
import svg from "./svg.js";
import checkliste from "./checkliste.js";
import bild from "./bild.js";

const registry = {
  text,
  liste,
  tabelle,
  code,
  hinweis,
  schritte,
  formel,
  ueberschrift,
  svg,
  checkliste,
  bild,
};

const aliases = {
  paragraph: "text",
  absatz: "text",
  ul: "liste",
  table: "tabelle",
  callout: "hinweis",
  merke: "hinweis",
  steps: "schritte",
  formula: "formel",
  heading: "ueberschrift",
  check: "checkliste",
  image: "bild",
};

export function renderBlock(block, context = {}) {
  if (!block || typeof block !== "object") return document.createComment("leerer Block");
  const renderer = registry[block.typ] || registry[aliases[block.typ]];
  if (!renderer) {
    const notice = document.createElement("div");
    notice.className = "blk blk-unknown";
    notice.textContent = `Unbekannter Block-Typ: ${block.typ || "ohne typ"}`;
    return notice;
  }
  return renderer(block, context);
}

export function registerBlock(name, renderer) {
  registry[name] = renderer;
}

export const blockNames = Object.keys(registry);
