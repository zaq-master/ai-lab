"""1月公開：受験生の勉強部屋 デスクヒーターの電気代 記事の公開スクリプト（2026-12-09 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める）ので --date が必須。2027-01-01〜2027-01-31 だけ受け付ける（この記事は 2027-01-15 まで）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_juken-desk-heater-denkidai_jan.py --date 2027-01-05 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_juken-desk-heater-denkidai_jan.py --date 2027-01-05           # 本番（公開日の当日以降だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_juken-desk-heater-denkidai_draft.md → content/posts/juken-desk-heater-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 desk-heater（KEYWORDS は 2026-12-08 に追加済み（同じキーワードなら何もしない）。products.json に枠を足して make_links を実行）、
  逆リンク2か所：足元暖房の記事（foot-heater-electricity-cost）と寝るときの暖房の記事（neru-danbou-denkidai-calculator）：「冬の電気代・寒さ対策の記事とツールは、…一覧にしています。」の直後に空行＋1段落（リンク追加だけなので相手の記事の updated は変えない）。
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-01_jan5.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jan_publish_lib as lib  # noqa: E402

SLUG = "juken-desk-heater-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 1), datetime.date(2027, 1, 31))  # 受け付ける最初の日・最後の日（この間なら --date で選ぶ）。content_guard の「公開待ちと重複」は最初の日を見る
LATEST = datetime.date(2027, 1, 15)  # 共通テスト本試験（2027-01-16）の前日まで。それより後は「試験前」の記事として遅いので止める
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_juken-desk-heater-denkidai_draft.md",
    key="desk-heater", kw="デスクヒーター パネル 足元", label="デスクヒーター・足元暖房",
    edits=[
        ("foot-heater-electricity-cost.md",
         "冬の電気代・寒さ対策の記事とツールは、悩み別に[冬の電気代まとめ](fuyu-denkidai-matome.html)で一覧にしています。",
         "after",
         "\n受験生の勉強部屋で、夜の時間割（3・5・8時間）と試験前の日数でいくらになるかは、[受験生の勉強部屋 デスクヒーターは1日いくら？](juken-desk-heater-denkidai.html)で計算しています。"),
        # 2027-01-01 05:05 追加（03:10監査NG1：下書きTODOは逆リンク2本）
        ("neru-danbou-denkidai-calculator.md",
         "冬の電気代・寒さ対策の記事とツールは、悩み別に[冬の電気代まとめ](fuyu-denkidai-matome.html)で一覧にしています。",
         "after",
         "\n寝る前の勉強時間に机の足元を温める電気代は、[受験生の勉強部屋 デスクヒーターは1日いくら？](juken-desk-heater-denkidai.html)で時間割ごとに計算しています。"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, LATEST)
