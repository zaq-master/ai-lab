# 1月公開の下書き5本：公開スクリプトと手順（2026-12-09 ペンネ・作業用コピーで通し確認済み）

本番の content/posts・build.py・make_links.py・products.json はまだ何も変えていない。下書きの本文も触っていない。

## ✅ スマホの表のはみ出し（7つ）は 2026-12-09 13時台に直した
- 6つは金額のマスを数字だけにして表の上に単位の1行、ノンフライヤーのレシピ表は2つに分けた（数字は変えていない）。記録：ops/drafts/jan_mobile_fix_2026-12-09.md
- 直した後、作業用コピーで5本公開 → mobile_check・content_guard・check_affiliate・site_health すべて問題0（監査：ops/audit/2026-12-09_1310_kansa_jan_scripts.md）
- ✅ **解決済み（12/10計画回で決定、同日ペンネが下書きに反映）**：①カーボンの日立旧2機種 → 案A（機種は残し、商品枠を「W数別の早見表」の後ろへ移す＋直前に「おすすめ順や販売中の機種の一覧ではありません」の1行）②受験生の期間の表 → 案C（「1月6日〜15日の10日間（例）」に変更・数字を再計算）③公開日 → 案X（下の表）。変更記録：ops/drafts/jan_decisions_applied_2026-12-10.md

## ✅ 決定：1月の公開日（12/10計画回・案X）

> ⚠️ **2027-01-01 月次で変更：1月に出すのは1/4・1/7・1/14の3本だけ。** ノンフライヤー（元1/12）・カーボン（元1/19）・窓用ヒーター（元1/21）は**2月以降に延期＝1/11・1/12・1/18・1/19・1/20・1/21の回は公開しない**。延期3本のスクリプトは jan_publish_lib の日付範囲（1/1〜1/31）のため2月の日付では止まる→2月の公開日を決めた回で feb_publish_lib に切替（ops/audit/2027-01-01_1010_deferred_deps.md）

| 公開日 | 記事 | 前日の回で確認だけ | 当日（11:00の制作回）の本番 |
|---|---|---|---|
| 2027-01-04（月） | 受験生の勉強部屋 | 1/3：`python3 ops/drafts/publish_juken-desk-heater-denkidai_jan.py --date 2027-01-04 --check` | `python3 ops/drafts/publish_juken-desk-heater-denkidai_jan.py --date 2027-01-04` |
| 2027-01-07（木） | 凍結防止ヒーター | 1/6：`python3 ops/drafts/publish_touketsu-heater-denkidai_jan.py --date 2027-01-07 --check` | `python3 ops/drafts/publish_touketsu-heater-denkidai_jan.py --date 2027-01-07` |
| **延期**（元 1/12・2月以降） | ノンフライヤー | 1/11：`python3 ops/drafts/publish_nonfryer-denkidai_jan.py --date 2027-01-12 --check` | `python3 ops/drafts/publish_nonfryer-denkidai_jan.py --date 2027-01-12` |
| 2027-01-14（木） | 靴乾燥機 | 1/13：`python3 ops/drafts/publish_kutsu-kansouki-denkidai_jan.py --date 2027-01-14 --check` | `python3 ops/drafts/publish_kutsu-kansouki-denkidai_jan.py --date 2027-01-14` |
| **延期**（元 1/19・2月以降） | カーボン・ハロゲン | 1/18：`python3 ops/drafts/publish_carbon-heater-denkidai_jan.py --date 2027-01-19 --check` | `python3 ops/drafts/publish_carbon-heater-denkidai_jan.py --date 2027-01-19` |

