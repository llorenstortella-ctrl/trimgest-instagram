// CAPÍTULO: «Toni le enseña TrimGest a Paco» (30 s). Formato charla entre dos: uno se queja, el otro le enseña el móvil,
// reacciones con emojis y rótulos numerados. Pantallas del móvil = capturas REALES de la app (copia local con datos de ejemplo),
// cargadas desde capitulos/charla_pantallas/ (render.py las deja en window.PANT).
// Tiempos (a juego con charla_audio.py):
//  0.0-3.2 gancho: plano general en el bar, Paco con el montón de facturas  ·  3.2-6.4 Toni (primer plano): «¿Todavía con papeles?»
//  6.4-14.6 el móvil a pantalla completa: 1 subir, 2 datos, 3 enlace (Paco asoma y reacciona)  ·  14.6-17.6 Paco: «¡HOSTIA!»
// 17.6-20.6 Toni con gafas: «Le paso el enlace y listo»  ·  20.6-24.0 plano general: «¿Y cuánto cuesta?» «Hay plan gratis»
// 24.0-26.2 Paco coge el móvil  ·  26.2-30.0 cierre con logo
window.DUR=30;
const CUTS=[3.2,6.4,14.6,17.6,20.6,24.0,26.2];
const AZUL='#2f6fb0', AZUL2='#255a92', PIEL='#e2a77f', PIEL2='#c98b65';
const EMO='"Noto Color Emoji"';

function cam(cx,cy,z,rot=0){ g.translate(540,960);g.rotate(rot);g.scale(z,z);g.translate(-cx,-cy); }
function TX(s,x,y,sz,f,al='center',w=800){ g.font=`${w} ${sz}px Poppins, ${EMO}`;g.textAlign=al;g.textBaseline='alphabetic';g.fillStyle=f;g.fillText(s,x,y); }
function emo(t,a,b,ch,x,y,sz=120){ if(t<a||t>b)return; const s=back(seg(t,a,a+.35))*(1-seg(t,b-.15,b)); if(s<=0)return;
  g.save();g.translate(x,y+Math.sin((t-a)*5)*8);g.rotate(Math.sin((t-a)*3)*.12);g.scale(s,s);g.globalAlpha=1;g.fillStyle='#000';g.font=`${sz}px ${EMO}`;g.textAlign='center';g.textBaseline='middle';g.fillText(ch,0,0);g.restore(); }
// palabra grande en caja blanca ladeada (rótulo de golpe)
function golpe(t,a,b,txt,y,sz=120,rot=-.04){ if(t<a||t>b)return; const p=seg(t,a,a+.22), s=t<a?0:(1.5-.5*back(p)), out=1-seg(t,b-.15,b);
  g.save();g.globalAlpha=cl(p*4)*out;g.translate(540,y);g.rotate(rot);g.scale(s,s);g.font=`900 ${sz}px Poppins, ${EMO}`;const w=g.measureText(txt).width;
  rr(-w/2-40,-sz*.95,w+80,sz*1.3,10,'rgba(0,0,0,.25)');rr(-w/2-46,-sz*1.02,w+80,sz*1.3,10,'#fffdf6');TX(txt,-6,sz*.06,sz,INK,'center',900);g.restore(); }
// rótulo numerado (como una etiqueta: número en caja oscura + texto)
function paso(t,a,b,n,txt,y=250){ if(t<a||t>b)return; const p=eo(seg(t,a,a+.3)), out=1-seg(t,b-.15,b); g.save();g.globalAlpha=p*out;
  g.font='800 54px Poppins';const w=g.measureText(txt).width, x0=540-(w+150)/2+(1-p)*-80;
  rr(x0+6,y+8,w+150,104,14,'rgba(0,0,0,.25)');rr(x0,y,w+150,104,14,'#fffdf6');rr(x0,y,104,104,[14,0,0,14],INK);
  TX(String(n),x0+52,y+76,64,GOLD,'center',900);TX(txt,x0+132,y+71,54,INK,'left',800);g.restore(); }

// ---------- Paco: fontanero, gorra y mono azul, bigote ----------
function brazo(x0,y0,x1,y1,bend,s,col){ const q=s/1.25;g.strokeStyle=col;g.lineWidth=66*q;g.lineCap='round';g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo((x0+x1)/2+bend*q,(y0+y1)/2+34*q,x1,y1);g.stroke();
  el(x1,y1,36*q,36*q,PIEL);el(x1+(bend>0?-20:20)*q,y1-18*q,13*q,17*q,PIEL); }
