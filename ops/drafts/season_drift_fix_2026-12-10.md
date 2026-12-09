# 季節ずれの修正（本番反映）2026-12-10 ペンネ

元メモ：ops/drafts/season_drift_check_2026-12-10.md の「高」10か所＋「中」のセール言い回し4か所＋hikouki:11。
commit / push はしていない（司令塔の監査後）。

## 1. 安全確認（公開スクリプトとの重なり）
`LC_ALL=C.UTF-8` で ops/drafts/*.py・*.patch・ss_switch_handoff.md を grep。
今回の対象ファイルを書き換えるスクリプトはあるが、**置換・参照している文字列（位置の行）はどれも今回直した行と別**。直さずに残した箇所はなし。

| スクリプト | 触るファイル | 位置に使う文字列 | 今回の変更と重なり |
|---|---|---|---|
| publish_yutanpo_2026-12-14.py | denki-blanket-denkidai-1jikan.md | 「寝る前に布団だけ温めたいなら…」の箇条 | なし |
| 同上 | denki-moufu-kotatsu-denkidai-telework.md | 「寝るときに使う場合は…」の段落 | なし |
| publish_mado-heater-denkidai_jan.py | mado-danetsu-sheet-chintai-ketsuro.md | 「窓の対策だけで寒さが取れないときは…」の箇条 | なし |
| publish_benza_2026-12-30／gohan_2026-12-23／nabe_2026-12-28／reizouko_2026-12-21.py | denkidai-calculator.md／fuyu-denkidai-matome.md | 関連記事の箇条・早見表の行・FAQの回答 | なし（69行・86〜90行には触れない） |
| publish_samusa_2026-12-16.py | hikouki-mobile-battery.md | 計算ツール案内の段落（11行ではない） | なし |
| jan_publish_lib.py ほか | `id="pr-osusume"` を必須チェック | — | pr-osusume は消していない |
| ss_switch_handoff.md | 今回の対象ファイルの文字列なし | — | なし |

`fuyu-denkidai-matome.html#_3`（自動の見出しid）へのリンクはサイト内に0件 → 見出し文を変えても壊れるリンクなし。

## 2. 変更一覧（ファイル:行　前 → 後）

### リンク先の受け皿（新しい飛び先）
- fuyu-denkidai-matome.md:88〜90
  - 前：`## セールで冬家電を買う前のチェックリスト`／「楽天市場などのセール期間中は、勢いで選びがちです。」
  - 後：`<div id="kaimae-check"></div>`（固定の飛び先。既存の shien-2027・pr-osusume と同じ書き方）＋`## 冬家電を買う前のチェックリスト`／「冬家電は、値段やポイントだけを見て勢いで選びがちです。」
  - 理由：自動の見出しid（`_3`）は見出しが増えるとずれるため、固定idを置いた

### BFメモへの固定リンク（高・5か所）　リンク先 rakuten-blackfriday-memo.html → `fuyu-denkidai-matome.html#kaimae-check`
- circulator-danbou-denkidai.md:105
  前：暖房器具をまとめて買うときの考え方は、[冬家電を買う前の買い物メモ](rakuten-blackfriday-memo.html)にまとめています。
  後：暖房器具をまとめて買うときに確かめることは、[冬の電気代まとめの「冬家電を買う前のチェックリスト」](fuyu-denkidai-matome.html#kaimae-check)にまとめています。
- denki-blanket-denkidai-1jikan.md:106
  前：冬の家電をまとめて買うときの「何にいくらまで」の決め方は、[冬家電を買う前の買い物メモ](…blackfriday…)にまとめています。
  後：冬の家電をまとめて買うときに確かめることは、[冬の電気代まとめの「冬家電を買う前のチェックリスト」](…#kaimae-check)にまとめています。
- hot-carpet-denkidai.md:124
  前：買う物と予算を先に決めておくなら[冬家電を買う前の買い物メモ](…blackfriday…)、候補のW数で…
  後：買う前に確かめることは[冬の電気代まとめの「冬家電を買う前のチェックリスト」](…#kaimae-check)、候補のW数で…
- mado-danetsu-sheet-chintai-ketsuro.md:58
  前：大型セールでは、急いで買って「うちの窓に貼れなかった」となりがちです。…セール全体の買い方は[冬家電を買う前の買い物メモ](…blackfriday…)にまとめています。
  後：急いで買って「うちの窓に貼れなかった」となりがちです。…冬家電全体で買う前に確かめることは[冬の電気代まとめの「冬家電を買う前のチェックリスト」](…#kaimae-check)にまとめています。
- dennetsu-vest-battery-jikan-denkidai.md:124
  前：…セール中の買いすぎを防げます。決め方は[冬家電を買う前の買い物メモ](…blackfriday…)にまとめています。
  後：…買いすぎを防げます。冬家電を買う前に確かめることは[冬の電気代まとめの「冬家電を買う前のチェックリスト」](…#kaimae-check)にまとめています。

### 電気・ガス支援（高・5か所）
対象：aircon-danbou-denkidai-calculator.md:82／denki-moufu-kotatsu-denkidai-telework.md:72／denkidai-calculator.md:69／hot-carpet-denkidai.md:67／humidifier-electricity-cost-telework.md:65
- 前：この冬は政府の電気・ガス料金の支援で、1月・2月使用分は電気1kWhあたり4.5円の値引きが予定されています（[くわしくはこちら](fuyu-denkidai-matome.html#shien-2027)）。
- 後：この冬は政府の電気・ガス料金の支援で、電気は2026年12月使用分が1kWhあたり1円、2027年1月・2月使用分が4.5円の値引きと発表されています（[くわしくはこちら](fuyu-denkidai-matome.html#shien-2027)）。
- 数字の照合：futon-kansouki-denkidai.md:62・led-illumination-denkidai.md:24 の文、fuyu-denkidai-matome.md:40〜42 の表（12月 1円／1月 4.5円／2月 4.5円）と一致。新しい数字は書いていない。後ろの「上の計算は31円/kWhのままなので…」はそのまま。

### セール前提の言い回し（中）
- circulator-danbou-denkidai.md:94　「セール中は値段に目が行きやすいので、」→「値段やポイントに目が行きやすいので、」
- denki-blanket-denkidai-1jikan.md:77　同上
- hot-carpet-denkidai.md:114　`## セールで買う前の選び方チェック` → `## 買う前の選び方チェック`
- hot-carpet-denkidai.md:116　「セール中は値段に目が行きがちなので、」→「値段に目が行きがちなので、」

### 推測の削除（中）
- hikouki-mobile-battery.md:11
  前：年末年始の帰省で、このルールになってから初めて飛行機に乗る人も多いはず。出発前に「自分のバッテリーは何Whか」…
  後：年末年始や春休みの帰省・旅行で飛行機に乗る前に、「自分のバッテリーは何Whか」…

PR表記・pr-osusume・products の目印には触れていない。

## 3. 確認結果
- `python3 build.py` → built 41 posts
- `python3 ops/tests/content_guard.py` → OK（41記事・期限の直書き0件・単価前提の漏れ0件）
- `python3 ops/tests/mobile_check.py` → ページ44／画面4種／問題0件
- `python3 ops/check_affiliate.py` → posts 41 buttons 179（修正前と同じ）OK
- build後のHTML：`id="kaimae-check"` が fuyu-denkidai-matome.html に1個、`#kaimae-check` へのリンクは5記事。5記事のHTMLに rakuten-blackfriday-memo.html へのリンクは0件（目印つきのBF案内は期限切れで消えている）
- build の副産物：docs/og/rakuten-blackfriday-memo.png・rakuten-supersale-fuyu-memo.png・rakuten-supersale-point-calculator.png、feed.xml、sitemap.xml も更新された（記事本文の変更ではない。ended_title 等による再生成と思われる。commit 時に確認を）

## 4. 今回の範囲外で残っているもの
- dennetsu-vest-battery-jikan-denkidai.md:116 の見出し `## セールで買う前の選び方チェック`（元メモに未記載。hot-carpet と同じ直し方で「買う前の選び方チェック」にできる）
- 元メモの「中」残り：fuyu-denkidai-matome の3月分（1月上旬に公式確認）、rakuten-supersale-fuyu-memo:77（12/11 SALE終了切替の後）、telework-gadget-present-erabikata:173・191〜193
- 元メモの「低」全部
