"""2月向け（バレンタイン）：手作りお菓子の電気代（ハンドミキサー＋オーブン）記事の公開スクリプト（2026-12-10 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補：2/14 の2〜3週間前＝1/24〜1/31）ので --date が必須。
2027-01-20〜2027-02-13 だけ受け付ける（バレンタイン当日以降は出さない）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_valentine-handmixer-oven-denkidai_feb.py --date 2027-01-29 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_valentine-handmixer-oven-denkidai_feb.py --date 2027-01-29           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_valentine-handmixer-oven-denkidai_draft.md → content/posts/valentine-handmixer-oven-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 hand-mixer（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行）、
  逆リンク1か所：ノンフライヤーの記事（nonfryer-denkidai、1/12公開予定）のQ「電子レンジやオーブントースターと比べて高い？」の答えの直後に空行＋1段落
  （リンク追加だけなので相手の記事の updated は変えない。ノンフライヤーがまだ無ければ飛ばして手で足す文を表示）。
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "valentine-handmixer-oven-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 20), datetime.date(2027, 2, 13))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "バレンタイン 2/14 の当日以降は出さない"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_valentine-handmixer-oven-denkidai_draft.md",
    key="hand-mixer", kw="ハンドミキサー", label="ハンドミキサー",
    edits=[
        ("nonfryer-denkidai.md",
         "A. 電気代は「W×分」なので、W数と使う時間がわかれば同じ式で比べられます。お使いの家電の表示W数で計算してみてください。",
         "after",
         "\nオーブンレンジのオーブン機能で、予熱と焼きの時間を足して1回分を計算した例は[バレンタインの手作りお菓子、電気代は1回いくら？](valentine-handmixer-oven-denkidai.html)にあります。"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
