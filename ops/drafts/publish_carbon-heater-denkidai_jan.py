"""1月公開：カーボン・ハロゲンヒーターの電気代 記事の公開スクリプト（2026-12-09 ペンネ作成・作業用コピーで通し確認済み）
⚠️ 2月以降に延期（2027-01-01 月次決定）：1月には実行しない。2月の公開日を決めた回で feb_publish_lib に切替（ops/audit/2027-01-01_1010_deferred_deps.md）

公開日はまだ決まっていない（計画回が決める）ので --date が必須。2027-01-01〜2027-01-31 だけ受け付ける。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_carbon-heater-denkidai_jan.py --date 2027-01-16 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_carbon-heater-denkidai_jan.py --date 2027-01-16           # 本番（公開日の当日以降だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_carbon-heater-denkidai_draft.md → content/posts/carbon-heater-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 carbon-heater（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行）、
  逆リンク1か所：暖房比較ツール（heater-denkidai-hikaku）：箇条書き「- 窓ぎわが寒いなら → …」の直後に1行（12/30 便座の行とは別の行）（リンク追加だけなので相手の記事の updated は変えない）。
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-01_jan5.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jan_publish_lib as lib  # noqa: E402

SLUG = "carbon-heater-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 1), datetime.date(2027, 1, 31))  # 受け付ける最初の日・最後の日（この間なら --date で選ぶ）。content_guard の「公開待ちと重複」は最初の日を見る
LATEST = None  # 1月中ならいつでも
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_carbon-heater-denkidai_draft.md",
    key="carbon-heater", kw="カーボンヒーター 首振り", label="カーボンヒーター",
    edits=[
        ("heater-denkidai-hikaku.md",
         "- 窓ぎわが寒いなら → [窓の断熱シートは賃貸でも使える？（貼れないガラスと選び方表）](mado-danetsu-sheet-chintai-ketsuro.html)",
         "after",
         "- 脱衣所・洗面所で短時間あたるカーボン・ハロゲンヒーターの強弱別の電気代は → [カーボン・ハロゲンヒーターの電気代は1時間いくら？](carbon-heater-denkidai.html)"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, LATEST)
