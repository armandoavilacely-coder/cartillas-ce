import re,html
# ---------- visual helpers
def bar(segs,cap=''):
    cells=''.join(f'<div style="flex:{v} 1 0;background:{c}"><b>{v}{u if v>=10 else ""}</b></div>' for t,v,u,c in segs)
    leg=''.join(f'<span><i style="background:{c}"></i>{t}: <b>{v}{u}</b></span>' for t,v,u,c in segs)
    return f'<div class="vbar">{cells}</div><div class="vleg">{leg}</div>'+(f'<p class="vcap">{cap}</p>' if cap else '')
def tiles(items,cols=4,cls='tiles'):
    return f'<div class="{cls}" style="grid-template-columns:repeat({cols},1fr)">'+''.join(f'<div><i>{e}</i><b>{t}</b>{"<span>"+d+"</span>" if d else ""}</div>' for e,t,d in items)+'</div>'
def chevrons(items):
    return '<div class="chev">'+''.join(f'<div style="background:{c}"><b>{t}</b><span>{w}</span><em>{d}</em></div>' for t,w,d,c in items)+'</div>'
def stairs(items):
    return '<div class="stairs">'+''.join(f'<div style="height:{18+i*9}mm;background:{c}"><b>{t}</b><code>{ex}</code></div>' for i,(t,ex,c) in enumerate(items))+'</div>'
def hub(center,items):
    pos=[(1,1),(1,3),(2,1),(2,3),(3,2)]
    cells=''.join(f'<div class="hc" style="grid-row:{r};grid-column:{c}"><i>{e}</i><b>{a}</b><span>{t}</span></div>' for (e,a,t),(r,c) in zip(items,pos))
    return f'<div class="hub">{cells}<div class="hcen" style="grid-row:1 / span 2;grid-column:2">{center}</div></div>'

extra='''
a{color:#1E5AA8;text-decoration:none}.ft a{color:inherit}.ft a.wa{color:#12A05A}
.vp{position:absolute;top:10.5mm;right:17mm;font:600 8.5pt M;letter-spacing:.08em;color:#B5651D}
.pic{top:24mm}
.case .ans{margin:2mm 0 0;font-size:10.8pt;color:#33415C;background:#EAF7EF;border-radius:2mm;padding:2mm 3mm}
.case{border:1px solid #DCE2EE;font-size:10.6pt;padding:3mm 4mm;margin-bottom:3mm}.case .q{font-size:10.8pt}.case ol{font-size:10.6pt}.case li{margin-bottom:1mm}
ul.src li{margin-bottom:2mm}
.end a{color:#F6C445}.end .links a{display:block;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);border-radius:2.5mm;padding:2.6mm 4mm;color:#fff;font-weight:600}.end .links a.w{background:#12A05A;border-color:#12A05A}
.end .links{gap:2.5mm;margin-top:3mm}.end .legal{position:static;margin-top:3mm;font-size:8.6pt}.end h1{margin-top:7mm !important}.end .cta{margin:4mm 0;font-size:13.5pt}.end table{font-size:10.6pt}.end table a{color:#fff;text-decoration:underline}
.cover .foot a{color:#fff}.cover .foot .d a{color:#2DD4BF}

.vbar{display:flex;border-radius:3mm;overflow:hidden;margin:2mm 0 1.5mm;box-shadow:0 2mm 4mm rgba(11,27,63,.12)}
.vbar div{color:#fff;padding:2.6mm 2mm;min-width:0;display:flex;flex-direction:column;justify-content:center;border-right:1.5px solid #fff}
.vbar b{font:700 14pt/1 PS}.vbar div{align-items:center;padding:3mm 0}
.vleg{display:flex;flex-wrap:wrap;gap:1.5mm 4mm;font-size:9.4pt;color:#33415C;margin-bottom:1.5mm}.vleg i{display:inline-block;width:3mm;height:3mm;border-radius:1mm;margin-right:1.2mm;vertical-align:-.3mm}
.vcap{font-size:10pt;color:#53607A;margin:0 0 3mm}
.tiles{display:grid;gap:3mm;margin:2mm 0 3mm}
.tiles div{background:linear-gradient(160deg,#fff,#EEF4FF);border:1px solid rgba(42,111,196,.2);border-radius:3.5mm;padding:3mm;box-shadow:0 1.5mm 3mm rgba(11,27,63,.08);text-align:center}
.tiles i{display:block;font-style:normal;font-size:22pt;line-height:1.2;margin-bottom:1mm}.tiles b{display:block;font:700 10.5pt/1.2 PS;color:#0B1B3F}.tiles span{display:block;font-size:9pt;line-height:1.25;color:#53607A;margin-top:1mm}
.tiles.sm div{padding:2mm;display:flex;align-items:center;gap:2mm;text-align:left}.tiles.sm i{font-size:15pt;margin:0}.tiles.sm b{font-size:9.6pt}
.chev{display:flex;gap:1mm;margin:3mm 0 4mm}.chev div{flex:1;color:#fff;padding:3mm 7mm 3mm 6mm;clip-path:polygon(0 0,calc(100% - 5mm) 0,100% 50%,calc(100% - 5mm) 100%,0 100%,5mm 50%)}
.chev div:first-child{clip-path:polygon(0 0,calc(100% - 5mm) 0,100% 50%,calc(100% - 5mm) 100%,0 100%);padding-left:4mm}
.chev b{display:block;font:700 12pt PS}.chev span{display:block;font:600 8pt M;letter-spacing:.06em;text-transform:uppercase;opacity:.9}.chev em{display:block;font-style:normal;font-size:9.4pt;line-height:1.25;margin-top:1mm}
.stairs{display:flex;align-items:flex-end;gap:2.5mm;margin:2mm 0 3mm}.stairs div{flex:1;border-radius:3mm 3mm 0 0;color:#fff;padding:2.5mm;display:flex;flex-direction:column;justify-content:space-between}
.stairs b{font:700 10pt/1.15 PS}.stairs code{font:600 13pt M;background:rgba(255,255,255,.92);color:#0B1B3F;border-radius:1.5mm;padding:1mm 2mm;align-self:flex-start}
.hub{display:grid;grid-template-columns:1fr 46mm 1fr;gap:2.5mm 4mm;margin:2mm 0 3mm;align-items:center}
.hc{background:#F6F8FC;border:1px solid #DCE2EE;border-radius:3mm;padding:2.2mm 3mm}.hc i{font-style:normal;font-size:14pt;margin-right:1.5mm}.hc b{font:700 10.5pt PS;color:#0B1B3F}.hc span{display:block;font-size:9pt;line-height:1.25;color:#53607A}
.hcen{background:radial-gradient(circle at 35% 30%,#6FA8FF,#1E4FA8);color:#fff;border-radius:50%;width:44mm;height:44mm;justify-self:center;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:4mm;box-shadow:0 3mm 6mm rgba(30,79,168,.35)}
.hcen i{font-style:normal;font-size:20pt}.hcen b{font:700 11pt/1.15 PS}.hcen span{font-size:8.4pt;line-height:1.2;opacity:.9;margin-top:1mm}
.cover .ill{position:absolute;left:18mm;right:18mm;top:196mm;display:flex;justify-content:space-between}
.cover .ill span{width:22mm;height:22mm;border-radius:50%;display:grid;place-items:center;font-size:24pt;background:linear-gradient(145deg,rgba(255,255,255,.22),rgba(255,255,255,.06));border:1px solid rgba(255,255,255,.28);box-shadow:0 3mm 6mm rgba(0,0,0,.25)}
.box{font-size:11pt}.lead{font-size:12.6pt}p{font-size:11.4pt}
'''
