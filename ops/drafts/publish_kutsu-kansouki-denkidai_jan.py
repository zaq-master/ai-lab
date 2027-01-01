"""1月公開：靴乾燥機の電気代 記事の公開スクリプト（2026-12-09 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める）ので --date が必須。2027-01-01〜2027-01-31 だけ受け付ける。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_kutsu-kansouki-denkidai_jan.py --date 2027-01-13 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_kutsu-kansouki-denkidai_jan.py --date 2027-01-13           # 本番（公開日の当日以降だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_kutsu-kansouki-denkidai_draft.md → content/posts/kutsu-kansouki-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 kutsu-kansouki（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行）、
  逆リンク2か所（リンク追加だけなので相手の記事の updated は変えない）：
    ①冬の部屋干しの記事（fuyu-heyaboshi-joshitsuki-denkidai）：「暖房・加湿も含めた冬の電気代の記事とツールは、…」の直後に空行＋1段落
    ②布団乾燥機の記事（futon-kansouki-denkidai）：「## 電気毛布・部屋干しとの使い分け」の最後の箇条「- 電気毛布のW数別の目安は…」の直後に1行
      （2027-01-01 10:40 追加。10:10カンサ監査NG2：下書きTODOは布団乾燥機の使い分けの節。12/14 湯たんぽ・冬の電気代アプリ・2月の布団クリーナーが触る行とは別）
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-01_jan5.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jan_publish_lib as lib  # noqa: E402

SLUG = "kutsu-kansouki-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 1), datetime.date(2027, 1, 31))  # 受け付ける最初の日・最後の日（この間なら --date で選ぶ）。content_guard の「公開待ちと重複」は最初の日を見る
LATEST = None  # 1月中ならいつでも
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_kutsu-kansouki-denkidai_draft.md",
    key="kutsu-kansouki", kw="靴乾燥機 タイマー", label="靴乾燥機",
    edits=[
        ("fuyu-heyaboshi-joshitsuki-denkidai.md",
         "暖房・加湿も含めた冬の電気代の記事とツールは、悩み別に[冬の電気代まとめ](fuyu-denkidai-matome.html)で一覧にしています。",
         "after",
         "\n雨・雪でぬれた通勤靴を乾かす靴乾燥機の1回の電気代は、[靴乾燥機の電気代は1回いくら？](kutsu-kansouki-denkidai.html)で計算しています。"),
        # 2027-01-01 10:40 追加（10:10カンサ監査NG2：下書きTODOは futon-kansouki の「電気毛布・部屋干しとの使い分け」節）。箇条の1行なので空行なし
        ("futon-kansouki-denkidai.md",
         "- 電気毛布のW数別の目安は[電気毛布・こたつの電気代](denki-moufu-kotatsu-denkidai-telework.html)、洗濯物の乾燥は[冬の部屋干し 除湿機の電気代](fuyu-heyaboshi-joshitsuki-denkidai.html)にまとめています",
         "after",
         "- 雨・雪でぬれた靴を乾かす靴乾燥機の1回の電気代は、[靴乾燥機の電気代は1回いくら？](kutsu-kansouki-denkidai.html)で計算しています"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, LATEST)
