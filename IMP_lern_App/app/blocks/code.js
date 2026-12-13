import { h } from "../util.js";

export default function code(block) {
  const codeText = String(block.code || "").replace(/\t/g, "    ");
  const copy = h(
    "button",
    {
      class: "code-copy",
      type: "button",
      title: "Code kopieren",
      "aria-label": "Code kopieren",
      onClick: async () => {
        try {
          await navigator.clipboard.writeText(codeText);
          copy.textContent = "Kopiert";
          setTimeout(() => (copy.textContent = "Kopieren"), 1400);
        } catch (error) {
          copy.textContent = "Fehler";
          setTimeout(() => (copy.textContent = "Kopieren"), 1400);
        }
      },
    },
    "Kopieren"
  );

  const figure = h(
    "figure",
    { class: "blk blk-code" },
    h(
      "div",
      { class: "code-head" },
      h("span", { class: "code-title" }, block.titel || "Code"),
      block.kopieren === false ? null : copy
    ),
    h("pre", { class: "code-pre" }, h("code", {}, codeText))
  );

  if (block.ausgabe !== undefined) {
    const output = Array.isArray(block.ausgabe) ? block.ausgabe.join("\n") : String(block.ausgabe);
    figure.append(
      h(
        "div",
        { class: "code-out" },
        h("span", { class: "code-out-label" }, "Ausgabe"),
        h("pre", {}, h("code", {}, output))
      )
    );
  }
  return figure;
}
