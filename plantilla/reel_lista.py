"""Reel viral «Como si no tuviera un negocio que llevar» (lista interminable), para subir a mano el 26/12.
Uso: python3 reel_lista.py frames 2 5 ...  |  python3 reel_lista.py video salida.mp4"""
import sys
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
from reel_motor import render, LOGO_BIG

DUR = 17.0
ITEMS = ['Contestar al cliente del «ya que estás…»', 'Pasar el presupuesto del baño', 'Pedir azulejos para el lunes', 'Llamar al fontanero (otra vez)',
         'Buscar el ticket del gasoil', 'Facturar la obra de noviembre', 'Cobrar al de la cocina', 'Revisar la furgo', 'Cuadrar el banco',
         'Devolver 14 llamadas perdidas', 'Pedir material para enero', 'Responder 37 WhatsApps', 'Arreglar la escalera', 'Ir a por el bocadillo',
         'Mirar si el cliente ha pagado', 'Cerrar el trimestre el día 31', 'Mandar todas las facturas a la gestoría', 'Comer turrón', 'Dormir (?)',
         'Presupuesto de la terraza', 'Llamar al proveedor de ventanas', 'Sacar la basura de la obra', 'Contestar a la gestoría', 'Descansar 😅']
HIT = ITEMS.index('Mandar todas las facturas a la gestoría')
REP = ITEMS * 3
HITM = len(ITEMS) + HIT          # la tarea de las facturas en la copia del medio
lista = ''.join(f'<div class="it{" hit" if i == HITM else ""}" id="it{i}"><span class="bx"></span>{t}</div>' for i, t in enumerate(REP))

CSS = '''
.big{font-size:220px;margin-top:40px}
.scroll{position:absolute;left:0;right:0;top:470px;height:1100px;overflow:hidden;-webkit-mask-image:linear-gradient(180deg,transparent,#000 12%,#000 85%,transparent)}
.inner{position:absolute;left:0;right:0;top:0}
.it{display:flex;align-items:center;gap:30px;font-size:50px;font-weight:600;color:#e0d8cc;padding:22px 0;border-bottom:2px solid #1f1f2c}
.bx{flex:none;width:58px;height:58px;border-radius:14px;border:4px solid #4a4a66}
.it.hit{color:#fff;background:#e8c87a1f;border-radius:18px;padding-left:18px;padding-right:18px}
.it.hit .bx{border-color:#e8c87a}
.it.done{color:#7ec47e;text-decoration:line-through;text-decoration-thickness:5px}
.it.done .bx{background:#7ec47e;border-color:#7ec47e}
.tit{position:absolute;left:0;right:0;top:250px}
.cta{align-items:center;text-align:center}
'''

ESCENAS = f'''
<div class="sc" data-a="0" data-b="2.4">
  <div class="pov" data-in="0.05" data-fx="pop" data-sfx="pop">POV:</div>
  <h1 class="ww" style="font-size:100px">es 26 de diciembre y por fin <span>descansas…</span></h1>
  <div class="big" data-in="1.5" data-fx="stamp">🛋️</div>
</div>

<div class="sc" data-a="2.4" data-b="12.6" style="justify-content:flex-start">
  <div class="tit"><h1 data-in="2.45" data-fx="pop" data-sfx="whoosh" style="font-size:76px;margin:0">Como si no tuviera <span>un negocio que llevar:</span></h1></div>
  <div class="scroll"><div class="inner" id="inner">{lista}</div></div>
</div>

<div class="sc cta" data-a="12.6" data-b="99">
  <h1 data-in="12.7" data-fx="pop" data-sfx="whoosh" style="font-size:100px">Una menos.</h1>
  <h1 data-in="13.3" data-fx="up" data-sfx="none" style="font-size:66px;margin-top:30px;color:#e0d8cc">Las facturas, en TrimGest:<br>subes el PDF y se lo compartes<br>a tu gestoría con un enlace.</h1>
  <div data-in="14.4" data-fx="stamp" data-sfx="thud" style="margin-top:50px">{LOGO_BIG}</div>
  <div class="badge" data-in="15.0" data-fx="pop">trimgest.es · gratis y sin tarjeta</div>
</div>
'''

JS = f'''
const NT={len(ITEMS)*3}, HIT={len(ITEMS)+HIT};
window.extra=function(t){{
  const inner=document.getElementById('inner'); if(!inner) return;
  const it=document.getElementById('it'+HIT); const tgt = it.offsetTop - 420;
  // la lista sube cada vez más rápido y frena justo en la tarea de las facturas
  const q=Math.max(0,Math.min(1,(t-2.6)/7.4)); const e = q<.5 ? 4*q*q*q : 1-Math.pow(-2*q+2,3)/2;
  const y = -200 + (tgt+200)*e;
  inner.style.transform=`translateY(${{-y}}px)`;
  for(let i=0;i<NT;i++){{ const el=document.getElementById('it'+i); const r=Math.sin(i*91.7)*43758.5; const rr=r-Math.floor(r);
    const on = i!==HIT && rr<0.35 && t>3+rr*12;
    el.classList.toggle('done', on || (i===HIT && t>10.9)); }}
  it.style.transform = (t>10.1&&t<10.9) ? `scale(${{1.04+0.04*Math.sin((t-10.1)*30)}})` : 'none';
}};
'''
TICS = ''.join(f'<span data-in="{3.0 + i*0.35:.2f}" data-fx="none" data-sfx="pop"></span>' for i in range(18)) + \
       '<span data-in="10.2" data-fx="none" data-sfx="thud"></span><span data-in="10.9" data-fx="none" data-sfx="ding"></span>'
ESCENAS = ESCENAS.replace('<div class="scroll">', TICS + '<div class="scroll">', 1)

if __name__ == '__main__':
    if sys.argv[1] == 'frames':
        render(ESCENAS, CSS, DUR, [float(x) for x in sys.argv[2:]], JS)
    else:
        render(ESCENAS, CSS, DUR, sys.argv[2], JS)
