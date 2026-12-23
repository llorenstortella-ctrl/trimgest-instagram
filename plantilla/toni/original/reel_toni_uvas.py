"""Corto de Nochevieja 2026: «Toni y las uvas» (continuación de «Toni y las facturas»). Sin voz.
Todo se dibuja en un canvas con draw(t). Música y efectos generados aquí ("Auld Lang Syne", dominio público).
Uso: python3 reel_toni_uvas.py frames 2 5 ... (deja f_*.jpg en el directorio actual) | video salida.mp4 | audio salida.wav"""
import sys, os, base64, subprocess, wave
import numpy as np
from playwright.sync_api import sync_playwright
DUR, FPS, SR = 48.0, 30, 44100
BELL0, BD = 10.9, 1.3

HTML = r'''<!DOCTYPE html><meta charset="utf-8"><style>body{margin:0;background:#000}canvas{display:block}</style>
<canvas id="c" width="1080" height="1920"></canvas><script>
const c=document.getElementById('c'),g=c.getContext('2d');
const TAU=Math.PI*2, cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,p)=>a+(b-a)*p;
const eo=x=>1-Math.pow(1-cl(x),3), eio=x=>{x=cl(x);return x*x*(3-2*x)}, back=x=>{x=cl(x);const k=1.9;return 1+(k+1)*Math.pow(x-1,3)+k*Math.pow(x-1,2)};
const seg=(t,a,b)=>cl((t-a)/(b-a)), rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const BELL0=10.9,BD=1.3,MID=26.4,CUA=[4.9,5.55,6.2,6.85];
const SKIN='#d0926b',SKIN2='#b9785a',BEARD='#83452a',SLATE='#4d5761',INK='#2a2030',GOLD='#e8c87a',CREAM='#fffdf6',GREEN='#349a86';
function rr(x,y,w,h,r,f){g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}}
function el(x,y,a,b,f,rot=0){g.beginPath();g.ellipse(x,y,Math.max(0,a),Math.max(0,b),rot,0,TAU);g.fillStyle=f;g.fill()}
function lin(x0,y0,x1,y1,...s){const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach((k,i)=>q.addColorStop(i/(s.length-1),k));return q}
function glow(x,y,r,col,a){const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,col);q.addColorStop(1,'rgba(0,0,0,0)');g.save();g.globalAlpha*=a;g.globalCompositeOperation='lighter';g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function T(s,x,y,sz,f,al='center',w=700,fam='Poppins'){g.font=`${w} ${sz}px ${fam}`;g.textAlign=al;g.textBaseline='alphabetic';g.fillStyle=f;g.fillText(s,x,y)}
// titular palabra a palabra; líneas [[texto,color]]
function title(t,a,b,lines,y=290,sz=88){ if(t<a||t>b)return; const out=1-seg(t,b-.18,b); let k=0;
  lines.forEach((L,i)=>{ g.font=`700 ${sz}px Poppins`; const ws=L[0].split(' '),sp=g.measureText(' ').width; const W=ws.map(w=>g.measureText(w).width);
    let x=540-(W.reduce((p,q)=>p+q,0)+sp*(ws.length-1))/2;
    ws.forEach((w,j)=>{ const p=seg(t,a+k*.07,a+k*.07+.28),s=back(p); k++; g.save(); g.globalAlpha=cl(p*3)*out; g.translate(x+W[j]/2,y+i*sz*1.14+(1-eo(p))*30); g.scale(.6+.4*s,.6+.4*s);
      T(w,0,5,sz,'rgba(8,8,25,.45)'); T(w,0,0,sz,L[1]||'#fff'); g.restore(); x+=W[j]+sp; }); }); }
function bubble(t,a,b,x,y,w,head,lines,tail,col=GREEN){ if(t<a||t>b)return; const s=back(seg(t,a,a+.3))*(1-seg(t,b-.15,b)); if(s<=0)return; const h=(head?62:24)+lines.length*62+34;
  g.save(); g.translate(x+tail[0],y+h+tail[1]); g.scale(s,s); g.translate(-x-tail[0],-y-h-tail[1]);
  const shape=(o)=>{g.beginPath();g.roundRect(x+o,y+o,w,h,34);g.fill();g.beginPath();g.moveTo(x+tail[2]+o,y+h-4+o);g.lineTo(x+tail[0]+o,y+h+tail[1]+o);g.lineTo(x+tail[2]+64+o,y+h-4+o);g.fill()};
  g.fillStyle='rgba(10,8,30,.35)';shape(8);g.fillStyle=CREAM;shape(0);
  if(head)T(head,x+40,y+58,34,col,'left'); lines.forEach((l,i)=>T(l,x+40,y+(head?116:74)+i*60,46,INK,'left')); g.restore(); }

// ---------- fuegos y confeti ----------
const FC=['#ff6b5e','#ffd166','#7ee0c3','#8ab6ff','#f59bd3','#fff3c4'];
function fire(t,t0,x,y,R,i){ const p=t-t0; if(p<-.55||p>1.7)return; const col=FC[i%6];
  if(p<0){const q=eo((p+.55)/.55); const yy=lerp(y+420,y,q); for(let k=0;k<7;k++){g.globalAlpha=(1-k/7)*.9;el(x+Math.sin(k+i)*2,yy+k*13,5-k*.5,5-k*.5,'#ffe7ad')}g.globalAlpha=1;return}
  glow(x,y,R*1.5,col,.5*Math.exp(-p*4)); const n=26; for(let ring=0;ring<2;ring++)for(let k=0;k<n;k++){ const an=k/n*TAU+ring*.12, r=R*(ring?.55:1)*(1-Math.exp(-p*3.4))*(.9+.2*rnd(k+i*31)); const a=Math.pow(1-cl(p/1.7),1.4);
    for(let q=0;q<4;q++){const rq=r*(1-q*.075*Math.exp(-p*1.2)); g.globalAlpha=a*(1-q/4)*(p>.8?(.5+.5*Math.sin(t*40+k*2)):1); el(x+Math.cos(an)*rq,y+Math.sin(an)*rq+p*p*46,5.5-q,5.5-q,ring?'#fff3c4':col)} } g.globalAlpha=1; }
function confetti(tc,n=150,x0=0,x1=1080){ if(tc<0)return; for(let i=0;i<n;i++){ const d=rnd(i)*1.6, p=tc-d; if(p<0)continue; const v=330+rnd(i+500)*260, y=-60+p*v; if(y>1960)continue;
    const x=lerp(x0,x1,rnd(i+900))+Math.sin(p*3+i)*46; g.save();g.translate(x,y);g.rotate(p*4+i);g.scale(1,Math.cos(p*8+i*2));g.fillStyle=FC[i%6];
    if(i%3)g.fillRect(-11,-7,22,14);else{g.beginPath();g.arc(0,0,9,0,TAU);g.fill()}g.restore(); } }

// ---------- salón ----------
function clock(x,y,r,m,hit){ el(x,y,r+12,r+12,'#b88a3e'); el(x,y,r,r,'#fff7df'); for(let i=0;i<12;i++){const a=i/12*TAU;g.save();g.translate(x,y);g.rotate(a);rr(-3,-r+7,6,i%3?10:18,3,INK);g.restore()}
  const hand=(a,l,w)=>{g.save();g.translate(x,y);g.rotate(a);rr(-w/2,-l,w,l+6,w/2,INK);g.restore()}; hand(-(1-m)*TAU/60*.5,r*.5,9); hand(-(1-m)*TAU/60*2,r*.76,6); el(x,y,7,7,'#c9373b');
  if(hit>0){g.strokeStyle=GOLD;for(let k=0;k<2;k++){g.globalAlpha=hit*.8;g.lineWidth=7*hit;g.beginPath();g.arc(x,y,r+18+(1-hit)*(70+k*36),0,TAU);g.stroke()}g.globalAlpha=1} }
function room(t,hit){
  g.fillStyle=lin(0,0,0,1340,'#1c2450','#2f3f78','#4a5590');g.fillRect(-200,-200,1480,1600);
  g.globalAlpha=.10;g.fillStyle='#fff';for(let x=-200;x<1300;x+=80)g.fillRect(x,-200,34,1600);g.globalAlpha=1;
  glow(540,820,820,'#ffcf87',.36+.05*Math.sin(t*2));
  // ventana
  const wx=704,wy=560,ww=310,wh=350; rr(wx-20,wy-20,ww+40,wh+40,18,'#e9d9b5'); g.save();g.beginPath();g.rect(wx,wy,ww,wh);g.clip();
  g.fillStyle=lin(0,wy,0,wy+wh,'#0d1236','#2b2f6b');g.fillRect(wx,wy,ww,wh);
  for(let i=0;i<34;i++){g.globalAlpha=.4+.6*Math.abs(Math.sin(t*1.5+i));el(wx+rnd(i)*ww,wy+rnd(i+60)*wh*.75,2.4,2.4,'#fff')}g.globalAlpha=1;
  if(t<MID){el(wx+225,wy+82,38,38,'#fbe9ae');el(wx+208,wy+74,36,36,'#121743')}
  g.fillStyle='#0b0e29';[[0,70,90],[60,60,130],[118,80,80],[190,56,150],[240,80,100]].forEach(b=>g.fillRect(wx+b[0],wy+wh-b[2],b[1],b[2]));
  g.fillStyle='#ffd98a';for(let i=0;i<12;i++)g.fillRect(wx+12+i*25,wy+wh-34-(i%3)*18,8,10);
  if(t>MID)for(let i=0;i<26;i++){const ft=MID+.15+i*.62;const stop=(t>29.6&&t<33);if(!stop)fire(t,ft,wx+50+rnd(i+3)*210,wy+60+rnd(i+8)*120,95+rnd(i)*40,i)}
  g.restore(); rr(wx+ww/2-7,wy,14,wh,0,'#e9d9b5');rr(wx-34,wy+wh+14,ww+68,26,8,'#d6c295');
  // tele
  const tx=62,ty=580,tw=350,th=290; glow(tx+tw/2,ty+th/2,380,'#88b6ff',.28+.25*hit); rr(tx-16,ty-16,tw+32,th+32,24,'#14141d');
  g.save();g.beginPath();g.roundRect(tx,ty,tw,th,12);g.clip(); g.fillStyle=lin(0,ty,0,ty+th,'#28245f','#7a4a8d');g.fillRect(tx,ty,tw,th);
  if(t<MID){ rr(tx+95,ty+34,160,300,8,'#c98b62');g.fillStyle='#a96d4a';g.beginPath();g.moveTo(tx+78,ty+40);g.lineTo(tx+175,ty-34);g.lineTo(tx+272,ty+40);g.fill(); clock(tx+175,ty+140,74,seg(t,0,BELL0),hit);
    for(let i=0;i<16;i++)el(tx+i*25,ty+th+4-Math.abs(Math.sin(t*5+i*1.3))*9,17,24,'#1a1638'); }
  else { g.fillStyle=lin(tx,ty,tx+tw,ty+th,'#c9373b','#e8893b');g.fillRect(tx,ty,tw,th); const s=1+.06*Math.sin(t*9); g.save();g.translate(tx+tw/2,ty+th/2+38);g.scale(s,s);T('2027',0,5,118,'rgba(0,0,0,.3)');T('2027',0,0,118,'#fff3c4');g.restore(); }
  g.globalAlpha=.10;g.fillStyle='#fff';g.beginPath();g.moveTo(tx+200,ty);g.lineTo(tx+300,ty);g.lineTo(tx+140,ty+th);g.lineTo(tx+40,ty+th);g.fill();g.globalAlpha=1; g.restore();
  // guirnalda de luces
  g.strokeStyle='#12162f';g.lineWidth=5;const gy=x=>66+Math.pow(Math.sin((x+60)/300*Math.PI),2)*62; g.beginPath();for(let x=-60;x<=1140;x+=12)x<-50?g.moveTo(x,gy(x)):g.lineTo(x,gy(x));g.stroke();
  for(let i=0;i<20;i++){const x=-30+i*60,y=gy(x)+17,on=.45+.55*Math.pow(Math.sin(t*2.4+i*1.9),2);glow(x,y,54,FC[i%6],on*.7);el(x,y,11,15,FC[i%6])} }
function table(t){ g.fillStyle=lin(0,1335,0,1920,'#a8643f','#7d432b');g.fillRect(-200,1335,1480,800); g.fillStyle='#c27b50';g.fillRect(-200,1335,1480,14);
  g.fillStyle='rgba(70,30,20,.28)';for(let i=0;i<26;i++)rr(rnd(i)*1080,1380+rnd(i+40)*520,60+rnd(i+9)*90,7,4,'rgba(80,34,20,.25)');
  // serpentinas sobre la mesa
  g.lineWidth=11;g.lineCap='round';[[60,1640,FC[1]],[640,1700,FC[2]],[330,1800,FC[0]]].forEach((s,k)=>{g.strokeStyle=s[2];g.beginPath();for(let a=0;a<60;a++){const x=s[0]+a*6,y=s[1]+Math.sin(a*.42)*24;a?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}); }
function glass(x,y,t){ el(x,y+6,46,11,'rgba(40,10,10,.35)'); el(x,y,40,9,'#dfe9f2'); rr(x-5,y-70,10,70,4,'#dfe9f2'); g.fillStyle='rgba(225,238,250,.45)';g.beginPath();g.moveTo(x-36,y-222);g.lineTo(x+36,y-222);g.quadraticCurveTo(x+34,y-78,x,y-66);g.quadraticCurveTo(x-34,y-78,x-36,y-222);g.fill();
  g.fillStyle='#f3cf6b';g.beginPath();g.moveTo(x-34,y-186);g.lineTo(x+34,y-186);g.quadraticCurveTo(x+30,y-82,x,y-72);g.quadraticCurveTo(x-30,y-82,x-34,y-186);g.fill();
  for(let i=0;i<8;i++){const p=(t*.7+rnd(i))%1;g.globalAlpha=.8;el(x-18+rnd(i+5)*36*(p*.6+.4),y-84-p*96,3.4,3.4,'#fff8dc')}g.globalAlpha=1; }
function grape(x,y,s=1){ el(x,y,25*s,27*s,'#6fa53c'); el(x,y,23*s,25*s,'#94c952'); el(x-7*s,y-9*s,7*s,8*s,'rgba(255,255,255,.6)'); }
const PG=[...Array(12)].map((_,i)=>i<5?[-116+i*58,-26]:i<9?[-90+(i-5)*60,2]:[-60+(i-9)*60,30]);
function plate(x,y,left,t,popT){ el(x+4,y+24,214,56,'rgba(40,12,8,.4)'); el(x,y+12,208,58,'#d9dfe8'); el(x,y+4,208,56,CREAM); el(x,y+6,160,40,'#e8ecf2');
  for(let i=0;i<12;i++){ if(!left(i))continue; const s=popT?back(seg(t,popT+i*.055,popT+i*.055+.22)):1; if(s>0)grape(x+PG[i][0],y+PG[i][1]-8,s*1.02); } }
function phone(x,y,rot,lit,s=1){ g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s); if(lit)glow(0,0,230,'#7ee0c3',.55); rr(-54,-98,108,196,20,'#14141d');rr(-44,-84,88,168,10,lit?'#bff3e2':'#3b3850'); if(lit){el(0,-14,26,26,GREEN);rr(-26,34,52,10,5,'#7cc9b4')}g.restore(); }

// ---------- Toni (cabeza en 0,0; mismo diseño que en su primer corto) ----------
function arm(x0,y0,x1,y1,bend){ g.strokeStyle=SLATE;g.lineWidth=66;g.lineCap='round';g.lineJoin='round';const mx=(x0+x1)/2+bend,my=(y0+y1)/2+34;g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(mx,my,x1,y1);g.stroke(); el(x1,y1,36,36,SKIN);el(x1+(bend>0?-20:20),y1-18,13,17,SKIN); }
function toni(t,o){ const {x,y,s=1.25}=o, k=o.cheeks||0; g.save();g.translate(x,y);g.scale(s,s);
  const br=Math.sin(t*2.6)*2.5; g.save();g.translate(0,br);
  // cuerpo
  rr(-116,140,232,230,40,'#f37021'); g.fillStyle='#fdf0a0';g.fillRect(-76,140,26,230);g.fillRect(50,140,26,230);g.fillRect(-116,252,232,30); g.fillStyle=SLATE;g.fillRect(-25,140,50,230);
  g.restore(); g.save();g.translate(0,br*1.6+(o.hop||0));g.rotate(o.tilt||0); const sq=o.squash||0;g.scale(1+sq,1-sq);
  // orejas, barba, cara
  el(-120,12,25,28,SKIN2);el(120,12,25,28,SKIN2);
  g.fillStyle='#f5c542';g.save();g.translate(112,-14);g.rotate(-.26+(o.pencil||0));g.fillRect(0,-7,60,14);g.fillStyle='#e6b98d';g.beginPath();g.moveTo(60,-7);g.lineTo(82,0);g.lineTo(60,7);g.fill();el(80,0,4,3,INK);g.restore();
  g.fillStyle=BEARD;g.beginPath();g.moveTo(-117,-30);g.lineTo(117,-30);g.lineTo(117+k*14,70);g.bezierCurveTo(115+k*26,150,70,184,0,184);g.bezierCurveTo(-70,184,-115-k*26,150,-117-k*14,70);g.fill();
  g.fillStyle=SKIN;g.beginPath();g.moveTo(-108,-52);g.lineTo(108,-52);g.lineTo(108,6);g.bezierCurveTo(106,54,62,62,0,62);g.bezierCurveTo(-62,62,-106,54,-108,6);g.fill();
  // mofletes de uvas
  if(k>0.02){ const w=k>.3?Math.sin(t*17)*2.5*k:0; [-1,1].forEach(d=>{const cx=d*(66+44*k),cy=78+w*d,r=22+56*k; el(cx,cy+3,r+3,r*.93+3,SKIN2);el(cx,cy,r,r*.93,SKIN);el(cx+d*r*.2,cy+r*.12,r*.46,r*.34,'rgba(226,96,80,.42)');el(cx-r*.3,cy-r*.42,r*.2,r*.13,'rgba(255,255,255,.35)')}); }
  // ojos
  const bl=(o.wide||o.glasses>0)?0:(((t+.4)%3.1)<.13?1:0), R=27+(o.wide||0)*9, lk=o.look||[0,0];
  [-40,40].forEach((e,i)=>{ el(e,0,R,R*(bl?.08:(1-(o.squint||0)*.75)),'#fff'); if(!bl)el(e+lk[0]*11,lk[1]*11,13-(o.wide||0)*4,(13-(o.wide||0)*4)*(1-(o.squint||0)*.6),INK); g.save();g.translate(e,-38-(o.brow||0)*14);g.rotate((i?1:-1)*(o.browR||0));rr(-24,-6,48,12,6,'#5f2f1b');g.restore(); });
  el(0,36,20,16,SKIN2);
  // boca
  const m=o.mouth||'smile', my=96; if(m==='smile'){g.fillStyle='#fff';g.beginPath();g.moveTo(-38,my-14);g.lineTo(38,my-14);g.quadraticCurveTo(34,my+26,0,my+26);g.quadraticCurveTo(-34,my+26,-38,my-14);g.fill()}
  else if(m==='o'){el(0,my+8,25,32,'#4a0f1a');el(0,my+26,15,10,'#c9525a')} else if(m==='open'){el(0,my+6,38,30,'#4a0f1a');el(0,my+22,24,12,'#c9525a')}
  else if(m==='chew'){const a=Math.sin(t*17);g.strokeStyle='#4a1a10';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(-19+a*4,my+4);g.quadraticCurveTo(a*6,my+4+a*9,19+a*4,my+4);g.stroke()}
  else if(m==='flat'){rr(-22,my,44,9,5,'#4a1a10')} else if(m==='smirk'){g.strokeStyle='#fff';g.lineWidth=13;g.lineCap='round';g.beginPath();g.moveTo(-26,my+4);g.quadraticCurveTo(8,my+22,36,my-8);g.stroke()}
  // casco
  const h=o.helmet||0; g.save();g.translate(0,h); g.fillStyle='#f4f2ea';g.beginPath();g.moveTo(-114,-56);g.bezierCurveTo(-112,-210,112,-210,114,-56);g.fill(); g.save();g.clip();g.fillStyle=GREEN;g.fillRect(-130,-108,260,27);g.fillStyle='rgba(0,0,0,.06)';g.fillRect(50,-220,90,180);g.restore(); rr(-14,-176,28,66,12,'rgba(0,0,0,.05)'); rr(-136,-66,272,27,13,'#d9d7cc');
  // gorrito de fiesta encima del casco
  if(o.hat!==undefined&&o.hat>0){ const q=o.hat; g.save();g.translate(30,-164-(1-q)*620);g.rotate(.16+(1-cl(q))*2+(o.hatW||0)); g.fillStyle=lin(-50,0,50,0,'#d93d55','#f0637a');g.beginPath();g.moveTo(-52,12);g.lineTo(0,-124);g.lineTo(52,12);g.quadraticCurveTo(0,28,-52,12);g.fill();g.save();g.clip();g.strokeStyle='#ffd166';g.lineWidth=13;for(let i=0;i<4;i++){g.beginPath();g.moveTo(-70,-6-i*38);g.lineTo(70,-36-i*38);g.stroke()}g.restore();for(let i=0;i<7;i++){const a=i/7*TAU;el(Math.cos(a)*13,-128+Math.sin(a)*13,11,11,'#fff3c4')}g.restore(); }
  g.restore();
  // gafas
  if(o.glasses>0){ g.save();g.translate(0,-(1-o.glasses)*520); rr(-82,-24,74,50,[8,8,24,24],'#101018');rr(8,-24,74,50,[8,8,24,24],'#101018');rr(-104,-24,208,13,6,'#101018');g.fillStyle='rgba(255,255,255,.5)';[-66,24].forEach(q=>{g.beginPath();g.moveTo(q,-12);g.lineTo(q+16,-12);g.lineTo(q+4,16);g.lineTo(q-8,16);g.fill()});
    const gl=seg(t,33.05,33.5);if(gl>0&&gl<1){g.save();g.translate(68,-20);g.rotate(gl*2);g.globalAlpha=Math.sin(gl*Math.PI);g.fillStyle='#fff';for(let i=0;i<4;i++){g.rotate(Math.PI/2);g.beginPath();g.moveTo(-6,0);g.lineTo(0,-52);g.lineTo(6,0);g.fill()}g.restore()}g.restore(); }
  // matasuegras
  if(o.blow>0){ const L=300*o.blow; rr(12,my-4,40,18,6,'#ffd166'); g.save();g.translate(50,my+5);g.rotate(-.12);for(let i=0;i<L;i+=22)g.fillStyle=(i/22)%2?'#7ee0c3':'#d93d55',g.fillRect(i,-13,Math.min(22,L-i),26);el(L,0,22-14*o.blow,22-14*o.blow,'#d93d55');g.restore(); }
  g.restore();
  // pajarita y brazos
  g.save();g.translate(0,br+192);g.fillStyle=GOLD;[-1,1].forEach(d=>{g.beginPath();g.moveTo(0,0);g.lineTo(d*50,-27);g.quadraticCurveTo(d*60,0,d*50,27);g.fill()});el(0,0,14,15,'#c9a24e');g.restore();
  g.restore(); const L=o.L||[-190,1310],Rr=o.R||[190,1310]; g.save(); arm(x-118*s,y+205*s,x+L[0],L[1],-(o.bend||60)); if(o.item)o.item(x+Rr[0],Rr[1]); arm(x+118*s,y+205*s,x+Rr[0],Rr[1],o.bend||60); if(o.itemF)o.itemF(x+Rr[0],Rr[1]); g.restore(); }

// mano que lleva una uva del plato a la boca. q en 0..1
const PX=540,PY=1420,TX=540,TY=965;
function eat(q,i){ const rest=[195,1315], gp=[PX+PG[i][0]-TX,PY+PG[i][1]-20], mo=[46,TY+118*1.25];
  if(q<.22){const p=eio(q/.22);return {p:[lerp(rest[0],gp[0],p),lerp(rest[1],gp[1],p)],gr:0}}
  if(q<.5){const p=eio((q-.22)/.28);return {p:[lerp(gp[0],mo[0],p)+Math.sin(p*Math.PI)*70,lerp(gp[1],mo[1],p)],gr:1}}
  const p=eio((q-.5)/.32);return {p:[lerp(mo[0],rest[0],p)+Math.sin(p*Math.PI)*40,lerp(mo[1],rest[1],p)],gr:0} }

const FR=[['Por el cliente del','«ya que estás…»'],['Por el','«es un momentito»'],['Por el presupuesto','«para ayer»'],['Por el almuerzo','de las diez'],['Por el lápiz que','nunca encuentro'],['Por el plano','que nadie miró'],['Por la furgo,','que sigue viva'],['Pof mi fuñado,','que «fabe de obraf»'],['Pof… mmpf…','laf facfuraf'],['Mmmpf…',''],['¡Mmmmmpf!',''],['¡¡MMMMMMPF!!','']];

function salon(t){
  let hit=0; for(const b of CUA)if(t>=b)hit=Math.max(hit,Math.exp(-(t-b)*6)*.6); for(let k=0;k<12;k++){const b=BELL0+k*BD;if(t>=b)hit=Math.max(hit,1-seg(t,b,b+.7))}
  const inB=t>=BELL0-.35&&t<MID; let z=1; if(inB)z=1+.13*eio(seg(t,BELL0,MID-.4))+hit*.012; if(t>=MID&&t<MID+.7)z=lerp(1.13,1,back(seg(t,MID,MID+.6)));
  if(t>29.6&&t<33)z=1+.16*eo(seg(t,29.9,30.4))*(1-eo(seg(t,32.7,32.95)));
  const sh=t>MID-1.3&&t<MID?Math.sin(t*60)*4*seg(t,MID-1.3,MID):0; g.save();g.translate(540+sh,1000);g.scale(z,z);g.translate(-540,-1000);
  room(t,hit);
  const o={x:TX,y:TY,mouth:'smile',look:[0,0],cheeks:0,hat:0}; let left=()=>true, popT=0;
  // gorro cae sobre el casco
  const hq=seg(t,2.15,2.6); o.hat=hq<=0?0:(hq<1?eio(hq):1); o.hatW=t>2.6?Math.sin((t-2.6)*16)*.16*Math.exp(-(t-2.6)*3):0; o.squash=t>2.58&&t<3.4?Math.sin((t-2.58)*18)*.05*Math.exp(-(t-2.58)*6):0;
  if(t<4.6){ if(t>1.4&&t<2.6)o.look=[.2,-1]; else o.look=[-.5+Math.sin(t*2)*.2,-.2]; const w=seg(t,.3,.7)*(1-seg(t,1.5,1.8)); o.R=[lerp(195,300,eio(w)),lerp(1315,1000+Math.sin(t*14)*26,eio(w))]; o.brow=t>2.6?.8:.2; if(t>2.6&&t<4.4){const p=eio(seg(t,2.8,3.05))*(1-eio(seg(t,4.1,4.4)));o.L=[lerp(-190,-205,p),lerp(1315,860,p)]} }
  // cuartos: se lanza a comer
  let eaten=0;
  if(t>=4.6&&t<10.55){ CUA.forEach((b,i)=>{const q=(t-b)/.62; if(q>.5)eaten=i+1; if(q>=0&&q<1){const e=eat(q,i);o.R=e.p;if(e.gr)o.itemF=(x,y)=>grape(x-26,y-22);o.mouth=q<.52?'open':'chew';}}); o.cheeks=eaten*.12; if(t>=7.3)o.mouth='chew'; o.look=[0,.7];
    if(t>7.5){o.look=[.95,-.1];o.wide=eo(seg(t,7.5,7.7));o.brow=1.2;o.mouth='flat'} if(t>8.5){o.look=[0,0];} if(t>9.25){const p=seg(t,9.25,9.5);o.cheeks=.48*(1-p);o.wide=1-p;o.squash=Math.sin(p*Math.PI)*.07;o.mouth=t>9.6?'smile':'flat'; }
    left=i=>i>=eaten; if(t>9.45){left=()=>true;popT=9.45} }
  // campanadas
  if(t>=10.55&&t<MID){ let n=0; for(let k=0;k<12;k++){const b=BELL0+k*BD,q=(t-b)/1.05; if(q>.48)n=k+1; if(q>=0&&q<1){const e=eat(q,k);o.R=e.p;if(e.gr)o.itemF=(x,y)=>grape(x-26,y-22);o.mouth=q<.5?'open':'chew'}else if(q>=1&&t<b+BD)o.mouth='chew'}
    left=i=>i>=n; const ph=(t-BELL0)/BD,k=Math.floor(ph); o.cheeks=n/12*1.02+(n?.03*Math.exp(-((ph%1)-.45)*6)*((ph%1)>.45?1:0):0); o.tilt=Math.sin(t*TAU/BD/2)*.035; o.look=[-.75,-.45]; o.squash=hit*.025;
    if(k===4){o.look=[1,-.1];o.pencil=Math.sin(t*22)*.14} if(k>=8){o.wide=.5+.5*seg(ph,8,12);o.brow=.9;o.look=[0,-.1]} if(k>=6)o.helmet=-Math.max(0,n-6)*2.5; if(t<BELL0){o.mouth='smile'} }
  // medianoche
  if(t>=MID){ left=()=>false; o.cheeks=1.05;o.mouth='chew';o.hop=0; const party=t<29.6; if(party){o.hop=-Math.abs(Math.sin((t-MID)*TAU/1.3))*24;o.tilt=Math.sin((t-MID)*TAU/1.3)*.06;o.squint=.6;o.brow=.6;const u=back(seg(t,MID,MID+.3));o.bend=60+190*cl(u);o.L=[lerp(-190,-385,u),lerp(1315,800,u)+Math.sin(t*12)*20];o.R=[lerp(195,385,u),lerp(1315,800,u)+Math.cos(t*12)*20]; o.blow=t>28.1&&t<29.55?Math.min(eo(seg(t,28.1,28.3)),1-eo(seg(t,29.2,29.5)))*(.93+.07*Math.sin(t*50)):0;if(o.blow>0)o.cheeks=1.05-.12*o.blow }
    else if(t<33.6){ o.wide=eo(seg(t,29.7,29.85))*(1-seg(t,32.5,32.7));o.brow=1.2;o.mouth='flat';o.look=[.75,.85];if(t>31.1)o.look=[0,0]; const p=seg(t,31.5,31.85);o.cheeks=1.05*(1-eio(p));o.squash=Math.sin(p*Math.PI)*.1;
      if(t>32.35){o.mouth='smirk';o.brow=.1} o.glasses=t>32.55?(t<32.95?eio(seg(t,32.55,32.95)):1):0; if(t>32.95)o.hop=Math.sin((t-32.95)*22)*7*Math.exp(-(t-32.95)*7);
      const r=eio(seg(t,33.0,33.3));o.R=[lerp(195,245,r),lerp(1315,1180,r)];if(r>0)o.item=(x,y)=>phone(x+6,y-60,.12,1); }
    else { o.glasses=1;o.mouth='smirk';o.cheeks=0;o.tilt=Math.sin((t-MID)*TAU/1.3)*.05;o.hop=-Math.abs(Math.sin((t-MID)*TAU/1.3))*12; const u=eio(seg(t,39.6,39.95)); o.R=[lerp(195,265,u),lerp(1315,1120,u)]; if(u>0)o.item=(x,y)=>glass(x,y+120,t); if(t>39.9)o.mouth='smile'; } }
  toni(t,o); table(t);
  // manos por delante de la mesa cuando va al plato
  if(!(t>=39.6&&t<43))glass(190,1430,t); plate(PX,PY,left,t,popT);
  const taken=t>33.0&&t<33.8; const buzz=t>29.6&&t<31?Math.sin(t*90)*6*(((t-29.6)%.5)<.3?1:0):0; if(!taken)phone(895+buzz,1410,.1,t>29.6);
  // repinta brazo derecho sobre el plato si está comiendo
  if((t>4.6&&t<7.6)||(t>=BELL0&&t<MID)){ const Rr=o.R||[195,1315]; if(Rr[1]>1290&&Rr[0]<150){ arm(TX+118*1.25,TY+205*1.25,TX+Rr[0],Rr[1],60); if(o.itemF)o.itemF(TX+Rr[0],Rr[1]); } }
  g.restore();
  if(t>=MID){ let tc=t-MID; if(t>29.6)tc=3.2+(Math.min(t,33)-29.6)*.04+(t>33?t-33:0); confetti(tc,170); if(t>37)confetti(t-37.6,170) }
  // viñeta
  const v=g.createRadialGradient(540,960,620,540,960,1250);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(5,5,25,.55)');g.fillStyle=v;g.fillRect(0,0,1080,1920);
  if(t>29.6&&t<33){g.globalAlpha=.28*eo(seg(t,29.6,29.75))*(1-seg(t,32.6,32.95));g.fillStyle='#0a1040';g.fillRect(0,0,1080,1920);g.globalAlpha=1}
  if(t>=MID&&t<MID+.35){g.globalAlpha=1-seg(t,MID,MID+.35);g.fillStyle='#fff8dc';g.fillRect(0,0,1080,1920);g.globalAlpha=1}
  // textos
  title(t,.1,2.1,[['Nochevieja.'],['Toni está preparado.']],270,84); title(t,2.7,4.5,[['Casco incluido.',GOLD]],320,96);
  title(t,4.85,7.25,[['¡¡Las uvas!!',GOLD]],320,104); bubble(t,7.35,9.05,250,235,740,'Toda la familia',['¡Toni, que son','los cuartos!'],[800,50,600],'#c9373b'); title(t,8.95,10.5,[['Uy.',GOLD]],330,120);
  if(t>=BELL0-.05&&t<MID-.02){ const k=cl(Math.floor((t-BELL0+.05)/BD),0,11),a=BELL0-.05+k*BD,p=back(seg(t,a,a+.25)); const f=FR[k];
    g.save();g.translate(540,186);g.scale(.4+.6*p,.4+.6*p);el(0,0,58,58,GOLD);T(String(k+1),0,22,62,'#17130a');g.restore();
    title(t,a+.03,a+BD+.02,f[1]?[[f[0]],[f[1],k>=7?'#fff':GOLD]]:[[f[0],GOLD]],f[1]?330:370,f[1]?76:92+(k-9)*7); }
  title(t,MID+.05,29.55,[['¡FELIZ 2027!',GOLD]],320,128); bubble(t,27,28.05,560,600,440,'',['¡Fefif afo!'],[90,60,70]);
  bubble(t,29.75,32.5,150,235,790,'Tu gestoría · 00:01',['¡Feliz año, Toni!','¿Y las facturas?'],[700,60,590]);
  bubble(t,37.75,41.7,120,215,840,'Tu gestoría · 00:02',['Perdona, ¿quién eres','y qué has hecho con Toni?'],[740,60,620]);
}
function logo(x,y,s,p=1){ g.save();g.translate(x,y);g.scale(s,s); [[3,3,1],[18,3,0],[3,18,0],[18,18,0]].forEach((q,i)=>{const a=back(seg(p,i*.18,i*.18+.4));if(a<=0)return;g.save();g.translate(q[0]+5.5-16,q[1]+5.5-16);g.scale(a,a);g.beginPath();g.roundRect(-5.5,-5.5,11,11,2.5);if(q[2]){g.fillStyle=GOLD;g.fill()}else{g.strokeStyle=GOLD;g.lineWidth=1.5;g.stroke()}g.restore()});g.restore(); }
function dark(){ g.fillStyle='#0f0f13';g.fillRect(0,0,1080,1920);g.strokeStyle='rgba(255,255,255,.03)';g.lineWidth=1;for(let i=0;i<1920;i+=60){g.beginPath();g.moveTo(0,i);g.lineTo(1080,i);g.stroke();if(i<1080){g.beginPath();g.moveTo(i,0);g.lineTo(i,1920);g.stroke()}}glow(1000,120,760,'#e8c87a',.2); }
const ROWS=[['Yesos y Morteros Sol','242,00 €'],['Ferretería La Tuerca','86,40 €'],['Gasoil furgoneta','74,10 €'],['Alquiler andamio','363,00 €'],['Maderas del Norte','158,75 €']];
function check(x,y,p,r=26){const s=back(p);if(p<=0)return;g.save();g.translate(x,y);g.scale(s,s);el(0,0,r,r,'#7ec47e');g.strokeStyle='#0f0f13';g.lineWidth=r*.22;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(-r*.4,0);g.lineTo(-r*.08,r*.34);g.lineTo(r*.44,-r*.32);g.stroke();g.restore()}
function app(t){ dark(); title(t,33.85,37.5,[['Las facturas ya estaban.'],['Todas.',GOLD]],270,74);
  const u=eo(seg(t,33.7,34.1)),y0=470+(1-u)*160; g.save();g.globalAlpha=u; rr(90,y0,900,900,36,'#16161e');g.strokeStyle='#2b2b3c';g.lineWidth=3;g.stroke(); T('4.º trimestre 2026',140,y0+88,46,'#f0ede8','left',600,'Inter');
  ROWS.forEach((r,i)=>{const y=y0+130+i*106,p=eo(seg(t,34+i*.09,34.3+i*.09));g.globalAlpha=u*p;rr(130,y,820,90,18,'#1e1e2a');T(r[0],165,y+58,36,'#f0ede8','left',500,'Inter');T(r[1],855,y+58,36,'#f0ede8','right',600,'Inter');check(905,y+45,seg(t,34.6+i*.16,34.85+i*.16))}); g.globalAlpha=u;
  const sent=t>36.2, pr=t>36.05&&t<36.25?.95:1; g.save();g.translate(540,y0+780);g.scale(pr,pr);rr(-410,-58,820,116,30,sent?'#7ec47e':GOLD);T(sent?'Compartido con tu gestoría':'Compartir trimestre',sent?28:0,15,42,'#17130a','center',700,'Inter');g.restore(); if(sent)check(205,y0+780,seg(t,36.2,36.45),24);
  if(sent){const q=seg(t,36.2,36.8);g.globalAlpha=(1-q)*.8;g.strokeStyle='#7ec47e';g.lineWidth=8;rr(130-q*40,y0+722-q*40,820+q*80,116+q*80,30+q*30);g.stroke();g.globalAlpha=1}
  if(!(t>36.9)){const cp=eio(seg(t,35.3,36));const cx=lerp(980,700,cp),cy=lerp(1500,y0+800,cp);g.globalAlpha=seg(t,35.3,35.5);g.save();g.translate(cx,cy);g.beginPath();[[0,0],[0,62],[15,48],[26,73],[38,68],[27,43],[47,43]].forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();g.fillStyle='#fff';g.strokeStyle='#111';g.lineWidth=5;g.stroke();g.fill();g.restore()}
  g.globalAlpha=1; T('Datos de ejemplo',540,y0+960,28,'#6d6a80','center',400,'Inter'); g.restore(); }
function outro(t){ dark(); g.save();g.globalAlpha=1; for(let i=0;i<9;i++){const l=i%2;fire(t,42.6+i*.6,l?860+rnd(i)*110:110+rnd(i)*110,250+rnd(i+4)*230,170,i)} g.restore();
  logo(540,620,8.2,seg(t,42.2,42.9)); const p=back(seg(t,42.7,43)); g.save();g.globalAlpha=cl(p);g.translate(540,870);g.scale(.8+.2*p,.8+.2*p);g.font='700 112px Poppins';const a=g.measureText('Trim').width,b=g.measureText('Gest').width;T('Trim',-(a+b)/2,0,112,'#f0ede8','left');T('Gest',-(a+b)/2+a,0,112,GOLD,'left');g.restore();
  title(t,43.2,99,[['En 2027, que no se te'],['atragante el papeleo.']],1010,66);
  const q=back(seg(t,44.5,44.8)),pu=1+.02*Math.sin(t*6); if(q>0){g.save();g.globalAlpha=cl(q);g.translate(540,1240);g.scale(q*pu,q*pu);rr(-290,-66,580,132,66,GOLD);T('trimgest.es',0,23,66,'#17130a');g.restore()}
  g.globalAlpha=seg(t,45,45.3);T('Empieza gratis, sin tarjeta',540,1375,42,'#7ec47e','center',600);g.globalAlpha=1; }
function iris(p){ if(p>=1)return; const r=Math.max(0,p)*1300; g.fillStyle='#14101f';g.beginPath();g.rect(0,0,1080,1920);g.arc(540,980,r,0,TAU,true);g.fill('evenodd'); }
window.draw=t=>{ g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  if(t<33.6||(t>=37.5&&t<42))salon(t); else if(t<37.5)app(t); else outro(t);
  const cuts=[33.6,37.5,42]; for(const k of cuts){ if(t>=k-.22&&t<k)iris(1-eio((t-k+.22)/.22)); if(t>=k&&t<k+.25)iris(eio((t-k)/.25)); }
};
</script>'''

