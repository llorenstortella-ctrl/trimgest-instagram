// CAPÍTULO: «Las 5 fases del autónomo cuando la gestoría pide las facturas» (31 s). Formato viral «las 5 fases de…».
// Herramienta: compartir el trimestre con la gestoría (botón «Compartir trimestre con gestoría» de la app).
// Tiempos (van a juego con fases_audio.py):
//  0.0-3.2 gancho: mensaje de la gestoría  ·  3.2-7.6 fase 1 negación (café)  ·  7.6-12.0 fase 2 buscar en la furgoneta
// 12.0-16.2 fase 3 pánico (de noche, montón)  ·  16.2-20.6 fase 4 negociación  ·  20.6-26.2 fase 5 TrimGest (gafas + app)
// 26.2-31.0 cierre
window.DUR=31;
const CUTS=[3.2,7.6,12.0,16.2,20.6,23.0,26.2];
const FASES=[[3.2,'1','Negación'],[7.6,'2','Buscar en la furgo'],[12.0,'3','Pánico'],[16.2,'4','Negociación'],[20.6,'5','TrimGest']];

function sobre(x,y,rot=0,s=1,i=0){ g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);
  rr(-74,-46,150,96,12,'rgba(40,30,60,.25)'); rr(-78,-50,150,96,12,['#fffdf6','#fbf3d6','#e9f1fb'][i%3]);
  g.strokeStyle='#cfc7b8';g.lineWidth=5;g.lineJoin='round';g.beginPath();g.moveTo(-72,-44);g.lineTo(-3,6);g.lineTo(66,-44);g.stroke();
  rr(36,-40,26,20,4,['#c9373b','#349a86','#e0a52f'][i%3]); g.restore(); }

// cartel de fase: número en círculo dorado + nombre
function cartel(t,a,num,txt,oscuro){ const p=back(seg(t,a+.05,a+.4)); if(p<=0)return; const out=1-seg(t,a+4.0,a+4.3);
  g.save();g.globalAlpha=cl(p)*out;g.translate(540,300);g.scale(.6+.4*p,.6+.4*p);
  el(0,0,96,96,GOLD); T(num,0,40,120,'#17130a'); T(txt,0,200,86,oscuro?'#fff':INK); g.restore(); }

function gancho(t){ exterior(t,'dia'); pared(440,1470,19); phone(905,1040,t<1.4?Math.sin(t*70)*.09:0,true,.72);
  toni(t,{x:250,y:980,...POSE.dePiePaleta,pajarita:false,item:(x,y)=>paleta(x,y,.25),mouth:t<1.6?'smile':'o',wide:t>1.6?1:0,brow:t>1.6?1.2:0,look:[1,-.2]});
  bubble(t,.1,3.1,300,560,720,'Tu gestoría',['¿Me mandas las facturas','del trimestre?'],[560,80,470]);
  title(t,1.5,3.2,[['Las 5 fases del autónomo',INK],['cuando la gestoría pide','#b4532a'],['las facturas','#b4532a']],215,64); }

function negacion(t){ exterior(t,'dia'); pared(440,1470,19); calendario(880,960,'ENERO',null,.8,.05);
  const sip=Math.max(0,Math.sin((t-4.5)*2.2));
  toni(t,{x:300,y:980,dePie:true,s:1,L:[-40,lerp(1130,1080,sip)],R:[150,1290],pajarita:false,itemL:(x,y)=>taza(x,y-20),mouth:'smile',squint:.5,look:[-.3,-.3]});
  bubble(t,4.6,7.5,380,600,620,'Toni',['Bah, aún queda','un montón…'],[40,150,20]);
  cartel(t,3.2,'1','Negación'); }

function buscar(t){ exterior(t,'tarde','asfalto'); const ab=eio(seg(t,7.9,8.5));
  furgoneta(690,1440,{abierta:ab,carga:()=>{ for(let i=0;i<40;i++)factura((rnd(i)*2-1)*230,-300+rnd(i+9)*180,(rnd(i+3)-.5)*1.5,.7,i); }});
  // facturas que salen volando de la furgoneta
  for(let i=0;i<14;i++){ const a=8.7+i*.18, q=seg(t,a,a+.9); if(q<=0||q>=1)continue; const x=lerp(690,690+(rnd(i)*2-1)*560,q), y=lerp(1000,900,q)-Math.sin(q*Math.PI)*420+q*q*500; factura(x,y,q*6*(rnd(i+5)-.5),.6,i); }
  const pan=t>8.6;
  toni(t,{x:240,y:980,...(pan?POSE.dePieSusto:POSE.dePie),pajarita:false,mouth:pan?'open':'flat',wide:pan?1:0,brow:pan?1:.3,look:[1,0],hop:pan?Math.sin(t*14)*6:0});
  cartel(t,7.6,'2','Buscar en la furgo'); }

function panico(t){ exterior(t,'noche'); calendario(860,640,'ENERO',null,1,.05);
  const n=Math.floor(90*eio(seg(t,12.2,13.6))); for(let i=0;i<n;i++){const p=i/90,yy=1900-560*(1-p)*(.55+.45*rnd(i+3)),an=320*Math.sqrt(cl(1-(1900-yy)/560)); (i%2?sobre:factura)(760+(rnd(i)*2-1)*an,yy,(rnd(i+50)-.5)*1.4,.72,i);}
  const sh=Math.sin(t*50)*5*seg(t,13.0,13.3)*(1-seg(t,15.6,16.0)); g.save();g.translate(sh,0);
  toni(t,{x:260,y:980,...POSE.dePieSusto,...EXPR.susto,pajarita:false,look:[1,.4],helmet:t>13.2?Math.abs(Math.sin(t*9))*14:0});
  g.restore(); cartel(t,12.0,'3','Pánico',true); }

