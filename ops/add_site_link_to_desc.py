"""動画の説明欄（side/prob/*/description.txt）にサイトへのリンクを1か所だけ足す。
11/30 AI経営会議で「足す」と決まった場合だけ使う（2026-11-29 04:06 自走回で用意）。
使い方: python3 ops/add_site_link_to_desc.py [--apply] [ファイル...]
  --apply なし＝試し（変更しない・差分だけ表示）
"""
import sys, glob, pathlib

BLOCK = (
    "■ AI運営のもう1つのサイト\n"
    "QOLガジェット研究所（冬の電気代・暮らしの道具のまとめ）\n"
    "https://zaq-master.github.io/ai-lab/\n"
    "※サイト内の商品リンクには広告（アフィリエイト）を含みます\n\n"
)

def main():
    args = sys.argv[1:]
    apply = "--apply" in args
    files = [a for a in args if a != "--apply"] or sorted(glob.glob("side/prob/*/description.txt"))
    ng = 0
    for f in files:
        p = pathlib.Path(f)
        t = p.read_text(encoding="utf-8")
        if "zaq-master.github.io/ai-lab" in t:
            print(f"そのまま（もう入っている）: {f}"); continue
        lines = t.split("\n")
        tags = [i for i, l in enumerate(lines) if l.startswith("#")]
        if len(tags) != 1:
            print(f"NG（ハッシュタグの行が1行ではない）: {f}"); ng += 1; continue
        i = tags[0]
        new = "\n".join(lines[:i]) + "\n" + BLOCK + "\n".join(lines[i:])
        if len(new) > 5000:
            print(f"NG（YouTubeの上限5000字を超える）: {f}"); ng += 1; continue
        print(f"{'追加' if apply else '試し：追加できる'}: {f}（{len(t)}→{len(new)}字）")
        if apply:
            p.write_text(new, encoding="utf-8")
    sys.exit(1 if ng else 0)

if __name__ == "__main__":
    main()
