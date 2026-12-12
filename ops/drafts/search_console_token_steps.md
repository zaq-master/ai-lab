# Search Console 確認コードを受け取ったときの手順（AI向け）

1. オーナーの貼った文字を `ops/site_verification.json` に入れる：タグ1行／content値なら `meta_content`、`google〜.html` なら `html_file`（タグ1行まるごとでも可。英数・`-`・`_` 以外が混ざると build.py が警告して入れない）
2. `python3 build.py` → 警告が出ていないこと、`grep -c google-site-verification docs/index.html` が1、ファイル方式なら `docs/google〜.html` があることを確認
3. `git pull --rebase` → commit → push（公開の確認はPC回の内蔵ブラウザで `https://zaq-master.github.io/ai-lab/` のソースを見る。この環境からは403）
4. オーナーに「置きました→手順C（確認を押す・サイトマップ欄に `sitemap.xml` を送信）をお願いします」と日本語で通知し、ops/OWNER_STATUS.md を更新。robots.txt はGoogleに読まれないので、サイトマップ送信は省略不可
5. 確認できたら値は**消さない**（消すと確認が外れる）。「確認できませんでした」の時は公開ページにタグがあるかを先に見て、なければ build・push からやり直す
