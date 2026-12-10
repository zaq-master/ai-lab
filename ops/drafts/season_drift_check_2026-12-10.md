# 季節ずれ点検（公開済み記事）2026-12-10 ペンネ

対象：content/posts/*.md（41本）。**この回では本番ファイルを変更していない**（直すのは司令塔・監査の確認後）。
ss_switch_handoff.md・年賀状記事の公開関連のファイルには触れていない。

## 調べ方
- build.py の `strip_expired`（目印 `<!-- TAG -->`／`started:`／`ended:`／`before:`／`lastday:`）を、**2026-12-20 と 2027-01-05 の時点**で各記事に当て、
  実際にページに残る行だけを抜き出して、期限つきの言い回し（今年・この冬・開催中・セール中・クリスマス・年末・〇月〇日 など）を検索した。
- 目印で出し分け済みのもの・front matter の `ended_title`／`ended_description` で差し替わるものは「問題なし」とした。
- `python3 ops/tests/content_guard.py` は現時点で OK（期限の直書き0件）。以下はこのチェックが拾わない「言い回し」の問題。

## 問題なし（確認済み）
- 全記事の「楽天ブラックフライデー（11/19〜11/25）」「楽天スーパーSALE（12/4〜12/11）」の1行案内 → 目印つき。期限後は消える。
- rakuten-supersale-fuyu-memo／rakuten-supersale-point-calculator／rakuten-blackfriday-memo／rakuten-marathon-* の title・description → `ended_title`・`ended_description` で「終了」に差し替わる。本文の終了告知も `ended:` で出る。
- telework-gadget-present-erabikata のクリスマス向け文（38〜47行・165〜168行・187〜193行）→ `xmas-2026` で 12/26 09:59 に年末年始向けへ切り替わる。
- futon-kansouki-denkidai:62、led-illumination-denkidai:24 の電気・ガス支援 → 「12月 1円、1・2月 4.5円と発表されています」で時制の問題なし。
- products.json の label にセール・期限の言葉なし。

## 要修正リスト

| 優先度 | 記事ファイル:行 | 該当文（抜粋） | なぜ問題か | 直し案（1行） |
|---|---|---|---|---|
| 高 | circulator-danbou-denkidai.md:105 | 暖房器具をまとめて買うときの考え方は、[冬家電を買う前の買い物メモ](rakuten-blackfriday-memo.html) | 目印の外にある固定リンク。飛んだ先のタイトルは「楽天ブラックフライデー2026は終了」。12月〜1月に読む人には終わったセールのページに見える | リンク先を `fuyu-denkidai-matome.html`（「セールで冬家電を買う前のチェックリスト」の節、88行）に変える |
| 高 | denki-blanket-denkidai-1jikan.md:106 | 「何にいくらまで」の決め方は、[冬家電を買う前の買い物メモ](rakuten-blackfriday-memo.html) | 同上 | 同上 |
| 高 | hot-carpet-denkidai.md:124 | 買う物と予算を先に決めておくなら[冬家電を買う前の買い物メモ](rakuten-blackfriday-memo.html) | 同上 | 同上 |
| 高 | mado-danetsu-sheet-chintai-ketsuro.md:58 | 大型セールでは、急いで買って…セール全体の買い方は[冬家電を買う前の買い物メモ](rakuten-blackfriday-memo.html) | 同上＋「大型セールでは」がセール中の前提の書き方 | 「急いで買って…となりがちです」に変え、リンク先を冬の電気代まとめに |
| 高 | dennetsu-vest-battery-jikan-denkidai.md:124 | …セール中の買いすぎを防げます。決め方は[冬家電を買う前の買い物メモ](rakuten-blackfriday-memo.html) | 「セール中」が今セール中のように読める＋終了済みBFページへのリンク | 「買いすぎを防げます」にし、リンク先を冬の電気代まとめに |
| 高 | aircon-danbou-denkidai-calculator.md:82 | この冬は…1月・2月使用分は電気1kWhあたり4.5円の値引きが予定されています | 12月はすでに支援中（1円）なのに書いていない。1月になると「予定」が古くなる | 「12月使用分は1円、1月・2月使用分は4.5円の値引きと発表されています（2026年10月29日）」に（futon-kansouki:62 と同じ書き方） |
| 高 | denki-moufu-kotatsu-denkidai-telework.md:72 | 同上の文 | 同上 | 同上 |
| 高 | denkidai-calculator.md:69 | 同上の文 | 同上 | 同上 |
| 高 | hot-carpet-denkidai.md:67 | 同上の文 | 同上 | 同上 |
| 高 | humidifier-electricity-cost-telework.md:65 | 同上の文 | 同上 | 同上 |
| 中 | fuyu-denkidai-matome.md:34（見出し）／42行の表 | 「3月は検討中」「2027年3月使用分 未定」 | 出典の確認日は 2026-11-08。1〜2月に3月分が決まると古い情報になる（今の時点では未確認なので書き換えはしない） | 1月上旬に首相官邸・経産省の公式発表を確かめ直し、決まっていれば表と見出しを直す（確認日も更新） |
| 中 | circulator-danbou-denkidai.md:94 | セール中は値段に目が行きやすいので、… | セール終了後も「セール中」が前提の書き出しのまま | 「値段やポイントに目が行きやすいので、…」 |
| 中 | denki-blanket-denkidai-1jikan.md:77 | セール中は値段に目が行きやすいので、… | 同上 | 同上 |
| 中 | hot-carpet-denkidai.md:114・116 | ## セールで買う前の選び方チェック／セール中は値段に目が行きがちなので | 同上（見出しにも「セール」） | 見出しを「買う前の選び方チェック」、本文を「値段に目が行きがちなので」に |
| 中 | rakuten-supersale-fuyu-memo.md:77 | ブラックフライデー向けにまとめた[冬ガジェット買い物メモ](rakuten-blackfriday-memo.html) | 終了済みセール同士の相互リンク。SALE終了後はトップの「セールの合間」の入口がこの記事になるため、行き止まり感が出る | 「11月のブラックフライデー向けにまとめた（終了）」と書くか削除。※SALE終了切替（12/11 03:00の回）の担当範囲なので、その回の後で判断 |
| 中 | telework-gadget-present-erabikata.md:173 | **届く日**：12月は配送が混みやすい時期です | 目印の外。1月に読むと古い | 「年末年始など配送が混みやすい時期は、」に。または新しい期限タグ（12/31まで）で包む |
| 中 | telework-gadget-present-erabikata.md:191〜193 | （ended:xmas-2026）Q. 年末年始に間に合わせるには…12月は配送が混みやすいので | 12/26以降に出る文だが、1月に入ると「年末年始に間に合わせる」が過去の話になる | 「Q. 贈り物を届けたい日に間に合わせるには？」にして日付の言葉を外す |
| 中 | hikouki-mobile-battery.md:11 | 年末年始の帰省で、このルールになってから初めて飛行機に乗る人も多いはず | 1月4日以降は古い。「多いはず」は確かめられない推測（絶対ルール6に近い） | 「年末年始や春休みの帰省・旅行で飛行機に乗る前に、」にして推測の部分を消す |
| 低 | fuyu-denkidai-matome.md:99 | お買い物マラソンで何店舗買うと何倍になるかは、[…計算ツール](rakuten-marathon-point-calculator.html) | 飛んだ先は「2026年11月回は終了」の表示。次回の日程は未確認 | 「（条件は2026年11月回のもの。次回は楽天公式で確認）」を足す |
| 低 | fuyu-denkidai-matome.md:88・90 | ## セールで冬家電を買う前のチェックリスト／楽天市場などのセール期間中は、勢いで選びがちです | 一般論として読めるので誤解は小さい | そのままでよい。上の「高」のリンク先にするなら「冬家電を買う前のチェックリスト」に見出しを変える |
| 低 | led-illumination-denkidai.md:2・33 | title「クリスマスのLEDイルミネーションの電気代は？｜W数で1日・12月分を計算」、表の「12/1〜25」 | 12/26以降は季節外れに見える（12/25までは今が一番読まれる時期なので今は触らない） | front matter に `ended_title: xmas-2026|冬のLEDイルミネーションの電気代は？｜W数で1日・1か月を計算` を足す（本文の表はそのまま） |
| 低 | oosouji-kaden-oteire-matome.md:2・4・9 | 年末の大掃除で家電のお手入れ3つ… | 1月以降は「年末」が過去。季節記事なので来年また読まれる | 1月以降の `ended_description` で「年末に限らず、冬のうちにやっておく家電のお手入れ3つ」等に（新しい期限タグが要る） |
| 低 | robot-cleaner-denkidai.md:69・106 | ## 年末の大掃除で使う前に：床の片付けチェック表／Q. 年末の大掃除の前に… | 1月以降は古いが、内容は一年中使える | 「大掃除の前に」「掃除の前に」に変える（「年末の」を外す） |
| 低 | smart-plug-guide.md:87 | 年末年始の帰省などで何日も家を空ける前のチェック | 「など」があり通年で読める | そのままでよい（気になるなら「帰省や旅行で」） |
| 低 | aircon-danbou-denkidai-calculator.md:122／heater-denkidai-hikaku.md:155 | 年末にまとめて掃除するときの手順は／年末の大掃除でまとめてやる手順は | 1月以降少し古いが誤解はない | 「まとめて掃除するときの手順は」に |

## 直す順番のおすすめ
1. 高の5記事の「BFメモへの固定リンク」（同じ直し方で5か所）→ 12/11 のSALE終了切替のあとにまとめて。
2. 高の電気・ガス支援の5か所（同じ1文の置き換え）→ 12月中に。
3. 1月上旬：支援の3月分を公式で確認（まとめ記事の表）。
4. 12/26以降：LEDイルミの ended_title、プレゼント記事の Q の言い回し。
5. 1月以降：大掃除・帰省の言い回し（低）。

※直したあとは `python3 build.py` → `python3 ops/tests/content_guard.py` → `python3 ops/tests/mobile_check.py` で確認（site-article の公開前チェック）。

## 12/10 23:05 自走回で対応
- ✅ telework-gadget-present-erabikata:173「12月は配送が混みやすい」→「年末年始など、配送が混みやすい時期があります」
- ✅ 同:192〜193（12/26以降に出るQ）→「贈り物を届けたい日に間に合わせるには…」、本文も「年末年始などは配送が混みやすいので」
- ✅ denki-blanket-denkidai-1jikan:100「価格はセール中に変わるため」→「価格は時期やセールで変わるため」
- ✅ 12/11 00:06 LEDイルミ ended_title・ended_description（xmas-2026）追加
- 残り：大掃除・ロボット掃除機の「年末」（1月以降）、支援3月分（1月上旬）
