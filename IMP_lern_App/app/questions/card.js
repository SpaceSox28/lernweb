import { h, rich, difficultyName } from "../util.js";
import { questionState, recordAnswer } from "../store.js";
import { typeFor } from "./index.js";
import codeBlock from "../blocks/code.js";

export function renderQuestion(question, options = {}) {
  const contentId = options.contentId || null;
  const impl = typeFor(question.typ);
  const card = h("article", { class: "qcard" + (options.compact ? " compact" : ""), id: `frage-${question.id}` });
  card.dataset.qid = question.id;

  let solvedBefore = false;
  const previous = contentId ? questionState(contentId, question.id) : null;
  if (previous && previous.richtig) solvedBefore = true;

  const status = h(
    "span",
    { class: "q-status" + (solvedBefore ? " was-solved" : ""), "aria-live": "polite" },
    solvedBefore ? "✓ gelöst" : ""
  );

  const head = h(
    "header",
    { class: "qhead" },
    h(
      "div",
      { class: "qhead-main" },
      h("span", { class: "q-nr" }, options.number ? String(options.number) : "•"),
      h("span", { class: `badge diff diff-${question.schwierigkeit}` }, difficultyName(question.schwierigkeit)),
      question.thema ? h("span", { class: "badge ghost" }, question.thema) : null
    ),
    status
  );

  const body = h("div", { class: "qbody" });
  body.append(h("div", { class: "qtext", html: rich(question.frage) }));
  if (question.code) {
    body.append(
      codeBlock({
        code: question.code,
        titel: question.codeTitel || "Code",
        ausgabe: question.codeAusgabe,
        kopieren: false,
      })
    );
  }

  if (!impl) {
    body.append(
      h("p", { class: "qfallback" }, `Für den Aufgabentyp „${question.typ}“ gibt es noch keinen Baustein.`)
    );
    card.append(head, body);
    return card;
  }

  const view = impl.build(question, { contentId });
  const inputWrap = h("div", { class: "qinput" }, view.node);
  body.append(inputWrap);

  const tippBox = question.tipp ? fold("Tipp", question.tipp, "tipp") : null;
  const wegBox = question.weg ? fold("Lösungsweg", question.weg, "weg") : null;
  if (tippBox) body.append(tippBox);
  if (wegBox) body.append(wegBox);

  const feedback = h("div", { class: "qfeedback", hidden: true });
  body.append(feedback);

  let checked = false;
  let revealed = false;

  const btnTipp = tippBox
    ? button("💡 Tipp", "ghost small", () => toggleFold(tippBox, btnTipp))
    : null;
  const btnWeg = wegBox
    ? button("Lösungsweg", "ghost small", () => toggleFold(wegBox, btnWeg))
    : null;
  const btnCheck = button("Prüfen", "primary", check);
  const btnSolution = button("Lösung", "ghost", solution);
  const btnReset = button("Nochmal", "ghost small", reset);
  btnReset.hidden = true;

  function check() {
    if (checked || revealed) return;
    if (!view.ready()) {
      status.textContent = "Bitte zuerst antworten";
      status.className = "q-status is-bad";
      inputWrap.classList.remove("shake");
      void inputWrap.offsetWidth;
      inputWrap.classList.add("shake");
      return;
    }
    const result = view.check() || { ok: false };
    checked = true;
    if (contentId && options.record !== false) recordAnswer(contentId, question.id, Boolean(result.ok));
    if (result.ok) solvedBefore = true;
    status.textContent = result.ok ? "✓ richtig" : "✗ noch nicht";
    status.className = "q-status " + (result.ok ? "is-ok" : "is-bad");
    showFeedback(result.ok, result.detail);
    btnCheck.disabled = true;
    btnSolution.disabled = true;
    btnReset.hidden = false;
    if (typeof options.onResult === "function") options.onResult(question, Boolean(result.ok));
  }

  function solution() {
    if (checked || revealed) return;
    revealed = true;
    view.reveal();
    status.textContent = "Lösung angesehen";
    status.className = "q-status is-neutral";
    feedback.hidden = false;
    feedback.className = "qfeedback info";
    const parts = [h("strong", {}, "Lösung eingeblendet.")];
    if (question.erklaerung) parts.push(h("div", { class: "fb-explain", html: rich(question.erklaerung) }));
    feedback.replaceChildren(...parts);
    btnCheck.disabled = true;
    btnSolution.disabled = true;
    btnReset.hidden = false;
    if (typeof options.onResult === "function") options.onResult(question, null);
  }

  function reset() {
    checked = false;
    revealed = false;
    view.reset();
    feedback.hidden = true;
    feedback.replaceChildren();
    feedback.className = "qfeedback";
    btnCheck.disabled = false;
    btnSolution.disabled = false;
    btnReset.hidden = true;
    status.textContent = solvedBefore ? "✓ gelöst" : "";
    status.className = "q-status" + (solvedBefore ? " was-solved" : "");
  }

  function showFeedback(ok, detail) {
    feedback.hidden = false;
    feedback.className = "qfeedback " + (ok ? "ok" : "bad");
    const parts = [h("strong", {}, ok ? "Richtig!" : "Noch nicht ganz.")];
    if (detail) parts.push(h("div", { class: "fb-detail", html: rich(detail) }));
    if (question.erklaerung) parts.push(h("div", { class: "fb-explain", html: rich(question.erklaerung) }));
    feedback.replaceChildren(...parts);
  }

  const actions = h(
    "div",
    { class: "qactions" },
    h("div", { class: "qactions-left" }, btnTipp, btnWeg),
    h("div", { class: "qactions-right" }, btnReset, btnSolution, btnCheck)
  );

  card.append(head, body, actions);
  card.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && event.target.tagName === "INPUT" && !event.isComposing) {
      event.preventDefault();
      if (!btnCheck.disabled) check();
    }
  });

  return card;
}

function button(label, variant, onClick) {
  const btn = h("button", { type: "button", class: `btn ${variant}` }, label);
  btn.addEventListener("click", onClick);
  return btn;
}

function fold(label, content, art) {
  return h(
    "div",
    { class: `fold fold-${art}`, hidden: true },
    h("span", { class: "fold-label" }, label),
    h("div", { class: "fold-body", html: rich(content) })
  );
}

function toggleFold(box, buttonEl) {
  box.hidden = !box.hidden;
  buttonEl.classList.toggle("active", !box.hidden);
  buttonEl.setAttribute("aria-expanded", box.hidden ? "false" : "true");
}
