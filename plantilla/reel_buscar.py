"""Reel: «¿Me pasas la factura del gasoil de marzo?» → antes, 23 minutos buscando → ahora, TrimGest en el móvil:
filtro Proveedores, buscar por proveedor, la encuentras y abres el PDF. Pantalla fiel a la app (buscador, filtros, Ver PDF).
Uso: python3 reel_buscar.py frames 2 5 ...  |  python3 reel_buscar.py video salida.mp4"""
import sys
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
from reel_motor import render, LOGO_BIG, LOGO

DUR = 20.0

CAOS = ['IMG_4032.jpg', 'escaneo_final_FINAL.pdf', 'factura??.pdf', 'ticket.jpg', 'WhatsApp Image…', 'sin título.pdf', 'factura (2).pdf', 'doc_scan_003.pdf']
chips = ''.join(f'<div class="chaos">{n}</div>' for n in CAOS)

FILAS = [('Materiales Sol', '18/12', '459,80'), ('Ferretería La Tuerca', '08/01', '86,40'), ('Gasolinera Sol', '12/03', '74,10'),
         ('Maderas del Norte', '20/02', '158,75'), ('Yesos y Morteros', '03/03', '242,00'), ('Alquiler andamio', '15/01', '363,00')]
filas = ''.join(f'<div class="fila" data-n="{n}"><div><b>{n}</b><small>{d}/2027 · Proveedor</small></div><div class="imp">{i} €</div></div>' for n, d, i in FILAS)

CSS = '''
.chat{background:#1d2a24;border-radius:34px 34px 34px 8px;padding:34px 40px;box-shadow:0 20px 50px #000a}
.chat .h{color:#7ec47e;font-size:40px;font-weight:700}
.chat .m{color:#f0ede8;font-size:68px;font-weight:600;margin-top:10px;line-height:1.2}
.chaos{position:absolute;padding:20px 28px;border-radius:18px;background:#1b1b26;border:2px solid #34344a;color:#d8d2e6;font-size:44px;font-weight:600;white-space:nowrap;opacity:0}
.timer{position:absolute;left:0;right:0;top:420px;text-align:center;font-size:190px;font-weight:800;color:#e0574a;font-variant-numeric:tabular-nums;letter-spacing:-3px}
.antes{position:absolute;left:0;right:0;top:300px;text-align:center;font-size:56px;font-weight:700;color:#9a90b4}
.phone{position:absolute;left:0px;top:370px;width:900px;height:1270px;border-radius:70px;background:#000;padding:22px;box-shadow:0 40px 90px #000c}
.scr{position:relative;width:100%;height:100%;border-radius:50px;background:#0f0f13;overflow:hidden;padding:60px 30px 30px}
.top{display:flex;align-items:center;gap:14px;font-size:42px;font-weight:700} .top b{color:#e8c87a}
.tabs{display:flex;gap:10px;margin-top:34px}
.tab{flex:1;text-align:center;padding:18px 0;border-radius:14px;font-size:29px;font-weight:700;background:#1e1e28;color:#9a90b4;border:1px solid #2a2a3a}
.tab.on{background:#e8c87a;color:#0f0f13}
.buscar{margin-top:24px;background:#1e1e28;border:2px solid #2a2a3a;border-radius:18px;padding:22px 26px;font-size:36px;color:#6a6070;min-height:88px;white-space:nowrap;overflow:hidden}
.buscar.act{border-color:#e8c87a;color:#e0d8cc}
.fila{display:flex;justify-content:space-between;align-items:center;background:#16161e;border:1px solid #24243a;border-radius:18px;padding:24px 28px;margin-top:14px;transform-origin:50% 0}
.fila b{font-size:40px;color:#f0ede8;display:block} .fila small{font-size:29px;color:#9a90b4}
.fila .imp{font-size:40px;font-weight:700;color:#e0d8cc}
.fila.hit{border-color:#e8c87a}
.verpdf{display:none;margin-top:14px;background:#1e1e28;border:1px solid #e8c87a;color:#e8c87a;border-radius:14px;padding:18px;text-align:center;font-size:34px;font-weight:700}
.pdf{position:absolute;left:30px;right:30px;bottom:-900px;height:820px;background:#f3efe7;border-radius:30px 30px 0 0;padding:44px 40px;color:#2a2a33}
.pdf h3{font-size:50px} .pdf .ln{height:18px;background:#d9d3c7;border-radius:9px;margin-top:24px}
.pdf .tot{margin-top:60px;font-size:50px;font-weight:800;text-align:right}
.dedo{position:absolute;width:90px;height:90px;border-radius:50%;background:rgba(255,255,255,.35);border:4px solid rgba(255,255,255,.8);opacity:0;margin:-45px 0 0 -45px}
.t3{position:absolute;right:-10px;top:1500px;background:#7ec47e;color:#0f0f13;border-radius:40px;padding:16px 34px;font-size:64px;font-weight:800}
.ahora{position:absolute;left:0;right:0;top:250px;text-align:center}
.cta{align-items:center;text-align:center}
'''

