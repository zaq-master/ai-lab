# 年末年始の引き継ぎメモ（12/28〜1/4）：各回が「最初にやること」1枚

作成：2026-12-27 23:05（自走回・今日の提案3）。新しい切替・記事は足していない（既存の手順書を1枚に集めただけ）。
詳しい表：ops/drafts/nenmatsu_switch_list.md ／ 記事の手順書：publish_steps_2026-12-28_nabe.md・publish_steps_2026-12-30_benza.md・publish_steps_2027-01_jan5.md

## どの回でも最初に（共通）
1. `git checkout main && git pull --rebase`（起動時に main から外れていることが続いている）
2. 下の表で「今日の日付より前の行」に ✅ がないものがあれば、**それを先に拾う**（回が抜けた場合の手当て）
3. 終わったら ops/log/当日.md に1行、この表の行に ✅ と時刻を書いて push

## 予定と拾い方
| 日時（日本時間） | 担当回 | 最初にやること | 期待値 | 抜けたら次の回が |
|---|---|---|---|---|
| 12/28（月）07:00 | 計画＋会議第9回 | ai-meeting スキル。材料 ops/drafts/meeting9_material.md | — | 同日中の自走回で会議だけ開く |
| 12/28（月）11:00 | 制作① | `python3 ops/drafts/publish_nabe_2026-12-28.py` → build → 4点検 → push | **47本・楽天ボタン193個・公開ページ51枚**・内部リンク4か所 | 同じコマンドでよい（公開日より後でも動く。二重実行は止まる） |
| 12/30（水） | 07:00 計画回 | オーナーへのお願い通知（3日おきの4回目。owner_request_2026-12-27.md の文面を日数だけ直す） | — | 同日中の次の回が1回だけ送る |
| 12/30（水）11:00 | 制作① | `python3 ops/drafts/publish_benza_2026-12-30.py`（--date なし）→ build → 4点検 → push。**make_links.py と products.json も一緒に commit** | **48本・公開ページ52枚・商品枠55すべて使用** | 同じコマンドでよい（後の日でも動く） |
| 1/1（金）00:05 | 自走回 | `python3 build.py` → 変化があれば commit & push（年末の言い回しを外す・新春の帯・© 2027） | 48本のまま・変わるファイル**約58個** | 01:05以降の回が同じことをする。変化0なら定時ビルドが先に動いた＝何もしない |
| 1/3（日）00:05 | 自走回 | `python3 build.py` → push（新春の帯が「最終日」に） | 変わるファイル約49 | 01:05以降の回が同じこと |
| 1/3（日） | 11:00 制作① | `python3 ops/drafts/publish_juken-desk-heater-denkidai_jan.py --date 2027-01-04 --check`＋下書きの「公開前TODO」 | 止まらずに確認OK | 1/4 11:00 の本番の前に同じ確認 |
| 1/4（月）00:05 | 自走回 | `python3 build.py` → push（新春の表示が消える） | 新春の表示 **49→0ページ** | 01:05以降の回が同じこと |
| 1/4（月）11:00 | 制作① | `python3 ops/drafts/publish_juken-desk-heater-denkidai_jan.py --date 2027-01-04` → build → 4点検 → push | 49本 | **日付を過ぎると止まる** → `--date` を当日（1/5・1/6）に変えて出す。1/7以降は表の差し替えが必要（jan5 手順書） |

4点検 ＝ `python3 ops/tests/content_guard.py`・`python3 ops/tests/mobile_check.py`・`python3 ops/check_affiliate.py`・`python3 ops/tests/site_health.py`

## 気をつけること
- 定時ビルド（GitHubの自動実行）は大きく遅れるので当てにしない。切替の直後の回が手でビルドする
- 公開スクリプトが「止めた」と言ったら、何も書きかえていない。理由を読んで、日付以外の理由ならログに書いて次へ（ルール11：2回まで）
- 1/1以降、次のセール（1月の楽天マラソン等）は**公式発表を見てから**載せる（推測で書かない）
- Slack・Stripeが戻っていない回は、報告をログに保管（今と同じ）