function paco(t,o){ const {x,y,s=1}=o, br=Math.sin(t*2.4+1)*2.5;
  g.save();g.translate(x,y);g.scale(s,s);
  g.save();g.translate(0,br); rr(-116,140,232,230,40,'#f3efe6'); rr(-96,190,192,190,24,AZUL); g.fillStyle=AZUL;g.fillRect(-92,140,30,60);g.fillRect(62,140,30,60);
  el(-77,196,11,11,'#d9b765');el(77,196,11,11,'#d9b765'); rr(-40,226,80,56,10,AZUL2); g.restore();
  g.save();g.translate(0,br*1.6+(o.hop||0));g.rotate(o.tilt||0);
  el(-118,18,24,28,PIEL2);el(118,18,24,28,PIEL2);
  g.fillStyle=PIEL;g.beginPath();g.moveTo(-112,-50);g.lineTo(112,-50);g.lineTo(112,30);g.bezierCurveTo(110,120,62,150,0,150);g.bezierCurveTo(-62,150,-110,120,-112,30);g.fill();
  if(o.rubor)[-1,1].forEach(d=>el(d*70,72,26,16,'rgba(226,96,80,.35)'));
  const P=PARTES; P.ojos(t,o); el(0,38,22,17,PIEL2);
  P.boca(t,Object.assign({},o,{}));  // boca en my=96
  g.fillStyle='#6b4a35';g.beginPath();g.moveTo(-62,72);g.quadraticCurveTo(-30,52,0,64);g.quadraticCurveTo(30,52,62,72);g.quadraticCurveTo(40,84,0,74);g.quadraticCurveTo(-40,84,-62,72);g.fill();
  // gorra
  g.fillStyle=AZUL;g.beginPath();g.moveTo(-118,-50);g.bezierCurveTo(-116,-196,116,-196,118,-50);g.fill(); rr(-124,-62,248,24,12,AZUL2);
  g.save();g.translate(0,-50);g.fillStyle=AZUL2;g.beginPath();g.ellipse(o.visera||40,4,120,26,0,Math.PI,TAU);g.fill();g.restore();
  el(0,-150,14,10,AZUL2); rr(-38,-128,76,40,10,'#fffdf6'); g.fillStyle=AZUL;g.font='900 26px Poppins';g.textAlign='center';g.fillText('H₂O',0,-99);
  g.restore(); g.restore();
  const L=o.L||[-150,1330],R=o.R||[150,1330],b=o.bend||60;
  brazo(x-118*s,y+205*s,x+L[0],L[1],-b,s,'#f3efe6'); if(o.item)o.item(x+R[0],R[1]); brazo(x+118*s,y+205*s,x+R[0],R[1],b,s,'#f3efe6'); }

// ---------- escenario: el bar del almuerzo ----------
function bar(t){ g.fillStyle=lin(0,0,0,1400,'#efdcbc','#ddc298');g.fillRect(-300,-300,1680,1700);
  g.fillStyle='#c9a678';g.fillRect(-300,900,1680,500); for(let x=-300;x<1400;x+=70){rr(x+3,904,64,64,6,'#d6b78b');rr(x+3,972,64,64,6,'#cfae80')}
  g.fillStyle='#b89064';g.fillRect(-300,1040,1680,14);
  rr(120,330,300,360,14,'#fff6e2'); g.fillStyle=lin(0,345,0,675,'#8fd1e0','#d8f1ef');g.fillRect(135,345,270,330); nube(260,470,.4,.9); g.fillStyle='#fff6e2';g.fillRect(266,345,8,330);g.fillRect(135,505,270,8);
  clock(800,380,78,(t*.05)%1,0);
  rr(590,610,420,16,6,'#8a5a3a'); [640,720,800,880,960].forEach((xx,i)=>{rr(xx-24,560,48,50,[6,6,14,14],['#fffdf6','#e9f1fb','#fbf3d6'][i%3]);});
  glow(540,600,700,'#ffe2a8',.25); }
function mesa(t,conMonton){ table(t,{limpia:true}); taza(250,1450); taza(860,1460);
  if(conMonton) montonFacturas(720,1520,330,200,40); }

function escenaGeneral(t,o){ bar(t);
  toni(t,Object.assign({x:300,y:1000,s:1,L:[-150,1330],R:[150,1330],pajarita:false,look:[.7,0]},o.toni||{}));
  paco(t,Object.assign({x:780,y:1000,s:1,look:[-.7,0]},o.paco||{}));
  mesa(t,o.monton); }

function movilMano(x,y,lit=1){ phone(x,y-60,-.12,lit,1.1); }

