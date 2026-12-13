/* Hash-Routing: #/i/<inhalt>/<modus>[/<abschnitt>] */

export function parseRoute() {
  const raw = location.hash.replace(/^#/, "");
  const parts = raw.split("/").filter(Boolean).map((part) => {
    try {
      return decodeURIComponent(part);
    } catch (error) {
      return part;
    }
  });

  if (!parts.length) return { name: "home" };

  if (parts[0] === "i" && parts[1]) {
    const modus = ["lesen", "ueben", "vokabeln", "nachschlagen"].includes(parts[2]) ? parts[2] : "lesen";
    return { name: modus, id: parts[1], section: parts[3] || null };
  }

  return { name: "home" };
}

export function go(path) {
  if (location.hash === path) {
    window.dispatchEvent(new HashChangeEvent("hashchange"));
  } else {
    location.hash = path;
  }
}

export function contentPath(contentId, mode = "lesen", section = null) {
  return `#/i/${encodeURIComponent(contentId)}/${mode}${section ? `/${encodeURIComponent(section)}` : ""}`;
}

export function onRoute(handler) {
  window.addEventListener("hashchange", handler);
  handler();
}
