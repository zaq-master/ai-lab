# スーパーSALE 最終日（12/10 00:06）・終了（12/11 02:06）の切替 引き継ぎ1枚
作成：2026-12-05 23:05（自走回・backlog 15＝今日の提案③）

## 試した結果（本番の最新mainを作業用コピーで、時刻を固定してbuild。本番は触っていない）
| 時刻 | トップ | SSメモ記事 | 買いまわり計算 | 楽天ボタン（トップ/メモ/計算） | リンク切れ |
|---|---|---|---|---|---|
| 12/9 23:59 | 「開催中」の帯 | 題名「開催中（12/11 01:59まで）」 | 題名「開催中」 | 7/18/14 | 0 |
| 12/10 00:06 | 帯が「SALE**最終日**」に | 本文に「最終日です（12月11日（金）01:59まで）」 | 「SALE 最終日」の表示 | 7/18/14 | 0 |
| 12/11 01:58 | 変わらず（最終日） | 変わらず | 変わらず | 7/18/14 | 0 |
| 12/11 02:06 | 「開催中」が消える | 題名「（2026年12月）は終了｜次も使える冬家電の買い物メモ」 | 題名「【終了しました】…」 | 6/12/13 | 0 |
→ build.py の直しは不要。題名は12/10では変わらない（本文と帯だけ最終日表示）＝正しい動き。

## 定時ビルド（自動）
- 最終日：12/10 **00:05・00:35**、予備 01:15・02:15・03:15・04:15（2026-12-06 00:05 追加）
- 終了：12/11 **02:05・02:35**、予備 03:15・04:15・05:15
- 過去の実績は**30〜60分遅れ**で動く → 手動ビルドで約10分に縮める

## ① 12/10 00:06（00時の自走回）でやること
```
git pull --rebase
python3 build.py
python3 ops/check_affiliate.py
grep -c 最終日 docs/index.html docs/posts/rakuten-supersale-fuyu-memo.html   # 各1以上ならOK
git checkout -q -- docs/og ':(exclude)docs/og/rakuten-blackfriday-memo.png' ':(exclude)docs/og/rakuten-supersale-fuyu-memo.png' ':(exclude)docs/og/rakuten-supersale-point-calculator.png'
git add -A docs && git commit -m "SS最終日の手動切替" && git pull --rebase && git push
```
- **00:00より前に実行しない**（「開催中」のまま固まる。後の定時ビルドで直るが遅れる）
- 定時ビルドが先に済んでいれば `git status` に差分が出ない → 何もせず終わり

## ② 12/11 02:06（02時のPC回の最初）でやること
- ①と同じ手順。確認の grep だけ差し替え：
  `grep -o "<title>[^<]*" docs/posts/rakuten-supersale-fuyu-memo.html docs/posts/rakuten-supersale-point-calculator.html` が「終了」、`grep -c 開催中 docs/index.html` が **0**
- commit文は「SS終了の手動切替」。**02:00より前に実行しない**（01:59までは開催中）
- PC回が動かない場合：12/11 03:00の回（持ち越し表の担当）が同じ確認→必要ならbuild→push

## NGのとき（grepが合わない・buildが落ちる）
1. `git log --oneline -5` で定時ビルド（github-actions）が既に入っていないか確認（入っていれば pull だけで済む）
2. build のエラー → systematic-debugging で原因を1つに絞る。2回直して駄目なら、手動ビルドはやめて定時ビルド（02:35・03:15…）に任せ、ログに記録
3. 戻し方：push済みで表示がおかしい → `git revert <自分のcommit>` → push（定時ビルドが次に正しい中身で作り直す）
