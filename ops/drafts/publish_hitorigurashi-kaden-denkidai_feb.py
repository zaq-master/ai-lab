"""新生活向け：一人暮らしの家電の電気代（冷蔵庫・電子レンジ・炊飯器・洗濯機）記事の公開スクリプト（2026-12-10 ペンネ作成・作業用コピーで通し確認済み）

公開日はまだ決まっていない（計画回が決める。候補は手順書 ops/drafts/publish_steps_2027-02_feb3.md の「新2本」）ので --date が必須。
2027-01-20〜2027-03-15 だけ受け付ける（新生活の家電をそろえる前に読む記事。本文の支援の段落が「1月・2月使用分」「2月に使う分」で書かれているため 3/15 まで）。
使い方（リポジトリ直下で）：
  git pull --rebase
  python3 ops/drafts/publish_hitorigurashi-kaden-denkidai_feb.py --date 2027-02-08 --check   # 確認だけ（何も書きかえない）
  python3 ops/drafts/publish_hitorigurashi-kaden-denkidai_feb.py --date 2027-02-08           # 本番（公開日の当日だけ動く）
  python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
  → 確認後 commit & push（push前に git pull --rebase）。ops/make_links.py・content/products.json・逆リンク先の記事も一緒に commit
やること：下書き ops/drafts/article_hitorigurashi-kaden-denkidai_draft.md → content/posts/hitorigurashi-kaden-denkidai.md（先頭・末尾のメモを消し、date を公開日に）、
  商品枠 shinseikatsu-kaden「一人暮らし 家電 セット」（KEYWORDS に無いのでこのスクリプトが1行足す。products.json に枠を足して make_links を実行）、
  条件つきの1行（下書き末尾メモの公開前TODO「公開待ち記事へのリンクは公開後に足す」。恵方巻のスクリプトと同じく、相手の記事があれば足し、無ければ何も残さない）：
    冷蔵庫の詰め込み（reizouko-tsumekomi-denkidai、12/21予定）→ 冷蔵庫の節の最後の箇条の直後に1行＋関連記事に1行
    ご飯の保温（gohan-hoon-vs-reitou-denkidai、12/23予定）・恵方巻の炊飯器（ehoumaki-suihanki-denkidai、1/20〜2/3）→ 炊飯器の節の最後の箇条の直後に1行ずつ＋関連記事に1行ずつ
    電動アシスト自転車（e-assist-bike-juden-denkidai）→ 関連記事に1行だけ
  逆リンク1か所：ロボット掃除機の記事（robot-cleaner-denkidai）の「## 電気代を気にするときの注意点」の箇条の最後「1ヶ月100円前後の差…」の直後に1行
  （リンク追加だけなので相手の記事の updated は変えない。11/30 の大掃除スクリプトが触った行（表の下の段落・Q&A）とは別の行。12月・1月・2月のスクリプトはこの記事を触らない）。
止まる条件は ops/drafts/jan_publish_lib.py の先頭と手順書 ops/drafts/publish_steps_2027-02_feb3.md。
"""
import datetime, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import feb_publish_lib as lib  # noqa: E402

SLUG = "hitorigurashi-kaden-denkidai"
ALLOWED_DATES = (datetime.date(2027, 1, 20), datetime.date(2027, 3, 15))  # 受け付ける最初の日・最後の日。content_guard の「公開待ちと重複」は最初の日を見る
WHY = "新生活の準備の時期。本文の支援の段落が1月・2月使用分で書かれているため 3/15 まで"
FRIDGE_LAST = "- 古い年式の冷蔵庫や中古品のカタログで「旧JIS」の値を見るときは注意が必要です。パナソニックの2機種は、旧JISの値（NR-B148W 280kWh/年、NR-B178W 300kWh/年）も並べて載せており、**新JISより小さい数字**になっています。比べるときは、同じ測定方法の値どうしで比べてください"
RICE_LAST = "- 一人暮らしなら3合炊き、まとめて炊いて冷凍するなら5.5合炊き、という選び方もあります。容量が大きい機種のほうが、この2機種では年間消費電力量も大きくなっています"
REIZOUKO = "[冷蔵庫の詰め込みすぎで電気代はいくら変わる？](reizouko-tsumekomi-denkidai.html)"
GOHAN = "[ご飯の保温と冷凍→レンジ、電気代はどっちが安い？](gohan-hoon-vs-reitou-denkidai.html)"
EHOU = "[恵方巻の酢飯、炊飯器で炊くと1回いくら？](ehoumaki-suihanki-denkidai.html)"
CFG = dict(
    slug=SLUG,
    src="ops/drafts/article_hitorigurashi-kaden-denkidai_draft.md",
    key="shinseikatsu-kaden", kw="一人暮らし 家電 セット", label="一人暮らしの家電",
    cond=[
        ("reizouko-tsumekomi-denkidai", FRIDGE_LAST,
         f"- 使い始めてから、食品の詰め込み方で冷蔵庫の電気代がどう変わるかは{REIZOUKO}で計算しています",
         f"- {REIZOUKO}"),
        # 同じ位置に順に足すので、後に書いたもの（恵方巻）が上の行になる
        ("gohan-hoon-vs-reitou-denkidai", RICE_LAST,
         f"- 炊いたご飯を保温するか冷凍してレンジで温めるかの電気代は、{GOHAN}で計算しています",
         f"- {GOHAN}"),
        ("ehoumaki-suihanki-denkidai", RICE_LAST,
         f"- 炊飯1回の電気代を機種別に見るなら、{EHOU}にまとめています",
         f"- {EHOU}"),
        ("e-assist-bike-juden-denkidai", None, None,
         "- [電動アシスト自転車の充電1回いくら？](e-assist-bike-juden-denkidai.html)"),
    ],
    edits=[
        ("robot-cleaner-denkidai.md",
         "- **1ヶ月100円前後の差**なので、電気代だけで機種を選ぶより、部屋の広さに合う運転時間・段差・お手入れのしやすさなどを販売ページや公式サイトで確認するほうが大切です（価格は販売ページで確認してください）",
         "after",
         "- **ほかの家電と並べて見るなら**：一人暮らしの冷蔵庫・電子レンジ・炊飯器・洗濯機の1か月の電気代を、メーカー公表値で[一人暮らしの家電、電気代は1か月いくら？](hitorigurashi-kaden-denkidai.html)にまとめています"),
    ],
)

if __name__ == "__main__":
    lib.run(CFG, *ALLOWED_DATES, WHY)
