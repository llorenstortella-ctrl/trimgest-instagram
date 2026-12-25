"""Reel profesional: «Date de alta en TrimGest en menos de 1 minuto». Pantallas fieles a la web:
landing («El papeleo del trimestre, resuelto en minutos» + «Empezar gratis»), formulario «Crear cuenta» (Nombre de tu empresa, Email,
Contraseña, Confirmar contraseña), bienvenida («Bienvenido a TrimGest»), «+ Subir» → «¿Qué quieres subir?» → Factura de proveedor → la IA rellena.
Uso: python3 reel_alta.py frames 2 5 ...  |  python3 reel_alta.py video salida.mp4"""
import sys
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
from reel_motor import render, LOGO_BIG, LOGO

DUR = 25.0
STOP = 20.6       # el cronómetro se para aquí, marcando 0:48

CSS = '''
.crono{position:absolute;right:60px;top:120px;background:#16161e;border:3px solid #e8c87a;border-radius:40px;padding:14px 30px;font-size:52px;font-weight:800;color:#e8c87a;font-variant-numeric:tabular-nums;opacity:0}
.crono.stop{border-color:#7ec47e;color:#7ec47e}
.big{font-size:240px;font-weight:800;color:#e8c87a;text-align:center;font-variant-numeric:tabular-nums;letter-spacing:-6px}
.phone{position:absolute;left:0px;top:330px;width:900px;height:1290px;border-radius:70px;background:#000;padding:22px;box-shadow:0 40px 90px #000c}
.scr{position:relative;width:100%;height:100%;border-radius:50px;background:#0f0f13;overflow:hidden}
.pg{position:absolute;inset:0;padding:70px 44px;opacity:0}
.url{background:#1e1e28;border-radius:16px;padding:14px 22px;font-size:28px;color:#9a90b4;text-align:center}
.top{display:flex;align-items:center;gap:14px;font-size:42px;font-weight:700;margin-top:40px} .top b{color:#e8c87a}
.hero{font-size:74px;font-weight:800;line-height:1.05;letter-spacing:-2px;margin-top:80px} .hero span{color:#e8c87a}
.btnp{display:inline-block;margin-top:60px;background:#e8c87a;color:#0f0f13;border-radius:18px;padding:28px 46px;font-size:38px;font-weight:800}
.auth{text-align:center}
.auth h2{font-size:58px;font-weight:800;margin-top:60px}
.inp{margin-top:26px;background:#1e1e28;border:2px solid #2a2a3a;border-radius:18px;padding:26px 28px;font-size:36px;color:#6a6070;text-align:left;min-height:96px;white-space:nowrap;overflow:hidden}
.inp.act{border-color:#e8c87a;color:#e0d8cc}
.abtn{margin-top:40px;background:#e8c87a;color:#0f0f13;border-radius:18px;padding:28px;font-size:40px;font-weight:800}
.welcome{position:absolute;left:44px;right:44px;top:300px;background:#16161e;border:2px solid #e8c87a;border-radius:34px;padding:56px 44px;text-align:center}
.welcome h3{font-size:56px;font-weight:800;margin-top:24px} .welcome p{font-size:34px;color:#e0d8cc;line-height:1.4;margin-top:24px}
.tag{display:inline-block;margin-top:34px;border:3px solid #7ec47e;color:#7ec47e;border-radius:40px;padding:14px 30px;font-size:34px;font-weight:700}
.bar{display:flex;justify-content:space-between;align-items:center}
.subir{background:#e8c87a;color:#0f0f13;border-radius:16px;padding:18px 30px;font-size:34px;font-weight:800}
.menu{margin-top:40px;background:#16161e;border:1px solid #2a2a3a;border-radius:26px;padding:30px;opacity:0}
.menu .h{font-size:34px;color:#9a90b4;font-weight:700;margin-bottom:12px}
.opt{background:#1e1e28;border:1px solid #2a2a3a;border-radius:16px;padding:24px 26px;font-size:36px;font-weight:600;margin-top:14px}
.opt.sel{border-color:#e8c87a;color:#e8c87a}
.fila{display:flex;justify-content:space-between;align-items:center;background:#16161e;border:1px solid #24243a;border-radius:18px;padding:24px 28px;margin-top:16px;font-size:36px;opacity:0}
.fila .k{color:#9a90b4} .fila .v{font-weight:700;display:flex;gap:18px;align-items:center}
.ck{width:52px;height:52px;border-radius:14px;background:#7ec47e;color:#0f0f13;display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:800}
.dedo{position:absolute;width:90px;height:90px;border-radius:50%;background:rgba(255,255,255,.35);border:4px solid rgba(255,255,255,.85);opacity:0;margin:-45px 0 0 -45px;z-index:5}
.cta{align-items:center;text-align:center}
'''

