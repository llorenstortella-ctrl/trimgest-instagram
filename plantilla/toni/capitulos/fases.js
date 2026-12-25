// CAPÍTULO: «Las 5 fases del autónomo cuando la gestoría pide las facturas» (32 s). Formato viral «las 5 fases de…».
// Versión 2: cada fase con un plano distinto (primeros planos, cámara que se mueve, Toni caminando, salón, chat, plano de héroe).
// Herramienta: compartir el trimestre con la gestoría (botón «Compartir trimestre» de la app).
// Tiempos (a juego con fases_audio.py):
//  0.0-3.2 gancho: primer plano leyendo el móvil y la cámara se aleja  ·  3.2-7.6 fase 1 negación: salón, café, cámara que se acerca
//  7.6-12.0 fase 2: Toni entra caminando hasta la furgoneta y le cae una lluvia de facturas  ·  12.0-16.2 fase 3 pánico: primerísimo plano, lluvia de papeles
// 16.2-20.6 fase 4 negociación: pantalla del chat con la gestoría y Toni en un círculo  ·  20.6-23.0 fase 5: plano de héroe con foco
// 23.0-26.4 la app: compartir trimestre  ·  26.4-28.4 remate: Toni en el salón con el bocadillo  ·  28.4-32.0 cierre
window.DUR=32;
const CUTS=[3.2,7.6,12.0,16.2,20.6,23.0,26.4,28.4];

function sobre(x,y,rot=0,s=1,i=0){ g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);
  rr(-74,-46,150,96,12,'rgba(40,30,60,.25)'); rr(-78,-50,150,96,12,['#fffdf6','#fbf3d6','#e9f1fb'][i%3]);
  g.strokeStyle='#cfc7b8';g.lineWidth=5;g.lineJoin='round';g.beginPath();g.moveTo(-72,-44);g.lineTo(-3,6);g.lineTo(66,-44);g.stroke();
  rr(36,-40,26,20,4,['#c9373b','#349a86','#e0a52f'][i%3]); g.restore(); }
function cam(cx,cy,z,rot=0){ g.translate(540,960);g.rotate(rot);g.scale(z,z);g.translate(-cx,-cy); }
function lluvia(t,t0,n,vel=900,sz=.8){ for(let i=0;i<n;i++){ const d=rnd(i)*2.2, p=t-t0-d; if(p<0)continue; const y=-160+p*vel*(.7+.5*rnd(i+7)); if(y>2100)continue;
  const x=rnd(i+300)*1080+Math.sin(p*3+i)*60; (i%3?factura:sobre)(x,y,p*2*(rnd(i+11)-.5)+rnd(i),sz,i); } }
function cartel(t,a,num,txt,oscuro,y=300){ const p=back(seg(t,a+.05,a+.4)); if(p<=0)return; const out=1-seg(t,a+4.0,a+4.3);
  const m=eio(seg(t,a+1.4,a+1.8)), x=lerp(540,150,m), yy=lerp(y,150,m), s=lerp(1,.42,m);   // tras 1,4 s se encoge a la esquina
  g.save();g.globalAlpha=cl(p)*out;g.translate(x,yy);g.scale((.6+.4*p)*s,(.6+.4*p)*s);
  el(0,0,96,96,GOLD); T(num,0,40,120,'#17130a');
  if(m<1){ g.globalAlpha*=1-m; T(txt,0,200,86,oscuro?'#fff':INK); }
  g.restore();
  if(m>0){ g.save(); g.globalAlpha=cl(p)*out*m; g.font='700 44px Poppins'; const w=g.measureText(txt).width; rr(205,122,w+44,60,30,oscuro?'rgba(0,0,0,.45)':'rgba(255,255,255,.7)'); T(txt,227,166,44,oscuro?'#fff':INK,'left'); g.restore(); } }