// ---------- el móvil grande con pantallas reales ----------
function movilGrande(t,a){ const p=back(seg(t,a,a+.45)); if(p<=0)return; const X=540,Y=1030,Wp=560,Hp=1090;
  g.save();g.translate(X,Y+(1-p)*900);g.rotate((1-p)*.2);
  rr(-Wp/2+14,-Hp/2+24,Wp,Hp,70,'rgba(0,0,0,.3)'); rr(-Wp/2-16,-Hp/2-16,Wp+32,Hp+32,78,'#15151c');
  g.save();g.beginPath();g.roundRect(-Wp/2,-Hp/2,Wp,Hp,60);g.clip();
  const pant=[['1_subir.jpg',a],['2_datos.jpg',a+2.75],['3_enlace.jpg',a+5.5]];
  pant.forEach(([f,t0],i)=>{ const im=window.PANT&&window.PANT[f]; if(!im)return; const q=eio(seg(t,t0,t0+.35)); if(t<t0&&i>0)return;
    const nx=i<2?eio(seg(t,pant[i+1][1],pant[i+1][1]+.35)):0, dx=(i?(1-q)*Wp:0)-nx*Wp*.3;
    const h=Wp*im.height/im.width; g.drawImage(im,-Wp/2+dx,-Hp/2,Wp,h); });
  g.restore(); rr(-70,-Hp/2+18,140,30,15,'#15151c'); g.restore(); }
function dedo(t,a,x,y){ const q=seg(t,a,a+.5); if(q<=0||q>=1)return; const s=Math.sin(q*Math.PI); g.save();g.globalAlpha=s;el(x,y,46,46,'rgba(255,255,255,.45)');g.strokeStyle=GOLD;g.lineWidth=7;g.beginPath();g.arc(x,y,46,0,TAU);g.stroke();g.restore(); }

// fondo desenfocado barato: la escena a 1/8 de tamaño y ampliada (el filtro blur del canvas es lentísimo)
const _bc=document.createElement('canvas'); _bc.width=135; _bc.height=240;
function fondoBorroso(t){ g.save();cam(540,1060,1.1);escenaGeneral(t,{monton:true,toni:{...EXPR.contento},paco:{...EXPR.susto}});g.restore();
  const b=_bc.getContext('2d'); b.imageSmoothingQuality='high'; b.drawImage(c,0,0,135,240);
  g.imageSmoothingEnabled=true; g.imageSmoothingQuality='high'; g.drawImage(_bc,0,0,1080,1920); }
