import { h, rich, normAnswer } from "../util.js";

export default {
  id: "luecke",
  build(question) {
    const text = String(question.text || "");
    const gaps = (question.luecken || []).map((entry) =>
      (Array.isArray(entry) ? entry : [entry]).map((value) => String(value))
    );
    const inputs = new Map();
    const node = h("div", { class: "cloze" + (question.mono ? " mono" : "") });

    const pattern = /\{\{(\d+)\}\}/g;
    let last = 0;
    let match;
    while ((match = pattern.exec(text)) !== null) {
      if (match.index > last) node.insertAdjacentHTML("beforeend", rich(text.slice(last, match.index)));
      const number = Number(match[1]);
      const first = gaps[number - 1]?.[0] || "";
      const input = h("input", {
        class: "gap-input",
        type: "text",
        autocomplete: "off",
        autocapitalize: "off",
        spellcheck: "false",
        "aria-label": `Lücke ${number}`,
        size: String(Math.min(Math.max(first.length + 1, 4), 30)),
        value: "",
      });
      inputs.set(number, input);
      node.append(input);
      last = pattern.lastIndex;
    }
    if (last < text.length) node.insertAdjacentHTML("beforeend", rich(text.slice(last)));

    let locked = false;

    return {
      node,
      ready: () => [...inputs.values()].every((input) => input.value.trim().length > 0),
      check() {
        let correct = 0;
        let total = 0;
        inputs.forEach((input, number) => {
          const accepted = (gaps[number - 1] || []).map((value) => normAnswer(value));
          const ok = accepted.includes(normAnswer(input.value));
          input.classList.toggle("ok", ok);
          input.classList.toggle("bad", !ok);
          input.disabled = true;
          total += 1;
          if (ok) correct += 1;
        });
        locked = true;
        return {
          ok: correct === total && total > 0,
          detail: correct === total ? "" : `${correct} von ${total} Lücken richtig.`,
        };
      },
      reveal() {
        inputs.forEach((input, number) => {
          input.value = gaps[number - 1]?.[0] || "";
          input.classList.add("ok");
          input.classList.remove("bad");
          input.disabled = true;
        });
        locked = true;
      },
      reset() {
        if (!locked) return;
        inputs.forEach((input) => {
          input.value = "";
          input.classList.remove("ok", "bad");
          input.disabled = false;
        });
        locked = false;
      },
    };
  },
};
