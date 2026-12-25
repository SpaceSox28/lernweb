/* Aufgabentypen registrieren – neuer Typ = Datei + eine Zeile hier. */

import single from "./single.js";
import multi from "./multi.js";
import kurz from "./kurz.js";
import luecke from "./luecke.js";
import reihenfolge from "./reihenfolge.js";

const registry = { single, multi, kurz, luecke, reihenfolge };

const aliases = {
  choice: "single",
  auswahl: "single",
  multiple: "multi",
  mehrfach: "multi",
  text: "kurz",
  antwort: "kurz",
  cloze: "luecke",
  lueckentext: "luecke",
  order: "reihenfolge",
  sortieren: "reihenfolge",
};

export function typeFor(name) {
  return registry[name] || registry[aliases[name]] || null;
}

export function registerQuestionType(name, type) {
  registry[name] = type;
}

export const questionTypeNames = Object.keys(registry);
