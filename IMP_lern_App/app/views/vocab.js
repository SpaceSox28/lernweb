import { h, rich, shuffle, pct } from "../util.js";
import { contentState, recordCard } from "../store.js";
import { flatCards } from "../data.js";
import { renderQuestion } from "../questions/card.js";
import { contentPath } from "../router.js";

export function vocabView(content) {
  if (!content.kartenGesamt) {
    return {
      el: h(
        "div",
        { class: "view empty-state" },
        h("h1", {}, "Noch keine Vokabeln"),
        h("p", {}, "Für diesen Lernbereich sind noch keine Karten hinterlegt."),
        h("a", { class: "btn primary", href: contentPath(content.id, "lesen") }, "Zum Aufschrieb")
      ),
      title: `Vokabeln – ${content.titel}`,
    };
  }

  const el = h("div", { class: "view vocab" });
  const allCards = flatCards(content);
  const chaptersEl = h("div", { class: "chapter-grid" });
  const stage = h("div", { class: "vocab-stage", "aria-live": "polite" });
  const summaryEl = h("div", { class: "vocab-summary" });

  const selected = new Set(content.vokabeln.map((chapter) => chapter.id));
  let direction = "vor";
  let tab = "karten";
  let onlyWeak = false;
  let queue = [];
  let queuePos = 0;
  let flipped = false;
  let roundTotal = 0;
  const sessionCorrect = new Set();
  let quiz = null;
  let quizIndex = 0;
  let quizScore = 0;
  let quizAnswered = 0;

  const cardState = () => contentState(content.id).karten;

  function pool() {
    const answers = cardState();
    return allCards
      .filter((card) => selected.has(card.chId))
      .filter((card) => !onlyWeak || (answers[card.key]?.level || 0) < 3);
  }

  function renderChapters() {
    chaptersEl.replaceChildren(
      ...content.vokabeln.map((chapter) => {
        const answers = cardState();
        const master = chapter.karten.filter((card) => (answers[card.key]?.level || 0) >= 3).length;
        const active = selected.has(chapter.id);
        return h(
          "button",
          {
            type: "button",
            class: "chapter" + (active ? " active" : ""),
            "aria-pressed": active ? "true" : "false",
            onClick: () => {
              if (selected.has(chapter.id)) selected.delete(chapter.id);
              else selected.add(chapter.id);
              renderChapters();
              resetRound();
              updateSummary();
            },
          },
          h("span", { class: "chapter-top" }, h("span", { class: "chapter-name" }, chapter.kapitel), h("span", { class: "chapter-count" }, `${master}/${chapter.karten.length}`)),
          h("span", { class: "chapter-bar" }, h("span", { style: { width: pct(master, chapter.karten.length) + "%" } }))
        );
      })
    );
  }

  function updateSummary() {
    const answers = cardState();
    const sitzen = allCards.filter((card) => (answers[card.key]?.level || 0) >= 3).length;
    summaryEl.replaceChildren(
      summaryItem(String(pool().length), "in Auswahl"),
      summaryItem(String(sitzen), "sitzen"),
      summaryItem(String(selected.size), "Kapitel")
    );
    void answers;
  }

  function summaryItem(value, label) {
    return h("div", { class: "summary-item" }, h("strong", {}, value), h("span", {}, label));
  }

  function resetRound() {
    queue = shuffle(pool());
    queuePos = 0;
    flipped = false;
    roundTotal = queue.length;
    sessionCorrect.clear();
    quiz = null;
    quizIndex = 0;
    quizScore = 0;
    quizAnswered = 0;
    renderStage();
  }

  function setTab(next) {
    tab = next;
    tabButtons.forEach(([button, value]) => {
      button.classList.toggle("active", value === next);
      button.setAttribute("aria-pressed", value === next ? "true" : "false");
    });
    renderStage();
  }

  function renderStage() {
    if (tab === "karten") renderCards();
    else renderQuiz();
  }

  function emptyForPool() {
    const reason = pool().length
      ? ""
      : onlyWeak
        ? "Alle Karten dieser Auswahl sitzen schon. Schalte „Nur schwierige“ aus oder lerne neue Kapitel."
        : "Wähle oben mindestens ein Kapitel aus.";
    return h(
      "div",
      { class: "empty-inline" },
      h("span", { "aria-hidden": "true" }, onlyWeak || !selected.size ? "🎉" : "🃏"),
      h("p", {}, reason || "Für diese Auswahl gibt es keine Karten."),
      h(
        "button",
        {
          type: "button",
          class: "btn ghost small",
          onClick: () => {
            content.vokabeln.forEach((chapter) => selected.add(chapter.id));
            onlyWeak = false;
            weakToggle.checked = false;
            renderChapters();
            resetRound();
            updateSummary();
          },
        },
        "Alle Karten nehmen"
      )
    );
  }

  function renderCards() {
    if (!queue.length) {
      stage.replaceChildren(emptyForPool());
      return;
    }

    if (sessionCorrect.size >= roundTotal && roundTotal > 0) {
      stage.replaceChildren(roundDone());
      return;
    }

    if (queuePos >= queue.length) queuePos = 0;
    const card = queue[queuePos];
    if (!card) {
      stage.replaceChildren(emptyForPool());
      return;
    }

    const frontText = direction === "vor" ? card.vorne : card.hinten;
    const backText = direction === "vor" ? card.hinten : card.vorne;
    const frontLabel = direction === "vor" ? "Begriff" : "Bedeutung";
    const backLabel = direction === "vor" ? "Bedeutung" : "Begriff";

    const progressHead = h(
      "div",
      { class: "vocab-progress-head" },
      h("span", {}, `Karte ${Math.min(queuePos + 1, queue.length)} von ${queue.length}`),
      h("span", {}, `${sessionCorrect.size}/${roundTotal} geschafft`)
    );
    const progress = h(
      "div",
      { class: "vocab-progress" },
      progressHead,
      h(
        "div",
        { class: "bar small", role: "progressbar", "aria-valuemin": "0", "aria-valuemax": String(roundTotal), "aria-valuenow": String(sessionCorrect.size) },
        h("span", { style: { width: pct(sessionCorrect.size, roundTotal) + "%" } })
      )
    );

    const termIsShort = frontText.length <= 42 && !frontText.includes("\n");
    const flash = h("div", {
      class: "flash" + (flipped ? " flipped" : ""),
      role: "button",
      tabindex: "0",
      "aria-label": flipped ? "Karte zurückdrehen" : "Karte umdrehen",
      onClick: () => {
        flipped = !flipped;
        renderCards();
      },
      onKeydown: (event) => {
        if (event.key === "Enter") {
          event.preventDefault();
          flipped = !flipped;
          renderCards();
        }
      },
    });

    flash.append(
      h(
        "div",
        { class: "flash-top" },
        h("span", { class: "flash-label" }, frontLabel),
        h("span", { class: "flash-chapter" }, card.kapitel)
      ),
      h("div", { class: "flash-term" + (termIsShort ? " mono" : ""), html: rich(frontText) })
    );

    if (flipped) {
      const back = h(
        "div",
        { class: "flash-back" },
        h("span", { class: "flash-label" }, backLabel),
        h("div", { class: "flash-def", html: rich(backText) })
      );
      if (card.beispiel) {
        back.append(
          h(
            "div",
            { class: "flash-example" },
            h("span", {}, "Beispiel"),
            h("code", {}, card.beispiel)
          )
        );
      }
      if (card.hinweis) back.append(h("div", { class: "flash-note", html: rich(card.hinweis) }));
      flash.append(h("div", { class: "flash-divider" }), back);
    }

    flash.append(
      h(
        "div",
        { class: "flash-hint" },
        flipped ? "Klicken oder Leertaste zum Zurückdrehen" : "Klicken oder Leertaste zum Umdrehen"
      )
    );

    const actions = flipped
      ? h(
          "div",
          { class: "assess" },
          h("button", { type: "button", class: "btn danger-ghost", onClick: () => grade(false) }, "✗ Nochmal"),
          h("button", { type: "button", class: "btn success", onClick: () => grade(true) }, "✓ Gewusst")
        )
      : h(
          "div",
          { class: "assess single" },
          h("button", { type: "button", class: "btn primary", onClick: () => { flipped = true; renderCards(); } }, "Karte umdrehen")
        );

    stage.replaceChildren(progress, flash, actions, h("p", { class: "shortcut-hint" }, "Tastatur: Leertaste = umdrehen, 1 = nochmal, 2 = gewusst"));
  }

  function grade(correct) {
    const card = queue[queuePos];
    if (!card) return;
    recordCard(content.id, card.key, correct);
    if (correct) sessionCorrect.add(card.key);
    else {
      sessionCorrect.delete(card.key);
      queue.push(card);
    }
    queuePos += 1;
    flipped = false;
    renderChapters();
    updateSummary();
    renderCards();
  }

  function roundDone() {
    const nextWeak = allCards.filter((card) => {
      const level = cardState()[card.key]?.level || 0;
      return selected.has(card.chId) && level < 3;
    }).length;
    return h(
      "div",
      { class: "round-done" },
      h("span", { class: "done-icon", "aria-hidden": "true" }, "🎉"),
      h("h2", {}, "Runde geschafft"),
      h("p", {}, `Alle ${roundTotal} Karten dieser Auswahl saßen mindestens einmal.`),
      h(
        "div",
        { class: "done-actions" },
        h("button", { type: "button", class: "btn primary", onClick: resetRound }, "Neu mischen"),
        h("button", { type: "button", class: "btn ghost", onClick: () => setTab("quiz") }, "Zur Abfrage"),
        nextWeak
          ? h("button", { type: "button", class: "btn ghost", onClick: () => { onlyWeak = true; weakToggle.checked = true; renderChapters(); resetRound(); updateSummary(); } }, `Nur schwierige (${nextWeak})`)
          : null
      )
    );
  }

  function buildQuiz() {
    const cards = shuffle(pool()).slice(0, 10);
    if (cards.length < 3) return [];
    const forward = direction === "vor";
    return cards
      .map((card) => {
        const answer = forward ? card.hinten : card.vorne;
        const ask = forward ? card.vorne : card.hinten;
        const sameChapter = allCards.filter(
          (other) => other.chId === card.chId && (forward ? other.hinten : other.vorne) !== answer
        );
        const others = allCards.filter((other) => (forward ? other.hinten : other.vorne) !== answer);
        const seen = new Set([answer]);
        const distractors = [];
        for (const other of [...shuffle(sameChapter), ...shuffle(others)]) {
          const text = forward ? other.hinten : other.vorne;
          if (!text || seen.has(text)) continue;
          seen.add(text);
          distractors.push(text);
          if (distractors.length >= 2) break;
        }
        if (distractors.length < 2) return null;
        const options = shuffle([answer, ...distractors]);
        return {
          id: `vok-${card.key}-${forward ? "v" : "r"}`,
          typ: "single",
          frage: forward
            ? `Was bedeutet \`${card.vorne}\`?`
            : `Welcher Begriff passt zu dieser Beschreibung?\n\n${card.hinten}`,
          optionen: options,
          richtig: [options.indexOf(answer)],
          thema: "Vokabelabfrage",
          schwierigkeit: 1,
          erklaerung: `**${card.vorne}** – ${card.hinten}${card.beispiel ? `\nBeispiel: \`${card.beispiel}\`` : ""}`,
          tipp: `Kapitel: ${card.kapitel}`,
        };
      })
      .filter(Boolean);
  }

  function renderQuiz() {
    if (!quiz) {
      quiz = buildQuiz();
      quizIndex = 0;
      quizScore = 0;
      quizAnswered = 0;
    }

    if (!quiz.length) {
      stage.replaceChildren(
        h(
          "div",
          { class: "empty-inline" },
          h("span", { "aria-hidden": "true" }, "🧩"),
          h("p", {}, "Für eine Abfrage braucht es mindestens drei Karten in der Auswahl."),
          h("button", { type: "button", class: "btn ghost small", onClick: () => setTab("karten") }, "Zu den Karteikarten")
        )
      );
      return;
    }

    if (quizIndex >= quiz.length) {
      const percent = pct(quizScore, quiz.length);
      stage.replaceChildren(
        h(
          "div",
          { class: "round-done" },
          h("span", { class: "done-icon", "aria-hidden": "true" }, percent >= 80 ? "🏆" : "📚"),
          h("h2", {}, "Abfrage beendet"),
          h("p", {}, `${quizScore} von ${quiz.length} richtig (${percent} %).`),
          h(
            "div",
            { class: "done-actions" },
            h("button", { type: "button", class: "btn primary", onClick: () => { quiz = null; renderQuiz(); } }, "Neue Runde"),
            h("button", { type: "button", class: "btn ghost", onClick: () => setTab("karten") }, "Zu den Karteikarten"),
            h("a", { class: "btn ghost", href: contentPath(content.id, "ueben") }, "Weitere Aufgaben")
          )
        )
      );
      return;
    }

    const question = quiz[quizIndex];
    const nextButton = h(
      "button",
      { type: "button", class: "btn primary", disabled: true, onClick: () => { quizIndex += 1; renderQuiz(); } },
      quizIndex === quiz.length - 1 ? "Auswertung →" : "Weiter →"
    );

    const scoreLine = h("span", { class: "quiz-score" }, `Richtig: ${quizScore} · Beantwortet: ${quizAnswered}`);
    const quizBar = h(
      "div",
      { class: "quiz-bar" },
      h("span", {}, `Frage ${quizIndex + 1} von ${quiz.length}`),
      scoreLine,
      h("button", { type: "button", class: "text-link", onClick: resetRound }, "Neu mischen")
    );

    const questionCard = renderQuestion(question, {
      contentId: content.id,
      number: quizIndex + 1,
      compact: true,
      onResult: (q, ok) => {
        if (!nextButton.disabled) return;
        if (ok === true) quizScore += 1;
        if (ok !== null) quizAnswered += 1;
        nextButton.disabled = false;
        scoreLine.textContent = `Richtig: ${quizScore} · Beantwortet: ${quizAnswered}`;
      },
    });

    stage.replaceChildren(
      quizBar,
      questionCard,
      h("div", { class: "quiz-next" }, h("span", { class: "muted" }, "Erst prüfen, dann weiter."), nextButton)
    );
  }

  /* Werkzeugleiste */
  const tabButtons = [];
  const cardsTab = h("button", { type: "button", class: "seg active", "aria-pressed": "true" }, "🃏 Karteikarten");
  const quizTab = h("button", { type: "button", class: "seg", "aria-pressed": "false" }, "✅ Abfrage");
  cardsTab.addEventListener("click", () => setTab("karten"));
  quizTab.addEventListener("click", () => setTab("quiz"));
  tabButtons.push([cardsTab, "karten"], [quizTab, "quiz"]);
  const tabs = h("div", { class: "segmented" }, cardsTab, quizTab);

  const weakToggle = h("input", {
    type: "checkbox",
    onChange: (event) => {
      onlyWeak = event.target.checked;
      renderChapters();
      resetRound();
      updateSummary();
    },
  });
  const weakLabel = h("label", { class: "switch" }, weakToggle, h("span", { class: "switch-track", "aria-hidden": "true" }), h("span", {}, "Nur schwierige Karten"));

  const directionButton = h(
    "button",
    { type: "button", class: "btn ghost small" },
    "↔ Richtung: Begriff → Bedeutung"
  );
  directionButton.addEventListener("click", () => {
    direction = direction === "vor" ? "rueck" : "vor";
    directionButton.textContent =
      direction === "vor" ? "↔ Richtung: Begriff → Bedeutung" : "↔ Richtung: Bedeutung → Begriff";
    resetRound();
  });

  const bulkAll = h("button", {
    type: "button",
    class: "text-btn",
    onClick: () => {
      content.vokabeln.forEach((chapter) => selected.add(chapter.id));
      renderChapters();
      resetRound();
      updateSummary();
    },
  }, "Alle");
  const bulkNone = h("button", {
    type: "button",
    class: "text-btn",
    onClick: () => {
      selected.clear();
      renderChapters();
      resetRound();
      updateSummary();
    },
  }, "Keine");

  const header = h(
    "header",
    { class: "view-head vocab-head" },
    h(
      "div",
      { class: "view-head-copy" },
      h("p", { class: "eyebrow" }, "Vokabeln"),
      h("h1", {}, "Begriffe sicher können"),
      h(
        "p",
        { class: "lede" },
        "Karteikarten nach Kapiteln, mit Selbsteinschätzung. Was zweimal saß, wandert in den Hintergrund – falsche Karten kommen wieder."
      )
    ),
    summaryEl
  );

  const controls = h(
    "section",
    { class: "vocab-controls" },
    h("div", { class: "chapter-head" }, h("h2", {}, "Kapitel"), h("div", { class: "chapter-bulk" }, bulkAll, bulkNone)),
    chaptersEl,
    h("div", { class: "vocab-toolbar" }, tabs, weakLabel, directionButton)
  );

  el.append(header, controls, stage);
  renderChapters();
  updateSummary();
  resetRound();

  function onKey(event) {
    if (tab !== "karten") return;
    const tag = (event.target.tagName || "").toUpperCase();
    if (["INPUT", "TEXTAREA", "SELECT", "BUTTON", "A"].includes(tag)) return;
    if (!queue.length || queuePos >= queue.length || sessionCorrect.size >= roundTotal) return;
    if (event.code === "Space" || event.key === " ") {
      event.preventDefault();
      flipped = !flipped;
      renderCards();
    } else if (flipped && event.key === "1") {
      event.preventDefault();
      grade(false);
    } else if (flipped && event.key === "2") {
      event.preventDefault();
      grade(true);
    }
  }
  document.addEventListener("keydown", onKey);

  return { el, title: `Vokabeln – ${content.titel}`, dispose: () => document.removeEventListener("keydown", onKey) };
}
