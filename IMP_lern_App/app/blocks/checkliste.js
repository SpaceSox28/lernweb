import { h } from "../util.js";
import { contentState, toggleCheck } from "../store.js";

export default function checkliste(block, context = {}) {
  const contentId = context.contentId || "unbekannt";
  const sectionId = context.section ? context.section.id : "allgemein";
  const state = contentState(contentId);
  const list = h("div", { class: "checklist" });

  (block.punkte || []).forEach((punkt, index) => {
    const key = `${sectionId}-check-${index}`;
    const checked = Boolean(state.checkliste[key]);
    const button = h(
      "button",
      {
        type: "button",
        class: "check-item" + (checked ? " checked" : ""),
        "aria-pressed": checked ? "true" : "false",
        onClick: () => {
          const now = toggleCheck(contentId, key);
          button.classList.toggle("checked", now);
          button.setAttribute("aria-pressed", now ? "true" : "false");
          button.querySelector(".check-box").textContent = now ? "✓" : "";
        },
      },
      h("span", { class: "check-box", "aria-hidden": "true" }, checked ? "✓" : ""),
      h("span", { class: "check-text" }, punkt)
    );
    list.append(button);
  });

  return h(
    "div",
    { class: "blk blk-checkliste" },
    h(
      "div",
      { class: "check-head" },
      h("strong", {}, block.titel || "Das kann ich jetzt"),
      h("span", { class: "check-hint" }, "Zum Abhaken anklicken")
    ),
    list
  );
}
