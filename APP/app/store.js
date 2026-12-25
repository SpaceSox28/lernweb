/* Fortschritt und Einstellungen im Browser speichern (localStorage). */

const KEY = "lernwerk.v1";

let cache = null;

function leer() {
  return { version: 1, theme: null, zuletzt: null, inhalte: {} };
}

function laden() {
  try {
    const raw = localStorage.getItem(KEY);
    if (raw) {
      const data = JSON.parse(raw);
      if (data && data.version === 1 && typeof data.inhalte === "object") return data;
    }
  } catch (error) {
    /* localStorage kann blockiert sein – dann eben ohne Speicher. */
  }
  return leer();
}

export function store() {
  if (!cache) cache = laden();
  return cache;
}

export function persist() {
  try {
    localStorage.setItem(KEY, JSON.stringify(store()));
  } catch (error) {
    /* ignorieren */
  }
}

export function contentState(contentId) {
  const data = store();
  if (!data.inhalte[contentId]) {
    data.inhalte[contentId] = { gelesen: {}, fragen: {}, karten: {}, checkliste: {}, letzterAbschnitt: null };
  }
  const state = data.inhalte[contentId];
  state.gelesen ||= {};
  state.fragen ||= {};
  state.karten ||= {};
  state.checkliste ||= {};
  if (state.letzterAbschnitt === undefined) state.letzterAbschnitt = null;
  return state;
}

export function markRead(contentId, abschnittId) {
  const state = contentState(contentId);
  if (!state.gelesen[abschnittId]) {
    state.gelesen[abschnittId] = true;
    state.letzterAbschnitt = abschnittId;
    persist();
  } else if (state.letzterAbschnitt !== abschnittId) {
    state.letzterAbschnitt = abschnittId;
    persist();
  }
}

export function questionState(contentId, questionId) {
  return contentState(contentId).fragen[questionId] || null;
}

export function recordAnswer(contentId, questionId, correct) {
  const state = contentState(contentId);
  const result = state.fragen[questionId] || { versuche: 0, richtig: false };
  result.versuche += 1;
  if (correct) result.richtig = true;
  result.zuletzt = Date.now();
  state.fragen[questionId] = result;
  persist();
  return result;
}

export function cardState(contentId, key) {
  return contentState(contentId).karten[key] || null;
}

export function recordCard(contentId, key, correct) {
  const state = contentState(contentId);
  const result = state.karten[key] || { level: 0, gesehen: 0, richtig: 0, falsch: 0 };
  result.gesehen += 1;
  if (correct) {
    result.level = Math.min(5, (result.level || 0) + 1);
    result.richtig += 1;
  } else {
    result.level = 0;
    result.falsch += 1;
  }
  result.zuletzt = Date.now();
  state.karten[key] = result;
  persist();
  return result;
}

export function toggleCheck(contentId, key) {
  const state = contentState(contentId);
  state.checkliste[key] = !state.checkliste[key];
  persist();
  return state.checkliste[key];
}

export function resetQuestions(contentId) {
  contentState(contentId).fragen = {};
  persist();
}

export function resetCards(contentId) {
  contentState(contentId).karten = {};
  persist();
}

export function setLast(path, label) {
  const data = store();
  data.zuletzt = { path, label, zeit: Date.now() };
  persist();
}

export function getStatus(contentId, content) {
  const state = contentState(contentId);
  const fragen = content.fragen || [];
  const karten = (content.vokabeln || []).flatMap((chapter) => chapter.karten);
  const gelesen = (content.abschnitte || []).filter((section) => state.gelesen[section.id]).length;
  const richtig = fragen.filter((q) => state.fragen[q.id] && state.fragen[q.id].richtig).length;
  const sitzen = karten.filter((card) => state.karten[card.key] && state.karten[card.key].level >= 3).length;
  return {
    gelesen,
    abschnitte: (content.abschnitte || []).length,
    richtig,
    fragen: fragen.length,
    sitzen,
    karten: karten.length,
    prozent: Math.round(
      ((content.abschnitte?.length ? gelesen / content.abschnitte.length : 0) +
        (fragen.length ? richtig / fragen.length : 0) +
        (karten.length ? sitzen / karten.length : 0)) /
        ((content.abschnitte?.length ? 1 : 0) + (fragen.length ? 1 : 0) + (karten.length ? 1 : 0) || 1) *
        100
    ),
  };
}
