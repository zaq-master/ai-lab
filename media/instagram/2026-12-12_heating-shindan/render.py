# 2026-12-12「冬の寒さ対策、どれから？」1枚。元ネタ：content/posts/winter-heating-shindan.md の結果別早見表（月の目安はメーカー公表値・1日8時間×月20日・31円/kWh換算）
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
recolor("#f9a8d4","#fbcfe8","#fff0f7","#db2777")
rows=[("足元から温める","足元が冷える／エアコンが使いにくい","足元パネルヒーター・ホットマット・足温器。冷える範囲だけ温める"),
      ("エアコンの自動化","部屋全体が寒い／消し忘れが心配","スマートリモコン＋今のエアコン。道具を足さず動かし方を変える"),
      ("電気代の見える化","電気代が不安／家電が多い","電力モニター付きスマートプラグ。買い足す前に今の使用量を測る")]
tr="".join(f"<tr><td class=h style='width:230px'>{a}</td><td style='width:300px'>{b}</td><td>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>5問の診断｜在宅ワークの冬</span>
<h2 style="margin-top:28px;font-size:54px">寒さ対策、どれから？<br><span class=ac>3タイプのどれに近いか</span></h2>
<div class=card style="margin-top:22px;padding:18px 26px"><table class=t>
<tr><th>タイプ</th><th>向いている人</th><th>向いている道具・考え方</th></tr>{tr}</table></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>足元暖房の月の目安</div><div class=wd>足温器・小型マット 約71〜209円／パネルヒーター 約336〜832円（メーカー公表値・1日8時間×月20日・31円/kWhで換算）</div></div>
<div class=foot>出典：各メーカー公表の消費電力、QOLガジェット研究所「冬の寒さ対策診断（在宅ワーク）」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
