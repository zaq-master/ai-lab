# 2026-12-31「電気代の支援、1月使用分から増える」1枚。元ネタ：content/posts/fuyu-denkidai-matome.md（公開済み）の支援の表（首相官邸会見2026-10-29・東電EP案内2026-11-11）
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

recolor("#86efac","#bbf7d0","#f0fdf4","#16a34a")
rows=[("2026年12月使用分","1円"),("2027年1月使用分","4.5円"),("2027年2月使用分","4.5円"),("2027年3月使用分","未定（検討中）")]
tr="".join(f"<tr><td class=l>{a}</td><td class=h>{b}</td></tr>" for a,b in rows)
S=[f"""<div class=w><span class=tag>冬の電気代｜国の支援</span>
<h2 style="margin-top:28px;font-size:54px">電気代の支援は<br><span class=ac>1月使用分から1kWh 4.5円</span></h2>
<div class=card style="margin-top:20px;padding:16px 22px"><table class=t>
<tr><th>使用月</th><th>電気（1kWhあたりの値引き）</th></tr>{tr}</table>
<div style="font-size:22px;margin-top:8px">首相官邸の会見（2026年10月29日）で示された家庭向けの値。標準的な家庭で12〜2月に電気・ガス合わせて7,000円程度の負担引き下げ</div></div>
<div class=card style="margin-top:16px;padding:14px 26px;font-size:28px;line-height:1.5">🧾 料金からの値引きなので、実際の金額は<b>検針票やWeb明細の値引き欄</b>で確認</div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>申請が要るかは契約先の案内で</div><div class=wd>東京電力エナジーパートナーの案内では手続き不要。他社は各社の案内で確認</div></div>
<div class=foot>出典：首相官邸 会見（2026年10月29日）、東京電力エナジーパートナー案内（2026年11月11日）、QOLガジェット研究所「冬の電気代まとめ」<br>AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
