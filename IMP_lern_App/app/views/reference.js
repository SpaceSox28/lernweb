import { h, rich, clearNode } from "../util.js";
import { contentPath } from "../router.js";

export function referenceView(content) {
  const el = h("div", { class: "view reference" });
  const search = h("input", {
    type: "search",
    class: "search-input",
    placeholder: "Begriff, Befehl oder Formel suchen …",
    "aria-label": "Nachschlagen durchsuchen",
    autocomplete: "off",
  });
  const countEl = h("span", { class: "search-count" });
  const glossary = h("div", { class: "ref-chapters" });
  const formulas = h("div", { class: "formula-grid" });
  const formulasSection = h("section", { class: "ref-section" });

  if (content.formeln.length) {
    formulas.append(
      ...content.formeln.map((formula) =>
        h(
          "article",
          { class: "formula-card" },
          h("span", { class: "formula-title" }, formula.titel || "Formel"),
          h("div", { class: "formula-body", html: rich(formula.formel || "") }),
          formula.erklaerung ? h("p", { class: "formula-note", html: rich(formula.erklaerung) }) : null
        )
      )
    );
    formulasSection.append(h("h2", {}, "Formeln auf einen Blick"), formulas);
  }

  function draw(filter) {
    const needle = String(filter || "").trim().toLowerCase();
    clearNode(glossary);
    let found = 0;

    content.vokabeln.forEach((chapter) => {
      const group = h("section", { class: "ref-group" });
      const list = h("div", { class: "ref-list" });
      chapter.karten.forEach((card) => {
        const haystack = [card.vorne, card.hinten, card.beispiel, card.hinweis, chapter.kapitel]
          .join(" ")
          .toLowerCase();
        if (needle && !haystack.includes(needle)) return;
        found += 1;
        list.append(
          h(
            "div",
            { class: "ref-row" },
            h("div", { class: "ref-term", html: rich(card.vorne) }),
            h(
              "div",
              { class: "ref-def" },
              h("div", { html: rich(card.hinten) }),
              card.beispiel ? h("div", { class: "ref-example" }, h("code", {}, card.beispiel)) : null
            )
          )
        );
      });
      if (list.children.length) {
        group.append(h("h3", {}, chapter.kapitel), list);
        glossary.append(group);
      }
    });

    if (!found) {
      glossary.append(
        h(
          "div",
          { class: "empty-inline" },
          h("span", { "aria-hidden": "true" }, "🔎"),
          h("p", {}, `Kein Treffer für „${filter}“.`)
        )
      );
    }
    countEl.textContent = needle
      ? `${found} Treffer`
      : `${content.kartenGesamt} Begriffe in ${content.vokabeln.length} Kapiteln`;
  }

  search.addEventListener("input", () => draw(search.value));
  draw("");

  const header = h(
    "header",
    { class: "view-head" },
    h(
      "div",
      { class: "view-head-copy" },
      h("p", { class: "eyebrow" }, "Nachschlagen"),
      h("h1", {}, "Begriffe & Formeln"),
      h("p", { class: "lede" }, "Jederzeit nachlesen: Suche nach einem Befehl, Begriff oder einer Formel.")
    ),
    h(
      "div",
      { class: "search-wrap" },
      h("span", { class: "search-icon", "aria-hidden": "true" }, "🔎"),
      search,
      countEl
    )
  );

  el.append(header);
  if (content.formeln.length) el.append(formulasSection);
  el.append(h("section", { class: "ref-section" }, h("h2", {}, "Begriffe & Befehle"), glossary));

  if (content.quellen.length) {
    el.append(
      h(
        "section",
        { class: "ref-section" },
        h("h2", {}, "Quellen"),
        h(
          "ul",
          { class: "source-list" },
          content.quellen.map((quelle) =>
            h("li", {}, quelle.url ? h("a", { href: quelle.url, target: "_blank", rel: "noreferrer" }, quelle.titel || quelle.url) : quelle.titel)
          )
        )
      )
    );
  }

  return { el, title: `Nachschlagen – ${content.titel}` };
}
