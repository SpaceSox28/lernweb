import { h, formatCount, pct } from "../util.js";
import { contentState, markRead } from "../store.js";
import { contentPath } from "../router.js";
import { renderBlock } from "../blocks/index.js";
import { renderQuestion } from "../questions/card.js";
import { questionsForSection } from "../data.js";

export function learnView(content, route) {
  const state = contentState(content.id);
  const sections = content.abschnitte;

  if (!sections.length) {
    return {
      el: h(
        "div",
        { class: "view empty-state" },
        h("h1", {}, "Noch kein Aufschrieb"),
        h("p", {}, "Für diesen Lernbereich sind noch keine Abschnitte hinterlegt."),
        h("a", { class: "btn primary", href: contentPath(content.id, "ueben") }, "Zu den Aufgaben")
      ),
      title: `${content.titel} – Lesen`,
    };
  }

  const current =
    sections.find((section) => section.id === route.section) ||
    sections.find((section) => section.id === state.letzterAbschnitt) ||
    sections[0];
  const index = sections.indexOf(current);
  markRead(content.id, current.id);

  const gelesen = sections.filter((section) => contentState(content.id).gelesen[section.id]).length;

  const side = h(
    "aside",
    { class: "learn-side", "aria-label": "Abschnitte" },
    h(
      "div",
      { class: "side-card" },
      h(
        "div",
        { class: "side-head" },
        h("span", {}, "Aufschrieb"),
        h("strong", {}, `${gelesen}/${sections.length}`)
      ),
      h(
        "div",
        { class: "bar small", role: "progressbar", "aria-valuenow": String(gelesen), "aria-valuemin": "0", "aria-valuemax": String(sections.length) },
        h("span", { style: { width: pct(gelesen, sections.length) + "%" } })
      ),
      h(
        "nav",
        { class: "toc" },
        sections.map((section) =>
          h(
            "a",
            {
              class:
                "toc-item" +
                (section.id === current.id ? " active" : "") +
                (state.gelesen[section.id] ? " read" : ""),
              href: contentPath(content.id, "lesen", section.id),
              "aria-current": section.id === current.id ? "page" : null,
            },
            h("span", { class: "toc-nr" }, section.nr || "•"),
            h("span", { class: "toc-title" }, section.titel),
            h("span", { class: "toc-check", "aria-hidden": "true" }, state.gelesen[section.id] ? "✓" : "")
          )
        )
      )
    )
  );

  const article = h("article", { class: "article" });
  article.append(
    h(
      "header",
      { class: "article-head" },
      h("p", { class: "article-meta" }, `${content.fach || "Lernbereich"} · Abschnitt ${current.nr || index + 1} von ${sections.length}`),
      h("h1", {}, current.titel)
    )
  );

  const body = h("div", { class: "article-body" });
  current.bloecke.forEach((block) => {
    body.append(renderBlock(block, { contentId: content.id, section: current }));
  });
  article.append(body);

  const sectionQuestions = questionsForSection(content, current.id);
  if (sectionQuestions.length) {
    article.append(
      h(
        "section",
        { class: "section-quiz", "aria-label": "Aufgaben zu diesem Abschnitt" },
        h(
          "div",
          { class: "section-quiz-head" },
          h("h2", {}, "Aufgaben zu diesem Abschnitt"),
          h("span", { class: "badge" }, formatCount(sectionQuestions.length, "Aufgabe", "Aufgaben"))
        ),
        h("p", { class: "muted" }, " Erst überlegen, dann Tipp oder Lösungsweg nutzen."),
        h(
          "div",
          { class: "qlist" },
          sectionQuestions.map((question) =>
            renderQuestion(question, {
              contentId: content.id,
              number: content.fragen.indexOf(question) + 1,
            })
          )
        )
      )
    );
  }

  const prev = index > 0 ? sections[index - 1] : null;
  const next = index < sections.length - 1 ? sections[index + 1] : null;

  article.append(
    h(
      "nav",
      { class: "pager", "aria-label": "Abschnitt wechseln" },
      prev
        ? h(
            "a",
            { class: "pager-btn", href: contentPath(content.id, "lesen", prev.id) },
            h("span", { class: "pager-arrow", "aria-hidden": "true" }, "←"),
            h("span", { class: "pager-text" }, h("small", {}, "Zurück"), h("strong", {}, prev.titel))
          )
        : h("span"),
      next
        ? h(
            "a",
            { class: "pager-btn next", href: contentPath(content.id, "lesen", next.id) },
            h("span", { class: "pager-text" }, h("small", {}, "Weiter"), h("strong", {}, next.titel)),
            h("span", { class: "pager-arrow", "aria-hidden": "true" }, "→")
          )
        : null
    )
  );

  if (!next) {
    article.append(
      h(
        "section",
        { class: "done-panel" },
        h("span", { class: "done-icon", "aria-hidden": "true" }, "✓"),
        h("h2", {}, "Alle Abschnitte gelesen"),
        h("p", {}, "Jetzt ohne Erklärung üben oder die Vokabeln abfragen."),
        h(
          "div",
          { class: "done-actions" },
          content.fragen.length
            ? h("a", { class: "btn primary", href: contentPath(content.id, "ueben") }, "Alle Aufgaben üben")
            : null,
          content.kartenGesamt
            ? h("a", { class: "btn ghost", href: contentPath(content.id, "vokabeln") }, "Vokabeln abfragen")
            : null,
          h("a", { class: "btn ghost", href: contentPath(content.id, "nachschlagen") }, "Nachschlagen")
        )
      )
    );
  }

  const el = h("div", { class: "view learn view-accent" }, side, article);
  return { el, title: `${current.titel} – ${content.titel}` };
}
