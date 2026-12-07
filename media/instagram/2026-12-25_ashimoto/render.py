# 2026-12-25「足元暖房、冷える場所でえらぶ」1枚。元ネタ：content/posts/foot-heater-electricity-cost.md（公開済み）の「冷える場所別」表（メーカー公表値・8時間×20日・31円/kWh）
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
base.CSS+=(".foot{font-size:22px}.t td{padding:10px 8px;font-size:28px;line-height:1.36;text-align:center}.t th{padding:10px 6px;font-size:25px}"
           ".t td.h{font-weight:900}.t td.l{text-align:left}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE
recolor("#f9a8d4","#fbcfe8","#fdf2f8","#db2777")
rows=[("足先だけ冷たい","足温器","約73〜147円"),("足裏が冷たい","ホットマット","約71〜209円"),("ふくらはぎ・足首まで","巻きつけパネル","約336〜592円"),("膝まわりまで","デスクパネル<br>ひざ掛け付きパネル","約600〜832円")]
tr="".join(f"<tr><td class=l>{a}</td><td class=h>{b}</td><td class=h>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>在宅ワークの足元｜電気代</span>
<h2 style="margin-top:28px;font-size:54px">足元暖房は<br><span class=ac>冷える場所でえらぶ</span></h2>
<div class=card style="margin-top:20px;padding:16px 22px"><table class=t>
<tr><th>困っていること</th><th>検討するタイプ</th><th>1日8時間×月20日</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:8px">足元暖房7機種のメーカー公表値（定格消費電力）×31円/kWhで計算。範囲は機種による差</div></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>買う前に机の下を測る</div><div class=wd>幅・奥行・高さ、ごみ箱やPC本体と当たらないか。切り忘れ防止の自動オフも確認</div></div>
<div class=foot>出典：QOLガジェット研究所「足元暖房の電気代はいくら？」（アイリスオーヤマ・パナソニック・山善の公式ページ）、単価31円/kWh：全国家庭電気製品公正取引協議会の目安単価<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