// ---------- gancho: primer plano que se abre ----------
function gancho(t){ const q=eio(seg(t,1.2,2.6)), z=lerp(2.1,1,q);
  g.save(); cam(lerp(330,540,q),lerp(900,960,q),z);
  exterior(t,'dia'); pared(440,1470,19);
  toni(t,{x:300,y:980,dePie:true,s:1,L:[-140,1290],R:[120,1060],pajarita:false,itemF:(x,y)=>phone(x+10,y-40,t<1.0?Math.sin(t*70)*.09:.1,true,.75),
    mouth:t<1.0?'smile':'o',wide:t>1.0?1:0,brow:t>1.0?1.2:0,look:[.6,.3]});
  g.restore();
  bubble(t,.1,1.9,250,320,760,'Tu gestoría',['¿Me mandas las facturas','del trimestre?'],[120,60,80]);
  title(t,1.85,3.2,[['Las 5 fases del autónomo',INK],['cuando la gestoría pide','#b4532a'],['las facturas','#b4532a']],250,62); }

// ---------- fase 1: salón, café y la cámara que se acerca ----------
function negacion(t){ g.save(); cam(540,1080,lerp(1,1.15,eio(seg(t,3.2,7.6))));
  room(t,{reloj:.25}); const sip=Math.max(0,Math.sin((t-4.6)*2.0));
  toni(t,{x:540,y:965,L:[-120,lerp(1300,1150,sip)],R:[195,1315],itemL:(x,y)=>taza(x,y-20),mouth:sip>.5?'flat':'smile',squint:.55,look:[-.4,-.4],pajarita:false});
  table(t); glass(860,1430,t); calendario(200,1450,'ENERO',null,.8,-.06);
  g.restore();
  bubble(t,4.8,7.5,180,330,720,'Toni',['Bah, aún queda','un montón…'],[360,90,300]);
  cartel(t,3.2,'1','Negación',true,250); }

// ---------- fase 2: entra caminando y le cae todo ----------
function buscar(t){ const sh=t>9.0&&t<10.2?Math.sin(t*55)*7:0; g.save(); g.translate(sh,0);
  exterior(t,'tarde','asfalto'); const ab=eio(seg(t,9.0,9.4));
  furgoneta(720,1440,{abierta:ab,carga:()=>{ for(let i=0;i<40;i++)factura((rnd(i)*2-1)*230,-300+rnd(i+9)*180,(rnd(i+3)-.5)*1.5,.7,i); }});
  const w=seg(t,7.7,9.0), x=lerp(-150,330,w), anda=w>0&&w<1;
  const pan=t>9.3;
  toni(t,{x,y:980,...(pan?POSE.dePieSusto:POSE.dePie),pajarita:false,hop:anda?-Math.abs(Math.sin(t*12))*22:0,tilt:anda?Math.sin(t*12)*.05:0,
    mouth:pan?'open':'smile',wide:pan?1:0,brow:pan?1.1:.2,look:pan?[0,-1]:[1,0]});
  for(let i=0;i<22;i++){ const a=9.3+i*.09, q=seg(t,a,a+1.1); if(q<=0||q>=1)continue;
    const xx=lerp(720,lerp(80,1000,rnd(i)),q), yy=lerp(950,1650,q)-Math.sin(q*Math.PI)*620; factura(xx,yy,q*7*(rnd(i+5)-.5),.62,i); }
  g.restore(); cartel(t,7.6,'2','Buscar en la furgo',false,250); }

// ---------- fase 3: primerísimo plano y lluvia de papeles ----------
function panico(t){ const z=lerp(1.6,2.3,eio(seg(t,12.0,16.2))), sh=Math.sin(t*48)*.012*seg(t,12.8,13.1);
  g.fillStyle=lin(0,0,0,1920,'#3b1830','#6b2440');g.fillRect(0,0,1080,1920);
  g.save(); cam(540,930,z,sh);
  toni(t,{x:540,y:980,dePie:true,s:1,L:[-260,860],R:[260,860],bend:250,...EXPR.susto,pajarita:false,look:[Math.sin(t*9)*.9,0],helmet:Math.abs(Math.sin(t*9))*16});
  g.restore();
  g.save(); g.globalAlpha=.12+.08*Math.sin(t*10); g.fillStyle='#ff3b30'; g.fillRect(0,0,1080,1920); g.restore();
  lluvia(t,12.2,32,1000,.7);
  cartel(t,12.0,'3','Pánico',true,250); }

