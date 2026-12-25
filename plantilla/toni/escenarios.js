// ESCENARIOS Y OBJETOS. Necesita motor.js.
// RELOJ: m de 0 a 1 acerca las agujas a las doce; hit = onda de la campanada
function clock(x,y,r,m,hit){ el(x,y,r+12,r+12,'#b88a3e'); el(x,y,r,r,'#fff7df'); for(let i=0;i<12;i++){const a=i/12*TAU;g.save();g.translate(x,y);g.rotate(a);rr(-3,-r+7,6,i%3?10:18,3,INK);g.restore()}
  const hand=(a,l,w)=>{g.save();g.translate(x,y);g.rotate(a);rr(-w/2,-l,w,l+6,w/2,INK);g.restore()}; hand(-(1-m)*TAU/60*.5,r*.5,9); hand(-(1-m)*TAU/60*2,r*.76,6); el(x,y,7,7,'#c9373b');
  if(hit>0){g.strokeStyle=GOLD;for(let k=0;k<2;k++){g.globalAlpha=hit*.8;g.lineWidth=7*hit;g.beginPath();g.arc(x,y,r+18+(1-hit)*(70+k*36),0,TAU);g.stroke()}g.globalAlpha=1} }
// SALÓN de noche. o = {hit:0..1 golpe de campana, reloj:0..1 (1 = las doce), fiesta:false, fuegos:[t0,...], normal:true = sin nada de fiesta (ni guirnalda ni campanadas: la tele da el fútbol) }
function room(t,o={}){ const hit=o.hit||0;
  g.fillStyle=lin(0,0,0,1340,'#1c2450','#2f3f78','#4a5590');g.fillRect(-200,-200,1480,1600);
  g.globalAlpha=.10;g.fillStyle='#fff';for(let x=-200;x<1300;x+=80)g.fillRect(x,-200,34,1600);g.globalAlpha=1;
  glow(540,820,820,'#ffcf87',.36+.05*Math.sin(t*2));
  // ventana
  const wx=704,wy=560,ww=310,wh=350; rr(wx-20,wy-20,ww+40,wh+40,18,'#e9d9b5'); g.save();g.beginPath();g.rect(wx,wy,ww,wh);g.clip();
  g.fillStyle=lin(0,wy,0,wy+wh,'#0d1236','#2b2f6b');g.fillRect(wx,wy,ww,wh);
  for(let i=0;i<34;i++){g.globalAlpha=.4+.6*Math.abs(Math.sin(t*1.5+i));el(wx+rnd(i)*ww,wy+rnd(i+60)*wh*.75,2.4,2.4,'#fff')}g.globalAlpha=1;
  if(!o.fiesta){el(wx+225,wy+82,38,38,'#fbe9ae');el(wx+208,wy+74,36,36,'#121743')}
  g.fillStyle='#0b0e29';[[0,70,90],[60,60,130],[118,80,80],[190,56,150],[240,80,100]].forEach(b=>g.fillRect(wx+b[0],wy+wh-b[2],b[1],b[2]));
  g.fillStyle='#ffd98a';for(let i=0;i<12;i++)g.fillRect(wx+12+i*25,wy+wh-34-(i%3)*18,8,10);
  if(o.fuegos)for(let i=0;i<o.fuegos.length;i++){fire(t,o.fuegos[i],wx+50+rnd(i+3)*210,wy+60+rnd(i+8)*120,95+rnd(i)*40,i)}
  g.restore(); rr(wx+ww/2-7,wy,14,wh,0,'#e9d9b5');rr(wx-34,wy+wh+14,ww+68,26,8,'#d6c295');
  // tele
  const tx=62,ty=580,tw=350,th=290; glow(tx+tw/2,ty+th/2,380,'#88b6ff',.28+.25*hit); rr(tx-16,ty-16,tw+32,th+32,24,'#14141d');
  g.save();g.beginPath();g.roundRect(tx,ty,tw,th,12);g.clip(); g.fillStyle=lin(0,ty,0,ty+th,'#28245f','#7a4a8d');g.fillRect(tx,ty,tw,th);
  if(o.normal){ g.fillStyle=lin(0,ty,0,ty+th,'#2f8a4e','#256f3f');g.fillRect(tx,ty,tw,th); g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=4;g.strokeRect(tx+20,ty+20,tw-40,th-40);g.beginPath();g.moveTo(tx+tw/2,ty+20);g.lineTo(tx+tw/2,ty+th-20);g.stroke();g.beginPath();g.arc(tx+tw/2,ty+th/2,46,0,TAU);g.stroke();
    const bx=tx+tw/2+Math.sin(t*1.7)*110, by=ty+th/2+Math.cos(t*2.3)*70; el(bx,by,11,11,'#fff'); for(let i=0;i<6;i++){const px=tx+60+((i*53+t*40*(i%2?1:-1))%(tw-120)+tw-120)%(tw-120),py=ty+60+rnd(i)*(th-120);el(px,py,9,9,i%2?'#ffd166':'#ff6b5e')} }
  else if(!o.fiesta){ rr(tx+95,ty+34,160,300,8,'#c98b62');g.fillStyle='#a96d4a';g.beginPath();g.moveTo(tx+78,ty+40);g.lineTo(tx+175,ty-34);g.lineTo(tx+272,ty+40);g.fill(); clock(tx+175,ty+140,74,o.reloj===undefined?1:o.reloj,hit);
    for(let i=0;i<16;i++)el(tx+i*25,ty+th+4-Math.abs(Math.sin(t*5+i*1.3))*9,17,24,'#1a1638'); }
  else { g.fillStyle=lin(tx,ty,tx+tw,ty+th,'#c9373b','#e8893b');g.fillRect(tx,ty,tw,th); const s=1+.06*Math.sin(t*9); g.save();g.translate(tx+tw/2,ty+th/2+38);g.scale(s,s);T(o.tele||'2027',0,5,118,'rgba(0,0,0,.3)');T(o.tele||'2027',0,0,118,'#fff3c4');g.restore(); }
  g.globalAlpha=.10;g.fillStyle='#fff';g.beginPath();g.moveTo(tx+200,ty);g.lineTo(tx+300,ty);g.lineTo(tx+140,ty+th);g.lineTo(tx+40,ty+th);g.fill();g.globalAlpha=1; g.restore();
  // guirnalda de luces
  if(o.normal) return;
  g.strokeStyle='#12162f';g.lineWidth=5;const gy=x=>66+Math.pow(Math.sin((x+60)/300*Math.PI),2)*62; g.beginPath();for(let x=-60;x<=1140;x+=12)x<-50?g.moveTo(x,gy(x)):g.lineTo(x,gy(x));g.stroke();
  for(let i=0;i<20;i++){const x=-30+i*60,y=gy(x)+17,on=.45+.55*Math.pow(Math.sin(t*2.4+i*1.9),2);glow(x,y,54,FC[i%6],on*.7);el(x,y,11,15,FC[i%6])} }

