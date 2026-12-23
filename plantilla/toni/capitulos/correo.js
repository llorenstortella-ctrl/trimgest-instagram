// CAPÍTULO: «Toni y el correo del proveedor» (38 s). Herramienta: importar facturas por email.
// Tiempos (van a juego con correo_audio.py):
//  0.0-4.2 obra, Toni pone ladrillos  ·  4.2-8.6 le llega la factura por email, «ya la miro luego»
//  8.6-14.6 tres semanas después, de noche, montón de correos, la gestoría la pide  ·  14.6-17.0 gafas: «tiene un truco»
// 17.0-20.2 móvil: reenviar a su dirección de TrimGest  ·  20.2-27.0 TrimGest lee la factura, la guarda en su trimestre, resumen
// 27.0-32.6 obra: otra factura, la reenvía con la paleta  ·  32.6-38.0 cierre
window.DUR=38;
const CUTS=[8.6,17.0,20.2,27.0,32.6];
const BR=[...Array(9)].map((_,i)=>.5+i*.4);           // ladrillos de la escena A (de 11 a 19)

function sobre(x,y,rot=0,s=1,i=0){ g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);
  rr(-74,-46,150,96,12,'rgba(40,30,60,.25)'); rr(-78,-50,150,96,12,['#fffdf6','#fbf3d6','#e9f1fb'][i%3]);
  g.strokeStyle='#cfc7b8';g.lineWidth=5;g.lineJoin='round';g.beginPath();g.moveTo(-72,-44);g.lineTo(-3,6);g.lineTo(66,-44);g.stroke();
  rr(36,-40,26,20,4,['#c9373b','#349a86','#e0a52f'][i%3]); g.restore(); }
function montonSobres(x,y,w,h,n){ for(let i=0;i<n;i++){const p=i/90,yy=y-h*(1-p)*(.55+.45*rnd(i+3)),an=w/2*Math.sqrt(cl(1-(y-yy)/h));sobre(x+(rnd(i)*2-1)*an,yy,(rnd(i+50)-.5)*1.4,.8,i)} }
function avion(x,y,s,rot){ g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);g.fillStyle=CREAM;g.beginPath();g.moveTo(60,0);g.lineTo(-50,-38);g.lineTo(-22,0);g.lineTo(-50,38);g.closePath();g.fill();
  g.fillStyle='#d9d3c7';g.beginPath();g.moveTo(60,0);g.lineTo(-22,0);g.lineTo(-34,22);g.closePath();g.fill();g.restore(); }

function obra(t,tipo){ exterior(t,tipo); }

// ---------- A, B, F: obra de día ----------
function escenaObra(t){
  obra(t,'dia');
  const segunda=t>=27;
  const n= segunda?19: 11+BR.filter(b=>t>=b).length;
  pared(440,1470,n);
  // móvil encima de la pared
  const vib=(a)=>t>a&&t<a+1.2?Math.sin(t*70)*.09*(1-seg(t,a+.9,a+1.2)):0;
  const lit= segunda? (t>28.1&&t<31.6) : (t>4.4&&t<8.6);
  const rot= segunda? vib(28.1) : vib(4.4)+vib(5.4);
  phone(segunda?770:905,1040,rot,lit,.72);
  if(segunda&&t>30.0){ check(845,960,seg(t,30.0,30.3),30); }
  // Toni
  const o={x:250,y:980,...POSE.dePiePaleta,pajarita:false,item:(x,y)=>paleta(x,y,.25+(t<4.2?Math.sin(t*9)*.25:0))};
  if(!segunda){
    if(t<4.2){ o.mouth='smile'; o.look=[.8,.2]; const k=BR.findIndex(b=>t>=b&&t<b+.25); if(k>=0)o.hop=-6; }
    else { o.look=[1,-.2]; o.mouth=t<5.2?'o':'smirk'; o.brow=t<5.2?.9:.3; if(t>6.1){o.look=[-.2,.1];o.squint=.3;} }
  } else {
    o.mouth='smile'; o.look=[.8,.1];
    if(t>28.1&&t<29.2){o.look=[1,-.3];o.brow=.6}
    // toca el móvil con la punta de la paleta
    const r=eio(seg(t,29.2,29.7))*(1-eio(seg(t,30.3,30.8)));
    o.R=[lerp(235,400,r),lerp(1055,1010,r)]; o.item=(x,y)=>paleta(x,y,lerp(.25,0,r));
    if(t>30.1){o.mouth='smile';o.squint=.35}
  }
  toni(t,o);
  // textos
  if(!segunda){
    title(t,.15,2.1,[['Toni está en la obra.',INK]],290,80);
    title(t,2.2,4.2,[['Con las manos',INK],['llenas de cemento.','#b4532a']],290,80);
    bubble(t,4.6,8.5,360,640,660,'Materiales Sol · email',['Te envío la factura','de diciembre 📎'],[540,70,440],'#c9373b');
    bubble(t,6.1,8.5,60,330,520,'Toni',['Ya la miro luego…'],[200,250,140]);
  } else {
    bubble(t,28.2,29.9,360,640,660,'Materiales Sol · email',['Otra factura 📎'],[410,130,330],'#c9373b');
    title(t,30.2,32.6,[['Reenviar.',INK],['Y a seguir con la pared.','#b4532a']],290,70);
  }
}

