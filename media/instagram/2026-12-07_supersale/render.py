# 2026-12-07「楽天スーパーSALE 買う前に決める3つ」 1枚 python3 render.py <出力フォルダ>
# 元ネタ：content/posts/rakuten-supersale-fuyu-memo.md（公開済み）の「セール前に決めておくこと」と楽天公式の条件（記事に書かれた値だけ）。価格・割引率は書かない
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,"..","2026-11-11"))
import base
from base import AI
for a,b in [(".tag{display:inline-block;background:#5fd4e8",".tag{display:inline-block;background:#ff8a8a"),
            (".ac{color:#7fe3f2}",".ac{color:#ffc2c2}"),
            (".warn{background:#e8f8fb;border-left:12px solid #1aa6c0",".warn{background:#fff0f0;border-left:12px solid #dc2626")]:
    assert a in base.CSS,a
    base.CSS=base.CSS.replace(a,b)
base.CSS+=(".foot{font-size:22px}.st{display:flex;gap:18px;align-items:flex-start;margin:14px 0}.n{flex:none;width:58px;height:58px;border-radius:50%;background:#dc2626;color:#fff;font-size:34px;font-weight:900;text-align:center;line-height:58px}"
           ".sx{font-size:31px;font-weight:900;line-height:1.35}.sd{font-size:24px;color:#41507a;line-height:1.45;margin-top:4px}")
OUT=sys.argv[1] if len(sys.argv)>1 else HERE
steps=[("何に困っているか","足元・ひざ・部屋全体・寝るとき・窓ぎわ<br>一番つらい場所を1つ決める"),
       ("毎月の電気代の上限","候補の消費電力（W）と1日の使用時間を<br>メモ → 1ヶ月の電気代の目安を出す"),
       ("買いまわりをするか","もともと買う予定の物だけで<br>何ショップに分けられるか（足さない）")]
st="".join(f"<div class=st><div class=n>{i+1}</div><div><div class=sx>{a}</div><div class=sd>{b}</div></div></div>" for i,(a,b) in enumerate(steps))
S=[f"""<div class=w><span class=tag>楽天スーパーSALE｜12/11 01:59まで</span>
<h2 style="margin-top:28px;font-size:54px">ポチる前に決める3つ<br><span class=ac>値引きより先に「困りごと」と電気代</span></h2>
<div class=card style="margin-top:22px;padding:20px 34px">{st}</div>
<div class=warn style="margin-top:16px;padding:14px 30px"><div class=wt>買いまわりの条件（楽天公式）</div><div class=wd>エントリーが必要／1ショップ合計1,000円（税込）以上で1店<br>最大10倍・特典の上限7,000ポイント</div></div>
<div class=foot>出典：QOLガジェット研究所「楽天スーパーSALE 冬家電の買い物メモ」（条件は楽天市場公式ページ）<br>価格・ポイントは販売ページで確認／AIが作成・実機レビューではありません</div>"""+AI+"</div>"]
base.render(S,OUT)