// MESA de madera (tapa todo por debajo de y=1335). table(t,{limpia:true}) = sin serpentinas
function table(t,o={}){ g.fillStyle=lin(0,1335,0,1920,'#a8643f','#7d432b');g.fillRect(-200,1335,1480,800); g.fillStyle='#c27b50';g.fillRect(-200,1335,1480,14);
  g.fillStyle='rgba(70,30,20,.28)';for(let i=0;i<26;i++)rr(rnd(i)*1080,1380+rnd(i+40)*520,60+rnd(i+9)*90,7,4,'rgba(80,34,20,.25)');
  // serpentinas sobre la mesa
  if(o.limpia) return;
  g.lineWidth=11;g.lineCap='round';[[60,1640,FC[1]],[640,1700,FC[2]],[330,1800,FC[0]]].forEach((s,k)=>{g.strokeStyle=s[2];g.beginPath();for(let a=0;a<60;a++){const x=s[0]+a*6,y=s[1]+Math.sin(a*.42)*24;a?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}); }

// OBJETOS DE MESA: copa, uva, plato de uvas (left(i) dice si queda la uva i), móvil (lit = encendido)
function glass(x,y,t){ el(x,y+6,46,11,'rgba(40,10,10,.35)'); el(x,y,40,9,'#dfe9f2'); rr(x-5,y-70,10,70,4,'#dfe9f2'); g.fillStyle='rgba(225,238,250,.45)';g.beginPath();g.moveTo(x-36,y-222);g.lineTo(x+36,y-222);g.quadraticCurveTo(x+34,y-78,x,y-66);g.quadraticCurveTo(x-34,y-78,x-36,y-222);g.fill();
  g.fillStyle='#f3cf6b';g.beginPath();g.moveTo(x-34,y-186);g.lineTo(x+34,y-186);g.quadraticCurveTo(x+30,y-82,x,y-72);g.quadraticCurveTo(x-30,y-82,x-34,y-186);g.fill();
  for(let i=0;i<8;i++){const p=(t*.7+rnd(i))%1;g.globalAlpha=.8;el(x-18+rnd(i+5)*36*(p*.6+.4),y-84-p*96,3.4,3.4,'#fff8dc')}g.globalAlpha=1; }
function grape(x,y,s=1){ el(x,y,25*s,27*s,'#6fa53c'); el(x,y,23*s,25*s,'#94c952'); el(x-7*s,y-9*s,7*s,8*s,'rgba(255,255,255,.6)'); }
const PG=[...Array(12)].map((_,i)=>i<5?[-116+i*58,-26]:i<9?[-90+(i-5)*60,2]:[-60+(i-9)*60,30]);
function plate(x,y,left,t,popT){ el(x+4,y+24,214,56,'rgba(40,12,8,.4)'); el(x,y+12,208,58,'#d9dfe8'); el(x,y+4,208,56,CREAM); el(x,y+6,160,40,'#e8ecf2');
  for(let i=0;i<12;i++){ if(!left(i))continue; const s=popT?back(seg(t,popT+i*.055,popT+i*.055+.22)):1; if(s>0)grape(x+PG[i][0],y+PG[i][1]-8,s*1.02); } }
function phone(x,y,rot,lit,s=1){ g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s); if(lit)glow(0,0,230,'#7ee0c3',.55); rr(-54,-98,108,196,20,'#14141d');rr(-44,-84,88,168,10,lit?'#bff3e2':'#3b3850'); if(lit){el(0,-14,26,26,GREEN);rr(-26,34,52,10,5,'#7cc9b4')}g.restore(); }


