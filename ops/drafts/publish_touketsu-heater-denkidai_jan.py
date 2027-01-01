"""1月公開：凍結防止ヒーターの電気代 記事の公開スクリプト（2026-12-09 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める）ので --date が必須。2027-01-01〜2027-01-31 だけ受け付ける。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_touketsu-heater-denkidai_jan.py --date 2027-01-06 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_touketsu-heater-denkidai_jan.py --date 2027-01-06           # 本番（公開日の当日以降だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_touketsu-heater-denkidai_draft.md → content/posts/touketsu-heater-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 touketsu-heater（KEYWORDS は 2026-12-08 に追加済み（同じキーワードなら何もしない）。products.json に枠を足して make_links を実行）、
  逆リンク2か所（リンク追加だけなので相手の記事の updated は変えない）：
    ①帰省の記事（kisei-rusu-smartplug）：「飛行機で帰省する人は、…一覧にしています。」の段落の直後に空行＋1段落
    ②冬の電気代まとめ（fuyu-denkidai-matome）：「悩み別・どの記事を読めばいい？（早見表）」の「帰省で家を空ける前に…」の行の直後に表の1行
      （2027-01-01 10:40 追加。10:10カンサ監査NG1：下書きTODOは kisei・matome の2本。12月スクリプト・2月の水槽ヒーター・期間限定ブロックが触らない行）
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-01_jan5.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jan_publish_lib as lib  # noqa: E402

SLUG = "touketsu-heater-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 1), datetime.date(2027, 1, 31))  # 受け付ける最初の日・最後の日（この間なら --date で選ぶ）。content_guard の「公開待ちと重複」は最初の日を見る
LATEST = None  # 1月中ならいつでも
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_touketsu-heater-denkidai_draft.md",
    key="touketsu-heater", kw="凍結防止ヒーター 水道管 サーモスタット", label="凍結防止ヒーター",
    edits=[
        ("kisei-rusu-smartplug.md",
         "飛行機で帰省する人は、モバイルバッテリーの持ち込みルールも出発前に確認を：[飛行機のモバイルバッテリー新ルール](hikouki-mobile-battery.html)。冬の電気代・寒さ対策の記事は[冬の電気代まとめ](fuyu-denkidai-matome.html)で一覧にしています。",
         "after",
         "\n冬に家を空けるときの水道管の凍結対策と、凍結防止ヒーターの電気代の出し方は、[凍結防止ヒーターの電気代は1か月いくら？](touketsu-heater-denkidai.html)にまとめています。"),
        # 2027-01-01 10:40 追加（10:10カンサ監査NG1：下書きTODOは逆リンク2本）。表の行なので空行なし
        ("fuyu-denkidai-matome.md",
         "| 帰省で家を空ける前に消し忘れを防ぎたい | [帰省中の電気の消し忘れをスマホで確認](kisei-rusu-smartplug.html) |",
         "after",
         "| 寒い日や長く家を空けるとき、水道管の凍結が心配 | [凍結防止ヒーターの電気代は1か月いくら？](touketsu-heater-denkidai.html) |"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, LATEST)
