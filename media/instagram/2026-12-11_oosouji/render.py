# 2026-12-11「大掃除で家電のお手入れ3つ」1枚。元ネタ：content/posts/oosouji-kaden-oteire-matome.md の早見表（メーカー公式の数字のみ）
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
recolor("#fdba74","#fed7aa","#fff4e8","#ea580c")
rows=[("エアコン","ホコリ取り。汚れがひどい<br>ときは水洗い→陰干し","自動お掃除なしは<br><b>2週間に1度</b><br>（パナソニック）"),
      ("加湿器","白い固まり（水アカ）をクエン酸で（場所は方式で違う）","気化式：水3Lに<b>20g</b><br><b>約1か月に1回</b><br>（パナソニック）"),
      ("窓の結露","朝、ワイパーか<br>窓用バキュームで取る","<b>毎朝</b><br>減らないなら湿度を見直す")]
tr="".join(f"<tr><td class=h style='width:150px'>{a}</td><td>{b}</td><td style='width:340px'>{c}</td></tr>" for a,b,c in rows)
S=[f"""<div class=w><span class=tag>保存版｜年末の大掃除</span>
<h2 style="margin-top:28px;font-size:54px">家電のお手入れ3つ<br><span class=ac>自分でやってよい範囲だけ</span></h2>
<div class=card style="margin-top:22px;padding:18px 26px"><table class=t>
<tr><th>家電</th><th>自分でやること</th><th>目安（メーカーの例）</th></tr>{tr}</table></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>やってはいけないこと</div><div class=wd>エアコン内部を市販スプレーで洗う・分解する／クエン酸と塩素系洗剤を混ぜる／超音波式の内部にクエン酸を使う。手順は各機種の取扱説明書どおりに</div></div>
<div class=foot>出典：パナソニック・三菱電機・アイリスオーヤマの公式案内、QOLガジェット研究所「年末の大掃除で家電のお手入れ3つ」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
