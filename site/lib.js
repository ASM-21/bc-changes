// Pure helpers for the viewer, tested with node --test (site/lib.test.js).
// Data paths are relative to the repository root; the site lives in site/,
// so the viewer prefixes "../" (same origin only).

/** Escape text for HTML. */
export function esc(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

/** Compare version strings as integer tuples ("1.10.0" after "1.9.0"). */
export function compareVersions(a, b) {
  const pa = a.split(".").map(Number);
  const pb = b.split(".").map(Number);
  for (let i = 0; i < Math.max(pa.length, pb.length); i += 1) {
    const d = (pa[i] ?? 0) - (pb[i] ?? 0);
    if (d !== 0) return d;
  }
  return 0;
}

/** Parse JSONL text into records, skipping the header line. */
export function parseJsonl(text) {
  return text
    .split("\n")
    .filter((line) => line.trim() !== "")
    .map((line) => JSON.parse(line))
    .filter((rec) => rec.record !== "header");
}

/** Short text for an entity, matching the Markdown reports. */
export function describeEntity(entity) {
  if (!entity) return "";
  let text;
  if (entity.type === "enemy") text = `enemy ${entity.enemy_id}`;
  else if (entity.type === "unit_form") text = `unit ${entity.unit_id} form ${entity.form}`;
  else text = `unit ${entity.unit_id}`;
  if (entity.name) text = `${text} (${entity.name})`;
  // A row above the unit's form count is not a listed form; a stand-in repeats the Cat's
  // values (DECISIONS D73, D74). Same wording as the Markdown reports.
  if (entity.type === "unit_row") text += ", not a listed form";
  if (entity.stand_in) text += ", stand-in";
  return text;
}

/**
 * Search a region's names and entity index.
 * query: "unit 42", "enemy 7", a bare number (matches unit_id and enemy_id),
 * or text (case-insensitive substring of a name).
 * Returns [{type, id, name, pairs}] sorted by type then id, at most `limit`.
 */
export function search(query, names, entities, limit = 50) {
  const q = query.trim().toLowerCase();
  if (!q) return [];
  const out = [];
  const units = names?.units ?? {};
  const enemies = names?.enemies ?? {};
  const idMatch = q.match(/^(unit|enemy)?\s*(\d+)$/);
  const add = (type, id) => {
    const key = String(id);
    const name = type === "unit" ? (units[key]?.find((n) => n) ?? null) : (enemies[key] ?? null);
    const pairs = (type === "unit" ? entities?.units : entities?.enemies)?.[key] ?? [];
    out.push({ type, id: Number(id), name, pairs });
  };
  if (idMatch) {
    const id = idMatch[2];
    if (idMatch[1] !== "enemy") add("unit", id);
    if (idMatch[1] !== "unit") add("enemy", id);
  } else {
    for (const [id, forms] of Object.entries(units)) {
      if (forms.some((n) => n && n.toLowerCase().includes(q))) add("unit", id);
    }
    for (const [id, name] of Object.entries(enemies)) {
      if (name.toLowerCase().includes(q)) add("enemy", id);
    }
  }
  out.sort((a, b) => (a.type === b.type ? a.id - b.id : a.type < b.type ? 1 : -1));
  return out.slice(0, limit);
}