// ======================================================================================================
// OBJETOS Y EXTERIORES DE «TONI Y LAS FACTURAS»
// OJO: redibujados mirando el vídeo publicado (el código original de ese corto no estaba disponible).
// Son equivalentes, no idénticos al píxel.
// ======================================================================================================
function nube(x,y,s=1,a=.85){ g.save();g.translate(x,y);g.scale(s,s);g.globalAlpha*=a;el(0,28,120,40,'#fff');el(-44,0,54,46,'#fff');el(34,-14,70,60,'#fff');g.restore(); }
function sol(x,y,r=120){ g.save();g.globalAlpha*=.35;el(x,y,r*1.5,r*1.5,'#f8d873');g.restore();el(x,y,r,r,'#f8d873'); }
function luna(x,y,cielo='#232a63',r=62){ el(x,y,r,r,'#fbe9ae');el(x-26,y-12,r*.94,r*.94,cielo); }
function arbol(x,y,s=1){ g.save();g.translate(x,y);g.scale(s,s);rr(-10,-150,20,150,4,'#7a4a33');el(0,-190,112,58,'#41865a');el(-34,-168,70,40,'#377a50');g.restore(); }
// EXTERIOR: tipo = 'dia' | 'tarde' | 'noche' | 'amanecer'; suelo = 'tierra' | 'asfalto'. El suelo empieza en y=1440
const CIELOS={dia:['#63bfce','#a8e6df','#f7e3b0'],tarde:['#eeae66','#f3c47f','#fbe3ad'],noche:['#1a2150','#2f3673','#5b4a86'],amanecer:['#f58f76','#f6b98a','#fbe0a6']};
const MONTES={dia:['#8fc79a','#7fbd8b'],tarde:['#c98a66','#b06e4b'],noche:['#2b3068','#232858'],amanecer:['#a9cf9c','#94c48f']};
function exterior(t,tipo='dia',suelo='tierra'){ g.fillStyle=lin(0,0,0,1240,...CIELOS[tipo]);g.fillRect(-200,-200,1480,1700);
  if(tipo==='noche'){for(let i=0;i<80;i++){g.globalAlpha=.35+.6*Math.abs(Math.sin(t*1.4+i));el(rnd(i)*1080,rnd(i+80)*1000,3+rnd(i+7)*2,3+rnd(i+7)*2,'#fff')}g.globalAlpha=1;luna(180,560)} else { sol(tipo==='dia'?850:280,620,tipo==='dia'?120:100); nube(260+Math.sin(t*.2)*20,620); nube(760+Math.sin(t*.17)*24,800,.62,.7); }
  el(800,1420,620,390,MONTES[tipo][0]);el(120,1460,560,330,MONTES[tipo][1]); if(tipo==='dia'||tipo==='amanecer'){arbol(90,1250,1);arbol(985,1270,.9)}
  g.fillStyle=suelo==='asfalto'?(tipo==='noche'?'#39386b':'#8b7d83'):(tipo==='noche'?'#4a4470':'#c49a60');g.fillRect(-200,1440,1480,700);
  if(suelo==='asfalto'){g.fillStyle='rgba(0,0,0,.12)';g.fillRect(-200,1440,1480,14)} else for(let i=0;i<34;i++)el(rnd(i)*1080,1550+rnd(i+30)*340,20+rnd(i+5)*18,6,'rgba(120,80,40,.35)'); }
