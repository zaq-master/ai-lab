# 2026-12-09「モニターライトは必要？」 1枚 python3 render.py <出力フォルダ>
# 元ネタ：content/posts/monitor-light-guide.md（公開済み）の「今の状態→見直しの方向」表と厚労省ガイドラインの300ルクス。製品名・価格は書かない
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,"..","2026-11-11"))
import base
from base import AI
for a,b in [(".tag{display:inline-block;background:#5fd4e8",".tag{display:inline-block;background:#ffcf5c"),
            (".ac{color:#7fe3f2}",".ac{color:#ffe49a}"),
            (".warn{background:#e8f8fb;border-left:12px solid #1aa6c0",".warn{background:#fff8e6;border-left:12px solid #d97706")]:
    assert a in base.CSS,a
    base.CSS=base.CSS.replace(a,b)
base.CSS+=(".foot{font-size:22px}.t td{padding:10px 10px;font-size:26px;line-height:1.38;text-align:left}.t th{padding:10px 6px;font-size:26px}"
           ".t td.h{font-weight:900;width:420px}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE
rows=[("部屋を暗くして<br>画面だけ明るい","手元か部屋の照明を足して<br>明るさの差を小さく"),
      ("手元が暗くて<br>キーの文字が見にくい","手元を明るく<br>（300ルクスが目安）"),
      ("照明が画面に<br>映り込んでまぶしい","光の向きを変える<br>画面に当たりにくいライトに"),
      ("窓の光が<br>画面に当たる","ブラインド・カーテンで調整")]
tr="".join(f"<tr><td class=h>{a}</td><td>{b}</td></tr>" for a,b in rows)
S=[f"""<div class=w><span class=tag>保存版｜在宅ワークのデスク</span>
<h2 style="margin-top:28px;font-size:54px">夜のPC作業、目が疲れる？<br><span class=ac>まず「明るさの差」を見直す</span></h2>
<div class=card style="margin-top:22px;padding:20px 30px"><table class=t>
<tr><th>今の状態</th><th>見直しの方向</th></tr>{tr}</table></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>モニターライトは「手元だけ」照らす道具</div><div class=wd>画面に光を当てずに手元を明るくする。曲面・薄いモニター、上にWebカメラがある人は対応を確認</div></div>
<div class=foot>出典：厚生労働省「情報機器作業における労働衛生管理のためのガイドライン」、QOLガジェット研究所「モニターライトは必要？」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
