"""2〜3月向け（新生活・通学通勤の準備）：電動アシスト自転車の充電1回の電気代 記事の公開スクリプト（2026-12-10 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補は手順書 ops/drafts/publish_steps_2027-02_feb3.md の「新2本」）ので --date が必須。
2027-02-01〜2027-03-31 だけ受け付ける（通学・通勤の準備の時期。4月の新年度モデルに切り替わる前に出す）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_e-assist-bike-juden-denkidai_feb.py --date 2027-02-10 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_e-assist-bike-juden-denkidai_feb.py --date 2027-02-10           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_e-assist-bike-juden-denkidai_draft.md → content/posts/e-assist-bike-juden-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 assist-jitensha「電動アシスト自転車」（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行）、
  条件つきの1行：一人暮らしの家電の記事（hitorigurashi-kaden-denkidai）が content/posts にあれば関連記事に1行足す（無ければ何もしない）、
  逆リンク1か所：電熱ベストの記事（dennetsu-vest-battery-jikan-denkidai）の「## 充電1回の電気代はいくら？」の節の
  「参考に、消費電力160Wの足元パネルヒーター…」の段落の直後に空行＋1段落
  （リンク追加だけなので相手の記事の updated は変えない。12月・1月・2月のスクリプトはこの記事を触らない）。
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "e-assist-bike-juden-denkidai"
ALLOWED_DATES = (datetime.date(2027, 2, 1), datetime.date(2027, 3, 31))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "通学・通勤の準備の時期（2月〜3月）だけ。4月以降は新年度モデルで表の機種が変わりうるため"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_e-assist-bike-juden-denkidai_draft.md",
    key="assist-jitensha", kw="電動アシスト自転車", label="電動アシスト自転車",
    cond=[
        ("hitorigurashi-kaden-denkidai", None, None,
         "- [一人暮らしの家電、電気代は1か月いくら？](hitorigurashi-kaden-denkidai.html)"),
    ],
    edits=[
        ("dennetsu-vest-battery-jikan-denkidai.md",
         "参考に、消費電力160Wの足元パネルヒーターを8時間使うと **160W ÷ 1000 × 8h × 31円 ＝ 約40円**。同じ8時間を10Wの電熱ベストで過ごすと、電力そのものは **約2.5円分**（充電ロスは別）です。なお10W×8時間＝80Whは、10000mAh（使えるのは約30〜35Wh）1台では足りず、計算上は約3台分（2台でも少し足りない）が必要です。ただし温まる範囲がまったく違うので、どちらが「暖かいか」の比較ではありません。足元暖房の計算は[足元暖房の電気代の記事](foot-heater-electricity-cost.html)にまとめています。",
         "after",
         "\n電動アシスト自転車のバッテリーの充電1回の電気代を、メーカー公表の電力量(Wh)から計算した例は[電動アシスト自転車の充電1回いくら？](e-assist-bike-juden-denkidai.html)にあります（充電のロスを含まない下限の目安です）。"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
