# Search Console 登録の手順書（2026-11-30、カンサ）

目的：サイトがGoogleに載っているかを
数字で見られるようにする。
（Search Console＝Googleの無料の管理画面）
お金はかかりません。

---

## 第1部　りょうがさんの作業（約10分）

### いるもの
- PC（いつものClaudeアプリの内蔵ブラウザ）
- いつものGoogleアカウント

### 手順A（今日・約5分）
1. 内蔵ブラウザで次を開く
   `https://search.google.com/search-console`
2. Googleアカウントでログイン
   （ログインはAIはしません）
3. 「プロパティを追加」を押す
   （プロパティ＝登録するサイトのこと）
4. 右側の「URLプレフィックス」を選ぶ
   （左の「ドメイン」は使えません）
5. 次をそのまま貼る（最後の / まで）
   `https://zaq-master.github.io/ai-lab/`
6. 「続行」を押す
7. 確認方法の一覧から
   「HTMLタグ」を開く
8. 長い1行の文字が出る
   ＝これがAIに渡すもの
9. 「確認」はまだ押さない
10. **画面はそのまま開いておく**
    （AIが夜2時・朝8時に読みます）
    閉じてしまったら手順Bへ
    PCが眠って（スリープして）
    画面が消えていても手順Bへ
    （AIが読めなかった時は
    スマホ通知でお知らせします）

### いちばん簡単なやり方（2026-12-12 追記）
1. 7の画面の長い1行を「コピー」
   （`<meta name="google-site-verification" …>` の行。
   1行まるごとでOK。公開されて平気な文字です）
2. Slack（どのチャンネルでも可）か
   Claudeの会話に貼って送るだけ
3. AIがサイトに入れて公開し、
   「置きました」と知らせます
4. りょうがさんは手順Cへ
   （「確認」を押す → サイトマップ欄に
   `sitemap.xml` と入れて「送信」）

※サイトマップ（記事の一覧表）は
手で送る必要があります。
サイトの住所が `/ai-lab/` の下にあるため、
Googleが一覧の場所を自分で見つけられません。

### 手順B（閉じた・PCが使えない時）
0. 7の画面に戻る道順
   ・Search Console を開く
   ・左上のサイト名の欄を押す
   ・`zaq-master.github.io/ai-lab/`
     （「未確認」の印つき）を選ぶ
   ・出た画面の「HTMLタグ」を開く
   見つからなければ
   手順Aの1からやり直しでOK
   （出た文字を送り直してください）
1. 7の画面の「コピー」を押す
2. Claudeの会話に貼って送る
   （この1行は公開されて平気な文字。
   パスワードではありません）

### 手順C（AIの合図のあと・約3分）
AIが「置きました」と通知します。
1. Search Console を開く
2. 7の画面に戻り「確認」を押す
   （戻り方は手順Bの0と同じ）
3. 「所有権を確認しました」が出ればOK
4. 左の「サイトマップ」を開く
   （サイトマップ＝記事の一覧表）
5. 入力欄に `sitemap.xml` と入れる
6. 「送信」を押す
7. おわり。数日で数字が出ます

### うまくいかない時
- 「確認できませんでした」→ そのままでOK
  AIが原因を調べて、また通知します
- 迷ったら手順Aの10で止めてOK

---

## 第2部　AI側の引き継ぎ手順（エージェント向け）

