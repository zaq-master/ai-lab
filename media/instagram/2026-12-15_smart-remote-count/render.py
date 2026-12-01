# 2026-12-15「スマートリモコン何台いる？」1枚。元ネタ：content/posts/smart-remote-count-shindan.md の「家の状況」表と「数えない家電」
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

recolor("#93c5fd","#bfdbfe","#eef5ff","#2563eb")
rows=[("ひと部屋にエアコン1台","1台","家電に赤外線が届く位置に置く"),
      ("同じ部屋にエアコン2台","1〜2台","両方に届く位置が取れれば1台"),
      ("別々の部屋にエアコン2台","2台","壁を挟む部屋は1部屋1台が基本"),
      ("引き戸でつながったリビング＋隣室","1〜2台","戸を閉めることが多いなら2台")]
tr="".join(f"<tr><td class=h style='width:330px'>{a}</td><td class=h style='width:120px'>{b}</td><td>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>6問の診断｜スマートリモコン</span>
<h2 style="margin-top:28px;font-size:54px">スマートリモコン<br><span class=ac>家に何台いる？</span></h2>
<div class=card style="margin-top:22px;padding:18px 26px"><table class=t>
<tr><th>家の状況</th><th>台数</th><th>ポイント</th></tr>{tr}</table></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>数えなくてよい家電</div><div class=wd>スイッチだけの照明（電源の入切ならスマートプラグ）、Bluetooth・無線方式のリモコンの家電、ヒーター・電気毛布など発熱する家電（遠隔でのオンは避ける）</div></div>
<div class=foot>出典：QOLガジェット研究所「スマートリモコン何台いる？診断」（一般的な考え方にもとづく目安）<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
