import base64, pathlib, sys
from playwright.sync_api import sync_playwright
R=pathlib.Path('/home/claude/forkas-arena-media')
def uri(p):
    p=R/p; ext=p.suffix[1:]; mt='image/svg+xml' if ext=='svg' else 'image/png'
    return f'data:{mt};base64,'+base64.b64encode(p.read_bytes()).decode()
LOGO=uri('brand/logo.svg'); L=lambda n: uri(f'brand/logos/lib/{n}.png')
names = dict(zip(['mavi','beyaz','yesil'], sys.argv[1].split('|')))
BL,GR,PA,NV="#1E3A8A","#2ECC71","#EFE6D2","#0B1D2A"
base=f"""*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Bitter,serif}}
.A{{font-family:Anton,Impact,sans-serif;font-weight:400}}.K{{font-family:'Archivo Black',sans-serif}}
.top{{position:absolute;top:70px;left:80px;right:80px;display:flex;align-items:center;gap:18px}}
.top img{{width:64px;height:64px;border-radius:50%}}.br{{font-size:24px;letter-spacing:.14em}}
.corner{{margin-left:auto;font-size:24px;letter-spacing:.14em;padding:10px 18px}}
.foot{{position:absolute;bottom:64px;left:80px;right:80px;display:flex;font-size:22px;letter-spacing:.12em}}
.foot span:last-child{{margin-left:auto}}.top{{justify-content:center}}
.kose{{position:absolute;top:170px;left:0;right:0;text-align:center;font-size:132px;line-height:1;letter-spacing:.01em}}
.ksub{{position:absolute;top:322px;left:0;right:0;text-align:center;font-size:26px;letter-spacing:.22em}}"""
def page(body,css): return f"<html><head><meta charset=utf-8><style>{base}{css}</style></head><body>{body}</body></html>"
# MAVİ — sabah bülteni
mavi=page(f"""<div class=stripe></div>
<div class=top><img src="{LOGO}"><span class="K br">FORKAS ARENA</span></div><div class="A kose">{names['mavi']}</div><div class="K ksub">DÜNÜN SONUÇLARI · BUGÜNÜN MAÇLARI</div>
<div class=mid>
 <div class="K kick">PAZAR · 13 ARALIK</div>
 
 <div class=score><img src="{L('eyupspor')}"><span class=A>0</span><b class=A>–</b><span class="A w">4</span><img src="{L('galatasaray')}"></div>
 <div class=cap>Eyüpspor – Galatasaray · Süper Lig</div>
 <div class=today><span class=K>BUGÜN</span> 19.00 · Fenerbahçe – Trabzonspor</div>
</div>
<div class="foot K"><span>DÜN + BUGÜN</span><span>KAYDIR →</span></div>""",
f"""body{{background:{BL};color:{PA}}}.br,.foot{{color:{PA}}}
.corner{{background:{PA};color:{BL};box-shadow:6px 6px 0 {GR}}}
.kose{{color:{PA};text-shadow:7px 7px 0 {GR}}}.ksub{{color:{GR}}}.stripe{{position:absolute;right:0;top:0;bottom:0;width:26px;background:repeating-linear-gradient(180deg,{GR} 0 60px,{PA} 60px 80px)}}
.mid{{position:absolute;top:470px;left:80px;right:80px;text-align:center}}
.kick{{font-size:28px;letter-spacing:.2em;color:{GR}}}
.head{{font-size:170px;line-height:1;margin-top:18px;color:{PA};text-shadow:8px 8px 0 {GR}}}
.score{{display:flex;align-items:center;justify-content:center;gap:34px;margin-top:30px}}
.score img{{width:140px;height:140px;background:{PA};border-radius:50%;padding:12px}}
.score span{{font-size:200px;line-height:1}}.score b{{font-size:120px;color:{GR}}}.score .w{{text-shadow:8px 8px 0 {GR}}}
.cap{{font-size:36px;font-weight:600;margin-top:18px}}
.today{{display:inline-block;margin-top:60px;font-size:34px;font-weight:600;border-top:4px solid {GR};border-bottom:4px solid {GR};padding:18px 10px}}
.today span{{color:{GR};letter-spacing:.14em;margin-right:12px;font-size:28px}}""")
# BEYAZ — dev rakam
beyaz=page(f"""<div class=top><img src="{LOGO}"><span class="K br">FORKAS ARENA</span></div><div class="A kose">{names['beyaz']}</div><div class="K ksub">GÜNÜN RAKAMI</div>
<div class=screen><div class="A num">%74,8</div></div>
<div class=line>Galatasaray, Eyüp'te topun dörtte üçüne sahip oldu.</div>
<div class="foot K"><span>KAYDET · PAYLAŞ</span><span>SÜPER LİG</span></div>""",
f"""body{{background:#FBF8F1;color:{BL}}}.br,.foot{{color:{BL}}}
.corner{{border:4px solid {BL};color:{BL}}}
.kose{{color:{BL};text-shadow:7px 7px 0 {GR}}}.ksub{{color:{BL}}}.screen{{position:absolute;top:440px;left:80px;right:80px;height:400px;background:{NV};border:10px solid {BL};box-shadow:14px 14px 0 {GR};display:flex;align-items:center;justify-content:center;
 background-image:radial-gradient(rgba(46,204,113,.18) 2px,transparent 2.5px);background-size:14px 14px}}
.num{{font-size:250px;line-height:1;color:{GR};text-shadow:0 0 28px rgba(46,204,113,.55)}}
.line{{position:absolute;top:900px;left:110px;right:110px;text-align:center;font-size:44px;font-weight:700;line-height:1.45}}""")
# YEŞİL — bilgi / hikâye
yesil=page(f"""<div class=top><img src="{LOGO}" style="border:3px solid {BL}"><span class="K br">FORKAS ARENA</span></div><div class="A kose">{names['yesil']}</div><div class="K ksub">BİLİYOR MUYDUN?</div>
<div class=plate><div class="A yr">2000</div>
<div class=t>Galatasaray, UEFA Kupası'nı kazanan ilk Türk takımı oldu.</div></div>
<div class="foot K"><span>ARŞİVDEN</span><span>KAYDIR →</span></div>""",
f"""body{{background:{GR};color:{BL}}}.br,.foot{{color:{BL}}}
.corner{{background:{BL};color:{GR};box-shadow:6px 6px 0 {PA}}}
.kose{{color:{BL};text-shadow:7px 7px 0 {PA}}}.ksub{{color:{BL}}}.plate{{position:absolute;top:440px;left:110px;right:110px;background:{PA};border:8px solid {BL};border-radius:24px 24px 6px 6px;text-align:center;padding:60px 50px;
 box-shadow:inset 0 0 0 14px {PA},inset 0 0 0 18px {BL}}}
.q{{font-size:34px;letter-spacing:.22em}}.yr{{font-size:230px;line-height:1.05;margin-top:0;text-shadow:8px 8px 0 {GR}}}
.t{{font-size:46px;font-weight:700;line-height:1.45;margin-top:26px;color:#2B2B2B}}""")
out=pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for n,h in [('mavi',mavi),('beyaz',beyaz),('yesil',yesil)]:
        pg.set_content(h); pg.wait_for_timeout(300); pg.screenshot(path=str(out/f'{n}.png'))
    b.close()