// ---------- C, D: tres semanas después, de noche ----------
function escenaNoche(t){
  obra(t,'noche'); pared(440,1470,19);
  const ns=Math.floor(90*eio(seg(t,9.0,12.0)));
  montonSobres(790,1900,620,640*eio(seg(t,9.0,12.0))+40,ns);
  const o={x:250,y:980,...POSE.dePie,pajarita:false,...EXPR.cansado};
  if(t>11.3&&t<14.6){Object.assign(o,POSE.dePieSusto,EXPR.susto); o.look=[1,.3]; o.hop=t<11.6?-14*Math.sin(seg(t,11.3,11.6)*Math.PI):0;}
  if(t>=14.6){ // gafas y truco
    o.mouth='smirk'; o.brow=.2; o.glasses=eio(seg(t,15.0,15.45)); o.brillo=t>15.6&&t<16.1?1-Math.abs(seg(t,15.6,16.1)*2-1):0;
    o.R=[lerp(140,200,eio(seg(t,15.9,16.3))),lerp(1290,1090,eio(seg(t,15.9,16.3)))]; if(t>15.9)o.itemF=(x,y)=>phone(x,y-30,.1,1,.75);
  }
  toni(t,o);
  title(t,8.8,11.1,[['Tres semanas'],['después…',GOLD]],290,88);
  bubble(t,11.3,14.4,330,520,700,'Tu gestoría',['Toni, ¿y la factura','de Materiales Sol?'],[60,90,40]);
  title(t,14.7,17.0,[['Pero Toni'],['tiene un truco.',GOLD]],290,88);
}

// ---------- móvil en grande: reenviar ----------
function escenaMovil(t){
  dark(); title(t,17.1,20.2,[['La reenvía.'],['Y ya está.',GOLD]],250,80);
  const u=eo(seg(t,17.0,17.4)); g.save();g.globalAlpha=u;g.translate(0,(1-u)*80);
  rr(190,470,700,1180,70,'#1b1b26'); rr(218,510,644,1100,46,'#f5f2ea');
  T('Reenviar',540,600,44,INK,'center',700,'Inter'); rr(218,630,644,2,0,'#ddd6c8');
  T('Para:',258,712,36,'#7a7486','left',500,'Inter');
  const dest='facturas de TrimGest', k=Math.floor(dest.length*seg(t,17.5,18.2)); rr(370,670,450,62,31,k?'#efe1b5':'#ece7dc'); T(dest.slice(0,k),395,712,34,INK,'left',600,'Inter');
  T('Asunto:',258,812,36,'#7a7486','left',500,'Inter'); T('Fwd: Factura diciembre',405,812,36,INK,'left',600,'Inter');
  rr(258,860,564,2,0,'#ddd6c8');
  rr(258,900,564,120,22,'#e6e0d4'); T('📎  factura-diciembre.pdf',290,975,36,INK,'left',600,'Inter');
  for(let i=0;i<5;i++)rr(258,1080+i*52,[520,470,540,380,300][i],22,11,'#e2dccf');
  const sent=t>18.65, pr=t>18.5&&t<18.7?.94:1; g.save();g.translate(540,1480);g.scale(pr,pr);rr(-250,-60,500,120,60,sent?'#7ec47e':GOLD);T(sent?'Enviado':'Reenviar',sent?24:0,16,44,'#17130a','center',700,'Inter');g.restore(); if(sent)check(380,1480,seg(t,18.65,18.9),24);
  g.restore();
  const q=seg(t,18.7,19.6); if(q>0&&q<1){ const e=q*q; avion(lerp(540,1180,e),lerp(1360,300,e)-Math.sin(q*Math.PI)*120,1.2,-.6); }
}

