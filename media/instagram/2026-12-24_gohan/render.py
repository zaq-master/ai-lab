# 2026-12-24「ご飯は保温？冷凍→レンジ？」1枚。元ネタ：ops/drafts/article_gohan-hoon-vs-reitou_draft.md（12/23公開予定 gohan-hoon-vs-reitou-denkidai）の早見表（メーカー公表値×31円/kWh）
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
base.CSS+=(".foot{font-size:22px}.t td{padding:9px 8px;font-size:27px;line-height:1.36;text-align:center}.t th{padding:10px 6px;font-size:24px}"
           ".t td.h{font-weight:900}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE
recolor("#fcd34d","#fde68a","#fffbeb","#d97706")
rows=[("1杯","2時間","約1.2円","約2.2円","保温"),("1杯","6時間","約3.7円","約2.2円","冷凍"),
      ("2杯","6時間","約3.7円","約4.3円","保温（差は小さい）"),("2杯","12時間","約7.4円","約4.3円","冷凍"),
      ("3杯","12時間","約7.4円","約6.5円","冷凍（差は小さい）")]
tr="".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td class=h>{e}</td></tr>" for a,b,c,d,e in rows)
S=[f"""<div class=w><span class=tag>年末年始の炊きおきに｜ご飯</span>
<h2 style="margin-top:28px;font-size:52px">1杯なら<span class=ac>約3.5時間</span>が<br>保温と冷凍の分かれ目</h2>
<div class=card style="margin-top:20px;padding:16px 20px"><table class=t>
<tr><th>ご飯</th><th>保温時間</th><th>保温</th><th>冷凍→レンジ</th><th>安いのは</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:8px">保温：パナソニック SR-A110D 20.0Wh/時間（約0.62円）。レンジ：1400W×約3分＝1杯 約2.2円（多めに見た上限の目安）。31円/kWh</div></div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>保温は時間で、レンジは杯数でかかる</div><div class=wd>冷凍庫の電気代・ラップ代は含めていません</div></div>
<div class=foot>出典：パナソニック SR-A110D・NE-FL1C 仕様ページ、日立 MRO-S8E レシピページ、単価31円/kWh：全国家庭電気製品公正取引協議会の目安単価、QOLガジェット研究所の記事<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
