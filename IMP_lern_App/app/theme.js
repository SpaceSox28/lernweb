/* Hell/Dunkel-Umschaltung. */

import { store, persist } from "./store.js";

export function currentTheme() {
  const set = document.documentElement.dataset.theme;
  if (set === "dark" || set === "light") return set;
  return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

export function toggleTheme() {
  const next = currentTheme() === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = next;
  store().theme = next;
  persist();
  document.querySelectorAll("[data-theme-toggle]").forEach(updateButton);
  window.dispatchEvent(new CustomEvent("lernwerk:theme", { detail: next }));
}

export function updateButton(button) {
  const dark = currentTheme() === "dark";
  button.textContent = dark ? "☀" : "☾";
  button.setAttribute("aria-label", dark ? "Zum hellen Design wechseln" : "Zum dunklen Design wechseln");
  button.title = dark ? "Hell" : "Dunkel";
}

export function themeButton() {
  const button = document.createElement("button");
  button.type = "button";
  button.className = "icon-btn theme-btn";
  button.dataset.themeToggle = "";
  button.addEventListener("click", toggleTheme);
  updateButton(button);
  return button;
}
