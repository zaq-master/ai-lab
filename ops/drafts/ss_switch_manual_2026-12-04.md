# 12/3の発信照合＋12/4 20:06 スーパーSALE切替の手動手順（1枚）
作成：2026-12-02 23:06（自走回・backlog 15）

## A. 12/3（木）に出るはずの発信（記録との照合）
| 時刻 | 媒体 | 中身 | 記録 | 誘導先 | 照合 |
|---|---|---|---|---|---|
| 02:00 | note | 会議第4回（2026-11-23_meeting04.md） | 12/3 02:00 PC回で手で投稿（手順書 pc_0200_runbook_2026-12-03.md ②） | — | PC回しだい |
| 12:00 | IG | 毎朝の結露取り、3つの道具の向き不向き | 12/2 02:03 に日時指定済み（ig_schedule_2026-12-01_03.md） | telework-ketsuro-taisaku-roten.html | ✅ 記事は公開済み（docs/posts にあり）。**手で投稿しない**（1日1件） |
| 12:30 | X | V-11「319分の1の恋」｜「もう」が2回 | 予約済み（x_schedule_2026-12-03_06.md） | — | ✅ |
| 19:30 | X | V-12「319分の1の恋」｜いちばん多い文字 | 予約済み（同上） | — | ✅ |
→ 12/3は note がPC回で出なくても IG 1・X 2 が予約で出る＝決定①（発信1件以上）は満たせる見込み。X予約一覧は 12/3 02:00 時点で **20件**、12:30以降 19件・19:30以降 18件。

## B. 12/4 20:00 スーパーSALE開始の切替
### 自動で動くもの（何もしなくてよい）
- 定時ビルド（scheduled-rebuild.yml）：12/4 **20:05・20:35**、予備 21:15・22:15・23:15（JST）
- 12/2 23:06 試し：時刻を 12/4 20:06 にしてビルド → 42ファイルが切替、エラーなし
  - SSメモ：題名「楽天スーパーSALE開催中（12/11 01:59まで）｜冬家電の買い物メモ【PR】」
  - 買いまわり計算：題名「楽天スーパーSALE開催中（12/11 01:59まで）｜買いまわり計算（非公式）」
  - トップに「開催中」の帯が出る
- 12/11 02:06 試し：両ページとも「終了」の題名に変わる、トップの「開催中」は消える

### 12/2 23:06 に直したこと
- 買いまわり計算ページのSNS用画像（docs/og/rakuten-supersale-point-calculator.png）が、定時ビルドで毎回元に戻される設定だった → 開催中・終了の文字に変わらない
- 定時ビルドの「戻さない画像」に追加（BF・SSメモと同じ扱い）。設定ファイルの読み込み確認OK

### 20:06の回（自走回ではなく 20:00 枠の回）でやる確認・手動ビルド
1. `git pull --rebase` → `git log --oneline -3` に github-actions の「定時ビルド」の commit が 20:05〜20:10 にあるか
2. あれば：`grep -o "<title>[^<]*" docs/posts/rakuten-supersale-fuyu-memo.html docs/posts/rakuten-supersale-point-calculator.html` が「開催中」か、`grep -c 開催中 docs/index.html` が1以上か → OKなら終わり
3. なければ（定時ビルドが遅れた・失敗した）：手で切り替える
   ```
   git pull --rebase
   python3 build.py
   python3 ops/check_affiliate.py
   python3 ops/tests/ss_flow_check.py
   git checkout -q -- docs/og ':(exclude)docs/og/rakuten-blackfriday-memo.png' ':(exclude)docs/og/rakuten-supersale-fuyu-memo.png' ':(exclude)docs/og/rakuten-supersale-point-calculator.png'
   git add -A docs && git commit -m "SS開始の手動切替" && git pull --rebase && git push
   ```
   - 20:00より前に実行しない（「開催前」のまま固まる）。20:01以降ならいつでも同じ結果
   - push後、2の grep を手元でもう一度。公開サイトの反映は数分（クラウドから開けない回は手元の docs で確認とする）
4. 20:35 の定時ビルドが後から走っても、中身が同じなら commit しない（二重にならない）

## C. 最終日（12/10 00:05）・終了（12/11 02:05）
- 同じく定時ビルドが自動。12/10 07:00・12/11 07:00の計画回で 2 の grep（「最終日」／「終了」）を見るだけ
