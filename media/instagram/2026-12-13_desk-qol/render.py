# 2026-12-13「デスクの悩み別、まず見直すところ」1枚。元ネタ：content/posts/desk-qol-guide.md の悩み別早見表。製品名・価格は書かない
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,"..","2026-11-11"))
import base
from base import AI
def recolor(tag,ac,wbg,wb):
    for a,b in [(".tag{display:inline-block;background:#5fd4e8",".tag{display:inline-block;background:"+tag),
                (".ac{color:#7fe3f2}",".ac{color:"+ac+"}"),
                (".warn{background:#e8f8fb;border-left:12px solid #1aa6c0",".warn{background:"+wbg+";border-left:12px solid "+wb)]:
        assert a in base.CSS,a
        base.CSS=base.CSS.replace(a,b)
base.CSS+=(".foot{font-size:22px}.t td{padding:10px 10px;font-size:26px;line-height:1.38;text-align:left}.t th{padding:10px 6px;font-size:26px}"
           ".t td.h{font-weight:900}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE
recolor("#86efac","#bbf7d0","#effcf3","#16a34a")
base.CSS+=".t td{padding:8px 10px;font-size:25px;line-height:1.3}"
rows=[("首・肩がこる","画面の高さと距離","モニターアーム、ノートPCスタンド"),("腰がつらい","座る姿勢・足の置き場","フットレスト、腰クッション"),
      ("手元が暗い・目が疲れる","照明の位置と色","モニターライト、デスクライト"),("ケーブルが散らかる","電源タップの置き場所","ケーブルトレー"),
      ("冬の足元が寒い","足元だけを温める","足元ヒーター、ひざ掛け型の電気毛布"),("充電器が散らばる","充電器の数","複数ポートのUSB-C充電器"),
      ("乾燥で目や喉がつらい","部屋の湿度","加湿器、温湿度計")]
tr="".join(f"<tr><td class=h style='width:330px'>{a}</td><td style='width:270px'>{b}</td><td>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>保存版｜在宅ワークのデスク</span>
<h2 style="margin-top:24px;font-size:50px">デスクの悩み別<br><span class=ac>まず見直すところ7つ</span></h2>
<div class=card style="margin-top:22px;padding:18px 26px"><table class=t>
<tr><th>悩み</th><th>まず見直す</th><th>候補の道具</th></tr>{tr}</table></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>買う前に確認</div><div class=wd>天板の厚み・奥行き／モニターの重さ・VESA規格／電源の空き口／返品条件</div></div>
<div class=foot>出典：QOLガジェット研究所「在宅ワークのデスク環境を快適にするガジェット7カテゴリ」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
