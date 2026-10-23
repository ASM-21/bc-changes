// Viewer for bc-changes. Reads only files from this site's own origin:
// the repository is served as a whole, and the site lives in site/, so data
// paths get the prefix "../". Nothing is sent anywhere.
import { compareVersions, describeEntity, esc, parseJsonl, search } from "./lib.js";

const ROOT = "../";
const REGIONS = ["en", "jp", "kr", "tw"];
const ROWS_SHOWN = 200;

async function getJson(path) {
  const res = await fetch(ROOT + path);
  if (!res.ok) throw new Error(`${path}: HTTP ${res.status}`);
  return res.json();
}

async function getText(path) {
  const res = await fetch(ROOT + path);
  if (!res.ok) throw new Error(`${path}: HTTP ${res.status}`);
  return res.text();
}

function table(headers, rows) {
  if (!rows.length) return "";
  const head = headers.map((h) => `<th scope="col">${esc(h)}</th>`).join("");
  const body = rows.map((r) => `<tr>${r.map((c) => `<td>${c}</td>`).join("")}</tr>`).join("");
  return `<div class="scroll"><table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table></div>`;
}

const code = (v) => (v === null || v === undefined ? "(none)" : `<code>${esc(v)}</code>`);
const name = (v) => (v ? esc(v) : "(no name)");

function contentHtml(c) {
  let out = "";
  const units = c.units_added.map((u) => [esc(u.unit_id), name(u.name), esc(u.evidence.join("; "))]);
  if (units.length) out += `<h3>New units</h3>${table(["unit_id", "Name (form 0)", "Evidence"], units)}`;
  const forms = c.forms_added.map((f) => [esc(f.unit_id), esc(f.form), name(f.name)]);
  if (forms.length) out += `<h3>New forms of existing units</h3>${table(["unit_id", "form", "Name"], forms)}`;
  const enemies = c.enemies_added.map((e) => [esc(e.enemy_id), name(e.name), e.placeholder ? "yes" : "no"]);
  if (enemies.length) out += `<h3>New enemies</h3>${table(["enemy_id", "Name", "Placeholder row"], enemies)}`;
  const filled = c.placeholders_filled.map((e) => [esc(e.enemy_id), name(e.name)]);
  if (filled.length) out += `<h3>Placeholder enemy rows filled</h3>${table(["enemy_id", "Name"], filled)}`;
  return out || "<p>No new or removed units or enemies.</p>";
}

