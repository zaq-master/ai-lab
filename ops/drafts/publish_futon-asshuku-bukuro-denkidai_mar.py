"""引っ越し・衣替え向け：布団圧縮袋を掃除機で吸う電気代の記事の公開スクリプト（2026-12-11 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補：2/23〜3/5頃＝引っ越し・新生活の前）ので --date が必須。
2027-02-16〜2027-04-15 だけ受け付ける（引っ越しの3〜4月と、4月の衣替えまで。本文に時期限定の支援の段落は無い）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_futon-asshuku-bukuro-denkidai_mar.py --date 2027-02-26 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_futon-asshuku-bukuro-denkidai_mar.py --date 2027-02-26           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_futon-asshuku-bukuro-denkidai_draft.md → content/posts/futon-asshuku-bukuro-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 asshuku-bukuro「布団圧縮袋 掃除機」（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行）、
  条件つきの1行（相手の記事が content/posts にあるときだけ関連記事に1行。無ければ何も残さない）：
    一人暮らしの家電（hitorigurashi-kaden-denkidai、2月公開予定）・布団クリーナー（futon-cleaner-denkidai、2月公開予定）・
    ミシン（mishin-denkidai、2/9〜16頃公開予定。2026-12-12 追加＝相互リンク。ミシン側のスクリプトにも布団圧縮袋の条件つき1行がある）
  逆リンク3か所（リンク追加だけなので相手の記事の updated は変えない。位置の行が無ければ飛ばして手で足す文を表示）：
    ロボット掃除機の記事（robot-cleaner-denkidai）のまとめの最後の段落「冬の暖房・加湿・電気代の記事とツールは…」の直後に空行＋1段落
      （一人暮らしのスクリプトが触る「1ヶ月100円前後の差…」の行、11/30 大掃除スクリプトが触った行とは別の行）
    一人暮らしの家電の記事（hitorigurashi-kaden-denkidai）の関連記事「- [ロボット掃除機の電気代はいくら？]…」の直後に1行
      （まだ公開されていなければ飛ばす。そのときは公開後に手で足す）
    ミシンの記事（mishin-denkidai）の関連記事「- [スマートプラグの選び方]…」の直後に1行（2026-12-12 追加。まだ公開されていなければ飛ばす。
      ミシンが後から出るときは、ミシン側のスクリプトの条件つき1行で布団圧縮袋へのリンクが入るので手で足す必要はない）
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "futon-asshuku-bukuro-denkidai"
ALLOWED_DATES = (datetime.date(2027, 2, 16), datetime.date(2027, 4, 15))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "引っ越し・新生活と4月の衣替えの時期だけ"
LINK = "[布団圧縮袋を掃除機で吸う電気代は1回いくら？](futon-asshuku-bukuro-denkidai.html)"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_futon-asshuku-bukuro-denkidai_draft.md",
    key="asshuku-bukuro", kw="布団圧縮袋 掃除機", label="布団圧縮袋",
    cond=[
        ("hitorigurashi-kaden-denkidai", None, None,
         "- [一人暮らしの家電、電気代は1か月いくら？](hitorigurashi-kaden-denkidai.html)"),
        ("futon-cleaner-denkidai", None, None,
         "- [布団クリーナーの電気代は1回いくら？](futon-cleaner-denkidai.html)"),
        ("mishin-denkidai", None, None,
         "- [ミシンの電気代は1時間いくら？](mishin-denkidai.html)"),
    ],
    edits=[
        ("robot-cleaner-denkidai.md",
         "冬の暖房・加湿・電気代の記事とツールは、悩み別に[冬の電気代まとめ](fuyu-denkidai-matome.html)で一覧にしています。",
         "after",
         f"\n引っ越しや衣替えで、布団圧縮袋を手持ちの掃除機で吸うときの電気代は{LINK}で計算しています。"),
        ("hitorigurashi-kaden-denkidai.md",
         "- [ロボット掃除機の電気代はいくら？](robot-cleaner-denkidai.html)",
         "after",
         f"- {LINK}"),
        ("mishin-denkidai.md",  # 2026-12-12 追加：ミシンが先に出ていたら、ミシン側の関連記事の最後（スマートプラグの行）の直後に1行＝相互リンク
         "- [スマートプラグの選び方](smart-plug-guide.html)",
         "after",
         f"- {LINK}"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