// ---------- fase 4: el chat con la gestoría ----------
const CHAT=[[16.9,1,'¿Y si te las doy en marzo? 😇'],[17.8,0,'No.'],[18.6,1,'¿Y en abril? 🙏'],[19.4,0,'Tampoco.']];
function negociacion(t){ g.fillStyle='#0b141a';g.fillRect(0,0,1080,1920);
  for(let i=0;i<60;i++)el(rnd(i)*1080,rnd(i+60)*1920,30,30,'rgba(255,255,255,.02)');
  rr(0,230,1080,190,0,'#202c33'); el(130,325,46,46,GREEN); T('G',130,342,48,'#fff'); T('Tu gestoría',200,320,44,'#e9edef','left',700,'Inter'); T('en línea',200,362,30,'#8696a0','left',500,'Inter');
  let y=600; CHAT.forEach(([a,yo,txt])=>{ const p=back(seg(t,a,a+.3)); if(p<=0)return; g.font=`600 46px Inter`; const w=g.measureText(txt).width+80;
    const x=yo?1040-w:40, ox=yo?x+w:x; g.save(); g.translate(ox,y); g.scale(p,p); g.translate(-ox,-y);
    rr(x,y,w,100,26,yo?'#005c4b':'#202c33'); T(txt,x+40,y+64,46,'#e9edef','left',600,'Inter'); g.restore(); y+=140; });
  const sad=t>17.9; g.save(); g.beginPath(); g.arc(800,1430,210,0,TAU); g.clip(); g.fillStyle='#3a4886'; g.fillRect(560,1200,500,500);
  toni(t,{x:800,y:1470,s:.9,L:[-150,1800],R:[150,1800],pajarita:false,...(sad?EXPR.cansado:{mouth:'smirk',brow:.9,look:[-.5,-.6]})});
  g.restore(); g.strokeStyle=GOLD;g.lineWidth=10;g.beginPath();g.arc(800,1430,210,0,TAU);g.stroke();
  cartel(t,16.2,'4','Negociación',true,330); }

// ---------- fase 5: plano de héroe ----------
function heroe(t){ g.fillStyle=lin(0,0,0,1920,'#0d1030','#1b2150');g.fillRect(0,0,1080,1920);
  g.save(); g.globalAlpha=.55; g.fillStyle=lin(0,0,0,1600,'rgba(255,240,190,.55)','rgba(255,240,190,0)'); g.beginPath(); g.moveTo(400,0);g.lineTo(680,0);g.lineTo(900,1600);g.lineTo(180,1600);g.fill(); g.restore();
  el(540,1505,300,40,'rgba(255,240,190,.25)');
  g.save(); cam(540,1000,lerp(1,1.18,eio(seg(t,20.6,23.0))));
  toni(t,{x:540,y:980,dePie:true,s:1,L:[-140,1290],R:[200,lerp(1290,1090,eio(seg(t,21.7,22.1)))],pajarita:false,mouth:'smirk',brow:.2,
    glasses:eio(seg(t,21.0,21.45)),brillo:t>21.6&&t<22.1?1-Math.abs(seg(t,21.6,22.1)*2-1):0,itemF:t>21.7?(x,y)=>phone(x,y-30,.1,1,.75):null});
  g.restore(); cartel(t,20.6,'5','TrimGest',true,250); }