- 本番のあとは下の「使い方」どおり build → 4つのチェック → commit & push（push前に `git pull --rebase`）
- 前日の回で `--check` と下書きメモの「公開前TODO」（出典の開き直し・確認日の更新）を済ませる。開けなかった出典の確認日は書き換えない
- 受験生が1/4に失敗したら1/5・1/6に出し直してよい（期間の表は「1月6日〜15日」なので直さなくてよい）。**1/7以降になったら**、公開日〜1/15の日数で表を差し替える（数字は jan_decisions_memo_2026-12-09_19.md の要判断2の表）。1/15を過ぎたら出さない（スクリプトが止める）
- 週2本まで：1/4〜1/10＝受験生・凍結、1/11〜1/17＝靴だけ（ノンフライヤーは2月以降に延期）、1/18〜1/24＝なし（カーボン・窓用ヒーターは2月以降に延期）※1/1月次で変更
- 決定の通し確認（2026-12-10、作業用コピー）：結果は ops/drafts/jan_decisions_applied_2026-12-10.md

## スクリプト（5本＋共通部分）
| 記事 | スクリプト | 商品枠（KEYWORDS のキーワード） | 逆リンク（相手の記事に1か所ずつ。2027-01-01 10:40 実態に合わせた） |
|---|---|---|---|
| 凍結防止ヒーター | `ops/drafts/publish_touketsu-heater-denkidai_jan.py` | touketsu-heater（登録済み） | **2か所**：帰省の消し忘れ（kisei-rusu-smartplug）＋冬の電気代まとめ（fuyu-denkidai-matome：早見表の「帰省で家を空ける前に…」の行の直後に表の1行。1/1 10:40 追加） |
| 受験生の勉強部屋 | `ops/drafts/publish_juken-desk-heater-denkidai_jan.py` | desk-heater（登録済み） | **2か所**：足元暖房（foot-heater-electricity-cost）＋寝るときの暖房（neru-danbou-denkidai-calculator。1/1 05:05 追加） |
| ノンフライヤー | `ops/drafts/publish_nonfryer-denkidai_jan.py` | non-fryer（登録済み） | ケトルとポット（denki-kettle-vs-pot-denkidai） |
| 靴乾燥機 | `ops/drafts/publish_kutsu-kansouki-denkidai_jan.py` | kutsu-kansouki「靴乾燥機 タイマー」（**スクリプトが追加**） | **2か所**：冬の部屋干し（fuyu-heyaboshi-joshitsuki-denkidai）＋布団乾燥機（futon-kansouki-denkidai：「電気毛布・部屋干しとの使い分け」の最後の箇条の直後に1行。1/1 10:40 追加） |
| カーボン・ハロゲン | `ops/drafts/publish_carbon-heater-denkidai_jan.py` | carbon-heater「カーボンヒーター 首振り」（**スクリプトが追加**） | 暖房比較ツール（heater-denkidai-hikaku） |

共通部分は `ops/drafts/jan_publish_lib.py`（これだけ実行しても何もしない。5本のスクリプトと同じフォルダに置いたままにする）。
逆リンクの位置は、12月の公開スクリプト（年賀状〜便座）が触る行とは別の行にした。

## 使い方（公開日の当日、リポジトリ直下で）
```
git pull --rebase
python3 ops/drafts/publish_<記事名>_jan.py --date 2027-01-XX --check   # 確認だけ（何も書きかえない。前日までに使える）
python3 ops/drafts/publish_<記事名>_jan.py --date 2027-01-XX           # 本番
python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
```
→ 全部OKなら commit & push（push前に `git pull --rebase`）。**記事・make_links.py・products.json・逆リンク先の記事を一緒に commit**。

**チェックで落ちたときの戻し方**
- commit 前（build 後のチェックで1つでもNG）：`git checkout -- content ops/make_links.py && git clean -fd content/posts` のあと `git status` で変更0を確認 → `python3 build.py` で元の状態を作り直す。直してからスクリプトをやり直す
- push 後に公開ページで問題が見つかった：`git revert <その公開のcommit>` → `python3 build.py` → `git pull --rebase` → push。消すのではなく取り消しの commit を足す