ESCENAS = f'''
<div class="sc" data-a="0" data-b="2.5">
  <div class="chat" data-in="0.05" data-fx="pop" data-sfx="chime"><div class="h">Tu gestoría</div><div class="m">¿Me pasas la factura del gasoil de marzo?</div></div>
</div>

<div class="sc" data-a="2.5" data-b="5.0" style="justify-content:flex-start">
  <div class="antes" data-in="2.55" data-fx="pop" data-sfx="thud">Antes 😰</div>
  {chips}
  <div class="timer" id="timer">00:00</div>
  <h1 style="position:absolute;left:0;right:0;top:1420px;text-align:center;font-size:96px" data-in="3.0" data-fx="pop" data-sfx="none">23 minutos <span>buscando…</span></h1>
</div>

<div class="sc" data-a="5.0" data-b="14.4" style="justify-content:flex-start">
  <div class="ahora" data-in="5.05" data-fx="pop" data-sfx="whoosh"><h1 style="font-size:84px;margin:0">Ahora: <span>desde el móvil</span></h1></div>
  <div class="phone" data-in="5.3" data-fx="up" data-sfx="none"><div class="scr" id="scr">
    <div class="top">{LOGO}<span>Trim<b>Gest</b></span></div>
    <div class="tabs"><div class="tab" id="tTodos">Todos</div><div class="tab" id="tProv">Proveedores</div><div class="tab">Clientes</div><div class="tab">Nóminas</div></div>
    <div class="buscar" id="bus">Buscar proveedor, cliente o trabajador...</div>
    <div id="lista">{filas}</div>
    <div class="pdf" id="pdf"><h3>FACTURA</h3><div style="font-size:38px;margin-top:10px">Gasolinera Sol · 12/03/2027</div>
      <div class="ln" style="width:70%"></div><div class="ln" style="width:55%"></div><div class="ln" style="width:80%"></div><div class="ln" style="width:40%"></div>
      <div class="tot">Total 74,10 €</div></div>
  </div><div class="dedo" id="dedo"></div></div>
  <div class="t3" data-in="12.2" data-fx="stamp" data-sfx="thud">⏱ 3 s</div>
</div>

<div class="sc" data-a="14.4" data-b="17.0" style="align-items:center;text-align:center">
  <h1 class="ww" style="font-size:104px">Sin carpetas. <span>Sin ordenar nada.</span></h1>
  <h1 data-in="15.7" data-fx="up" data-sfx="none" style="font-size:72px;margin-top:40px;color:#e0d8cc">Buscas por proveedor <span>y ya está.</span></h1>
</div>

<div class="sc cta" data-a="17.0" data-b="99">
  <div data-in="17.1" data-fx="stamp" data-sfx="thud">{LOGO_BIG}</div>
  <h1 data-in="17.5" data-fx="pop" style="font-size:110px;margin-top:40px">trim<span>gest.es</span></h1>
  <div class="badge" data-in="18.1" data-fx="pop">Pruébalo gratis · Guárdalo 📌</div>
</div>
'''