window.draw=t=>{ g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';
  if(t<3.2){ // gancho
    g.save();cam(540,1120,lerp(1.22,1.32,eio(seg(t,0,3.2))));
    escenaGeneral(t,{monton:true,toni:{...EXPR.contento,look:[.8,.2]},paco:{mouth:'flat',squint:.5,brow:.9,browR:-.3,look:[0,.7],L:[-60,1180],R:[60,1180],bend:160,tilt:Math.sin(t*2)*.04}});
    g.restore();
    golpe(t,.05,3.2,'Paco y el trimestre',300,96);
    emo(t,.45,1.3,'😩',850,470,150);
    bubble(t,1.3,3.15,370,360,640,'Paco',['Tengo tickets hasta','en la guantera…'],[440,70,380],AZUL);
  } else if(t<6.4){ // Toni primer plano
    g.save();cam(360,1000,lerp(1.5,1.6,seg(t,3.2,6.4)));
    const ens=t>4.7;
    escenaGeneral(t,{monton:true,toni:{...(ens?EXPR.picaro:EXPR.hablando),look:[.6,0],R:ens?[205,1170]:[150,1330],item:ens?(x,y)=>movilMano(x,y,1):null},paco:{mouth:'flat',look:[-.7,0]}});
    g.restore();
    bubble(t,3.35,4.8,80,330,700,'Toni',['¿Todavía con papeles? 😏'],[200,70,140],GREEN);
    bubble(t,4.85,6.35,80,330,560,'Toni',['Mira esto 👇'],[200,70,140],GREEN);
  } else if(t<14.6){ // móvil a pantalla completa
    fondoBorroso(t);
    g.fillStyle='rgba(20,14,10,.35)';g.fillRect(0,0,1080,1920);
    movilGrande(t,6.4);
    dedo(t,7.6,540,1220); dedo(t,12.9,540,1000);
    paso(t,6.6,9.15,1,'Subes el PDF o lo reenvías',190);
    paso(t,9.15,11.9,2,'La IA saca los datos',190);
    paso(t,11.9,14.6,3,'Enlace para tu gestoría',190);
    // Paco asoma por la esquina y reacciona
    const asoma=eo(seg(t,7.0,7.5))*(1-seg(t,14.3,14.6));
    g.save();g.beginPath();g.rect(0,0,1080,1600);g.clip();
    paco(t,{x:200,y:1640-asoma*230,s:.62,...(t<11?EXPR.susto:{mouth:'o',wide:1,brow:1.2}),look:[.8,-.4],L:[-150,2400],R:[150,2400]});g.restore();
    emo(t,7.7,9.0,'👀',140,1200,95); emo(t,10.0,11.8,'😮',140,1200,95); emo(t,12.6,14.5,'🤯',140,1200,95);
  } else if(t<17.6){ // HOSTIA
    const sh=t<15.2?Math.sin(t*90)*.012*(1-seg(t,14.7,15.2)):0;
    g.save();cam(760,1010,1.65,sh);
    escenaGeneral(t,{monton:true,toni:{...EXPR.contento},paco:{mouth:'open',wide:1,brow:1.2,look:[-.4,-.2],L:[-330,1000],R:[330,1000],bend:220}});
    g.restore();
    golpe(t,14.65,17.6,'¡HOSTIA!',330,150);
    emo(t,14.8,17.6,'🤯',860,620,140); emo(t,15.0,17.6,'😱',200,700,110);
    bubble(t,15.6,17.55,180,1330,720,'Paco',['¿Y tu gestoría lo ve todo?'],[300,30,260],AZUL);
  } else if(t<20.6){ // Toni con gafas
    const gl=eo(seg(t,17.8,18.3));
    g.save();cam(330,1000,1.6);
    escenaGeneral(t,{monton:true,toni:{mouth:'smirk',glasses:gl,brillo:seg(t,18.3,18.6),look:[.4,0]},paco:{...EXPR.susto}});
    g.restore();
    bubble(t,18.4,20.55,80,330,760,'Toni',['Le paso el enlace','y listo 😎'],[200,70,140],GREEN);
  } else if(t<24.0){ // ¿cuánto cuesta?
    g.save();cam(540,1120,1.28);
    escenaGeneral(t,{monton:true,toni:{...(t>22.2?EXPR.hablando:EXPR.contento),glasses:1},paco:{...(t<22.2?EXPR.hablando:{mouth:'smile',wide:.6,brow:1}),look:[-.7,0]}});
    g.restore();
    bubble(t,20.75,22.3,330,330,640,'Paco',['¿Y cuánto me cuesta?'],[420,80,360],AZUL);
    bubble(t,22.35,23.95,60,330,600,'Toni',['Hay plan gratis 👌'],[200,80,140],GREEN);
  } else if(t<26.2){ // Paco coge el móvil
    const k=eo(seg(t,24.1,24.6));
    g.save();cam(540,1120,lerp(1.28,1.36,seg(t,24,26.2)));
    escenaGeneral(t,{monton:false,toni:{...EXPR.contento,glasses:1},paco:{mouth:'smile',squint:.5,brow:.6,rubor:1,hop:-Math.abs(Math.sin(t*9))*12,R:[lerp(150,70,k),lerp(1330,1250,k)],item:(x,y)=>movilMano(x,y,1)}});
    g.restore();
    bubble(t,24.2,26.15,330,330,640,'Paco',['¡Pásamelo ya! 🙏'],[420,80,360],AZUL);
    emo(t,24.5,26.2,'🙌',230,470,110); emo(t,24.8,26.2,'🎉',1010,620,100);
  } else { // cierre
    g.fillStyle=lin(0,0,0,1920,'#f4efe4','#ecdfc6');g.fillRect(0,0,1080,1920);
    const p=seg(t,26.3,26.9);
    g.save();g.translate(540,760);g.scale(5,5);g.fillStyle='#15151c';g.beginPath();g.roundRect(-20,-20,40,40,9);g.fill();g.restore(); logo(540,760,5,p);
    title(t,26.6,30,[['trimgest.es',INK]],1000,104);
    TX('Gratis y sin tarjeta',540,1110,48,'#2f8a4a','center',700);
    golpe(t,27.3,30,'Envíaselo a tu Paco 👇',1330,70,.02);
  }
  // transición rápida en cada corte
  CUTS.forEach(c=>{ const q=1-Math.abs(t-c)/.12; if(q>0){g.fillStyle=`rgba(255,253,246,${q*.85})`;g.fillRect(0,0,1080,1920);} });
};
