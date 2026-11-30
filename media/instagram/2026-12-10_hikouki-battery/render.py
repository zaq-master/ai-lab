# 2026-12-10「飛行機のモバイルバッテリー新ルール」1枚。元ネタ：content/posts/hikouki-mobile-battery.md の早見表とWhの式（国交省PDFの例）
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
recolor("#a5b4fc","#c7d2fe","#eef0ff","#6366f1")
rows=[("持ち込める個数","<b>1人2個まで</b>"),("1個の大きさ","<b>160Wh以下</b>（超えると持ち込みも預け入れも不可）"),
      ("機内でバッテリー本体を充電","<b>禁止</b>"),("バッテリーからスマホ等へ充電","<b>しないこと</b>"),
      ("預け入れ荷物","<b>入れられない</b>（必ず機内へ）"),("座席上の収納棚","<b>入れない</b>（座席ポケットなど手元に）")]
tr="".join(f"<tr><td class=h style='width:400px'>{a}</td><td>{b}</td></tr>" for a,b in rows)
S=[f"""<div class=w><span class=tag>保存版｜年末の帰省前に</span>
<h2 style="margin-top:28px;font-size:52px">飛行機のモバイルバッテリー<br><span class=ac>国内線の新ルール（2026/4/24〜）</span></h2>
<div class=card style="margin-top:22px;padding:18px 30px"><table class=t>
<tr><th>項目</th><th>ルール</th></tr>{tr}</table></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>Wh ＝ mAh × 定格電圧(V) ÷ 1,000</div><div class=wd>例：27,000mAh・3.7V → 99.9Wh（国交省の例）。電圧は自分の製品ラベルの値で。100Wh超・国際線・他社便は航空会社の公式案内を確認</div></div>
<div class=foot>出典：国土交通省・ANA・JAL・羽田空港の公式案内、QOLガジェット研究所「飛行機のモバイルバッテリー新ルール」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
