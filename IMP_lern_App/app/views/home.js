import { h, formatCount, pct } from "../util.js";
import { store, getStatus } from "../store.js";
import { contentPath } from "../router.js";

export function homeView(daten) {
  const el = h("div", { class: "view home" });
  const inhalte = daten.inhalte;
  const last = store().zuletzt;

  const totals = inhalte.reduce(
    (sum, content) => {
      sum.aufgaben += content.fragen.length;
      sum.karten += content.kartenGesamt;
      return sum;
    },
    { aufgaben: 0, karten: 0 }
  );

  const hero = h(
    "section",
    { class: "hero" },
    h(
      "div",
      { class: "hero-copy" },
      h("p", { class: "eyebrow" }, "Informatik · Mathematik · IMP"),
      h("h1", {}, "Verstehen. ", h("span", { class: "grad" }, "Üben."), " Sicher werden."),
      h(
        "p",
        { class: "lede" },
        "Erklärung lesen, direkt prüfen, Vokabeln abfragen – alles an einem Ort, ohne Anmeldung und ohne Wartezeit."
      ),
      h(
        "div",
        { class: "hero-actions" },
        last
          ? h(
              "a",
              { class: "btn primary", href: last.path },
              h("span", {}, "Weiterlernen"),
              h("small", {}, last.label)
            )
          : h("a", { class: "btn primary", href: contentPath(inhalte[0].id, "lesen") }, "Jetzt loslegen"),
        h(
          "button",
          {
            type: "button",
            class: "btn ghost",
            onClick: () => document.getElementById("inhalte")?.scrollIntoView({ behavior: "smooth", block: "start" }),
          },
          "Lernbereiche ansehen"
        )
      )
    ),
    h(
      "div",
      { class: "hero-stats" },
      statCard(String(inhalte.length), "Lernbereiche"),
      statCard(String(totals.aufgaben), "Aufgaben"),
      statCard(String(totals.karten), "Vokabelkarten")
    )
  );

  const warning = daten.fehler.length
    ? h(
        "div",
        { class: "notice warn" },
        h("strong", {}, "Eine Inhaltsdatei konnte nicht gelesen werden: "),
        daten.fehler.join(", "),
        " – bitte die JSON-Datei prüfen."
      )
    : null;

  const cards = h("div", { class: "content-grid", id: "inhalte" }, inhalte.map(contentCard));
  const addHint = h(
    "section",
    { class: "add-hint" },
    h("div", { class: "add-hint-icon", "aria-hidden": "true" }, "＋"),
    h(
      "div",
      {},
      h("strong", {}, "Neue Lernsache hinzufügen"),
      h(
        "p",
        {},
        "Eine JSON-Datei nach dem Muster der vorhandenen Dateien in den Ordner ",
        h("code", {}, "content/"),
        " legen. Lokal neu laden – auf GitHub Pages übernimmt das die Action beim Push."
      )
    )
  );

  el.append(hero, warning, h("div", { class: "section-head" }, h("h2", {}, "Deine Lernbereiche")), cards, addHint);
  return { el, title: "Lernwerk – Lernen, üben, abfragen" };
}

function statCard(value, label) {
  return h("div", { class: "stat-card" }, h("strong", {}, value), h("span", {}, label));
}

function contentCard(content) {
  const status = getStatus(content.id, content);
  const card = h("article", { class: "content-card", style: { "--card": content.farbe } });

  card.append(
    h(
      "div",
      { class: "content-card-top" },
      h("span", { class: "content-icon", "aria-hidden": "true" }, content.icon),
      h(
        "div",
        { class: "content-meta" },
        h("span", { class: "fach" }, content.fach || "Lernbereich"),
        h("span", { class: "progress-label" }, status.prozent + "% gesamt")
      )
    ),
    h("h3", {}, h("a", { href: contentPath(content.id, "lesen") }, content.titel)),
    h("p", { class: "content-sub" }, content.untertitel || "Erklärung, Aufgaben und Vokabelkarten."),
    h(
      "div",
      { class: "mini-stats" },
      miniStat("📖", `${status.gelesen}/${status.abschnitte}`, "gelesen"),
      miniStat("✏️", `${status.richtig}/${status.fragen}`, "gelöst"),
      status.karten ? miniStat("🃏", `${status.sitzen}/${status.karten}`, "sitzen") : null
    ),
    h(
      "div",
      {
        class: "bar small",
        role: "progressbar",
        "aria-valuenow": String(status.prozent),
        "aria-valuemin": "0",
        "aria-valuemax": "100",
        "aria-label": `Fortschritt ${content.titel}`,
      },
      h("span", { style: { width: pct(status.prozent, 100) + "%" } })
    )
  );

  const actions = h(
    "div",
    { class: "content-actions" },
    h("a", { class: "btn primary", href: contentPath(content.id, "lesen") }, "📖 Erklärung & Aufgaben"),
    content.fragen.length
      ? h("a", { class: "btn ghost", href: contentPath(content.id, "ueben") }, "✏️ Nur Aufgaben")
      : null,
    content.kartenGesamt
      ? h("a", { class: "btn ghost", href: contentPath(content.id, "vokabeln") }, "🃏 Vokabeln")
      : null
  );
  if (content.vokabeln.length || content.formeln.length) {
    actions.append(h("a", { class: "text-link", href: contentPath(content.id, "nachschlagen") }, "Nachschlagen →"));
  }
  card.append(actions);
  return card;
}

function miniStat(icon, value, label) {
  return h(
    "span",
    { class: "mini-stat", title: label },
    h("span", { "aria-hidden": "true" }, icon),
    h("strong", {}, value),
    h("span", { class: "mini-stat-label" }, label)
  );
}