# ---------------- audio ----------------
def env(n, a, d):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def tone(f, dur, amp, parts=((1, 1),), a=.004, d=.2):
    n = int(dur * SR); t = np.arange(n) / SR
    return amp * sum(k * np.sin(2*np.pi*f*r*t) for r, k in parts) * env(n, a, d)
def sweep(f0, f1, dur, amp, sq=False):
    n = int(dur * SR); f = np.geomspace(f0, f1, n); s = np.sin(2*np.pi*np.cumsum(f)/SR)
    if sq: s = np.tanh(3*s)
    return amp * s * np.sin(np.pi*np.linspace(0, 1, n))**.5
def noise(dur, amp, lo, hi, seed=1, shape=None):
    n = int(dur * SR); X = np.fft.rfft(np.random.default_rng(seed).standard_normal(n)); fr = np.fft.rfftfreq(n, 1/SR)
    X[(fr < lo) | (fr > hi)] = 0; y = np.fft.irfft(X, n); y /= np.abs(y).max() + 1e-9
    return amp * y * (np.sin(np.pi*np.linspace(0, 1, n))**2 if shape is None else shape(n))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def bell(f, amp, d): return tone(f, d*3, amp, ((.5, .5), (1, 1), (1.19, .45), (1.5, .3), (2, .55), (2.74, .25), (4.1, .12)), .003, d)

