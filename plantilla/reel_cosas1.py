"""Reel viral serie numerada «Cosas que solo entiende un autónomo #1» con contador 0/5 (1 de enero de 2027).
Uso: python3 reel_cosas1.py frames 2 5 ...  |  python3 reel_cosas1.py video salida.mp4"""
import sys
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
from reel_motor import render, LOGO_BIG, _musica

DUR = 28.0
HITS = [5.7, 9.3, 12.9, 16.5, 20.1]   # momento en que cada «cosa» suma 1 al contador

CSS = '''
.cnt{position:absolute;top:138px;right:90px;display:flex;align-items:center;gap:14px;padding:16px 30px;border-radius:60px;
     background:#1a1a24;border:3px solid #e8c87a;font-size:46px;font-weight:700;color:#e8c87a;opacity:0}
.num{font-size:58px;font-weight:800;color:#e8c87a;letter-spacing:-1px}
.lab{font-size:54px;font-weight:600;color:#9a90b4;margin-bottom:30px}
.bub{max-width:820px;padding:34px 40px;border-radius:40px;font-size:54px;line-height:1.25;font-weight:500;margin-top:26px}
.bub small{display:block;font-size:34px;font-weight:700;margin-bottom:10px}
.bl{background:#24243a;color:#f0ede8;border-bottom-left-radius:10px;align-self:flex-start}
.bl small{color:#7ec47e}
.br{background:#e8c87a;color:#0f0f13;border-bottom-right-radius:10px;align-self:flex-end}
.wa{display:flex;align-items:center;justify-content:space-between;gap:30px;background:#1d2a20;border-radius:30px 30px 30px 8px;
    padding:28px 34px;font-size:44px;font-weight:600;color:#e0d8cc;margin-top:22px;width:900px;white-space:nowrap}
.wa i{font-style:normal;font-size:36px;color:#7ec47e;font-weight:600;white-space:nowrap}
.clock{font-size:250px;font-weight:800;color:#e8c87a;letter-spacing:-8px;line-height:1;text-align:center}
.tks{position:relative;height:330px;margin-top:30px}
.tk{position:absolute;font-size:150px}
.barw{height:130px;border-radius:26px;background:#1a1a24;margin-top:40px;overflow:hidden;position:relative}
.bar{position:absolute;left:0;top:0;bottom:0;width:100%;background:linear-gradient(90deg,#7ec47e,#a9dca9);border-radius:26px}
.cut{font-size:60px;font-weight:700;color:#ff8a7a;margin-top:22px}
.lock{align-items:center;text-align:center}
.ltime{font-size:230px;font-weight:300;letter-spacing:-6px;line-height:1;color:#f0ede8}
.ldate{font-size:50px;color:#e0d8cc;margin-top:10px}
.noti{margin-top:70px;width:900px;text-align:left;background:#ffffff14;border:2px solid #ffffff22;border-radius:40px;padding:34px 40px;font-size:50px;line-height:1.25}
.noti b{display:flex;justify-content:space-between;font-size:36px;color:#9a90b4;font-weight:600;margin-bottom:12px}
.big5{font-size:380px;font-weight:800;color:#e8c87a;letter-spacing:-12px;line-height:1;text-align:center}
.cta{align-items:center;text-align:center}
'''