// ---------- la app ----------
const ROWS=[['Materiales Sol','459,80 €'],['Ferretería La Tuerca','86,40 €'],['Gasolinera Sol','74,10 €'],['Maderas del Norte','158,75 €'],['Alquiler andamio','363,00 €']];
function app(t){ dark(); title(t,23.1,26.4,[['Todo el trimestre,'],['a un clic.',GOLD]],250,80);
  const y0=440,u=eo(seg(t,23.1,23.5)); g.globalAlpha=u; rr(110,y0,860,820,34,'#16161e'); T('4.º trimestre 2026',150,y0+80,38,'#9a90b4','left',600,'Inter');
  ROWS.forEach((r,i)=>{const y=y0+120+i*106,p=eo(seg(t,23.3+i*.12,23.6+i*.12));g.globalAlpha=u*p;rr(140,y,800,90,18,'#1e1e2a');T(r[0],175,y+58,38,'#f0ede8','left',600,'Inter');T(r[1],830,y+58,38,'#e0d8cc','right',700,'Inter');check(890,y+45,seg(t,23.5+i*.12,23.75+i*.12))});
  g.globalAlpha=u; const sent=t>25.0,pr=t>24.8&&t<25.05?.95:1; g.save();g.translate(540,y0+720);g.scale(pr,pr);rr(-400,-62,800,124,62,sent?'#7ec47e':GOLD);
  T(sent?'Compartido con tu gestoría':'🔗 Compartir trimestre',sent?26:0,16,42,'#17130a','center',700,'Inter');g.restore(); if(sent)check(190,y0+720,seg(t,25.0,25.25),26);
  const hp=seg(t,24.3,24.8)*(1-seg(t,25.1,25.4)); if(hp>0){g.globalAlpha=hp;el(lerp(760,620,eio(seg(t,24.3,24.8))),y0+760,44,44,'rgba(255,255,255,.35)');}
  g.globalAlpha=1; }

// ---------- remate: fase 6, el bocadillo ----------
function remate(t){ g.save(); cam(540,1100,lerp(1.25,1.05,eio(seg(t,26.4,27.4))));
  room(t,{reloj:.4}); toni(t,{x:540,y:965,L:[-190,1315],R:[150,1180],itemF:(x,y)=>bocadillo(x+40,y+30,t,.55,0),mouth:t>27.2?'chew':'smile',cheeks:t>27.2?.4:0,squint:.5,pajarita:false});
  table(t); g.restore();
  title(t,26.6,28.4,[['Fase 6:'],['el bocadillo.',GOLD]],260,90); }

// ---------- cierre ----------
function cierre(t){ dark(); for(let i=0;i<6;i++){const l=i%2;fire(t,29.0+i*.55,l?860+rnd(i)*110:110+rnd(i)*110,250+rnd(i+4)*230,150,i)}
  logo(540,560,7.5,seg(t,28.6,29.3)); const p=back(seg(t,29.1,29.4)); g.save();g.globalAlpha=cl(p);g.translate(540,800);g.scale(.8+.2*p,.8+.2*p);g.font='700 112px Poppins';const a=g.measureText('Trim').width,b=g.measureText('Gest').width;T('Trim',-(a+b)/2,0,112,'#f0ede8','left');T('Gest',-(a+b)/2+a,0,112,GOLD,'left');g.restore();
  title(t,29.4,99,[['Sáltate las fases 1 a 4.'],['Directo a la 5.',GOLD]],960,70);
  const q=back(seg(t,30.2,30.5)),pu=1+.02*Math.sin(t*6); if(q>0){g.save();g.globalAlpha=cl(q);g.translate(540,1230);g.scale(q*pu,q*pu);rr(-290,-66,580,132,66,GOLD);T('trimgest.es',0,23,66,'#17130a');g.restore()}
  g.globalAlpha=seg(t,30.6,30.9);T('Empieza gratis, sin tarjeta',540,1365,42,'#7ec47e','center',600);g.globalAlpha=1; }

window.draw=t=>{ g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  if(t<3.2)gancho(t); else if(t<7.6)negacion(t); else if(t<12)buscar(t); else if(t<16.2)panico(t); else if(t<20.6)negociacion(t);
  else if(t<23)heroe(t); else if(t<26.4)app(t); else if(t<28.4)remate(t); else cierre(t);
  for(const k of CUTS){ if(t>=k-.18&&t<k)iris(1-eio((t-k+.18)/.18)); if(t>=k&&t<k+.22)iris(eio((t-k)/.22)); }
};
