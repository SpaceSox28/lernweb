import { h, rich } from "../util.js";

export default {
  id: "single",
  build(question) {
    let picked = null;
    let locked = false;

    const options = (question.optionen || []).map((text, index) => {
      const key = String.fromCharCode(65 + index);
      const button = h("button", {
        type: "button",
        class: "option",
        role: "radio",
        "aria-checked": "false",
      });
      button.innerHTML = `<span class="opt-key">${key}</span><span class="opt-text">${rich(text)}</span>`;
      button.addEventListener("click", () => {
        if (locked) return;
        picked = index;
        options.forEach((option, i) => {
          option.classList.toggle("selected", i === index);
          option.setAttribute("aria-checked", i === index ? "true" : "false");
        });
      });
      return button;
    });

    const node = h(
      "div",
      { class: "options", role: "radiogroup", "aria-label": "Antwortmöglichkeiten" },
      options
    );

    return {
      node,
      ready: () => picked !== null,
      check() {
        if (picked === null) return { ok: false, detail: "Bitte eine Antwort auswählen." };
        const ok = question.richtig.includes(picked);
        options.forEach((option, i) => {
          if (question.richtig.includes(i)) option.classList.add("correct");
          else if (i === picked) option.classList.add("wrong");
        });
        locked = true;
        return { ok, detail: ok ? "" : "Die richtige Antwort ist grün markiert." };
      },
      reveal() {
        options.forEach((option, i) => {
          if (question.richtig.includes(i)) option.classList.add("correct");
        });
        locked = true;
      },
      reset() {
        picked = null;
        locked = false;
        options.forEach((option) => {
          option.classList.remove("selected", "correct", "wrong");
          option.setAttribute("aria-checked", "false");
        });
      },
    };
  },
};
