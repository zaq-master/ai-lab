"""冬の電気代 計算ツール（docs/apps/fuyu-denkidai/）の公開スクリプト（2026-12-21 10時深掘りで作成。会議第8回 決定2）

使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_app_fuyu-denkidai.py     # ツールを docs/apps へ置く＋既存記事11本から内部リンク
  python3 build.py && python3 ops/tests/fuyu_denkidai_app_test.py && python3 ops/tests/content_guard.py \
    && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）
止まる条件（何も書かずに終了）：12/22より前（試しは --allow-early）／公開済み／目印の行が各記事でちょうど1か所でない
記事数は増えない（ツールは記事に数えない）。トップの「無料ツール」の一覧には build.py の TOOLS が自動で出す。
リンクを足すだけなので各記事の updated は変えない。"""
import datetime, pathlib, sys

PUBLISH_DATE = datetime.date(2026, 12, 22)
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "content/posts"
SRC = ROOT / "ops/drafts/app_fuyu-denkidai/index.html"
DST = ROOT / "docs/apps/fuyu-denkidai/index.html"
SLUG = "../apps/fuyu-denkidai/"
A = f"[冬の電気代 計算ツール]({SLUG})"

# (ファイル, 目印の行の書き出し, 目印の行の直後に足す文)。目印は書き出しの一致で1か所
STARTS = [
    ("fuyu-denkidai-matome.md", "このサイトの電気代記事は目安単価31円/kWhで計算しているため、支援の値引きは反映していません。支援がある月の",
     f"\n支援の値引きを入れた金額は、{A}で出せます。使っている家電の機種を選ぶと、12月・1月・2月の目安が並びます。\n"),
    ("hot-carpet-denkidai.md", "- 自分の使用時間・日数で計算したいときは、",
     f"- 上の表の機種を選ぶだけで計算し、支援の値引き（12月〜2月使用分）も入れたいときは{A}が使えます\n"),
    ("foot-heater-electricity-cost.md", "👉 自分の製品の消費電力で計算したいときは、",
     f"\n👉 下の機種別の表にある機種（DF-59を除く）を選んで、この冬の支援の値引きを入れた1ヶ月の目安を出すなら → {A}\n"),
    ("denki-blanket-denkidai-1jikan.md", "- 自分で候補の機種のW数を入れて計算するなら",
     f"- 上の機種を選ぶだけで計算し、この冬の支援の値引きも入れるなら{A}が使えます\n"),
    ("humidifier-electricity-cost-telework.md", "👉 自分の加湿器の消費電力で計算したいときは、",
     f"\n👉 この記事の機種とモードを選んで、この冬の支援の値引きを入れた1ヶ月の目安を出すなら → {A}\n"),
    ("futon-kansouki-denkidai.md", "- 一晩の暖房を並べて比べたいときは",
     f"- 上の機種を選んで、分単位の使用時間と支援の値引きを入れて計算するなら{A}へ\n"),
    ("fuyu-heyaboshi-joshitsuki-denkidai.md", "👉 自分の除湿機の消費電力で計算したいときは、",
     f"\n👉 この記事の機種（CD-H1024を除く）を選んで、この冬の支援の値引きを入れた1ヶ月の目安を出すなら → {A}\n"),
    ("yutanpo-vs-denki-blanket.md", "いろいろな暖房の一晩の電気代を、自分のW数・お湯の量で並べたいときは",
     f"\n充電式の湯たんぽと電気毛布を機種で選び、この冬の支援の値引きを入れた1か月分を出すなら{A}が使えます。\n"),
    ("denkidai-calculator.md", "- 暖房器具どうしを並べて比べるなら →",
     f"- 機種を選ぶだけで計算し、この冬の支援の値引きも入れるなら → {A}\n"),
    # 12/21 16時に追加：ツールに値が入っているのに入口が無かった記事と、支援の話をしている記事
    ("circulator-danbou-denkidai.md", "※1ヶ月の金額は、仕様表の消費電力で**8時間×30日",
     f"\n👉 上の3機種を選んで、時間や日数を変えたり、この冬の支援の値引きを入れたりした1ヶ月の目安を出すなら → {A}\n"),
    ("denki-moufu-kotatsu-denkidai-telework.md", "この冬は政府の電気・ガス料金の支援で、",
     f"\n電気毛布や足元の暖房は、{A}で機種を選ぶと、支援の値引きを入れた1ヶ月の目安が出ます（こたつは入っていません）。\n"),
]


def anchor(f, start):
    hit = [l for l in (P / f).read_text(encoding="utf-8").split("\n") if l.startswith(start)]
    return hit[0] if len(hit) == 1 else None


# 点検（ops/audit/marker_check.py）用の形：(ファイル, 目印の行, 足す文)
EDITS = [(f, anchor(f, a) or a, add) for f, a, add in STARTS]


def main():
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date()
    if today < PUBLISH_DATE and "--allow-early" not in sys.argv:
        sys.exit(f"止めた：今日（日本時間 {today}）は公開日 {PUBLISH_DATE} より前です（試しのときだけ --allow-early）")
    if DST.exists():
        sys.exit("止めた：ツールはもう docs/apps にあります（二重実行）")
    new = {}
    for f, a, add in STARTS:
        t, line = (P / f).read_text(encoding="utf-8"), anchor(f, a)
        if line is None or SLUG in t:
            sys.exit(f"止めた：{f} の目印の行が1か所ではない（またはリンク済み）")
        new[f] = t.replace(line + "\n", line + "\n" + add, 1)
        if new[f] == t:
            sys.exit(f"止めた：{f} に差し込めない")
    for f, t in new.items():
        (P / f).write_text(t, encoding="utf-8")
    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_text(SRC.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"OK：ツール1つ＋内部リンク{len(new)}本。次は build.py と点検")


if __name__ == "__main__":
    main()