JS = '''
const CH=[...document.querySelectorAll('.chaos')], FI=[...document.querySelectorAll('.fila')];
const TAPS=[[6.4,'tProv'],[7.1,'bus'],[10.0,'vp']];
function centro(el){ const r=el.getBoundingClientRect(), p=document.getElementById('dedo').parentElement.getBoundingClientRect(); return [r.left-p.left+r.width/2, r.top-p.top+r.height/2]; }
window.extra=function(t){
  CH.forEach((c,i)=>{ const a=2.6+i*0.13, p=cl((t-a)/0.3); const r=(k)=>{const s=Math.sin(i*91.7+k*17.3)*43758.5;return s-Math.floor(s)};
    const x=r(1)*560+Math.sin(t*(1.6+r(2))+i)*60, y=720+r(3)*600+Math.cos(t*(1.3+r(4))+i)*50;
    c.style.transform=`translate(${x}px,${y}px) rotate(${(r(5)-.5)*24+Math.sin(t*3+i)*6}deg) scale(${0.7+0.3*p})`; c.style.opacity=p; });
  const tm=document.getElementById('timer'); if(tm){ const s=Math.round(1427*cl((t-2.7)/2.1)); tm.textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0'); }
  // pantalla
  const prov=t>6.55; document.getElementById('tTodos').className='tab'+(prov?'':' on'); document.getElementById('tProv').className='tab'+(prov?' on':'');
  const q='gasolinera', k=Math.floor(q.length*cl((t-7.35)/1.0)); const b=document.getElementById('bus');
  b.textContent = t>7.2 ? (q.slice(0,k)+((Math.floor(t*3)%2&&t<8.8)?'|':'')) : 'Buscar proveedor, cliente o trabajador...'; b.className='buscar'+(t>7.2?' act':'');
  const f=cl((t-8.0)/0.5);
  FI.forEach(el=>{ const hit=el.dataset.n==='Gasolinera Sol'; el.className='fila'+(hit&&t>8.5?' hit':'');
    if(hit){ el.style.opacity=1; el.style.transform='none'; el.style.marginTop='14px'; el.style.maxHeight='none'; }
    else { el.style.opacity=1-f; el.style.transform=`scaleY(${1-f})`; el.style.marginTop=(14*(1-f))+'px'; el.style.maxHeight=(150*(1-f))+'px'; el.style.overflow='hidden'; el.style.paddingTop=el.style.paddingBottom=(24*(1-f))+'px'; } });
  let vp=document.getElementById('vp'); const hitEl=FI.find(e=>e.dataset.n==='Gasolinera Sol');
  if(!vp){ vp=document.createElement('div'); vp.id='vp'; vp.className='verpdf'; vp.textContent='Ver PDF'; hitEl.after(vp); }
  vp.style.display=t>8.9?'block':'none'; vp.style.opacity=cl((t-8.9)/0.3); vp.style.transform=t>9.95&&t<10.15?'scale(.95)':'none';
  const pd=document.getElementById('pdf'); const pp=t<10.2?0:1-Math.pow(1-cl((t-10.2)/0.5),3); pd.style.bottom=(-900+900*pp)+'px';
  // dedo
  const d=document.getElementById('dedo'); let on=0, pos=null;
  for(const [a,id] of TAPS){ const el=document.getElementById(id); if(!el||el.offsetParent===null&&id==='vp'&&t<8.9) continue; if(t>a-0.5&&t<a+0.35){ pos=centro(el); on=t<a?cl((t-a+0.5)/0.2):1-cl((t-a)/0.35); } }
  if(pos){ d.style.left=pos[0]+'px'; d.style.top=pos[1]+'px'; } d.style.opacity=on; d.style.transform=`scale(${on>0?1-0.25*Math.max(0,Math.sin(Math.PI*cl((t%10))))*0:1})`;
};
'''

TICS = ''.join(f'<span data-in="{7.35 + i*0.1:.2f}" data-fx="none" data-sfx="pop"></span>' for i in range(10)) + \
       '<span data-in="6.4" data-fx="none" data-sfx="pop"></span><span data-in="10.0" data-fx="none" data-sfx="pop"></span>' + \
       '<span data-in="8.5" data-fx="none" data-sfx="ding"></span><span data-in="10.3" data-fx="none" data-sfx="whoosh"></span>'
RELOJ = ''.join(f'<span data-in="{2.7 + i*0.11:.2f}" data-fx="none" data-sfx="pop"></span>' for i in range(18))
ESCENAS = ESCENAS.replace('<div class="timer"', RELOJ + '<div class="timer"', 1).replace('<div class="t3"', TICS + '<div class="t3"', 1)

if __name__ == '__main__':
    if sys.argv[1] == 'frames':
        render(ESCENAS, CSS, DUR, [float(x) for x in sys.argv[2:]], JS)
    else:
        render(ESCENAS, CSS, DUR, sys.argv[2], JS)