def audio(path):
    N = int(DUR * SR); mus = np.zeros(N); fx = np.zeros(N)
    def add(b, s, t):
        i = int(t * SR)
        if i < N: e = min(N, i + len(s)); b[i:e] += s[:e-i]
    b = .325
    pizz = lambda m, amp=.13: tone(hz(m), .35, amp, ((1, 1), (2, .35), (3, .12)), .003, .09)
    glk = lambda m, amp=.1: tone(hz(m), 1.1, amp, ((1, 1), (2.0, .3), (3.01, .15)), .002, .3)
    kick = lambda: tone(1, .001, 0) if False else (lambda n: .5*np.sin(2*np.pi*np.cumsum(110*np.exp(-np.arange(n)/SR*25)+46)/SR)*env(n, .001, .09))(int(.25*SR))
    hat = lambda s: noise(.05, .06, 6000, 14000, s, lambda n: env(n, .001, .012))
    # A: pizzicato travieso
    mel = [72, None, 76, 74, 72, None, 67, None, 69, None, 72, 71, 69, None, 67, None]
    t = .1; i = 0
    while t < 7.3:
        m = mel[i % 16]; r = [48, 55, 45, 55][(i // 4) % 4]
        if i % 2 == 0: add(mus, pizz(r if i % 4 == 0 else r + 7, .16), t)
        if m: add(mus, pizz(m, .12), t)
        if i % 2: add(mus, hat(i), t)
        t += b; i += 1
    # C: suspense que sube con cada campanada
    for k in range(12):
        t0 = BELL0 + k * BD; root = 45 + k // 2
        for j in range(4):
            add(mus, pizz(root + [0, 7, 12, 7][j], .15), t0 + j * b)
            if k > 1: add(mus, pizz(root + 24 + [0, 3, 7, 3][j], .05 + k * .004), t0 + j * b + b / 2)
            if k > 3: add(mus, hat(j + k), t0 + j * b + b / 2)
            if k > 6 and j % 2 == 0: add(mus, kick(), t0 + j * b)
    n = int(1.3 * SR); add(mus, noise(1.3, .14, 200, 3000, 9, lambda n: np.linspace(0, 1, n)**2), MID_ - 1.3)
    # D/F/G: Auld Lang Syne alegre
    ALS = [(60,1),(65,1.5),(65,.5),(65,1),(69,1),(67,1.5),(65,.5),(67,1),(69,1),(65,1.5),(65,.5),(69,1),(72,1),(74,3),(74,1),(72,1.5),(69,.5),(69,1),(65,1),(67,1.5),(65,.5),(67,1),(69,1),(65,1.5),(62,.5),(62,1),(60,1),(65,3)]
    CH = [53, 48, 53, 58, 53, 48, 50, 53]
    def fiesta(t0, t1, start=0, amp=1):
        tt = t0; q = 2 * b * .5 * 1.0  # negra = .325 s
        beats = 0
        for m, d in ALS[start:]:
            if tt >= t1: break
            add(mus, glk(m + 12, .13 * amp), tt); add(mus, tone(hz(m), d * q + .1, .07 * amp, ((1, 1), (2, .5), (3, .33), (4, .2)), .01, .3), tt); tt += d * q
        k = 0
        while t0 + k * q < min(t1, tt):
            c = CH[max(0, (k - 1 + (0 if start == 0 else 16)) // 4) % 8] if start == 0 else CH[(4 + k // 4) % 8]
            tq = t0 + k * q
            add(mus, tone(hz(c - 12 if k % 2 else c - 5 - 0), .3, .17 * amp, ((1, 1), (2, .4)), .004, .12), tq)
            if k % 2 == 1: add(mus, kick() * amp, tq)
            else: add(mus, noise(.14, .13 * amp, 1200, 9000, k, lambda n: env(n, .001, .035)), tq)
            for iv in (12, 16, 19): add(mus, tone(hz(c + iv), .2, .028 * amp, ((1, 1), (2, .4)), .003, .07), tq + q / 2)
            add(mus, hat(k), tq + q / 2); k += 1
    fiesta(MID_, 29.6); fiesta(33.0, 41.95); fiesta(42.0, 47.2, 14)
    for m in (53, 60, 65, 69, 72): add(mus, glk(m + 12, .09), 46.55)
    for a, z in ((29.6, 33.0),): mus[int(a*SR):int(z*SR)] *= 0
    # efectos
    pop = lambda: sweep(420, 980, .08, .3)
    for t0 in (.15, 2.72, 4.88, 8.98, 7.35, 27.0, 29.78): add(fx, pop(), t0)
    add(fx, sweep(1500, 420, .42, .14), 2.15); add(fx, tone(190, .2, .5, ((1, 1), (2.3, .4)), .001, .05), 2.6)
    for i, t0 in enumerate((4.9, 5.55, 6.2, 6.85)):
        add(fx, bell(hz(79), .16, .35), t0); add(fx, bell(hz(75), .16, .4), t0 + .2)
        add(fx, sweep(700, 260, .07, .3), t0 + .33)
    add(fx, sweep(900, 180, .3, .2, True), 7.4)
    gulp = lambda: np.concatenate([sweep(320, 130, .12, .5), sweep(150, 420, .1, .4)])
    add(fx, gulp(), 9.28)
    for i in range(12): add(fx, sweep(500 + i*45, 900 + i*60, .05, .16), 9.45 + i * .055)
    for k in range(12):
        t0 = BELL0 + k * BD; add(fx, bell(hz(55), .30, .75), t0); add(fx, sweep(700, 260, .07, .28), t0 + .52)
        for c in range(3): add(fx, noise(.05, .10 + .004*k, 500, 2600, k*3+c), t0 + .7 + c * .15)
    for i, t0 in enumerate([MID_ + .15 + i*.62 for i in range(26)] + [42.6 + i*.6 for i in range(8)]):
        if 29.4 < t0 < 33 or 33.6 < t0 < 37.4: continue
        add(fx, noise(.6, .20, 60, 900, i, lambda n: env(n, .002, .13)), t0); add(fx, noise(.7, .05, 3000, 9000, i+50, lambda n: env(n, .05, .2)), t0 + .25)
    n = int(1.6 * SR); add(fx, noise(1.8, .16, 500, 4000, 77, lambda n: env(n, .15, .8)), MID_)      # vítores
    n = int(1.25 * SR); tt = np.arange(n) / SR; add(fx, .13*np.tanh(2.5*np.sin(2*np.pi*np.cumsum(430+18*np.sin(2*np.pi*28*tt))/SR))*np.sin(np.pi*np.linspace(0,1,n))**.4, 28.15)  # matasuegras
    n = int(.4 * SR); sc = np.interp(np.linspace(0, 1, n), [0, .3, .5, 1], [600, 3200, 900, 200]); add(fx, .22*np.tanh(2*np.sin(2*np.pi*np.cumsum(sc)/SR))*np.linspace(1, 0, n) + noise(.4, .2, 800, 6000, 5), 29.58)  # frenazo del disco
    for k in range(3): add(fx, tone(150, .28, .16, ((1, 1), (2, .5), (3, .5)), .01, .5), 29.65 + k * .5)
    for k in range(3): add(fx, tone(2600 - k%2*400, .05, .05, ((1, 1),), .001, .01), 30.5 + k * .35)   # grillos/tic
    add(fx, gulp() * 1.2, 31.55); add(fx, sweep(1700, 500, .38, .14), 32.55); add(fx, tone(110, .3, .6, ((1, 1), (1.5, .4)), .001, .09), 32.93)
    for f in (88, 92, 95): add(fx, glk(f, .10), 33.08)
    for i in range(5): add(fx, glk(84 + [0, 2, 4, 7, 9][i], .13), 34.6 + i * .16)
    add(fx, tone(900, .05, .3, ((1, 1),), .001, .01), 36.1)
    for j, f in enumerate((84, 88, 91, 96)): add(fx, glk(f, .14), 36.2 + j * .07)
    for t0 in (33.42, 37.32, 41.82): add(fx, noise(.45, .2, 400, 5000, 31), t0)
    add(fx, pop(), 37.78)
    for j, t0 in enumerate((42.2, 42.33, 42.46, 42.58)): add(fx, glk([77, 81, 84, 89][j], .12), t0)
    add(fx, pop(), 44.5); add(fx, bell(hz(91), .1, .5), 40.0)
    mix = mus * .95 + fx; mix = np.tanh(mix * 1.15); fo = int(1.0 * SR); mix[-fo:] *= np.linspace(1, 0, fo); mix *= .87 / np.abs(mix).max()
    d = int(.011 * SR); R = mix.copy(); R[d:] = .86*mix[d:] + .14*mix[:-d]
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([mix, R], 1)*32767).astype('<i2').tobytes())
MID_ = 26.4

def abrir(p):
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.set_content(HTML)
    pg.evaluate("Promise.all(['600 40px Poppins','700 40px Poppins','500 40px Inter','600 40px Inter','700 40px Inter'].map(f=>document.fonts.load(f)))")
    if errs: raise SystemExit(errs)
    return b, pg
def frame(pg, t): return base64.b64decode(pg.evaluate(f"draw({t}),c.toDataURL('image/jpeg',.94)").split(',')[1])
def tramo(a, z, out):
    with sync_playwright() as p:
        b, pg = abrir(p); tmp = out + '.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18',tmp], stdin=subprocess.PIPE)
        for i in range(a, z): ff.stdin.write(frame(pg, i / FPS))
        ff.stdin.close(); assert ff.wait() == 0; b.close(); os.replace(tmp, out)
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'frames':
        with sync_playwright() as p:
            b, pg = abrir(p)
            for t in sys.argv[2:]: open(f'f_{float(t):05.2f}.jpg', 'wb').write(frame(pg, float(t)))
            b.close()
    elif m == 'audio': audio(sys.argv[2])
    elif m == 'tramo': tramo(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    else:
        out = os.path.abspath(sys.argv[2]); d = os.path.dirname(out); tot = int(DUR * FPS); h = tot // 2
        ps = [subprocess.Popen([sys.executable, __file__, 'tramo', str(a), str(z), f'{d}/_p{i}.mp4']) for i, (a, z) in enumerate([(0, h), (h, tot)])]
        assert all(p.wait() == 0 for p in ps); audio(f'{d}/_a.wav')
        open(f'{d}/_l.txt', 'w').write("file '_p0.mp4'\nfile '_p1.mp4'\n")
        subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{d}/_l.txt','-i',f'{d}/_a.wav','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(DUR),'-movflags','+faststart',out])
        for f in ('_p0.mp4', '_p1.mp4', '_a.wav', '_l.txt'): os.remove(f'{d}/{f}')
        print('ok', out)
