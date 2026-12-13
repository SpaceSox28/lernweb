import { h, formatCount, pct } from "../util.js";
import { contentState, resetQuestions } from "../store.js";
import { renderQuestion } from "../questions/card.js";
import { topics } from "../data.js";
import { contentPath } from "../router.js";

const LEVELS = [
  ["Alle", 0],
  ["Einfach", 1],
  ["Mittel", 2],
  ["Schwer", 3],
];

const STATUS = [
  ["Alle", "alle"],
  ["Offen", "offen"],
  ["Falsch", "falsch"],
];

export function practiceView(content) {
  const el = h("div", { class: "view practice" });
  const questions = content.fragen;

  if (!questions.length) {
    return {
      el: h(
        "div",
        { class: "view empty-state" },
        h("h1", {}, "Noch keine Aufgaben"),
        h("p", {}, "Für diesen Lernbereich sind noch keine Aufgaben hinterlegt."),
        h("a", { class: "btn primary", href: contentPath(content.id, "lesen") }, "Zum Aufschrieb")
      ),
      title: `Aufgaben – ${content.titel}`,
    };
  }

  const controls = { level: 0, topic: "alle", status: "alle" };
  const list = h("div", { class: "qlist" });
  const countEl = h("span", { class: "filter-count" });
  const valueEl = h("strong", { class: "progress-value" }, "0 / 0");
  const fill = h("span");
  const bar = h(
    "div",
    { class: "bar", role: "progressbar", "aria-valuemin": "0", "aria-valuemax": "100", "aria-valuenow": "0" },
    fill
  );

  const head = h(
    "header",
    { class: "view-head practice-head" },
    h(
      "div",
      { class: "view-head-copy" },
      h("p", { class: "eyebrow" }, "Üben"),
      h("h1", {}, "Nur Aufgaben"),
      h(
        "p",
        { class: "lede" },
        "Alle Aufgaben ohne Aufschrieb davor. Erst selbst versuchen, dann Tipp und Lösungsweg nutzen."
      )
    ),
    h(
      "div",
      { class: "progress-card" },
      h("span", { class: "progress-card-label" }, "Gelöst"),
      valueEl,
      bar
    )
  );

  const difficulty = segmented(LEVELS, controls.level, (value) => {
    controls.level = value;
    draw();
  });

  const status = segmented(STATUS, controls.status, (value) => {
    controls.status = value;
    draw();
  });

  const topicSelect = h(
    "select",
    {
      class: "select",
      "aria-label": "Thema filtern",
      onChange: (event) => {
        controls.topic = event.target.value;
        draw();
      },
    },
    h("option", { value: "alle" }, "Alle Themen"),
    topics(content).map((topic) => h("option", { value: topic }, topic))
  );

  const resetButton = h(
    "button",
    {
      type: "button",
      class: "btn ghost small",
      onClick: () => {
        if (!window.confirm("Wirklich alle Antworten dieses Lernbereichs zurücksetzen?")) return;
        resetQuestions(content.id);
        draw();
        updateProgress();
      },
    },
    "Fortschritt zurücksetzen"
  );

  const filters = h(
    "div",
    { class: "filterbar" },
    h("div", { class: "filter-group" }, h("span", { class: "filter-label" }, "Schwierigkeit"), difficulty),
    h("label", { class: "filter-group select-group" }, h("span", { class: "filter-label" }, "Thema"), topicSelect),
    h("div", { class: "filter-group" }, h("span", { class: "filter-label" }, "Status"), status),
    h("div", { class: "filter-end" }, countEl, resetButton)
  );

  function filtered() {
    const answers = contentState(content.id).fragen;
    return questions.filter((question) => {
      if (controls.level && question.schwierigkeit !== controls.level) return false;
      if (controls.topic !== "alle" && question.thema !== controls.topic) return false;
      const answer = answers[question.id];
      if (controls.status === "offen" && answer && answer.richtig) return false;
      if (controls.status === "falsch" && (!answer || !answer.versuche || answer.richtig)) return false;
      return true;
    });
  }

  function clearFilters() {
    controls.level = 0;
    controls.topic = "alle";
    controls.status = "alle";
    difficulty.setValue(0);
    status.setValue("alle");
    topicSelect.value = "alle";
    draw();
  }

  function draw() {
    const visible = filtered();
    countEl.textContent = `${visible.length} von ${questions.length} Aufgaben`;
    if (!visible.length) {
      list.replaceChildren(
        h(
          "div",
          { class: "empty-inline" },
          h("span", { "aria-hidden": "true" }, "🎉"),
          h("p", {}, "Keine Aufgabe passt zu diesem Filter."),
          h(
            "button",
            {
              type: "button",
              class: "btn ghost small",
              onClick: clearFilters,
            },
            "Filter zurücksetzen"
          )
        )
      );
      return;
    }
    list.replaceChildren(
      ...visible.map((question) =>
        renderQuestion(question, {
          contentId: content.id,
          number: questions.indexOf(question) + 1,
          onResult: () => {
            updateProgress();
          },
        })
      )
    );
  }

  function updateProgress() {
    const answers = contentState(content.id).fragen;
    const solved = questions.filter((question) => answers[question.id] && answers[question.id].richtig).length;
    valueEl.textContent = `${solved} / ${questions.length}`;
    const percent = pct(solved, questions.length);
    fill.style.width = percent + "%";
    bar.setAttribute("aria-valuenow", String(percent));
    bar.setAttribute("aria-label", `${solved} von ${questions.length} Aufgaben gelöst`);
  }

  el.append(head, filters, list, h("p", { class: "foot-note" }, "Tipp: Mit „Nochmal“ kannst du eine Aufgabe erneut versuchen."));
  draw();
  updateProgress();
  return { el, title: `Aufgaben – ${content.titel}` };
}

function segmented(options, current, onPick) {
  const entries = [];
  const wrap = h("div", { class: "segmented" });
  function setValue(value) {
    entries.forEach(([other, otherValue]) => {
      other.classList.toggle("active", otherValue === value);
      other.setAttribute("aria-pressed", otherValue === value ? "true" : "false");
    });
  }
  options.forEach(([label, value]) => {
    const button = h(
      "button",
      {
        type: "button",
        class: "seg" + (value === current ? " active" : ""),
        "aria-pressed": value === current ? "true" : "false",
      },
      label
    );
    button.addEventListener("click", () => {
      setValue(value);
      onPick(value);
    });
    entries.push([button, value]);
    wrap.append(button);
  });
  wrap.setValue = setValue;
  return wrap;
}
