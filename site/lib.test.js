// Tests for site/lib.js on SYNTHETIC data only (CLAUDE.md A5).
import { test } from "node:test";
import assert from "node:assert/strict";
import { compareVersions, describeEntity, esc, parseJsonl, search } from "./lib.js";

test("versions compare as integer tuples", () => {
  assert.ok(compareVersions("1.10.0", "1.9.0") > 0);
  assert.equal(compareVersions("1.0", "1.0.0"), 0);
});

test("escape", () => {
  assert.equal(esc('<a href="x">&'), "&lt;a href=&quot;x&quot;&gt;&amp;");
});

test("jsonl skips header", () => {
  const text = '{"record":"header","schema_version":"1.0.0"}\n{"record":"cell","n":1}\n';
  assert.deepEqual(parseJsonl(text), [{ record: "cell", n: 1 }]);
});

test("entity text", () => {
  assert.equal(describeEntity({ type: "unit_form", unit_id: 1, form: 2, name: "SYNTHETIC" }),
    "unit 1 form 2 (SYNTHETIC)");
  assert.equal(describeEntity({ type: "enemy", enemy_id: 3, name: null }), "enemy 3");
  assert.equal(describeEntity(null), "");
  assert.equal(describeEntity({ type: "unit_row", unit_id: 830, form: null, name: "SYNTHETIC",
    stand_in: false }), "unit 830 (SYNTHETIC), not a listed form");
  assert.equal(describeEntity({ type: "unit_form", unit_id: 788, form: 0, name: null,
    stand_in: true }), "unit 788 form 0, stand-in");
});

test("search by id and by name", () => {
  const names = { units: { 1: ["SYNTHETIC Alpha", null], 2: [null, "SYNTHETIC Beta"] },
    enemies: { 1: "SYNTHETIC Gamma" } };
  const entities = { units: { 1: ["1.0.0__1.1.0"] }, enemies: {} };
  const byId = search("1", names, entities);
  assert.deepEqual(byId.map((r) => [r.type, r.id]), [["unit", 1], ["enemy", 1]]);
  assert.deepEqual(byId[0].pairs, ["1.0.0__1.1.0"]);
  assert.deepEqual(search("enemy 1", names, entities).map((r) => r.type), ["enemy"]);
  assert.deepEqual(search("beta", names, entities).map((r) => [r.type, r.id, r.name]),
    [["unit", 2, "SYNTHETIC Beta"]]);
  assert.deepEqual(search("  ", names, entities), []);
});
