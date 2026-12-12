"""入園・入学準備向け：ミシンの電気代の記事の公開スクリプト（2026-12-12 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補：2/9〜16頃＝入園・入学グッズを作り始める前）ので --date が必須。
2027-01-25〜2027-03-31 だけ受け付ける（入園・入学グッズを作る1月下旬〜3月。本文に時期限定の支援の段落は無い）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_mishin-denkidai_feb.py --date 2027-02-10 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_mishin-denkidai_feb.py --date 2027-02-10           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_mishin-denkidai_draft.md → content/posts/mishin-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 kateiyou-mishin「家庭用ミシン 入園グッズ」（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行）、
  条件つきの1行（相手の記事が content/posts にあるときだけ関連記事に1行。無ければ何も残さない）：
    一人暮らしの家電（hitorigurashi-kaden-denkidai、2月公開予定）・布団圧縮袋（futon-asshuku-bukuro-denkidai、2/16以降公開予定）
  逆リンク2か所（リンク追加だけなので相手の記事の updated は変えない。位置の行が無ければ飛ばして手で足す文を表示）：
    電気代計算ツール（denkidai-calculator）のよくある質問「USB式の小さな電飾のように…にまとめています。」の直後に空行＋1段落
      （ご飯・冷蔵庫・鍋・便座のスクリプトが触る行とは別の行）
    布団圧縮袋の記事（futon-asshuku-bukuro-denkidai）の関連記事「- [電気代計算ツール]…」の直後に1行（2026-12-12 追加。まだ公開されていなければ飛ばす。
      布団圧縮袋が後から出るときは、布団圧縮袋のスクリプトがミシン側にも1行足すので手で足す必要はない）
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "mishin-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 25), datetime.date(2027, 3, 31))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "入園・入学グッズを作る1月下旬〜3月だけ"
LINK = "[ミシンの電気代は1時間いくら？](mishin-denkidai.html)"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_mishin-denkidai_draft.md",
    key="kateiyou-mishin", kw="家庭用ミシン 入園グッズ", label="家庭用ミシン",
    cond=[
        ("hitorigurashi-kaden-denkidai", None, None,
         "- [一人暮らしの家電、電気代は1か月いくら？](hitorigurashi-kaden-denkidai.html)"),
        ("futon-asshuku-bukuro-denkidai", None, None,
         "- [布団圧縮袋を掃除機で吸う電気代は1回いくら？](futon-asshuku-bukuro-denkidai.html)"),
    ],
    edits=[
        ("denkidai-calculator.md",
         "USB式の小さな電飾のように「5V ◯A」としか書かれていない製品は、5×電流（A）がW数の目安です。イルミネーションを点灯時間・日数別に計算した例は[LEDイルミネーション・ツリーライトの電気代は？](led-illumination-denkidai.html)にまとめています。",
         "after",
         f"\n入園・入学グッズの手作りなどで使うミシンの電気代を、メーカー公表のW数と時間別に計算した例は{LINK}にまとめています。"),
        ("futon-asshuku-bukuro-denkidai.md",  # 2026-12-12 追加：布団圧縮袋が先に出ていたら、その関連記事の「電気代計算ツール」の行の直後に1行＝相互リンク（無ければ飛ばす）
         "- [電気代計算ツール](denkidai-calculator.html)",
         "after",
         f"- {LINK}"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