スクリプトがやること：下書き → content/posts/<記事名>.md（先頭と末尾のメモを消し、products の目印1個だけ残す。date を公開日に）→ KEYWORDS に無ければ1行足す → products.json に枠を足す → make_links 実行（ログイン不要）→ 逆リンク（記事ごとに1〜2か所。上の表）。

## 止まる条件（止まったら何も書きかえない）
- `--date` が無い（**必須**）／形がおかしい／2027-01-01〜2027-01-31 の外
- **受験生の記事だけ 2027-01-15 まで**（共通テスト本試験 1/16 の前日。それより後は「試験前」の記事として遅い）
- 日本時間の今日が公開日より前（試しのときだけ `--allow-early`）
- 日本時間の今日が公開日より**後**（過去の日付で出さない。受験生の1/15締切のすり抜け防止。2026-12-09 カンサ追加）
- 知らない引数がある（`--chek` などの打ち間違いを本番扱いにしない。2026-12-09 カンサ追加）
- 記事がもう content/posts にある（二重実行）
- 下書きのどこかに「要判断」が残っている（メモの中でも止める。**決めたら注記ごと消す**）
- メモを消した後の本文に TODO・要確認・FIXME・仮置き・未確定・【メモ】・★ や、products 以外のコメントが残っている
- メモの文字（ペンネ・カンサ・ops/・make_links など）が本文に残っている
- 【PR】・「おすすめの探し方（PR）」・pr-osusume の目印・「AI（電脳アリス）が」・「実機で測った記録ではありません」のどれかが無い
- 本文に楽天・もしもの直書きURL
- 文中リンク先の記事（`#shien-2027` などの目印も）が無い
- 商品枠が KEYWORDS に**別のキーワードで**登録済み（上書きしない）
- make_links の後に正しいリンク（a_id=5877487・同じキーワード）が入らない → make_links.py・products.json・記事を全部元に戻す
- 逆リンクの位置の行が見つからないときは**止めずに飛ばし**、手で足す文を表示する（記事の公開は止めない）
- 本文の確認日が「2026-11-04確認」「2026年12月確認」「2026-12-09確認」などのままなら、OKのあと（`--check` でも）に**全部の種類と件数**を注意に表示（止めない。2027-01-01 10:40 から。それまでは最初の1つだけ出ていた）

止まることは作業用コピーで全部確かめた：日付なし・範囲外（12/31・2/1・形違い）・早すぎ・要判断・本文のTODO・本文途中のコメント・別キーワード登録・リンク先なし・【PR】なし・make_links 失敗（元に戻ることも確認）・二重実行。

## 通し試しの結果（2026-12-09、作業用コピー）
**案1：12月の公開スクリプト7本を先に全部当てた状態**（年賀状12/10→ゆたんぽ→寒さ→冷蔵庫→ご飯→鍋→便座12/30）
- 12月分のあと：**48本・楽天ボタン189個**。そこへ1月5本（仮日付：受験1/5、凍結1/8、ノンフライヤー1/13、靴1/16、カーボン1/20）
- → **53本・楽天ボタン194個（+5）**。content_guard OK（53記事）・check_affiliate OK（使っていない枠0）・site_health 問題0件（公開ページ56）
- mobile_check：**7件（上の表のはみ出し）**。それ以外の問題なし

**案2：今の main（41本）にそのまま1月5本**
- → **46本・楽天ボタン184個**。content_guard・check_affiliate・site_health OK、mobile_check は同じ7件

- 試しの途中で別のペンネが靴乾燥機・カーボンの下書きを直したので、直した後の版でも `--check` が5本ともOK、mobile_check も同じ7件だった
- 公開日の前日までに `--check` をもう一度通す（下書きはまだ直る可能性がある）

