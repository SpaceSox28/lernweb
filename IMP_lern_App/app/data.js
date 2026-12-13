/* Inhalte laden, prüfen und für die Oberfläche vorbereiten. */

import { hash } from "./util.js";

let cache = null;

export async function loadInhalte() {
  if (cache) return cache;

  let index;
  try {
    const response = await fetch("content/index.json", { cache: "no-store" });
    if (!response.ok) throw new Error(`Inhaltsliste nicht gefunden (HTTP ${response.status}).`);
    index = await response.json();
  } catch (error) {
    throw new Error(
      "Die Inhaltsliste content/index.json konnte nicht geladen werden. " +
        "Bitte die Website über Start.command bzw. „python3 serve.py“ öffnen."
    );
  }

  const eintraege = Array.isArray(index.inhalte) ? index.inhalte : [];
  const results = await Promise.allSettled(
    eintraege.map(async (eintrag) => {
      const response = await fetch(`content/${encodeURIComponent(eintrag.datei)}`, { cache: "no-store" });
      if (!response.ok) throw new Error(`${eintrag.datei}: HTTP ${response.status}`);
      return normalize(await response.json(), eintrag);
    })
  );

  const inhalte = [];
  const fehler = [];
  results.forEach((result, i) => {
    if (result.status === "fulfilled") inhalte.push(result.value);
    else fehler.push(eintraege[i] ? eintraege[i].datei : "unbekannte Datei");
  });

  if (!inhalte.length) {
    throw new Error(
      eintraege.length
        ? `Keine Inhaltsdatei konnte gelesen werden (${fehler.join(", ")}).`
        : "Im Ordner content/ liegt noch keine Inhaltsdatei."
    );
  }

  inhalte.sort(
    (a, b) =>
      (b.prioritaet || 0) - (a.prioritaet || 0) ||
      String(a.titel).localeCompare(String(b.titel), "de")
  );

  cache = { inhalte, fehler };
  return cache;
}

function normalize(data, eintrag) {
  const id = String(data.id || eintrag.id || eintrag.datei.replace(/\.json$/i, ""));
  const content = {
    id,
    titel: data.titel || eintrag.titel || id,
    untertitel: data.untertitel || eintrag.untertitel || "",
    fach: data.fach || eintrag.fach || "",
    icon: data.icon || eintrag.icon || "📘",
    farbe: data.farbe || eintrag.farbe || "#2563eb",
    prioritaet: Number.isFinite(Number(data.prioritaet)) ? Number(data.prioritaet) : 0,
    abschnitte: [],
    fragen: [],
    vokabeln: [],
    formeln: Array.isArray(data.formeln) ? data.formeln : [],
    quellen: Array.isArray(data.quellen) ? data.quellen : [],
  };

  const sections = Array.isArray(data.abschnitte) ? data.abschnitte : [];
  const usedSections = new Set();
  content.abschnitte = sections.map((section, i) => {
    let sectionId = String(section.id || `abschnitt-${i + 1}`);
    while (usedSections.has(sectionId)) sectionId += "-x";
    usedSections.add(sectionId);
    return {
      id: sectionId,
      nr: section.nr || "",
      titel: section.titel || `Abschnitt ${i + 1}`,
      bloecke: Array.isArray(section.bloecke) ? section.bloecke : [],
    };
  });

  const usedQuestions = new Set();
  content.fragen = (Array.isArray(data.fragen) ? data.fragen : []).map((question, i) => {
    let questionId = String(question.id || `q${i + 1}`);
    while (usedQuestions.has(questionId)) questionId += "-x";
    usedQuestions.add(questionId);

    let richtig = [];
    if (Array.isArray(question.richtig)) richtig = question.richtig.map(Number);
    else if (typeof question.richtig === "number") richtig = [question.richtig];

    let loesungen = [];
    if (Array.isArray(question.loesungen)) loesungen = question.loesungen;
    else if (question.loesung !== undefined) loesungen = [question.loesung];

    return {
      ...question,
      id: questionId,
      typ: question.typ || "single",
      frage: question.frage || question.text || "",
      schwierigkeit: [1, 2, 3].includes(Number(question.schwierigkeit)) ? Number(question.schwierigkeit) : 1,
      thema: question.thema || content.fach || "Allgemein",
      optionen: Array.isArray(question.optionen) ? question.optionen : [],
      richtig,
      loesungen,
      abschnitt: question.abschnitt ? String(question.abschnitt) : null,
    };
  });

  const usedKeys = new Set();
  content.vokabeln = (Array.isArray(data.vokabeln) ? data.vokabeln : [])
    .map((chapter, ci) => {
      const kapitel = chapter.kapitel || `Kapitel ${ci + 1}`;
      return {
        id: String(chapter.id || `k${ci + 1}`),
        kapitel,
        beschreibung: chapter.beschreibung || "",
        karten: (Array.isArray(chapter.karten) ? chapter.karten : []).map((card) => {
          let key = String(card.key || hash(`${kapitel}|${card.vorne}`));
          while (usedKeys.has(key)) key += "-x";
          usedKeys.add(key);
          return {
            ...card,
            key,
            vorne: card.vorne == null ? "" : String(card.vorne),
            hinten: card.hinten == null ? "" : String(card.hinten),
            beispiel: card.beispiel || "",
            hinweis: card.hinweis || "",
            kapitel,
            chId: String(chapter.id || `k${ci + 1}`),
          };
        }),
      };
    })
    .filter((chapter) => chapter.karten.length);

  content.kartenGesamt = content.vokabeln.reduce((sum, chapter) => sum + chapter.karten.length, 0);

  return content;
}

export function flatCards(content) {
  return (content.vokabeln || []).flatMap((chapter) => chapter.karten);
}

export function findSection(content, sectionId) {
  if (!sectionId) return null;
  return content.abschnitte.find((section) => section.id === sectionId) || null;
}

export function questionsForSection(content, sectionId) {
  return content.fragen.filter((question) => question.abschnitt === sectionId);
}

export function topics(content) {
  return [...new Set(content.fragen.map((question) => question.thema).filter(Boolean))].sort((a, b) =>
    a.localeCompare(b, "de")
  );
}
