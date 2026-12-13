import { h } from "./util.js";
import { loadInhalte } from "./data.js";
import { parseRoute } from "./router.js";
import { renderTopbar } from "./ui/topbar.js";
import { homeView } from "./views/home.js";
import { learnView } from "./views/learn.js";
import { practiceView } from "./views/practice.js";
import { vocabView } from "./views/vocab.js";
import { referenceView } from "./views/reference.js";
import { setLast } from "./store.js";

const app = document.getElementById("app");
const DEFAULT_ACCENT = "#2563eb";
const MODE_LABEL = { lesen: "Lesen", ueben: "Üben", vokabeln: "Vokabeln", nachschlagen: "Nachschlagen" };

let daten = null;
let ladefehler = null;
let dispose = null;

boot();

async function boot() {
  try {
    daten = await loadInhalte();
  } catch (error) {
    ladefehler = error;
  }
  window.addEventListener("hashchange", route);
  route();
}

function route() {
  if (dispose) {
    try {
      dispose();
    } catch (error) {
      /* Aufräumen darf nicht blockieren */
    }
    dispose = null;
  }

  const routeInfo = parseRoute();
  document.documentElement.style.setProperty("--accent", DEFAULT_ACCENT);
  let result;

  if (!daten) {
    renderTopbar(null, "");
    result = errorView(ladefehler);
  } else if (routeInfo.name === "home") {
    renderTopbar(null, "");
    result = homeView(daten);
  } else {
    const content = daten.inhalte.find((entry) => entry.id === routeInfo.id);
    if (!content) {
      renderTopbar(null, "");
      result = notFoundView();
    } else {
      document.documentElement.style.setProperty("--accent", content.farbe);
      renderTopbar(content, routeInfo.name);

      if (routeInfo.name === "lesen") result = learnView(content, routeInfo);
      else if (routeInfo.name === "ueben") result = practiceView(content);
      else if (routeInfo.name === "vokabeln") result = vocabView(content);
      else result = referenceView(content);

      setLast(
        location.hash || `#/i/${content.id}/lesen`,
        `${content.titel} · ${MODE_LABEL[routeInfo.name] || "Lernen"}`
      );
    }
  }

  app.replaceChildren(result.el);
  dispose = result.dispose || null;
  document.title = result.title || "Lernwerk";
  window.scrollTo(0, 0);
}

function errorView(error) {
  return {
    el: h(
      "div",
      { class: "view error-view" },
      h("p", { class: "eyebrow" }, "Ladefehler"),
      h("h1", {}, "Die Inhalte sind noch nicht da."),
      h("p", { class: "lede" }, error?.message || "Unbekannter Fehler beim Laden."),
      h(
        "div",
        { class: "panel steps-panel" },
        h("h2", {}, "So startest du die Website"),
        h(
          "ol",
          { class: "steps" },
          h("li", {}, h("div", { class: "step-title" }, "Lokal am Mac"), h("div", { class: "step-text" }, "Im Ordner die Datei ", h("code", {}, "Start.command"), " doppelklicken.")),
          h("li", {}, h("div", { class: "step-title" }, "Oder im Terminal"), h("div", { class: "step-text" }, h("code", {}, "python3 serve.py"), " im Projektordner ausführen.")),
          h("li", {}, h("div", { class: "step-title" }, "Online"), h("div", { class: "step-text" }, "Die Website über GitHub Pages aufrufen."))
        )
      ),
      h(
        "p",
        { class: "muted" },
        "Wichtig: Ein Doppelklick direkt auf index.html funktioniert in den meisten Browsern nicht, weil sie das Laden lokaler JSON-Dateien blockieren."
      )
    ),
    title: "Lernwerk – Ladefehler",
  };
}

function notFoundView() {
  return {
    el: h(
      "div",
      { class: "view error-view" },
      h("p", { class: "eyebrow" }, "Nicht gefunden"),
      h("h1", {}, "Diesen Lernbereich gibt es nicht."),
      h("p", { class: "lede" }, "Vielleicht wurde die Inhaltsdatei umbenannt oder entfernt."),
      h("a", { class: "btn primary", href: "#/" }, "Zur Startseite")
    ),
    title: "Lernwerk – Nicht gefunden",
  };
}
