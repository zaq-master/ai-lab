# 窓用ヒーター記事（mado-heater-denkidai）公開準備の記録（2026-12-10 ペンネ／深掘り）

公開候補日：2027-01-21（木）（backlog 優先15・12/10計画の案X）
本番（content/posts・build.py・make_links.py・products.json）は触っていない。直したのは下書きだけ。

## 1. W数のメーカー公式照合 → **公式未確認（0機種）**
- WebSearch で「森永エンジニアリング ウインドーラジエーター」「窓下ヒーター 消費電力 メーカー公式」等を再探索
- 検索に出た公式PDF https://morieng.co.jp/document/machine/publicfiles/NWH_c.pdf?202403 → 302で https://mnt.morinagamilk.co.jp/morieng/index.html へ転送。転送先は取得許可が下りず開けなかった（12/9と同じ状態）
- ほかに出たのは販売・レンタル・まとめサイト（rentio.jp、wowma.jp、yodobashi.com、osusume.mynavi.jp、rank-king.jp、my-best.com）だけ → 数字の根拠にしない
- 結論：本文は「機種名なし・W数別の早見表」のまま。未確認の数字は増やしていない。下書き末尾の「保留：機種別の表」（W/R・NWH）は入れない
- ※指示の「web-fetch サブエージェント」はこの回では使えなかったため、WebFetch を直接使った（取得は上記のとおり不可）

## 2. 出典の原文照合 → **未確認（取得許可待ち）**
- 政府広報オンライン entry-9903、消費者庁 子ども安全メール Vol.701 ともに今回も開けず
- 文言は12/9の下書きのまま（既存の確認済み記事・下書きと同じ範囲）

## 3. 下書きの修正（ops/drafts/article_mado-heater-denkidai_draft.md）
- 本文の出典行「出典（確認日は公開前の原文照合で記入）：」→「出典：」。内部メモが公開記事にそのまま出るのを防いだ（スクリプトの止める文字には当たらず素通りしていた）
- 先頭メモに12/10の照合結果を追記（メモは公開時に自動で消える）
- 数字・本文の内容は変更なし

## 4. 商品枠
- スクリプト（jan_publish_lib.add_keyword）が KEYWORDS に `"mado-heater": "窓下ヒーター ウインドーラジエーター"` を自動で足す作り → 追加不要と確認
- products.json にも自動で枠を足し、make_links 実行後にリンクが入ったかを確かめる

## 5. 通しの結果（作業用コピー /tmp/claude-0/-home-claude-ai-lab/ede16e08-97cf-5f92-868f-0b64aad6f821/scratchpad/work_mado）
- `--date 2027-01-21 --check`：確認OK（KEYWORDS・products.json に追加予定、逆リンク2か所）
- `--date 2027-01-21 --allow-early`：OK（記事1本・商品枠 mado-heater 追加・make_links filled 1・逆リンク2か所＝mado-danetsu-sheet-chintai-ketsuro／telework-ketsuro-taisaku-roten）
- build.py：built **42 posts**（本番は41）
- content_guard：OK（42記事）
- mobile_check：45ページ×4画面 問題 **0件**
- check_affiliate：OK（posts 42・buttons **180**（本番179→+1）・keys 53）
- site_health：45ページ 問題 **0件**
- 生成ページ docs/posts/mado-heater-denkidai.html：もしもリンク（a_id=5877487）1個、【PR】表記あり、表1つ

## 6. 残る宿題（公開日 1/21 の回）
1. morieng 公式が開けるか再確認。開けたら W/R・NWH のW数（特に W/R-1200 が 90W か 120W か）を照合し、合えば保留表を入れる。開けなければ機種名なしのまま公開
2. 政府広報・消費者庁の原文を開き、出典行に確認日を足す（開けなければ確認日なしのまま、文言は変えない）
3. 当日は `git pull --rebase` → `--date 2027-01-21` で本番 → build → 4チェック → commit & push（make_links.py・products.json・逆リンク2記事も一緒に）

- 2026-12-10 ペンネ：下書きの date と先頭メモを 2027-01-21（1/21木候補）に揃えた。公開スクリプトは jan_publish_lib.py 135行目で front matter の date を --date の値に上書きするため、公開日が変わっても下書きの date は実害なし（`--date 2027-01-21 --check` で確認）