### 0. 公式仕様の確認結果（2026-11-30、WebSearch／WebFetch）
| 項目 | 内容 | 出典 |
|---|---|---|
| プロパティの種類 | パスを含むなら URL-prefix が必須（"If you need to specify a protocol or path, you must create a URL-prefix property."）。Domain は DNS 確認のみ。github.io の DNS はこちらで触れないため Domain は使えない | [answer/34592](https://support.google.com/webmasters/answer/34592?hl=en) |
| 公開サフィックス | "We don't support domain-property verification of public suffixes."（github.io が公開サフィックス一覧に載っているかは**未確認**。結論は上の理由で同じ） | 同上 |
| HTMLタグ | 「ログアウト状態のホームページ」の `<head>` 内。ファイル先頭から2MB以内。Search Console が定期的に再チェック | [answer/9008080](https://support.google.com/webmasters/answer/9008080?hl=en) |
| HTMLファイル | ファイル名・中身を変えない（末尾の改行追加のみ可）。プロパティのルートに置く。認証不要で見えること。消すと確認が外れる | 同上 |
| 確認の維持 | トークン（タグ／ファイル）が確認できる間だけ有効。消すと猶予期間後に権限が切れる → **一度入れたタグは消さない** | 同上 |
| サイトマップ送信 | Sitemaps レポートからの送信は**オーナー権限が必要**。代替は robots.txt への記載（当サイトは記載済み） | [answer/7451001](https://support.google.com/webmasters/answer/7451001?hl=en) |
| リダイレクト | ヘルプ内で記述が食い違う（追わない／同一ドメイン内は追う）。当サイトは該当なしの見込み | answer/9008080 |

**URL-prefix の確認ファイルの置き場**：公式は「通常はプロパティのルート」。本件のプロパティは `https://zaq-master.github.io/ai-lab/` なので、置き場は `https://zaq-master.github.io/ai-lab/google〜.html`＝リポジトリの `docs/google〜.html` と判断（ドメイン直下 `zaq-master.github.io/` ではない。ここは公式に path 付きの例示がなく、**判断**）。

### 1. 方式の選択：HTMLタグを第一候補にした理由
- HTMLファイル方式の「ファイル名だけでAIが作れるか」：実例2件（android.googlesource.com の `googlef295f8c7d59b0d29.html`、chromium.googlesource.com の `googlea0e72f69fe7a802f.html`）では中身が1行 `google-site-verification: <ファイル名>` だった。ただし**公式ヘルプはこの中身の規則を書いていない**（「渡されたファイルをそのまま使え」とだけ）。→ **ファイル名だけで作れる可能性は高いが、断定しない**。
- HTMLタグ方式は、置く場所（ホームの `<head>`）も中身（画面に出る1行）も公式に書かれており、オーナー画面の文字をそのまま写せば済む。→ タグを第一候補、ファイルは予備。

### 2. オーナー → AI の受け渡し（手間の少ない順）
1. **PC回（02:00／08:00）で内蔵ブラウザの画面を読む**：手順A-10で開いたままのタブを `get_page_text`／`find` で読み、`<meta name="google-site-verification" content="…">` の1行を取る。オーナーの追加作業ゼロ。
2. **Claudeの会話に貼ってもらう**（手順B）：オーナー操作はコピー＆貼り付けのみ。
3. **予備：HTMLファイル方式**：オーナーが画面に出たファイル名（`google〜.html`）を伝える → 上の実例の形式で作り、公開後に中身の正しさは「確認」ボタンの結果で判定（失敗したらタグ方式へ戻す）。

**線引き（ルール7）**
- AIがしない：Googleへのログイン、アカウント作成、利用規約への同意、パスワード入力、プロパティの追加（アカウント設定の変更にあたるため手順A-3〜6はオーナー）。
- AIがしてよい：すでにログイン済みで開いている画面の**読み取りだけ**。
- 「確認」「送信」ボタン：既定ではオーナーが押す（手順C）。AIが押すのは、オーナーが会話等で「押してよい」と**その都度**明言した場合だけ（前回の許可を使い回さない）。
- **止まる条件**：AIがボタンを押す場面でも、利用規約への同意・アカウント作成・ログイン・パスワード入力・電話番号確認などの画面が出たら、**何も押さずにそこで止め**、スマホ通知と ops/OWNER_STATUS.md でオーナーに返す。
- PC回でタブが見つからない／スリープ等で画面が消えていた場合：Search Console を新しく開いてログイン状態で入れても、プロパティ追加などの操作はしない。「読めませんでした→手順Bをお願いします」と通知する。

**確認前のプロパティへ戻る道順（公式で確認できた範囲）**：answer/9008080 に「choose an unverified property from your property selector」（プロパティ選択の一覧から未確認のプロパティを選ぶ）、確認方法を足すときは「Settings page for the property and click Ownership verification」（設定 → 所有権の確認）とある。戻ったときに同じタグ（トークン）が出るかは公式に記載がなく**未確認** → オーナーには「出た文字を送り直して」と案内し、AIは base.html の古いタグを新しいものに差し替える（両方残しても害はない見込みだが未確認）。日本語画面での表記（「未確認」の印など）も**未確認**。

### 3. 受け取った後のAI作業
**2026-12-12 更新：受け口を作った**：`ops/site_verification.json` の `meta_content` にタグ1行（または content の値）、予備のファイル方式なら `html_file` にファイル名を入れて `python3 build.py` するだけで、全ページ（記事・トップ・about）の `<head>` にタグが入る／`docs/` 直下に確認ファイルが出る。base.html の手編集は不要。手順は ops/drafts/search_console_token_steps.md。下の base.html の説明は旧案。
- robots.txt の `Sitemap:` 行は `/ai-lab/robots.txt` にあり、Googleが読むのはドメイン直下だけなので**届いていない**（ops/audit/2026-12-12_1310_index_tech.md #9）→ 下の「サイトマップ」の「robots.txt に記載済みなので経路はある」は誤り。**送信はオーナーの手作業が必須**。

**タグ方式（第一候補）**
- 足す場所：`templates/base.html` の 4〜5行目（`<meta charset="utf-8">`・`<meta name="viewport" …>`）の直後。build.py は 19行目 `TPL = (ROOT / "templates" / "base.html")` でこれを読み、`page()`（225行目）が `docs/index.html` を含む全ページを書き出すので、ホームの `<head>` に入る。**build.py 自体は変更不要**。
- 手順：タグ1行を追加 → `python3 build.py` → `grep -c google-site-verification docs/index.html` が1以上 → `git pull --rebase` → commit → push → GitHub Pages 反映を確認（この環境は zaq-master.github.io に 403 のため、公開ページの確認は PC回の内蔵ブラウザで `view-source` か `find`）→ スマホ通知と ops/OWNER_STATUS.md に「手順Cをお願いします」。
- 注意：build.py の手書きツール（docs/apps/*/index.html）は base.html を通らないが、確認対象はホームだけなので問題なし。

**ファイル方式（予備）**
- 置く場所：`docs/google〜.html`（＝公開URL `…/ai-lab/google〜.html`）。build.py に docs/ の不要ファイルを消す処理は見当たらない（`rmtree`／`unlink` なし）ので、ビルドで消えない。sitemap には入らない（入れる必要もない）。
- 中身：実例の形式 `google-site-verification: google〜.html`（公式未記載・上記のとおり断定しない）。

**サイトマップ**
- 送信は**オーナー操作**（オーナー権限が要る＋ログイン中の画面操作のため）。手順C-4〜6。
- ただし robots.txt に `Sitemap: https://zaq-master.github.io/ai-lab/sitemap.xml` を記載済みなので、送信がなくても Google が見つける経路はある（公式の代替手段）。

**登録後に見るもの（17:00分析回）**
- 「ページ」レポート（＝インデックス登録の状況）の登録済み件数を ops/metrics.csv に記録。数字が出るまで数日（公式：「Data should begin to appear in your property in a few days」）。

### 4. Bing Webmaster Tools（参考・1段落）
Bing公式ブログ（2019年9月、[blogs.bing.com](https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools)）によると、Bing Webmaster Tools の「My Sites」→「Import」で Google Search Console にサインインして許可すると、確認済みサイトとサイトマップを取り込め、取り込んだサイトは自動で確認済みになる（1回100サイトまで、データ表示まで最大48時間、Search Console の許可を取り消すと再接続か別の確認方法が必要）。つまり **Google の確認が終われば、Bing は数クリックで済む**。ただし Bing へのサインイン（またはアカウント作成）と Google への許可はオーナー操作（ルール7）。2019年以降に画面や仕様が変わったかは**未確認**。優先度は Google の後。
