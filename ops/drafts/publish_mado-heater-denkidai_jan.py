"""1月公開：窓用ヒーター（窓下ヒーター）の電気代 記事の公開スクリプト（2026-12-09 ペンネ作成・作業用コピーで通し確認済み）
⚠️ 2月以降に延期（2027-01-01 月次決定）：1月には実行しない。2月の公開日を決めた回で feb_publish_lib に切替（ops/audit/2027-01-01_1010_deferred_deps.md）

公開日はまだ決まっていない（計画回が決める。案Xなら 2027-01-21（木））ので --date が必須。2027-01-01〜2027-01-31 だけ受け付ける。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_mado-heater-denkidai_jan.py --date 2027-01-21 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_mado-heater-denkidai_jan.py --date 2027-01-21           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_mado-heater-denkidai_draft.md → content/posts/mado-heater-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 mado-heater（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行）、
  逆リンク2か所（下書きメモの公開前TODO 5）：
    ①窓の断熱シートの記事（mado-danetsu-sheet-chintai-ketsuro）：「## 注意点」の箇条書き「- 窓の対策だけで寒さが取れないときは、…」の直後に1行
    ②窓の結露対策の記事（telework-ketsuro-taisaku-roten）：「賃貸で「どれなら元に戻せるか」…」の段落の直後に空行＋1段落
  （リンク追加だけなので相手の記事の updated は変えない。効果（暖かい・結露が減る）は書かず、電気代の計算だけを案内する）
公開日の前に手で済ませること：下書きメモの公開前TODO 2・3（森永エンジニアリング公式でW数照合・出典の原文を開いて確認日を記入）。スクリプトはこれを確かめられない。
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-01_jan5.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jan_publish_lib as lib  # noqa: E402

SLUG = "mado-heater-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 1), datetime.date(2027, 1, 31))  # 受け付ける最初の日・最後の日（この間なら --date で選ぶ）。content_guard の「公開待ちと重複」は最初の日を見る
LATEST = None  # 1月中ならいつでも
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_mado-heater-denkidai_draft.md",
    key="mado-heater", kw="窓下ヒーター ウインドーラジエーター", label="窓下ヒーター",
    edits=[
        ("mado-danetsu-sheet-chintai-ketsuro.md",
         "- 窓の対策だけで寒さが取れないときは、暖房の使い方も見直しましょう。暖房器具ごとの電気代は[冬の電気代まとめ](fuyu-denkidai-matome.html)から、エアコンの暖かい空気を部屋に回す方法は[サーキュレーターの電気代と置き方](circulator-danbou-denkidai.html)で確認できます",
         "after",
         "- 窓の下に置く窓用ヒーター（窓下ヒーター）を検討するなら、1か月の電気代をW数別に[窓用ヒーターの電気代は1か月いくら？](mado-heater-denkidai.html)で計算しています"),
        ("telework-ketsuro-taisaku-roten.md",
         "賃貸で「どれなら元に戻せるか」「貼れないガラスの見分け方」は、[窓の断熱シートは賃貸でも使える？原状回復の確認ポイント](mado-danetsu-sheet-chintai-ketsuro.html)で詳しく比べています。",
         "after",
         "\n窓の下に置く電気の暖房器具（窓用ヒーター・窓下ヒーター）を考えるときは、つけっぱなしにした場合の1か月の電気代を[窓用ヒーターの電気代は1か月いくら？](mado-heater-denkidai.html)の早見表で確かめられます。"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, LATEST)