async function showReport(entry) {
  const el = document.getElementById("report");
  if (entry.status !== "published") {
    el.innerHTML = `<p>This pair is ${esc(entry.status)}: ${esc(entry.reasons.join("; "))}</p>`;
    return;
  }
  el.innerHTML = "<p>Loading…</p>";
  const r = await getJson(entry.json_path);
  const s = r.summary;
  const names = r.names
    ? `Names: bc-dataset names table, ${esc(r.names.region)} ${esc(r.names.game_version)} (registry ${esc(r.names.registry_status)}, label ${esc(r.names.verification)}).`
    : "No names for this region.";
  const files = r.files.filter((f) => f.detail_paths.length);
  el.innerHTML = `
    <p>${esc(r.region.toUpperCase())} ${esc(r.from.game_version)} (commit <code>${esc((r.from.commit || "").slice(0, 7))}</code>, uploaded ${esc((r.from.commit_date_utc || "").slice(0, 10))})
    to ${esc(r.to.game_version)} (commit <code>${esc((r.to.commit || "").slice(0, 7))}</code>, uploaded ${esc((r.to.commit_date_utc || "").slice(0, 10))}).
    Upload dates are not release dates. <a href="${ROOT}${esc(entry.md_path)}">Markdown report</a>.</p>
    <p class="note">Raw data diff (basis: derived). ${r.labels.confirmed_columns === 0 ? "No column meaning is confirmed yet, so every column is shown as col_N and direction is unknown." : "Named columns are confirmed; col_N columns are not, and their direction is unknown."} ${names}</p>
    ${table(["Count", "Value"], [
      ["Files added / removed / changed", `${s.files_added} / ${s.files_removed} / ${s.files_changed}`],
      ["Rows added / removed (row-keyed files)", `${s.rows_added} / ${s.rows_removed}`],
      ["Values changed", String(s.cells_changed)],
      ["Values in appended columns", String(s.appended_values)],
      ["Changed runs of rows (list files)", String(s.hunks)],
    ])}
    ${contentHtml(r.content)}
    <h3>Values by file</h3>
    <form class="controls" id="file-pick"><label>File <select id="file">${files
      .map((f, i) => `<option value="${i}">${esc(f.file)} (${f.counts.cells} values, ${f.counts.rows_added} rows added, ${f.counts.hunks} runs)</option>`)
      .join("")}</select></label><button type="submit">Show values</button></form>
    <div id="detail"></div>`;
  const form = document.getElementById("file-pick");
  if (!files.length) { form.hidden = true; return; }
  form.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const f = files[Number(document.getElementById("file").value)];
    const out = document.getElementById("detail");
    out.innerHTML = "<p>Loading…</p>";
    const texts = await Promise.all(f.detail_paths.map(getText));
    const recs = texts.flatMap(parseJsonl);
    const rows = recs.slice(0, ROWS_SHOWN).map((x) => {
      if (x.record === "cell") return [esc(x.row_index), esc(describeEntity(x.entity)), esc(x.column), code(x.old), code(x.new), esc(x.direction)];
      if (x.record === "hunk") return [`${x.old_start}+${x.old_count}`, "", "run", `${x.old_count} rows`, `${x.new_count} rows`, ""];
      return [esc(x.row_index), esc(describeEntity(x.entity)), esc(x.record.replace("_", " ")), "", code(x.values.join(",")), ""];
    });
    const more = recs.length > ROWS_SHOWN ? `<p>${recs.length - ROWS_SHOWN} more records are in the detail files.</p>` : "";
    out.innerHTML = table(["Row", "Entity", "Column or change", "Old", "New", "Direction"], rows) + more;
  });
}

async function main() {
  const index = await getJson("changes/index.json");
  const pairs = index.pairs.slice().sort((a, b) => compareVersions(a.from_version, b.from_version));
  const regionSel = document.getElementById("region");
  const pairSel = document.getElementById("pair");
  const present = REGIONS.filter((r) => pairs.some((p) => p.region === r));
  regionSel.innerHTML = present.map((r) => `<option value="${r}">${r.toUpperCase()}</option>`).join("");
  const fillPairs = () => {
    const list = pairs.filter((p) => p.region === regionSel.value).reverse();
    pairSel.innerHTML = list.map((p, i) => `<option value="${i}">${esc(p.from_version)} to ${esc(p.to_version)}${p.status === "published" ? "" : ` (${esc(p.status)})`}</option>`).join("");
    pairSel.onchange = () => showReport(list[Number(pairSel.value)]).catch(fail);
    if (list.length) showReport(list[0]).catch(fail);
  };
  regionSel.onchange = fillPairs;
  document.getElementById("viewer").hidden = present.length === 0;
  fillPairs();

  const searchSel = document.getElementById("search-region");
  searchSel.innerHTML = present.map((r) => `<option value="${r}">${r.toUpperCase()}</option>`).join("");
  document.getElementById("search").hidden = present.length === 0;
  const cache = {};
  document.getElementById("find").addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const region = searchSel.value;
    cache[region] ??= await Promise.all([
      getJson(`labels/names/${region}.json`).catch(() => null),
      getJson(`changes/${region}/entities.json`).catch(() => null),
    ]);
    const [names, entities] = cache[region];
    const hits = search(document.getElementById("query").value, names, entities);
    const rows = hits.map((h) => [esc(h.type), esc(h.id), name(h.name),
      h.pairs.length ? h.pairs.map((p) => `<a href="${ROOT}changes/${region}/${esc(p)}.md">${esc(p.replace("__", " to "))}</a>`).join(", ") : "no listed change"]);
    document.getElementById("results").innerHTML = rows.length
      ? table(["Type", "ID", "Name", "Version pairs with a listed change"], rows)
      : "<p>No match.</p>";
  });
}

function fail(err) {
  document.getElementById("report").innerHTML = `<p>Could not load data: ${esc(err.message)}. The lists below still work.</p>`;
}

main().catch(fail);
