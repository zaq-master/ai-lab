"""2月向け（花粉の時期の前）：布団クリーナーの電気代 記事の公開スクリプト（2026-12-10 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補：2月上旬）ので --date が必須。
2027-02-01〜2027-02-28 だけ受け付ける（本文の支援の段落が「2月に使う分」で書かれているため2月中に出す）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_futon-cleaner-denkidai_feb.py --date 2027-02-04 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_futon-cleaner-denkidai_feb.py --date 2027-02-04           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_futon-cleaner-denkidai_draft.md → content/posts/futon-cleaner-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 futon-cleaner（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行）、
  逆リンク1か所：布団乾燥機の記事（futon-kansouki-denkidai）の「## ダニ対策モードは…」の箇条の最後（手順と時間は機種ごとに…）の直後に1行
  （リンク追加だけなので相手の記事の updated は変えない。12/14 の湯たんぽスクリプトが触る「電気毛布・部屋干しとの使い分け」の箇条とは別の行）。
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "futon-cleaner-denkidai"
ALLOWED_DATES = (datetime.date(2027, 2, 1), datetime.date(2027, 2, 28))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "本文の支援の段落が「2月に使う分」なので2月中だけ"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_futon-cleaner-denkidai_draft.md",
    key="futon-cleaner", kw="布団クリーナー", label="布団クリーナー",
    edits=[
        ("futon-kansouki-denkidai.md",
         "- 手順と時間は機種ごとに違うため、お使いの機種の取扱説明書に合わせてください",
         "after",
         "- 運転のあとにかける布団クリーナーの1回の電気代は、[布団クリーナーの電気代は1回いくら？](futon-cleaner-denkidai.html)で計算しています"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