FILAS = [('Proveedor', 'Materiales Sol'), ('Fecha', '12/01/2027'), ('Base', '380,00 €'), ('IVA 21 %', '79,80 €'), ('Total', '459,80 €')]
filas = ''.join(f'<div class="fila" id="r{i}"><span class="k">{k}</span><span class="v">{v}<span class="ck">✓</span></span></div>' for i, (k, v) in enumerate(FILAS))

ESCENAS = f'''
<div class="sc" data-a="0" data-b="2.6" style="align-items:center;text-align:center">
  <h1 data-in="0.05" data-fx="pop" data-sfx="none" style="font-size:92px">¿Cuánto se tarda en <span>empezar?</span></h1>
  <div class="big" id="big" data-in="0.6" data-fx="stamp" data-sfx="thud">0:00</div>
</div>

<div class="sc" data-a="2.6" data-b="21.0" style="justify-content:flex-start">
  <div class="phone" data-in="2.65" data-fx="up" data-sfx="whoosh"><div class="scr">
    <div class="pg" id="p1">
      <div class="url">🔒 trimgest.es</div>
      <div class="top">{LOGO}<span>Trim<b>Gest</b></span></div>
      <div class="hero">El papeleo del trimestre, resuelto en <span>minutos</span></div>
      <div class="btnp" id="bEmpezar">Empezar gratis</div>
    </div>
    <div class="pg auth" id="p2">
      <div>{LOGO}</div><h2>Crear cuenta</h2>
      <div class="inp" id="i0">Nombre de tu empresa</div>
      <div class="inp" id="i1">Email</div>
      <div class="inp" id="i2">Contraseña</div>
      <div class="inp" id="i3">Confirmar contraseña</div>
      <div class="abtn" id="bCrear">Crear cuenta</div>
    </div>
    <div class="pg" id="p3">
      <div class="welcome"><div>{LOGO}</div><h3>Bienvenido a TrimGest</h3><p>Gestiona tus facturas y nóminas con IA.</p><div class="tag">Sin tarjeta</div></div>
    </div>
    <div class="pg" id="p4">
      <div class="bar"><div class="top" style="margin:0">{LOGO}<span>Trim<b>Gest</b></span></div><div class="subir" id="bSubir">+ Subir</div></div>
      <div class="menu" id="menu"><div class="h">📋 ¿Qué quieres subir?</div>
        <div class="opt" id="oProv">📄 Factura de proveedor</div><div class="opt">🧾 Factura de cliente</div><div class="opt">👤 Nómina</div></div>
      <div id="filas">{filas}</div>
    </div>
  </div><div class="dedo" id="dedo"></div></div>
</div>

<div class="sc" data-a="21.0" data-b="22.8" style="align-items:center;text-align:center">
  <div class="big" data-in="21.05" data-fx="stamp" data-sfx="thud" style="color:#7ec47e">0:48</div>
  <h1 data-in="21.5" data-fx="pop" data-sfx="none" style="font-size:96px">Ya está.</h1>
</div>

<div class="sc cta" data-a="22.8" data-b="99">
  <div data-in="22.9" data-fx="stamp" data-sfx="thud">{LOGO_BIG}</div>
  <h1 data-in="23.3" data-fx="pop" style="font-size:110px;margin-top:40px">trim<span>gest.es</span></h1>
  <div class="badge" data-in="23.8" data-fx="pop">Gratis y sin tarjeta</div>
</div>
<div class="crono" id="crono">0:00</div>
'''

