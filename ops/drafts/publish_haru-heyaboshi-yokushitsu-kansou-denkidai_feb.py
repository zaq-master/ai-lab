"""2月後半〜3月向け（花粉の時期）：部屋干しの浴室乾燥の電気代 記事の公開スクリプト（2026-12-11 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補：ideas.md の並びで 2/16〜2/25頃）ので --date が必須。
2027-02-15〜2027-03-31 だけ受け付ける（スギ花粉の時期＝厚労省サイト掲載リーフレットで2〜4月頃。4月に入ってから出しても遅いため3月末まで）。
本文に政府の電気代支援の段落は入れていない（3月使用分が未定のため。支援は冬の電気代まとめへ任せる）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_haru-heyaboshi-yokushitsu-kansou-denkidai_feb.py --date 2027-02-20 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_haru-heyaboshi-yokushitsu-kansou-denkidai_feb.py --date 2027-02-20           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_haru-heyaboshi-yokushitsu-kansou-denkidai_draft.md → content/posts/haru-heyaboshi-yokushitsu-kansou-denkidai.md
  （先頭・末尾のメモを消し、date を公開日に）、
  商品枠 heyaboshi-haru「室内物干し 花粉」（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行。
  工事のいらない室内物干しだけを出すための枠。浴室乾燥機本体は工事が要るので商品枠にしない）、
  条件つきの1行：布団クリーナーの記事（futon-cleaner-denkidai、2月上旬公開予定）が content/posts にあれば関連記事に1行足す（無ければ何もしない）、
  逆リンク2か所（リンク追加だけなので相手の記事の updated は変えない）：
    1. 冬の部屋干しの記事（fuyu-heyaboshi-joshitsuki-denkidai）の「## 除湿機・加湿器・結露の関係」の箇条の最後
       （布団乾燥機への1行）の直後に1行。1/14 の靴乾燥機スクリプトが触るのは同じ記事の別の行（冬の電気代まとめへの1行の直後）なのでぶつからない
    2. 布団クリーナーの記事（futon-cleaner-denkidai）の「## 花粉の時期と布団の掃除」の2段落目の直後に空行＋1段落（まだ無ければ飛ばして手で足す文を表示）
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "haru-heyaboshi-yokushitsu-kansou-denkidai"
ALLOWED_DATES = (datetime.date(2027, 2, 15), datetime.date(2027, 3, 31))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "花粉の時期（2月中旬〜3月）だけ"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_haru-heyaboshi-yokushitsu-kansou-denkidai_draft.md",
    key="heyaboshi-haru", kw="室内物干し 花粉", label="室内物干し（花粉の時期の部屋干し）",
    cond=[
        ("futon-cleaner-denkidai", None, None,
         "- [布団クリーナーの電気代は1回いくら？](futon-cleaner-denkidai.html)"),
    ],
    edits=[
        ("fuyu-heyaboshi-joshitsuki-denkidai.md",
         "- 洗濯物ではなく布団を乾かしたいときは、[布団乾燥機の電気代（あたため・乾燥・ダニ対策モード別）](futon-kansouki-denkidai.html)にメーカー公表のW数で出した1回あたりの目安をまとめています",
         "after",
         "- 花粉の時期に浴室乾燥で部屋干しするときの1回の電気代は、[花粉の時期の部屋干し、浴室乾燥の電気代は1回いくら？](haru-heyaboshi-yokushitsu-kansou-denkidai.html)で計算しています"),
        ("futon-cleaner-denkidai.md",
         "同じマニュアルは、室内に入った花粉は床やカーテンなどに残るとして、**掃除をこまめにすること**と、カーテンを定期的に洗濯することをすすめています。布団クリーナーで花粉がどれだけ取れるかは、この記事では確認していません（電気代だけを計算しています）。",
         "after",
         "\n環境省の花粉症環境保健マニュアル2022は、花粉を家の中に持ち込まないために洗濯物や布団を外に干さないようにともすすめています。浴室乾燥で部屋干しするときの電気代は[花粉の時期の部屋干し、浴室乾燥の電気代は1回いくら？](haru-heyaboshi-yokushitsu-kansou-denkidai.html)で計算しています。"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
