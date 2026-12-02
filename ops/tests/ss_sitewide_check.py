#!/usr/bin/env python3
"""楽天スーパーSALE 全ページ切り替えチェック（2026-12-03 03:00 ペンネ作成。ss_flow_check.py の全ページ版）

作業用コピーで build.py の時刻（jst_now / jst_today）を固定してビルドし、docs/ の全HTMLを検査する。リポジトリは変えない。
使い方: python3 ops/tests/ss_sitewide_check.py <作業用フォルダ> [--json 結果.json]
  時刻と「公開スクリプトを先に当てるか」は SCENARIOS で決める。

検査項目
  bar    各記事の冒頭のセール1行（p.sale-bar）：開催中だけ出る／最終日（12/10 0:00〜）は「最終日」／特集ページ自身には出ない
  top    トップの期間限定枠の見出し
  link   サイト内リンク切れ（docs 内の相対リンク・base_url の絶対リンク）
  btn    楽天ボタン（af.moshimo.com のリンク）の数：最初の時刻と比べて減ったページ
  pr     楽天ボタンのあるページに【PR】表記があるか（無ければ「PR」「広告」のどちらかがあるかも見る）
  live   終了後（12/11 02:00〜）と開始前に「開催中」の文字が残るページ
  calc   買いまわり計算ページへのリンク数（トップ・特集）
終了コード：NG 0件なら0、あれば1。
"""
import datetime, json, pathlib, re, shutil, subprocess, sys
from urllib.parse import urlparse, unquote
from bs4 import BeautifulSoup

SRC = pathlib.Path(__file__).resolve().parents[2]
START, END = datetime.datetime(2026, 12, 4, 20, 0), datetime.datetime(2026, 12, 11, 1, 59, 59)
LAST_DAY = datetime.datetime(2026, 12, 10, 0, 0)
FEATURE = "posts/rakuten-supersale-fuyu-memo.html"
CALC = "posts/rakuten-supersale-point-calculator.html"
KISEI = ["ops/drafts/publish_kisei_2026-12-08.py", "--allow-early"]
NENGA = ["ops/drafts/publish_nenga_2026-12-10.py", "--allow-early"]
# (時刻, ビルド前に当てる公開スクリプト)
SCENARIOS = [
    ("2026-12-04T19:59", []),
    ("2026-12-04T20:06", []),
    ("2026-12-08T11:06", [KISEI]),
    ("2026-12-10T00:06", [KISEI]),
    ("2026-12-10T11:06", [KISEI, NENGA]),
    ("2026-12-11T01:58", [KISEI, NENGA]),
    ("2026-12-11T02:06", [KISEI, NENGA]),
]
CFG = json.loads((SRC / "config.json").read_text(encoding="utf-8"))
BASE = CFG["base_url"].rstrip("/")


