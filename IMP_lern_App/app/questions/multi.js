import { h, rich } from "../util.js";

export default {
  id: "multi",
  build(question) {
    const picked = new Set();
    let locked = false;

    const options = (question.optionen || []).map((text, index) => {
      const key = String.fromCharCode(65 + index);
      const button = h("button", {
        type: "button",
        class: "option",
        role: "checkbox",
        "aria-checked": "false",
      });
      button.innerHTML = `<span class="opt-key">${key}</span><span class="opt-text">${rich(text)}</span><span class="opt-mark" aria-hidden="true">✓</span>`;
      button.addEventListener("click", () => {
        if (locked) return;
        if (picked.has(index)) picked.delete(index);
        else picked.add(index);
        button.classList.toggle("selected", picked.has(index));
        button.setAttribute("aria-checked", picked.has(index) ? "true" : "false");
      });
      return button;
    });

    const node = h(
      "div",
      { class: "options", role: "group", "aria-label": "Mehrere Antworten möglich" },
      options,
      h("p", { class: "mini-hint" }, "Mehrere Antworten können richtig sein.")
    );

    return {
      node,
      ready: () => picked.size > 0,
      check() {
        const ok =
          picked.size === question.richtig.length && question.richtig.every((index) => picked.has(index));
        options.forEach((option, i) => {
          if (question.richtig.includes(i)) option.classList.add("correct");
          else if (picked.has(i)) option.classList.add("wrong");
        });
        locked = true;
        return { ok, detail: ok ? "" : "Grün markiert sind alle richtigen Antworten." };
      },
      reveal() {
        options.forEach((option, i) => {
          if (question.richtig.includes(i)) option.classList.add("correct");
        });
        locked = true;
      },
      reset() {
        picked.clear();
        locked = false;
        options.forEach((option) => {
          option.classList.remove("selected", "correct", "wrong");
          option.setAttribute("aria-checked", "false");
        });
      },
    };
  },
};