JS = '''
const PAGES=[['p1',2.8,5.0],['p2',5.0,11.7],['p3',11.7,14.2],['p4',14.2,21.0]];
const CAMPOS=[['i0','Reformas Ejemplo',5.6,6.6],['i1','hola@reformasejemplo.es',6.8,8.1],['i2','••••••••',8.3,8.9],['i3','••••••••',9.1,9.7]];
const TAPS=[[4.4,'bEmpezar'],[5.5,'i0'],[6.7,'i1'],[8.2,'i2'],[9.0,'i3'],[10.6,'bCrear'],[15.0,'bSubir'],[16.0,'oProv']];
function centro(el){ const r=el.getBoundingClientRect(), p=document.getElementById('dedo').parentElement.getBoundingClientRect(); return [r.left-p.left+r.width/2, r.top-p.top+r.height/2]; }
function mmss(s){ s=Math.max(0,Math.floor(s)); return Math.floor(s/60)+':'+String(s%60).padStart(2,'0'); }
window.extra=function(t){
  // cronómetro: la escena dura ~20 s pero marca 48 s reales (se acelera), y se para
  const sim = t<STOP ? 48*cl((t-0.6)/(STOP-0.6)) : 48;
  const b=document.getElementById('big'); if(b) b.textContent=mmss(sim);
  const c=document.getElementById('crono'); c.textContent=mmss(sim); c.style.opacity=(t>2.7&&t<21.0)?1:0; c.className='crono'+(t>=STOP?' stop':'');
  PAGES.forEach(([id,a,z])=>{ const el=document.getElementById(id); const i=cl((t-a)/0.25), o=cl((z-t)/0.25); el.style.opacity=Math.min(i,o); el.style.transform=`translateX(${(1-i)*80}px)`; });
  CAMPOS.forEach(([id,txt,a,z])=>{ const el=document.getElementById(id); const k=Math.floor(txt.length*cl((t-a)/(z-a))); if(t>a-0.15){ el.textContent=txt.slice(0,k)+((t<z&&Math.floor(t*4)%2)?'|':''); el.className='inp act'; } });
  document.getElementById('bCrear').style.transform=t>10.55&&t<10.75?'scale(.96)':'none';
  document.getElementById('bSubir').style.transform=t>14.95&&t<15.15?'scale(.94)':'none';
  const m=document.getElementById('menu'); const mo=cl((t-15.2)/0.25)*(1-cl((t-16.5)/0.25)); m.style.opacity=mo; m.style.display=t>16.8?'none':'block';
  document.getElementById('oProv').className='opt'+(t>16.0?' sel':'');
  [0,1,2,3,4].forEach(i=>{ const el=document.getElementById('r'+i); const p=cl((t-17.0-i*0.45)/0.3); el.style.opacity=p; el.style.transform=`translateX(${(1-p)*-60}px)`; });
  const d=document.getElementById('dedo'); let on=0,pos=null;
  for(const [a,id] of TAPS){ if(t>a-0.45&&t<a+0.3){ const el=document.getElementById(id); pos=centro(el); on=t<a?cl((t-a+0.45)/0.2):1-cl((t-a)/0.3); } }
  if(pos){ d.style.left=pos[0]+'px'; d.style.top=pos[1]+'px'; } d.style.opacity=on;
};
'''.replace('STOP', str(STOP))

TICS = ''.join(f'<span data-in="{a + i*0.1:.2f}" data-fx="none" data-sfx="pop"></span>' for a, n in ((5.6, 9), (6.8, 12), (8.3, 6), (9.1, 6)) for i in range(n)) + \
       ''.join(f'<span data-in="{a}" data-fx="none" data-sfx="pop"></span>' for a in (4.4, 10.6, 15.0, 16.0)) + \
       '<span data-in="11.75" data-fx="none" data-sfx="chime"></span>' + \
       ''.join(f'<span data-in="{17.0 + i*0.45:.2f}" data-fx="none" data-sfx="ding"></span>' for i in range(5)) + \
       f'<span data-in="{STOP}" data-fx="none" data-sfx="ding"></span>'
ESCENAS = ESCENAS.replace('<div class="phone"', TICS + '<div class="phone"', 1)

if __name__ == '__main__':
    if sys.argv[1] == 'frames':
        render(ESCENAS, CSS, DUR, [float(x) for x in sys.argv[2:]], JS)
    else:
        render(ESCENAS, CSS, DUR, sys.argv[2], JS)