// PARED DE LADRILLOS: n = ladrillos ya puestos (se colocan de abajo arriba, de 4 en 4). (x,y) = esquina inferior izquierda
function pared(x,y,n){ const col=['#c96e48','#d67f58','#c0663f']; for(let i=0;i<n;i++){const f=Math.floor(i/4),q=i%4,bx=x+q*138+(f%2?-30:0),by=y-70-f*72; rr(bx,by,130,64,8,col[(i*7+f)%3]);rr(bx+10,by+8,110,7,4,'rgba(255,255,255,.18)')} }
function paleta(x,y,rot=.25){ g.save();g.translate(x,y);g.rotate(rot);rr(-14,-9,64,18,8,'#6b3f2a');g.fillStyle='#ccd3dc';g.beginPath();g.moveTo(50,-28);g.lineTo(142,2);g.lineTo(50,28);g.fill();g.restore(); }
// FACTURA de papel (centro en x,y)
const FCOL=['#c9373b','#349a86','#e0a52f','#4a4456'],FPAP=['#fffdf6','#fbf3d6','#e9f1fb'];
function factura(x,y,rot=0,s=1,i=0){ g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);rr(-80,-100,164,206,12,'rgba(60,40,50,.22)');rr(-84,-104,164,206,12,FPAP[i%3]);rr(-64,-84,62,22,7,FCOL[3]);for(let k=0;k<5;k++)rr(-62,-42+k*24,k===4?70:118,8,4,'#b9b0ba');rr(10,70,56,20,7,FCOL[i%3]);g.restore(); }
// MONTAÑA DE FACTURAS: (x,y) = centro de la base, w = ancho, h = alto, n = cuántas
function montonFacturas(x,y,w,h,n=90){ for(let i=0;i<n;i++){const p=i/n,yy=y-h*(1-p)*(.55+.45*rnd(i+3)),an=w/2*Math.sqrt(cl(1-(y-yy)/h));factura(x+(rnd(i)*2-1)*an,yy,(rnd(i+50)-.5)*1.6,.72,i)} }
// FURGONETA vista por detrás. (x,y) = centro del suelo. abierta 0..1; carga(): dibuja lo de dentro (recortado al hueco)
function furgoneta(x,y,o={}){ const n=o.noche,B=n?'#c3cbe6':'#f1f0e6',P=n?'#dfe5f6':'#fdfcf6',G=n?'#8f98bd':'#d3d0c5',ab=o.abierta||0; g.save();g.translate(x,y);
  el(20,8,360,28,'rgba(50,30,50,.35)');rr(-270,-76,92,84,16,'#25212b');rr(178,-76,92,84,16,'#25212b'); rr(-310,-755,620,700,[70,70,16,16],B); rr(-262,-690,524,540,24,'#33283a');
  if(ab>0){g.save();g.beginPath();g.roundRect(-262,-690,524,540,24);g.clip();g.fillStyle='#46394e';g.fillRect(-262,-205,524,60);if(o.carga)o.carga();g.restore();}
  [-1,1].forEach(d=>{const w=lerp(262,34,eio(ab));g.save();if(d>0)g.translate(262-w,0);else g.translate(-262,0);rr(0,-690,w,540,18,P);g.strokeStyle='#cbc7bc';g.lineWidth=5;g.stroke();if(ab<.75){const k=w/262;rr(34*k,-650,194*k,168,14,'#a3d3d6');rr(d>0?14*k:236*k,-395,13*k,80,6,'#8b8791')}g.restore()});
  rr(-310,-134,620,82,[6,6,16,16],G);rr(-300,-122,34,44,8,'#c9373b');rr(266,-122,34,44,8,'#c9373b');rr(-90,-118,180,44,8,'#fff');T(o.matricula||'TONI 01',0,-86,29,INK);g.restore(); }
