# 2026-12-18「年賀状を家で刷ると1枚いくら？」1枚。元ネタ：content/posts/nenga-ink-dai.md（12/10公開）の計算式・はがき料金・早見表（キヤノンTS8730の公表値）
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
base.CSS+=(".foot{font-size:22px}.t td{padding:10px 10px;font-size:28px;line-height:1.38;text-align:center}.t th{padding:10px 6px;font-size:26px}"
           ".t td.h{font-weight:900}.f{font-size:34px;font-weight:900;text-align:center;line-height:1.5}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE

recolor("#fca5a5","#fecaca","#fff1f1","#dc2626")
rows=[("10枚","125円","850円","975円"),("30枚","375円","2,550円","2,925円"),("50枚","625円","4,250円","4,875円"),("100枚","1,250円","8,500円","9,750円")]
tr="".join(f"<tr><td class=h>{a}</td><td>{b}</td><td>{c}</td><td class=h>{d}</td></tr>" for a,b,c,d in rows)
S=[f"""<div class=w><span class=tag>年賀状｜家のプリンターで刷る費用</span>
<h2 style="margin-top:28px;font-size:54px">年賀状を家で刷ると<br><span class=ac>1枚いくら？</span></h2>
<div class=card style="margin-top:20px;padding:18px 26px"><div class=f>インク代/枚 × 枚数 ＋ はがき代</div>
<div style="text-align:center;font-size:26px;margin-top:6px">2027年用の無地・無地（インクジェット紙）は1枚85円（日本郵便）</div></div>
<div class=card style="margin-top:16px;padding:14px 26px"><table class=t>
<tr><th>枚数</th><th>インク代</th><th>はがき代</th><th>合計の目安</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:6px">インク代はキヤノンTS8730の公表値（裏面約11.3円＋宛名面1.2円/枚・税込・同社の測定条件）で計算した1例</div></div>
<div class=warn style="margin-top:14px;padding:12px 30px"><div class=wt>自分の機種は「型番＋印刷コスト」で</div><div class=wd>はがきの値がなければ、A4文書やL判写真の値で代用しない</div></div>
<div class=foot>出典：日本郵便 年賀はがきの券種一覧・キヤノン公式、QOLガジェット研究所「年賀状を家のプリンターで刷ると1枚いくら？」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