## 公開日の注意（12/10に案Xで決定済み。ずらすときに読む）
- 1日1本ずつ（同じ日に2本出すなら、2本目は1本目の commit・push のあとに実行）。どの順でも通ることは確認済み（逆リンクの相手が重ならない）
- 受験生：**1/15まで**（決定 1/4）。期間の表は「1月6日〜15日の10日間（例）」に変更済み（12/10・案C）
- 凍結防止：寒波の予報が出る前（決定 1/7）
- 靴乾燥機・カーボン：決定 1/14・1/19（別の週。下書きの date も合わせた）
- 公開日には下書きメモの「公開前TODO」（出典ページの開き直し・確認日の更新・支援の段落と fuyu-denkidai-matome#shien-2027 の一致）を手で済ませてから実行する。スクリプトはこれを確かめられない
- カーボンは、脱衣所ヒーターの下書き（datsuijo）と内容が重なる心配が監査で出ている。そちらを先に出すなら相互リンクを手で足す

## 6本目：窓用ヒーター（2026-12-09 ペンネ追記・作業用コピーで通し確認済み）
- スクリプト：`ops/drafts/publish_mado-heater-denkidai_jan.py`（共通部分 jan_publish_lib.py は**変更なし**。止まる条件は上と同じ）
- 下書き：`ops/drafts/article_mado-heater-denkidai_draft.md`（カンサ監査 ops/audit/2026-12-09_1910_kansa.md のNGは修正済み）
- 商品枠：mado-heater「窓下ヒーター ウインドーラジエーター」（KEYWORDS に無いので**スクリプトが1行追加**・products.json に「窓下ヒーター」の枠を追加 → make_links）
- 逆リンク2か所（12月・1月のほかのスクリプトが触る行とは別の行）：
  - 窓の断熱シート（mado-danetsu-sheet-chintai-ketsuro）：「## 注意点」の「- 窓の対策だけで寒さが取れないときは、…」の直後に1行
  - 窓の結露対策（telework-ketsuro-taisaku-roten）：「賃貸で「どれなら元に戻せるか」…」の段落の直後に空行＋1段落
  - どちらも電気代の計算を案内するだけ（暖かい・結露が減る等の効果は書かない）
- 公開日：**延期（1/1月次で2月以降。1/21は公開しない）**／旧案：1/21（木）候補（12/10計画回。商品枠とW数照合が先。1/25〜29 の週も可、と書いていたが、その週は2月の候補（恵方巻 1/27ごろ・バレンタイン）で2本になったので、動かすなら恵方巻かバレンタインの日も決め直す。2026-12-10 カンサ追記：ops/drafts/publish_steps_2027-02_feb3.md の「追加2本」）

**実行（公開日の当日、リポジトリ直下で）**
```
git pull --rebase
python3 ops/drafts/publish_mado-heater-denkidai_jan.py --date 2027-01-21 --check   # 確認だけ（前日までに）
python3 ops/drafts/publish_mado-heater-denkidai_jan.py --date 2027-01-21           # 本番（当日だけ動く）
python3 build.py && python3 ops/tests/content_guard.py && python3 ops/tests/mobile_check.py && python3 ops/check_affiliate.py && python3 ops/tests/site_health.py
```
→ 全部OKなら、記事・ops/make_links.py・content/products.json・逆リンク先の記事2本を一緒に commit（push前に `git pull --rebase`）

**戻し方**（上の5本と同じ）
- commit 前にチェックでNG：`git checkout -- content ops/make_links.py && git clean -fd content/posts` → `git status` で変更0を確認 → `python3 build.py`
- push 後に問題：`git revert <その公開のcommit>` → `python3 build.py` → `git pull --rebase` → push

**公開日の前に手で済ませること（スクリプトでは確かめられない）**：下書き末尾メモの公開前TODO 2・3（森永エンジニアリング公式が開けたらW数を照合して保留表を入れる／開けなければ機種名なしのまま）・政府広報オンライン・消費者庁の原文を開いて出典の確認日を記入

