import { h, normAnswer } from "../util.js";

export default {
  id: "kurz",
  build(question) {
    const input = h("input", {
      class: "text-input",
      type: "text",
      placeholder: question.platzhalter || "Deine Antwort …",
      autocomplete: "off",
      autocapitalize: "off",
      spellcheck: "false",
      "aria-label": "Antwort",
    });
    const node = h("div", { class: "answer-row" }, input);
    let locked = false;

    const accepted = (question.loesungen || []).map((value) => normAnswer(value));

    return {
      node,
      ready: () => input.value.trim().length > 0,
      check() {
        const normalized = normAnswer(input.value);
        const ok = accepted.includes(normalized);
        input.classList.add(ok ? "ok" : "bad");
        input.disabled = true;
        locked = true;
        return { ok, detail: ok ? "" : "Vergleiche deine Eingabe mit der eingeblendeten Lösung." };
      },
      reveal() {
        input.value = question.loesungen?.[0] ?? "";
        input.classList.add("ok");
        input.disabled = true;
        locked = true;
      },
      reset() {
        if (locked) {
          input.value = "";
          input.classList.remove("ok", "bad");
          input.disabled = false;
          locked = false;
        }
      },
    };
  },
};