// BOCADILLO de octubre: (x,y) = centro de la base; moscas y olor si pasado>0
function bocadillo(x,y,t,s=1,pasado=1){ g.save();g.translate(x,y);g.scale(s,s);el(0,2,128,14,'rgba(0,0,0,.35)');rr(-120,-46,240,46,[12,12,24,24],'#bf8646');for(let i=0;i<8;i++)el(-105+i*30,-52,22,13,i%2?'#7fc06a':'#6bb05a');rr(-116,-70,232,14,6,'#d9594c');rr(-122,-118,244,54,[34,34,12,12],'#d89b56');[-70,-20,34,82].forEach(q=>{g.save();g.translate(q,-94);g.rotate(.6);rr(-18,-4,36,8,4,'#a86a32');g.restore()});
  if(pasado>0){g.globalAlpha=pasado;el(8,-108,20,9,'#7fb36a');el(62,-96,24,11,'#7fb36a');g.strokeStyle='#86a76c';g.lineWidth=7;g.lineCap='round';for(let k=0;k<3;k++){g.beginPath();for(let j=0;j<=10;j++){const yy=-140-j*7,xx=-58+k*62+Math.sin(j*.8+t*4+k)*9;j?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.stroke()}
    for(let k=0;k<3;k++){const a=t*3+k*2.1,mx=Math.cos(a)*110,my=-190+Math.sin(a*1.7)*40;el(mx-7,my-6,8,5,'#dfe6ee',.5);el(mx+7,my-6,8,5,'#dfe6ee',-.5);el(mx,my,7,6,'#5a5564')}g.globalAlpha=1}g.restore(); }
// CALENDARIO de pared: dia opcional
function calendario(x,y,mes,dia,s=1,rot=0){ g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);const h=dia?270:150;rr(-120,0,240,h,20,CREAM);rr(-120,0,240,dia?72:56,[20,20,0,0],'#c9373b');if(dia){T(mes,0,48,30,'#fff');T(String(dia),0,204,118,INK)}else T(mes,0,116,38,INK);g.restore(); }
function sopa(x,y,t){ el(x,y+10,150,36,'rgba(40,12,8,.35)');el(x,y,148,38,CREAM);el(x,y-3,116,25,'#df7d3c');g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=8;g.lineCap='round';for(let k=0;k<3;k++){g.beginPath();for(let j=0;j<=12;j++){const yy=y-30-j*9,xx=x-40+k*40+Math.sin(j*.6+t*3+k)*10;j?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.stroke()} }
function taza(x,y){ g.strokeStyle=CREAM;g.lineWidth=10;g.beginPath();g.arc(x-32,y,17,0,TAU);g.stroke();rr(x-28,y-34,58,68,[8,8,16,16],CREAM);el(x+1,y-30,22,6,'#6b3f2a'); }

// REFORMA POR DENTRO (baño/cocina a medias): pared enlucida, azulejos a medio poner, hueco de ventana, escalera, cubo y bombilla de obra.
// n = azulejos puestos (0..48). El suelo empieza en y=1440.
function reforma(t,n=34){ g.fillStyle=lin(0,0,0,1440,'#f1e6d2','#e3d3b6');g.fillRect(-200,-200,1480,1640);
  g.fillStyle='rgba(120,90,60,.06)';for(let i=0;i<30;i++)el(rnd(i)*1080,rnd(i+30)*1400,40+rnd(i+5)*90,20+rnd(i+9)*40,'rgba(150,120,80,.07)');
  rr(90,470,330,400,10,'#cdbb9c'); g.fillStyle=lin(0,480,0,860,'#79c3d8','#cdeef0');g.fillRect(110,490,290,360); nube(250,640,.45,.8);
  for(let i=0;i<n;i++){const c=i%6,r=Math.floor(i/6),x=520+c*88,y=1340-r*88; rr(x,y-80,84,84,6,(c+r)%2?'#dfeff4':'#cfe5ee'); rr(x+8,y-74,30,8,4,'rgba(255,255,255,.6)');}
  g.strokeStyle='rgba(120,100,80,.25)';g.lineWidth=3;g.setLineDash([16,12]);g.strokeRect(520,1340-8*88-80+88,6*88,8*88);g.setLineDash([]);
  g.strokeStyle='#4a3f38';g.lineWidth=3;g.beginPath();g.moveTo(760,0);g.lineTo(760,250);g.stroke(); el(760,270,24,30,'#fff6c8'); glow(760,270,260,'#ffe9a8',.55+.05*Math.sin(t*8));
  g.fillStyle='#9aa1a8';g.fillRect(-200,1440,1480,700); g.strokeStyle='rgba(0,0,0,.08)';g.lineWidth=3;for(let x=-200;x<1300;x+=150){g.beginPath();g.moveTo(x,1440);g.lineTo(x-80,1920);g.stroke()}
  g.fillStyle='rgba(0,0,0,.12)';g.fillRect(-200,1440,1480,12);
  g.strokeStyle='#c2a46b';g.lineWidth=18;g.lineCap='round';g.beginPath();g.moveTo(880,720);g.lineTo(820,1470);g.moveTo(1010,720);g.lineTo(1060,1470);g.stroke();
  g.lineWidth=12;for(let k=0;k<7;k++){const q=k/6.5,y=lerp(800,1400,q);g.beginPath();g.moveTo(lerp(874,826,q),y);g.lineTo(lerp(1014,1056,q),y);g.stroke()}
  el(690,1488,92,18,'rgba(0,0,0,.2)'); rr(610,1360,160,130,[10,10,22,22],'#e8e8ea'); rr(604,1352,172,22,10,'#cfd0d6'); rr(640,1300,12,70,4,'#5c5f66'); rr(600,1290,90,30,12,'#f0c674'); }
