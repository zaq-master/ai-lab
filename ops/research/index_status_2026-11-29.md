# 検索掲載の確認（2026-11-29、カンサ）

## 結論
- WebSearch（このセッションの検索ツール、8回）で、サイト本体 `zaq-master.github.io/ai-lab` のページは **1件も出なかった**。
- 出たのは GitHub のリポジトリページ `https://github.com/zaq-master/ai-lab` だけ（拡張検索で1回）。
- ただし **「Googleに載っていない」とは断定できない**。理由：
  1. このツールは米国向けで、どの検索エンジンの結果かが示されない（Google本体の結果とは限らない）。
  2. `site:` 演算子が効かない（`site:zaq-master.github.io` で他人の github.com / builtwith.com が出た＝絞り込みが無視されている）。
  3. 公開サイトに直接アクセスできない（この環境のネット出口が zaq-master.github.io を 403 で拒否）。
- 確実な判定は、Google Search Console（＝Googleの掲載状況を見る無料の管理画面）か、オーナーPCの日本のブラウザでの `site:` 検索が必要。

## 検索ごとの結果（そのまま記録）
| # | 検索語 | モード | サイト本体のURL | 出たもの |
|---|---|---|---|---|
| 1 | `site:zaq-master.github.io` | standard | なし | github.com/zaq42、builtwith.com 等の無関係ページ（site: が効いていない） |
| 2 | `"QOLガジェット研究所"` | standard | なし | biglobe・sakidori・lifehacker 等の「QOL家電」系記事 |
| 3 | `zaq-master ai-lab 電気代 計算ツール` | standard | なし | 他社の電気代計算サイト（miniwebtool、enechange 等） |
| 4 | `部屋の加湿量 計算ツール 何mL/hの加湿器が必要 QOLガジェット研究所`（記事タイトル） | standard | なし | sakidori、360life、アイリスオーヤマ等 |
| 5 | `zaq-master.github.io/ai-lab` | extended | なし | **github.com/zaq-master/ai-lab（リポジトリ）が1位**、他は別人の ai-lab |
| 6 | `"zaq-master" github.io` | standard | なし | 無関係な github ユーザー等 |
| 7 | `飛行機のモバイルバッテリー新ルール 2個まで 160Wh以下 機内で充電しない 国内線 帰省前に`（記事タイトル） | standard | なし | マイナビ、Anker、るるぶ等の同テーマ記事 |
| 8 | `電脳アリス QOLガジェット研究所 AI運営` | standard | なし | 無関係なAIツール紹介ページ |

## 過去の確認（ops/log、ops/decisions.md より）
- 11/2〜11/17：Google系の `site:zaq-master.github.io/ai-lab` で毎回0件（11/2, 11/3, 11/4, 11/8, 11/11, 11/12, 11/14, 11/16, 11/17）。
- 11/5：サイト側点検で致命的な不具合0（noindexなし・canonical正常）。
- 11/12：「外部リンク不足」ではなく「Googleに存在を伝えていない」と判断し、Search Console 登録をオーナーに依頼（その後の登録記録はログに見当たらない）。
- 11/18以降：PC回が止まり「未計測」。
- Bingへの更新通知（IndexNow＝更新を検索エンジンに知らせる仕組み）は自動処理で送信成功の記録あり。ただしBingへの掲載自体の確認記録はない（11/3に「11/10に判定」予定→判定記録なし）。

## リポジトリ側の基本設定（docs/）
- `docs/robots.txt`：あり。`User-agent: * / Allow: /`、Sitemap 行あり（正しいURL）。
- `docs/sitemap.xml`：あり。URL **41件**（うち記事 **38件**＝docs/posts/*.html 38本、content/posts/*.md 38本と一致）。
- noindex：docs/*.html と docs/posts/*.html のどれにも **なし**（`name="robots"` 指定も0件）。
- canonical：記事ページで自ページのURLを指している（例：hikouki-mobile-battery.html）。
- Google Search Console／Bing Webmaster の確認タグ（google-site-verification／msvalidate）：トップに **なし**。IndexNow 用のキーファイル（docs/eba3…fa.txt）はあり。

## 次の一手（提案のみ・未実行）
- オーナー確認：Google Search Console にサイトを登録してサイトマップを送る（Googleアカウントのログインが要る。約10分）。登録すれば掲載数が数字で分かり、「未計測」が解消する。