function negociacion(t){ exterior(t,'noche');
  toni(t,{x:260,y:980,dePie:true,s:1,L:[-140,1290],R:[110,1080],pajarita:false,itemF:(x,y)=>phone(x+10,y-40,.15,1,.75),mouth:'smirk',brow:.8,look:[.4,-.2],tilt:-.08});
  bubble(t,17.0,20.5,330,640,700,'Toni',['¿Y si te las doy','en marzo? 😇'],[60,120,40]);
  bubble(t,18.6,20.5,520,900,480,'Tu gestoría',['No.'],[60,80,40],'#c9373b');
  cartel(t,16.2,'4','Negociación',true); }

function trimgest(t){ exterior(t,'noche');
  toni(t,{x:260,y:980,dePie:true,s:1,L:[-140,1290],R:[200,lerp(1290,1090,eio(seg(t,21.6,22.0)))],pajarita:false,mouth:'smirk',brow:.2,
    glasses:eio(seg(t,21.0,21.45)),brillo:t>21.6&&t<22.1?1-Math.abs(seg(t,21.6,22.1)*2-1):0,itemF:t>21.6?(x,y)=>phone(x,y-30,.1,1,.75):null});
  cartel(t,20.6,'5','TrimGest',true); }

const ROWS=[['Materiales Sol','459,80 €'],['Ferretería La Tuerca','86,40 €'],['Gasolinera Sol','74,10 €'],['Maderas del Norte','158,75 €'],['Alquiler andamio','363,00 €']];
function app(t){ dark(); title(t,23.1,26.2,[['Todo el trimestre,'],['a un clic.',GOLD]],250,80);
  const y0=440,u=eo(seg(t,23.1,23.5)); g.globalAlpha=u; rr(110,y0,860,820,34,'#16161e'); T('4.º trimestre 2026',150,y0+80,38,'#9a90b4','left',600,'Inter');
  ROWS.forEach((r,i)=>{const y=y0+120+i*106,p=eo(seg(t,23.3+i*.12,23.6+i*.12));g.globalAlpha=u*p;rr(140,y,800,90,18,'#1e1e2a');T(r[0],175,y+58,38,'#f0ede8','left',600,'Inter');T(r[1],830,y+58,38,'#e0d8cc','right',700,'Inter');check(890,y+45,seg(t,23.5+i*.12,23.75+i*.12))});
  g.globalAlpha=u; const sent=t>25.0,pr=t>24.8&&t<25.05?.95:1; g.save();g.translate(540,y0+720);g.scale(pr,pr);rr(-400,-62,800,124,62,sent?'#7ec47e':GOLD);
  T(sent?'Compartido con tu gestoría':'🔗 Compartir trimestre',sent?26:0,16,42,'#17130a','center',700,'Inter');g.restore(); if(sent)check(190,y0+720,seg(t,25.0,25.25),26);
  // mano que pulsa
  const hp=seg(t,24.3,24.8)*(1-seg(t,25.1,25.4)); if(hp>0){g.globalAlpha=hp;el(lerp(760,620,eio(seg(t,24.3,24.8))),y0+760,44,44,'rgba(255,255,255,.35)');}
  g.globalAlpha=1; }

function cierre(t){ dark(); for(let i=0;i<6;i++){const l=i%2;fire(t,26.8+i*.6,l?860+rnd(i)*110:110+rnd(i)*110,250+rnd(i+4)*230,150,i)}
  logo(540,560,7.5,seg(t,26.4,27.1)); const p=back(seg(t,26.9,27.2)); g.save();g.globalAlpha=cl(p);g.translate(540,800);g.scale(.8+.2*p,.8+.2*p);g.font='700 112px Poppins';const a=g.measureText('Trim').width,b=g.measureText('Gest').width;T('Trim',-(a+b)/2,0,112,'#f0ede8','left');T('Gest',-(a+b)/2+a,0,112,GOLD,'left');g.restore();
  title(t,27.3,99,[['Sáltate las fases 1 a 4.'],['Directo a la 5.',GOLD]],960,70);
  const q=back(seg(t,28.3,28.6)),pu=1+.02*Math.sin(t*6); if(q>0){g.save();g.globalAlpha=cl(q);g.translate(540,1230);g.scale(q*pu,q*pu);rr(-290,-66,580,132,66,GOLD);T('trimgest.es',0,23,66,'#17130a');g.restore()}
  g.globalAlpha=seg(t,28.8,29.1);T('Empieza gratis, sin tarjeta',540,1365,42,'#7ec47e','center',600);g.globalAlpha=1; }

window.draw=t=>{ g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  if(t<3.2)gancho(t); else if(t<7.6)negacion(t); else if(t<12)buscar(t); else if(t<16.2)panico(t); else if(t<20.6)negociacion(t); else if(t<23)trimgest(t); else if(t<26.2)app(t); else cierre(t);
  for(const k of CUTS){ if(t>=k-.18&&t<k)iris(1-eio((t-k+.18)/.18)); if(t>=k&&t<k+.22)iris(eio((t-k)/.22)); }
};
