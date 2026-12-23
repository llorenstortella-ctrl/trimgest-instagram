"""Reel: importar facturas por email (herramienta de TrimGest). Con música y efectos, sin voz.
Uso: python3 reel_email.py frames 2 5 ...  |  python3 reel_email.py video salida.mp4"""
import sys
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
from reel_motor import render, LOGO_BIG

DUR = 23.0

CSS = '''
.mail{position:relative;font-size:230px;margin-top:60px;align-self:flex-start}
.mail .n{position:absolute;top:10px;right:-40px;min-width:110px;height:110px;padding:0 20px;border-radius:60px;background:#e0574a;color:#fff;font-size:60px;font-weight:800;display:flex;align-items:center;justify-content:center}
.inbox{margin-top:60px}
.em{display:flex;align-items:center;gap:28px;background:#16161e;border:2px solid #24243a;border-radius:24px;padding:28px 32px;margin:16px 0;font-size:40px;color:#9a90b4}
.em b{color:#d8d2e6;font-weight:600}
.em.hl{border-color:#e8c87a;color:#e8c87a;opacity:.55}
.card{margin-top:60px;background:#f3efe7;color:#2a2a33;border-radius:30px;padding:46px 50px;font-size:42px;position:relative}
.card .l{color:#7a7486;font-size:34px}
.card .att{margin-top:26px;background:#e6e0d4;border-radius:16px;padding:20px 26px;font-weight:600;display:inline-block}
.card .btn{margin-top:34px;background:#e8c87a;color:#16161e;border-radius:18px;padding:22px 40px;font-weight:700;display:inline-block}
.plane{position:absolute;right:60px;bottom:40px;font-size:110px}
.rows{margin-top:50px}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:30px;margin-top:70px}
.tile{position:relative;border:3px solid #2e2e44;border-radius:30px;padding:46px 40px;font-size:64px;font-weight:700;color:#9a90b4}
.tile small{display:block;font-size:32px;font-weight:400;margin-top:8px}
.tile.on{border-color:#e8c87a;color:#e8c87a}
.plus{position:absolute;top:-34px;right:-20px;background:#7ec47e;color:#0f0f13;border-radius:40px;padding:12px 26px;font-size:44px;font-weight:800}
.toast{background:#f3efe7;color:#2a2a33;border-radius:34px;padding:38px 44px;display:flex;gap:30px;align-items:center;box-shadow:0 30px 70px #000a;margin-bottom:70px}
.toast .ic{font-size:90px}
.toast b{display:block;font-size:40px}
.toast span{font-size:36px;color:#55505e}
.cta{align-items:center;text-align:center}
'''

ESCENAS = f'''
<div class="sc" data-a="0" data-b="3.4">
  <h1 class="ww">El proveedor te manda la factura <span>por email…</span></h1>
  <div class="mail" data-in="1.5" data-fx="stamp" data-sfx="thud">📧<div class="n" id="cnt">1</div></div>
</div>

<div class="sc" data-a="3.4" data-b="6.6">
  <h1 class="ww">…y ahí se queda, <span>perdida.</span></h1>
  <div class="inbox">
    <div class="em" data-in="4.2" data-fx="up">✉️ <div><b>Ofertas de enero</b> · Newsletter</div></div>
    <div class="em" data-in="4.4" data-fx="up">✉️ <div><b>Re: presupuesto baño</b> · Cliente</div></div>
    <div class="em hl" data-in="4.6" data-fx="up">📎 <div><b>Factura nº 347</b> · Proveedor</div></div>
    <div class="em" data-in="4.8" data-fx="up">✉️ <div><b>Tu pedido ha salido</b> · Tienda</div></div>
    <div class="em" data-in="5.0" data-fx="up">✉️ <div><b>Re: Re: Re: horario</b> · Obra</div></div>
  </div>
</div>

<div class="sc" data-a="6.6" data-b="10.2">
  <div class="pov" data-in="6.7" data-fx="pop">Con TrimGest:</div>
  <h1 class="ww"><span>Reenvíala.</span> Y ya está.</h1>
  <div class="card" data-in="7.7" data-fx="up">
    <div class="l">Para:</div><div><b>tu dirección de facturas de TrimGest</b></div>
    <div class="att">📎 Factura_347.pdf</div><br>
    <div class="btn">Reenviar</div>
    <div class="plane" data-in="9.2" data-fx="fly" data-sfx="send">✈️</div>
  </div>
</div>

<div class="sc" data-a="10.2" data-b="13.8">
  <div class="pov" data-in="10.3" data-fx="pop">La IA lee el PDF</div>
  <div class="rows">
    <div class="row" data-in="11.0" data-fx="left" data-sfx="ding"><span class="k">Proveedor</span><span class="v">Materiales Ejemplo<span class="ck">✓</span></span></div>
    <div class="row" data-in="11.4" data-fx="left" data-sfx="ding"><span class="k">Fecha</span><span class="v">15/01/2027<span class="ck">✓</span></span></div>
    <div class="row" data-in="11.8" data-fx="left" data-sfx="ding"><span class="k">Base</span><span class="v">200,00 €<span class="ck">✓</span></span></div>
    <div class="row" data-in="12.2" data-fx="left" data-sfx="ding"><span class="k">IVA 21 %</span><span class="v">42,00 €<span class="ck">✓</span></span></div>
    <div class="row" data-in="12.6" data-fx="left" data-sfx="ding"><span class="k">Total</span><span class="v">242,00 €<span class="ck">✓</span></span></div>
  </div>
</div>

<div class="sc" data-a="13.8" data-b="16.8">
  <h1 class="ww">Y se guarda sola en <span>su trimestre.</span></h1>
  <div class="tiles">
    <div class="tile on" data-in="14.9" data-fx="pop" data-sfx="none">1T<small>ene – mar</small><div class="plus" data-in="15.6" data-fx="stamp">+1</div></div>
    <div class="tile" data-in="15.0" data-fx="pop" data-sfx="none">2T<small>abr – jun</small></div>
    <div class="tile" data-in="15.1" data-fx="pop" data-sfx="none">3T<small>jul – sep</small></div>
    <div class="tile" data-in="15.2" data-fx="pop">4T<small>oct – dic</small></div>
  </div>
</div>

<div class="sc" data-a="16.8" data-b="19.4">
  <div class="toast" data-in="17.0" data-fx="drop" data-sfx="chime"><div class="ic">📩</div><div><b>TrimGest</b><span>Hemos procesado tu email con 1 archivo.</span></div></div>
  <h1 class="ww">Y te llega <span>el resumen.</span></h1>
</div>

<div class="sc cta" data-a="19.4" data-b="99">
  <div data-in="19.5" data-fx="stamp">{LOGO_BIG}</div>
  <h1 data-in="19.9" data-fx="pop" style="font-size:118px;margin-top:40px">Reenvía y <span>olvídate.</span></h1>
  <div class="badge" data-in="20.6" data-fx="pop">Pruébalo gratis en trimgest.es</div>
</div>
'''

JS = '''window.extra=function(t){ const c=document.getElementById('cnt'); if(c) c.textContent = Math.max(1, Math.round(1 + 26*cl((t-1.8)/1.3))); };'''

if __name__ == '__main__':
    if sys.argv[1] == 'frames':
        render(ESCENAS, CSS, DUR, [float(x) for x in sys.argv[2:]], JS)
    else:
        render(ESCENAS, CSS, DUR, sys.argv[2], JS)
