"""2月中旬向け（ひな祭り）：ひな人形をしまう前の湿気チェック（温湿度計）記事の公開スクリプト（2026-12-11 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補：ideas.md 12/11 の優先順で 2/12〜2/18 頃＝飾る前）ので --date が必須。
2027-02-05〜2027-03-05 だけ受け付ける（しまう日＝3月上旬の前に出す。3/6 以降は「しまう前」の検索に間に合わないので出さない）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_hina-shikke-ondo-shitsudokei_feb.py --date 2027-02-15 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_hina-shikke-ondo-shitsudokei_feb.py --date 2027-02-15           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_hina-shikke-ondo-shitsudokei_draft.md → content/posts/hina-shikke-ondo-shitsudokei.md
  （先頭・末尾のメモを消し、date を公開日に）、
  商品枠 thermo-hygrometer「温湿度計 デジタル」（既存の枠。ideas 案の新枠 ondo-shitsudokei は同じキーワードで重複するため作らない。
  KEYWORDS・products.json は登録済みなので書きかえず、make_links を実行してリンクが入っていることだけ確かめる）、
  逆リンク2か所（リンク追加だけなので相手の記事の updated は変えない）：
    1. 窓の断熱シートの記事（mado-danetsu-sheet-chintai-ketsuro）の「## 貼ったあとに効果を確かめる方法」の商品枠の行の直後に空行＋1段落
       （1月の窓用ヒーター・11/30 の大掃除のスクリプトがこの記事に足すのは別の行）
    2. 窓の結露対策の記事（telework-ketsuro-taisaku-roten）のQ「温湿度計の数字はどれも同じくらい正確？」の答えの直後に空行＋1段落
       （窓用ヒーター・大掃除のスクリプトが足すのは別の行）
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "hina-shikke-ondo-shitsudokei"
ALLOWED_DATES = (datetime.date(2027, 2, 5), datetime.date(2027, 3, 5))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "ひな人形をしまう日（3月上旬）の前に出す記事のため 3/5 まで"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_hina-shikke-ondo-shitsudokei_draft.md",
    key="thermo-hygrometer", kw="温湿度計 デジタル", label="温湿度計（デジタル）",
    edits=[
        ("mado-danetsu-sheet-chintai-ketsuro.md",
         "<!-- products: thermo-hygrometer -->",
         "after",
         "\n温湿度計は、季節の物をしまう前の湿気チェックにも使えます。ひな人形をしまう日と場所を湿度の数字で選ぶ手順は[ひな人形をしまう前の湿気チェック](hina-shikke-ondo-shitsudokei.html)にまとめています。"),
        ("telework-ketsuro-taisaku-roten.md",
         "A. 機種によって違います。上の表のとおり、メーカー公式の湿度の精度は ±2%（SwitchBot 温湿度計、25℃・10〜90%RH）の機種もあれば、±5%（ドリテック O-448、50〜80%）の機種もあります。結露の判断に使うなら、仕様に書かれた精度を確認してください。",
         "after",
         "\n温湿度計の電池の持ち（メーカーの表示）と、押し入れなど収納の湿気を比べる使い方は[ひな人形をしまう前の湿気チェック](hina-shikke-ondo-shitsudokei.html)で紹介しています。"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