ESCENAS = f'''
<div class="cnt" id="cnt">✋ <span id="cv">0</span>/5</div>

<div class="sc" data-a="0" data-b="2.9">
  <div class="pov" data-in="0.05" data-fx="pop">Cosas que solo entiende</div>
  <h1 class="ww" style="font-size:150px">un autónomo <span>#1</span></h1>
  <div class="lab" data-in="1.6" data-fx="up" style="margin-top:60px;color:#e0d8cc">Cuenta cuántas te han pasado 👆</div>
</div>

<div class="sc" data-a="2.9" data-b="6.5">
  <div class="num" data-in="3.0" data-fx="left">1.</div>
  <div class="lab" data-in="3.1" data-fx="left" data-sfx="none">Que te digan:</div>
  <div class="bub bl" data-in="3.4" data-fx="left"><small>Tu cuñado</small>«Tú que eres tu propio jefe, te cogerás vacaciones cuando quieras, ¿no?»</div>
  <div class="bub br" data-in="4.9" data-fx="right" data-sfx="send">Claro. El 15 de agosto, de 4 a 5. 🙃</div>
</div>

<div class="sc" data-a="6.5" data-b="10.1">
  <div class="num" data-in="6.6" data-fx="left">2.</div>
  <h1 style="font-size:96px;margin:0 0 30px" data-in="6.7" data-fx="pop" data-sfx="none">«Ya te pago la <span>semana que viene</span>»</h1>
  <div class="wa" data-in="7.6" data-fx="left">Ya te pago la semana que viene 👍 <i>lun 3</i></div>
  <div class="wa" data-in="8.0" data-fx="left">Ya te pago la semana que viene 👍 <i>lun 10</i></div>
  <div class="wa" data-in="8.4" data-fx="left">Ya te pago la semana que viene 👍 <i>lun 17</i></div>
  <div class="wa" data-in="8.8" data-fx="left">Ya te pago la semana que viene 👍 <i>lun 24</i></div>
</div>

<div class="sc" data-a="10.1" data-b="13.7">
  <div class="num" data-in="10.2" data-fx="left">3.</div>
  <div class="clock" data-in="10.3" data-fx="stamp" id="clk">23:47</div>
  <h1 style="font-size:84px;text-align:center" data-in="10.9" data-fx="up" data-sfx="none">Buscando <span>UN</span> ticket<br>en la guantera</h1>
  <div class="tks">
    <div class="tk" style="left:40px;top:40px;transform:rotate(-14deg)" data-in="11.5" data-fx="drop">🧾</div>
    <div class="tk" style="left:250px;top:120px;transform:rotate(10deg)" data-in="11.8" data-fx="drop">🧾</div>
    <div class="tk" style="left:450px;top:20px;transform:rotate(-4deg)" data-in="12.1" data-fx="drop">🧾</div>
    <div class="tk" style="left:660px;top:110px;transform:rotate(18deg)" data-in="12.4" data-fx="drop">🧾</div>
  </div>
</div>

<div class="sc" data-a="13.7" data-b="17.3">
  <div class="num" data-in="13.8" data-fx="left">4.</div>
  <h1 style="font-size:96px;margin:0" data-in="13.9" data-fx="pop" data-sfx="none">Lo que facturas…</h1>
  <div class="barw" data-in="14.2" data-fx="up"><div class="bar" id="bar"></div></div>
  <div class="cut" data-in="14.9" data-fx="left">✂️ IVA</div>
  <div class="cut" data-in="15.3" data-fx="left">✂️ IRPF</div>
  <div class="cut" data-in="15.7" data-fx="left">✂️ Cuota de autónomos</div>
  <h1 style="font-size:88px;white-space:nowrap" data-in="16.2" data-fx="stamp">…y lo que <span>te queda</span> 🫠</h1>
</div>

<div class="sc lock" data-a="17.3" data-b="20.9">
  <div class="num" data-in="17.4" data-fx="left" style="align-self:flex-start">5.</div>
  <div class="ltime" data-in="17.5" data-fx="pop">00:01</div>
  <div class="ldate" data-in="17.7" data-fx="pop" data-sfx="none">viernes, 1 de enero</div>
  <div class="noti" data-in="18.6" data-fx="drop" data-sfx="chime"><b><span>💬 Gestoría</span><span>ahora</span></b>¿Me pasas las facturas del trimestre? 🙏</div>
</div>

<div class="sc cta" data-a="20.9" data-b="23.6">
  <div class="lab" data-in="21.0" data-fx="pop" style="color:#e0d8cc">¿Cuántas llevas?</div>
  <div class="big5" data-in="21.4" data-fx="stamp">5/5</div>
  <h1 style="font-size:84px;white-space:nowrap" data-in="22.2" data-fx="up" data-sfx="sparkle">Autónomo <span>de verdad</span> 🫡</h1>
</div>

<div class="sc cta" data-a="23.6" data-b="99">
  <h1 data-in="23.7" data-fx="pop" style="font-size:86px">La última, al menos, <span>tiene arreglo.</span></h1>
  <h1 data-in="24.5" data-fx="up" data-sfx="none" style="font-size:58px;margin-top:34px;color:#e0d8cc;font-weight:600;letter-spacing:-1px">Subes las facturas,<br>la IA saca los datos<br>y se las pasas a tu gestoría<br>con un enlace.</h1>
  <div data-in="25.4" data-fx="stamp" style="margin-top:50px">{LOGO_BIG}</div>
  <div class="badge" data-in="26.0" data-fx="pop">trimgest.es · plan gratis</div>
</div>
'''
# el «ding» de cada punto del contador va en una escena invisible que dura todo el vídeo
ESCENAS += ('<div class="sc" data-a="0" data-b="99">' +
            ''.join(f'<span data-in="{h}" data-fx="none" data-sfx="ding"></span>' for h in HITS) + '</div>')

JS = f'''
const HITS={HITS};
window.extra=function(t){{
  const c=document.getElementById('cnt'); let n=0, last=-9; HITS.forEach(h=>{{ if(t>=h){{n++; last=h;}} }});
  document.getElementById('cv').textContent=n;
  const vis=Math.min(Math.max(0,Math.min(1,(t-0.4)/0.3)), Math.max(0,Math.min(1,(23.6-t)/0.3)));
  const k=t-last; const bump = k<0.35 ? 1+0.25*Math.sin(k/0.35*Math.PI) : 1;
  c.style.opacity=vis; c.style.transform=`scale(${{bump}})`;
  c.style.background = k<0.5 ? '#e8c87a' : '#1a1a24'; c.style.color = k<0.5 ? '#0f0f13' : '#e8c87a';
  const b=document.getElementById('bar'); const q=Math.max(0,Math.min(1,(t-14.9)/1.2));
  b.style.width=(100 - 72*(1-Math.pow(1-q,2)))+'%';
  const clk=document.getElementById('clk'); const m=47+Math.floor(Math.max(0,Math.min(1,(t-10.6)/2.6))*12);
  clk.textContent = m<60 ? '23:'+m : '00:0'+(m-60);
}};
'''

musica = lambda d: _musica(d, bpm=124)

if __name__ == '__main__':
    if sys.argv[1] == 'frames':
        render(ESCENAS, CSS, DUR, [float(x) for x in sys.argv[2:]], JS, musica)
    else:
        render(ESCENAS, CSS, DUR, sys.argv[2], JS, musica)
