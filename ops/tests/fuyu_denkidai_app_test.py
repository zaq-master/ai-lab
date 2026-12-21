#!/usr/bin/env python3
"""冬の電気代 計算ツール（fuyu-denkidai）の点検。実行：python3 ops/tests/fuyu_denkidai_app_test.py
① 機種の値が、出典にしている記事（content/posts/<post>.md）の「同じ行（または同じ表のまわり）」に実際に載っているか
② 計算（支援の値引き・上限・月の自動選択）が手計算と合うか（node）
③ ブラウザで動かして、追加・削除・月の切替・0件・異常な入力で壊れないか（playwright）
公開前は ops/drafts/app_fuyu-denkidai/、公開後は docs/apps/fuyu-denkidai/ を見る。終了コード0＝問題なし"""
import json, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
APP = ROOT / "docs/apps/fuyu-denkidai/index.html"
if not APP.exists():
    APP = ROOT / "ops/drafts/app_fuyu-denkidai/index.html"
s = APP.read_text(encoding="utf-8")
bad = []
data = json.loads(re.search(r'id="data">(.*?)</script>', s, re.S).group(1))
n = 0
for t in data:
    md = (ROOT / f"content/posts/{t['post']}.md").read_text(encoding="utf-8")
    for m in t["models"]:
        n += 1
        code = re.search(r"[A-Z][A-Z0-9]*-[A-Z0-9-]+", m[0]).group(0)
        num = f"{m[1]:g}"
        # 温度段階の行など、型番が同じ行に無い表もあるため、型番の行から前後12行を見る
        lines = md.split("\n")
        near = "\n".join(l for i, l in enumerate(lines) if any(code in x for x in lines[max(0, i - 12):i + 13]))
        if not re.search(rf"(?<![\d.]){re.escape(num)}(?![\d.])", near):
            bad.append(f"① {m[0]} の {num} が {t['post']}.md の型番の近くに無い")
        if not (0 < m[1] < 1500) or m[2] not in "hw":
            bad.append(f"① {m[0]} の値か種類が不正")
matome = (ROOT / "content/posts/fuyu-denkidai-matome.md").read_text(encoding="utf-8")
for row in ("| 2026年12月使用分 | 1円 |", "| 2027年1月使用分 | 4.5円 |", "| 2027年2月使用分 | 4.5円 |"):
    if row not in matome:
        bad.append(f"① 支援の値がまとめ記事と合わない：{row}")

js = re.search(r'<script id="calc-js">(.*?)</script>', s, re.S).group(1) + r"""
const a=require('assert'),C=module.exports,near=(x,y)=>a(Math.abs(x-y)<1e-6,x+' != '+y);
const it=[{w:230,h:5,m:0,days:30},{w:560,h:0,m:20,days:30}]; // 34.5kWh と 5.6kWh
near(C.kwh(it[0]),34.5);near(C.kwh(it[1]),5.6);
let r=C.total(it,31,4.5);near(r.gross,40.1*31);near(r.off,40.1*4.5);near(r.net,40.1*26.5);
near(C.total(it,31,0).net,40.1*31);near(C.total(it,2,4.5).net,0);near(C.total([],31,1).net,0);
near(C.kwh({w:100,h:99,m:99,days:99}),100/1000*24*31);near(C.kwh({w:'x',h:-1,m:'',days:30}),0);
a.deepStrictEqual(C.MONTHS.map(m=>m[2]),[1,4.5,4.5,0]);
a.strictEqual(C.monthNow(new Date('2026-12-31T14:59:00Z')),'2026-12');
a.strictEqual(C.monthNow(new Date('2026-12-31T15:00:00Z')),'2027-01'); // 日本時間の1/1 0:00
a.strictEqual(C.monthNow(new Date('2027-03-01T00:00:00Z')),'none');
"""
p = subprocess.run(["node", "-e", js], capture_output=True, text=True)
if p.returncode:
    bad.append("② " + p.stderr.strip()[:400])