def prepare(work):
    """作業用コピーを元のリポジトリと同じ状態に戻す（.git は初回だけハードリンクで複製。元の .git は書きかえない）"""
    work.mkdir(parents=True, exist_ok=True)
    skip = {".git", "media", "music", "side"}  # ビルドに使わない大きいフォルダは写さない
    for x in work.iterdir():
        if x.name != ".git":
            shutil.rmtree(x) if x.is_dir() else x.unlink()
    for x in SRC.iterdir():
        if x.name in skip:
            continue
        if x.is_dir():
            shutil.copytree(x, work / x.name, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copy2(x, work / x.name)
    if not (work / ".git").exists():
        subprocess.run(["cp", "-al", str(SRC / ".git"), str(work / ".git")], check=True)


RUNNER = r"""
import sys, datetime
sys.path.insert(0, sys.argv[1])
import build as b
t = datetime.datetime.fromisoformat(sys.argv[2])
b.jst_now = lambda: t
b.jst_today = lambda: t.date()
b._UNSHALLOW_TRIED.append(1)   # 作業用コピーでネットから履歴を取りに行かない
b.main()
"""


def build(work, t, scripts):
    for s in scripts:
        r = subprocess.run([sys.executable, *s], cwd=work, capture_output=True, text=True)
        if r.returncode:
            raise SystemExit(f"公開スクリプト失敗 {s[0]}: {r.stdout[-400:]} {r.stderr[-400:]}")
    r = subprocess.run([sys.executable, "-c", RUNNER, str(work), t], cwd=work, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"build 失敗 {t}: {r.stderr[-800:]}")


def resolve(docs, rel, href):
    href = href.strip()
    if not href or href.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
        return None
    u = urlparse(href)
    if u.scheme in ("http", "https"):
        if not (href + "/").startswith(BASE + "/"):
            return None
        path = unquote(u.path)[len(urlparse(BASE).path):].lstrip("/")
    elif href.startswith("/"):
        return ("abs", href)
    else:
        parts = []
        for x in pathlib.PurePosixPath(pathlib.PurePosixPath(rel).parent, unquote(u.path)).parts:
            if x == "..":
                if parts: parts.pop()
            elif x != ".":
                parts.append(x)
        path = "/".join(parts)
    p = docs / path
    if path == "" or path.endswith("/") or p.is_dir():
        p = p / "index.html"
    return p


def scan(work):
    docs = work / "docs"
    out = {}
    for f in sorted(docs.rglob("*.html")):
        rel = f.relative_to(docs).as_posix()
        if rel.startswith("sns/") or rel.endswith(".src.html"):
            continue
        soup = BeautifulSoup(f.read_text(encoding="utf-8"), "html.parser")
        bar = soup.select_one("p.sale-bar")
        broken = []
        for a in soup.find_all("a", href=True):
            tgt = resolve(docs, rel, a["href"])
            if isinstance(tgt, tuple) or (isinstance(tgt, pathlib.Path) and not tgt.exists()):
                broken.append(a["href"])
        for s in soup(["script", "style"]):
            s.decompose()
        txt = soup.get_text(" ")
        hub = soup.select_one("section.hub a.hub-main b")
        raw = f.read_text(encoding="utf-8")
        out[rel] = {
            "bar": bar.get_text(" ", strip=True) if bar else "",
            "bar_href": bar.find("a")["href"] if bar else "",
            "btn": len(re.findall(r'href="[^"]*af\.moshimo\.com', raw)),
            "pr_strict": "【PR】" in txt,
            "pr_loose": bool(re.search(r"PR|広告", txt)),
            "live": [m.group(0) for m in re.finditer(r".{0,25}開催中.{0,15}", txt)],
            "broken": broken,
            "hub": hub.get_text(strip=True) if (rel == "index.html" and hub) else "",
            "calc": len(re.findall(r'href="[^"]*rakuten-supersale-point-calculator\.html', raw)),
        }
    return out


def judge(t, pages, base_btn):
    now = datetime.datetime.fromisoformat(t)
    on = START <= now <= END
    last = on and now >= LAST_DAY
    ng, info = [], {}
    posts = [r for r in pages if r.startswith("posts/")]
    with_bar = [r for r in posts if pages[r]["bar"]]
    info["記事数"] = len(posts)
    info["sale_bar あり"] = len(with_bar)
    for r in posts:
        b = pages[r]["bar"]
        if r == FEATURE:
            if b: ng.append(("bar", r, "特集ページ自身に sale_bar が出ている"))
            continue
        if on and not b: ng.append(("bar", r, "開催中なのに sale_bar が無い"))
        if not on and b: ng.append(("bar", r, f"開催期間外なのに sale_bar: {b[:30]}"))
        if b and last and "最終日" not in b: ng.append(("bar", r, f"最終日なのに「最終日」表示でない: {b[:30]}"))
        if b and not last and "最終日" in b: ng.append(("bar", r, f"最終日前なのに「最終日」: {b[:30]}"))
        if b and pages[r]["bar_href"] != FEATURE.split("/")[-1]: ng.append(("bar", r, f"sale_bar のリンク先が {pages[r]['bar_href']}"))
    for r in [x for x in pages if x not in posts]:
        if pages[r]["bar"]: ng.append(("bar", r, "記事以外に sale_bar"))
    info["トップ期間限定枠"] = pages.get("index.html", {}).get("hub", "")
    info["トップ→計算"] = pages.get("index.html", {}).get("calc", 0)
    info["特集→計算"] = pages.get(FEATURE, {}).get("calc", 0)
    br = {r: p["broken"] for r, p in pages.items() if p["broken"]}
    info["リンク切れ"] = sum(len(v) for v in br.values())
    for r, v in br.items():
        ng.append(("link", r, "リンク切れ: " + ", ".join(sorted(set(v))[:4])))
    info["楽天ボタン合計"] = sum(p["btn"] for p in pages.values())
    info["楽天ボタンのあるページ"] = sum(1 for p in pages.values() if p["btn"])
    changes = []
    for r, p in pages.items():
        if r in base_btn and p["btn"] != base_btn[r]:
            changes.append((r, base_btn[r], p["btn"]))
            if p["btn"] < base_btn[r]:
                ng.append(("btn", r, f"楽天ボタン {base_btn[r]}→{p['btn']} に減少"))
    newp = [(r, p["btn"]) for r, p in pages.items() if r not in base_btn]
    info["ボタン増減"] = changes
    info["新しいページ"] = newp
    nopr = []
    for r, p in pages.items():
        if p["btn"] and not p["pr_strict"]:
            nopr.append(r)
            if not p["pr_loose"]:
                ng.append(("pr", r, "楽天ボタンがあるのに PR/広告 表記なし"))
    info["【PR】なし（PR/広告はあり）"] = [r for r in nopr if pages[r]["pr_loose"]]
    live = {r: p["live"] for r, p in pages.items() if p["live"]}
    info["「開催中」があるページ"] = len(live)
    if not on:
        for r, v in live.items():
            ng.append(("live", r, "開催期間外に「開催中」: " + " / ".join(x.strip() for x in v[:2])))
    return ng, info, live


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    work = pathlib.Path(sys.argv[1]).resolve()
    if work == SRC or SRC in work.parents:
        raise SystemExit("作業用フォルダはリポジトリの外にしてください")
    md = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    base_btn, results = None, []
    for t, scripts in SCENARIOS:
        prepare(work)
        build(work, t, scripts)
        pages = scan(work)
        if base_btn is None:
            base_btn = {r: p["btn"] for r, p in pages.items()}
        ng, info, live = judge(t, pages, base_btn)
        label = t + (" ＋" + "・".join(pathlib.Path(s[0]).stem.split("_")[1] for s in scripts) if scripts else "")
        results.append((label, ng, info, live))
        print(f"=== {label}  NG {len(ng)}")
        for k, v in info.items():
            print(f"  {k}: {v}")
        for x in ng[:30]:
            print("  NG", *x)
    if md:
        pathlib.Path(md).write_text(json.dumps([[l, n, i, lv] for l, n, i, lv in results], ensure_ascii=False, indent=1),
                                    encoding="utf-8")
    sys.exit(1 if any(r[1] for r in results) else 0)


if __name__ == "__main__":
    main()
