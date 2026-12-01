// 楽天スーパーSALE 買いまわり計算（content/posts/rakuten-supersale-point-calculator.md）の検算テスト
// 実行：node ops/tests/supersale_calc.test.js
// 計算はマラソン用ページと同じコード（/* calc-start */〜/* calc-end */）。ずれていないかもここで確かめる
// 追加：2026-12-02 03:00 カルク
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const assert = require("assert");

const root = path.join(__dirname, "../..");
const read = (f) => fs.readFileSync(path.join(root, "content/posts", f), "utf8");
const md = read("rakuten-supersale-point-calculator.md");
const block = (s) => { const m = s.match(/\/\* calc-start \*\/([\s\S]*?)\/\* calc-end \*\//); if (!m) throw new Error("calc-start〜calc-end が見つかりません"); return m[1]; };
const ctx = {};
vm.createContext(ctx);
vm.runInContext(block(md) + "\nthis.calc=marathonCalc;", ctx);
const calc = ctx.calc;
const OPT = { threshold: 1000, maxRate: 10, cap: 7000 }; // 2026年12月 楽天スーパーSALE 公式条件（2026-12-02 照合）

let pass = 0, fail = 0;
function t(name, fn) {
  try { fn(); pass++; console.log("ok   " + name); }
  catch (e) { fail++; console.log("FAIL " + name + "\n     " + e.message); }
}
const shops = (n, amount) => Array.from({ length: n }, () => ({ amount }));

t("計算コードがマラソン用ページと同じ", () => {
  assert.strictEqual(block(md), block(read("rakuten-marathon-point-calculator.md")));
});
t("初期値（条件1,000円・最大10倍・上限7,000pt）がページの入力欄と一致", () => {
  assert.ok(md.includes('id="mth" type="number" value="1000"'));
  assert.ok(md.includes('id="mmax" type="number" value="10"'));
  assert.ok(md.includes('id="mcap" type="number" value="7000"'));
});
t("4ショップ×各3,000円 → 4倍・税抜10,908円・特典327pt（記事の計算例）", () => {
  const r = calc(shops(4, 3000), OPT);
  assert.strictEqual(r.shops, 4); assert.strictEqual(r.rate, 4); assert.strictEqual(r.extraRate, 3);
  assert.strictEqual(r.taxless, 10908); assert.strictEqual(r.points, 327);
  assert.ok(md.includes("合計10,908円") && md.includes("約327ポイント"));
});
t("1ショップだけ（5,000円）→ 1倍・特典0pt", () => {
  const r = calc(shops(1, 5000), OPT);
  assert.strictEqual(r.rate, 1); assert.strictEqual(r.points, 0); assert.strictEqual(r.nextRate, 2);
});
t("3ショップ（1,100円・999円・2,200円）→ 999円は対象外で2倍・税抜3,000円・特典30pt", () => {
  const r = calc([{ amount: 1100 }, { amount: 999 }, { amount: 2200 }], OPT);
  assert.deepStrictEqual(Array.from(r.flags), [true, false, true]);
  assert.strictEqual(r.rate, 2); assert.strictEqual(r.taxless, 3000); assert.strictEqual(r.points, 30);
});
t("12ショップ×各11,000円 → 10倍止まり・計算上10,800pt→上限7,000pt", () => {
  const r = calc(shops(12, 11000), OPT);
  assert.strictEqual(r.rate, 10); assert.strictEqual(r.rawPoints, 10800); assert.strictEqual(r.points, 7000); assert.ok(r.capped);
});
t("早見表の数字（70万・35万・17.5万・10万・約77,778円）", () => {
  const want = { 2: 700000, 3: 350000, 5: 175000, 8: 100000, 10: 77778 };
  for (const k of Object.keys(want)) assert.strictEqual(calc(shops(+k, 1100), OPT).capTaxless, want[k], k + "ショップ");
  for (const s of ["700,000円", "350,000円", "175,000円", "100,000円", "約77,778円"]) assert.ok(md.includes(s), "早見表に " + s);
});
t("非公式・AI運営・PRの表記がある", () => {
  for (const s of ["【PR】", "このツールは非公式です（楽天公式のツールではありません）", "AI（電脳アリス）が運営"]) assert.ok(md.includes(s), s);
});

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