from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 360, "height": 780})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.route("http*://**", lambda r: r.abort())
    pg.goto(APP.as_uri())
    chk = lambda ok, msg: ok or bad.append("③ " + msg)
    rows = lambda: pg.locator("#items .it").count()
    chk(rows() == 3 and pg.locator("#exNote").is_visible(), "最初の例3つと注意書き")
    pg.select_option("#month", "2027-01")
    # 230Wh×5h×30=34.5／30Wh×8h×30=7.2／410W×8h×30=98.4 → 140.1kWh × (31-4.5) = 3,713円
    chk(pg.inner_text("#net") == "約3,713円", "1月の合計 " + pg.inner_text("#net"))
    pg.select_option("#month", "none")
    chk(pg.inner_text("#net") == "約4,343円", "支援なしの合計 " + pg.inner_text("#net"))
    pg.select_option("#month", "2026-12")
    chk(not pg.locator("#own").is_visible() and pg.locator("#modelL").is_visible(), "機種を選ぶときは名前・Wの欄を隠す")
    chk("985W" in "".join(m[4] for t in data for m in t["models"] if len(m) > 4), "EE-FA50 の湯沸かしの注意")
    pg.select_option("#type", str(len(data)))
    chk(pg.locator("#own").is_visible() and not pg.locator("#modelL").is_visible(), "自分の機種では機種欄を隠す")
    pg.click("#add"); chk(rows() == 3, "W数が空なら例を消さない")
    pg.locator("#items .h").first.fill("30"); pg.locator("#items .h").first.blur()
    chk(pg.locator("#items .h").first.input_value() == "24", "範囲外の時間は上限に直す")
    pg.locator("#items .h").first.fill("5"); pg.reload(); pg.select_option("#month", "2026-12")
    pg.select_option("#type", "5"); pg.click("#add")
    chk("追加しました" in pg.inner_text("#done"), "追加の知らせ")
    chk(rows() == 1, "追加すると例が消える")
    chk(not pg.locator("#exNote").is_visible(), "例の注意書きが消える")
    chk(pg.inner_text("#net") == "約168円", "布団乾燥機 5.6kWh×30円 " + pg.inner_text("#net"))
    cnt = 1
    for i, t in enumerate(data):
        pg.select_option("#type", str(i))
        for j in range(len(t["models"])):
            pg.select_option("#model", str(j)); pg.click("#add"); cnt += 1
    chk(rows() == cnt and "NaN" not in pg.inner_text("body"), "全機種を追加")
    chk(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), "横にはみ出す")
    pg.select_option("#type", str(len(data))); pg.click("#add")
    chk(rows() == cnt, "W数が空なら追加しない")
    pg.fill("#ownW", "99999"); pg.click("#add"); chk(rows() == cnt, "大きすぎるWは追加しない")
    pg.fill("#ownName", "<img src=x onerror=alert(1)>"); pg.fill("#ownW", "500"); pg.click("#add")
    chk(rows() == cnt + 1 and pg.locator("#items img").count() == 0, "自分の機種・名前の安全な表示")
    pg.fill("#unit", ""); chk("NaN" not in pg.inner_text("body") and pg.locator("#unitErr").is_visible() and pg.inner_text("#net") == "—", "単価が空なら知らせる")
    pg.fill("#unit", "31"); chk(not pg.locator("#unitErr").is_visible(), "単価を入れたら知らせが消える")
    while rows():
        pg.locator("#items button").first.click()
    chk(pg.inner_text("#net") == "約0円" and pg.locator("#empty").is_visible(), "全部消した表示")
    # 値引き前 − 値引き ＝ 合計 が、画面に出る数字のままで合うか（1台ずつ全機種×支援のある3か月）
    num = lambda x: float(re.sub(r"[^0-9.]", "", x))
    for i, t in enumerate(data):
        pg.select_option("#type", str(i))
        for j in range(len(t["models"])):
            pg.select_option("#model", str(j)); pg.click("#add")
            for mo in ("2026-12", "2027-01", "2027-02"):
                pg.select_option("#month", mo)
                g = num(pg.inner_text("#detail").split("支援")[0]); o = num(pg.inner_text("#detail .off")); v = num(pg.inner_text("#net"))
                chk(abs(g - o - v) < 0.051, f"引き算が合わない {t['models'][j][0]} {mo} {g}-{o}!={v}")
            pg.locator("#items button").first.click()
    # 例を1つ削除したら、残した例は追加しても消えない
    pg.reload(); pg.locator("#items button").first.click(); pg.click("#add")
    chk(rows() == 3, "残した例が追加で消える")
    if errs:
        bad.append("③ JSエラー " + "; ".join(errs))
    b.close()
print(f"機種の値 {n}件を照合（{APP.relative_to(ROOT)}）")
for x in bad:
    print("NG", x)
print("OK" if not bad else f"NG {len(bad)}件")
sys.exit(1 if bad else 0)