// ---------- TrimGest lee la factura ----------
const ROWS=[['Proveedor','Materiales Sol'],['Fecha','18/12/2026'],['Base','380,00 €'],['IVA 21 %','79,80 €'],['Total','459,80 €']];
function escenaApp(t){
  dark(); title(t,20.4,27.0,[['TrimGest la lee'],['y la guarda sola.',GOLD]],270,76);
  const y0=470, u=eo(seg(t,20.4,20.8)); g.globalAlpha=u;
  rr(110,y0,860,700,34,'#16161e'); T('📩  Factura recibida por email',150,y0+80,34,'#9a90b4','left',600,'Inter');
  ROWS.forEach((r,i)=>{const y=y0+120+i*106,p=eo(seg(t,21.2+i*.35,21.5+i*.35));g.globalAlpha=u*p;rr(140,y,800,90,18,'#1e1e2a');T(r[0],175,y+58,36,'#9a90b4','left',500,'Inter');T(r[1],830,y+58,36,'#f0ede8','right',700,'Inter');check(890,y+45,seg(t,21.4+i*.35,21.65+i*.35))});
  g.globalAlpha=u;
  const q=back(seg(t,23.6,23.9)); if(q>0){g.save();g.translate(540,y0+800);g.scale(q,q);rr(-400,-56,800,112,56,'#7ec47e');T('Guardada en el 4.º trimestre 2026',0,14,38,'#0f1a10','center',700,'Inter');g.restore()}
  const r=eo(seg(t,24.8,25.2)); if(r>0){ g.save();g.globalAlpha=r;g.translate(0,(1-r)*-60); rr(110,y0+930,860,150,34,CREAM); T('📩',190,y0+1030,64,INK); T('TrimGest',260,y0+995,36,INK,'left',700,'Inter'); T('Hemos procesado tu email con 1 archivo.',260,y0+1045,32,'#55505e','left',500,'Inter'); g.restore(); }
  g.globalAlpha=1;
}

// ---------- cierre ----------
function escenaCierre(t){ dark();
  for(let i=0;i<6;i++){const l=i%2;fire(t,33.3+i*.7,l?860+rnd(i)*110:110+rnd(i)*110,250+rnd(i+4)*230,150,i)}
  logo(540,620,8.2,seg(t,32.8,33.5)); const p=back(seg(t,33.3,33.6)); g.save();g.globalAlpha=cl(p);g.translate(540,870);g.scale(.8+.2*p,.8+.2*p);g.font='700 112px Poppins';const a=g.measureText('Trim').width,b=g.measureText('Gest').width;T('Trim',-(a+b)/2,0,112,'#f0ede8','left');T('Gest',-(a+b)/2+a,0,112,GOLD,'left');g.restore();
  title(t,33.8,99,[['Reenvía la factura'],['y olvídate.',GOLD]],1010,70);
  const q=back(seg(t,34.9,35.2)),pu=1+.02*Math.sin(t*6); if(q>0){g.save();g.globalAlpha=cl(q);g.translate(540,1250);g.scale(q*pu,q*pu);rr(-290,-66,580,132,66,GOLD);T('trimgest.es',0,23,66,'#17130a');g.restore()}
  g.globalAlpha=seg(t,35.4,35.7);T('Empieza gratis, sin tarjeta',540,1385,42,'#7ec47e','center',600);g.globalAlpha=1; }

window.draw=t=>{ g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  if(t<8.6||(t>=27&&t<32.6))escenaObra(t); else if(t<17)escenaNoche(t); else if(t<20.2)escenaMovil(t); else if(t<27)escenaApp(t); else escenaCierre(t);
  for(const k of CUTS){ if(t>=k-.22&&t<k)iris(1-eio((t-k+.22)/.22)); if(t>=k&&t<k+.25)iris(eio((t-k)/.25)); }
};