**通し試しの結果（2026-12-09 19時台、作業用コピー）**：12月7本（年賀状〜便座）→ **48本・楽天ボタン189個** → 1月5本（案Xの日付：受験1/4・凍結1/7・ノンフライヤー1/12・靴1/14・カーボン1/19）→ **53本・194個** → 窓用ヒーター（1/21）→ **54本・楽天ボタン195個（+1）**
- check_affiliate OK（使っていない枠0）・content_guard OK（54記事）・mobile_check 問題0件（57ページ×4画面）・site_health 問題0件（公開ページ57）
- 止まることも確認：二重実行・2/1・--date なし・`--chek`
- 本番で `--check`：6本とも確認OK（何も書きかえていない）。本番の content・build.py・make_links.py・products.json は変更なし

## 2026-12-24 23:05 通し予行（最新main＝62e5fdb、作業用コピー、本番は触っていない）
12月の残り2本（鍋12/28・便座12/30）→ 1/1 00:05の切替 → 1月6本を公開日順に `--allow-early` で積み上げ、各公開日の11:05に時計をずらしてビルド＋4チェック。
| 時点 | 記事 | 公開ページ | content_guard | mobile_check | check_affiliate | site_health |
|---|---|---|---|---|---|---|
| 12/28 鍋 | 47 | 51 | OK | 問題0 | OK | 問題0 |
| 12/30 便座 | 48 | 52 | OK | 問題0 | OK | 問題0 |
| 1/1 00:05 | 48 | 52 | OK | 問題0 | OK | 問題0 |
| 1/4 受験生 | 49 | 53 | OK | 問題0 | OK | 問題0 |
| 1/7 凍結 | 50 | 54 | OK | 問題0 | OK | 問題0 |
| 1/12 ノンフライヤー | 51 | 55 | OK | 問題0 | OK | 問題0 |
| 1/14 靴 | 52 | 56 | OK | 問題0 | OK | 問題0 |
| 1/19 カーボン | 53 | 57 | OK | 問題0 | OK | 問題0 |
| 1/21 窓 | 54 | 58 | OK | 問題0 | OK | 問題0 |
- 6本とも「本文の確認日が 2026-11-04確認 のまま」の注意が出る（想定どおり。前日の回で出典を開き直し、開けたものだけ日付を直す）
- 手順書・スクリプトの修正は不要

## 出典の開き直し（2026-12-25 23:05 自走回・受験生 1/4分）
- 5ページ（アイリス ホットマット／デスクパネルヒーター、パナソニック DC-PKD4、大学入試センター r9、日立 31円の案内）を開こうとしたが、この回の閲覧の許可が下りず**全部開けず**
- → 確認日（2026-11-04確認・2026年12月確認）は**書き換えていない**。本文も変えていない
- 1/3 の `--check` の回で、もう一度5ページを開き直す（開けたものだけ日付を直す）

## 通し予行（2027-01-01 16:05 自走回、作業用コピー・1月3本版）
今の main（48本・楽天ボタン194個）に、本番と同じ日付で3本を順に当てた（`--allow-early` は予行だけ）。
- 受験生 1/4 → 凍結 1/7 → 靴 1/14：3本とも OK（商品枠は desk-heater・touketsu-heater が登録済み、kutsu-kansouki はスクリプトが追加。逆リンク各2か所すべて入った）
- **1/14 公開後の期待値：記事 51本・楽天ボタン 197個（+3）・商品枠 58種**。content_guard OK・mobile_check 問題0（55ページ×4画面）・check_affiliate OK（使っていない枠0）・site_health 問題0（公開ページ56）
- 1/4・1/7 の途中は：1/4 後＝49本・195個、1/7 後＝50本・196個（1本につきボタン+1）
- 各回の注意（止まらない）：本文の古い確認日 → 受験生「2026-11-04確認」1・「2026年12月確認」3／凍結「2026-11-04確認」1・「2026年12月確認」2／靴「2026-11-04確認」1・「2026-12-09確認」3。前日の `--check` の回で出典を開き直せたものだけ日付を直す
- 延期3本（ノンフライヤー・カーボン・窓用ヒーター）のスクリプト冒頭に「2月以降に延期」の1行を入れた
