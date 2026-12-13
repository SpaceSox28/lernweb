import { h } from "../util.js";
import { themeButton } from "../theme.js";
import { contentPath } from "../router.js";

const BOOK_SVG = `
<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false">
  <path d="M7 6.5h7.5A3.5 3.5 0 0 1 18 10v16h-7.5A3.5 3.5 0 0 1 7 22.5v-16Z" fill="currentColor" opacity=".55"/>
  <path d="M25 6.5h-7.5A3.5 3.5 0 0 0 14 10v16h7.5a3.5 3.5 0 0 0 3.5-3.5v-16Z" fill="currentColor"/>
</svg>`;

const TABS = [
  ["lesen", "Lesen", "📖"],
  ["ueben", "Üben", "✏️"],
  ["vokabeln", "Vokabeln", "🃏"],
  ["nachschlagen", "Nachschlagen", "🔎"],
];

export function renderTopbar(content, active) {
  const bar = document.getElementById("topbar");
  if (!bar) return;

  const brand = h(
    "a",
    { class: "brand", href: "#/", "aria-label": "Zur Startseite" },
    h("span", { class: "brand-mark", html: BOOK_SVG }),
    h("span", { class: "brand-name" }, "Lernwerk")
  );

  const left = h("div", { class: "topbar-left" }, brand);
  if (content) {
    left.append(
      h("span", { class: "crumb-sep", "aria-hidden": "true" }, "›"),
      h(
        "a",
        { class: "crumb", href: contentPath(content.id, "lesen"), title: content.titel },
        h("span", { class: "crumb-icon", "aria-hidden": "true" }, content.icon),
        h("span", { class: "crumb-title" }, content.titel)
      )
    );
  }

  const tabs = content
    ? h(
        "nav",
        { class: "tabs", "aria-label": "Lernbereiche" },
        TABS.map(([mode, label, icon]) =>
          h(
            "a",
            {
              class: "tab" + (active === mode ? " active" : ""),
              href: contentPath(content.id, mode),
              "aria-current": active === mode ? "page" : null,
            },
            h("span", { class: "tab-icon", "aria-hidden": "true" }, icon),
            h("span", { class: "tab-label" }, label)
          )
        )
      )
    : null;

  bar.replaceChildren(h("div", { class: "topbar-in" }, left, tabs, h("div", { class: "topbar-right" }, themeButton())));
}
