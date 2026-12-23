// TONI. Necesita motor.js. Mismo personaje de «Toni y las facturas»: casco blanco con franja verde, barba castaña,
// lápiz en la oreja derecha, chaleco naranja reflectante. Coordenadas locales: (0,0) = entre los ojos; la cabeza mide ~270 de ancho.
//
// USO:  toni(t, {x, y, s, ...pose, ...expresión})
//   x, y      posición de los ojos en el lienzo.  s = escala (1.25 sentado a la mesa, 1 de pie)
//   L, R      manos: [dx respecto a x, y ABSOLUTA en el lienzo].  bend = cuánto se abren los codos (60 normal, 250 brazos en alto)
//   dePie     true = con cinturón, piernas y botas (los pies quedan en y + 518*s)
//   mouth     smile | smirk | o | open | chew | flat        look = [-1..1, -1..1] hacia dónde mira
//   wide      0..1 ojos de susto    squint 0..1 ojos entornados    brow 0..1.2 cejas arriba    browR giro de cejas
//   cheeks    0..1 mofletes hinchados      tilt giro de cabeza (rad)   squash aplastar   hop desplazamiento vertical
//   hat       0..1 gorrito de fiesta (cae sobre el casco)   hatW vaivén   helmet sube el casco   pencil mueve el lápiz
//   glasses   0..1 gafas de sol (caen de arriba)   brillo 0..1 destello   blow 0..1 matasuegras   pajarita false para quitarla
//   item / itemF(x,y)   dibuja algo en la mano derecha, por detrás / por delante de ella.  itemL(x,y) en la izquierda
function arm(x0,y0,x1,y1,bend,s=1.25){ const q=s/1.25; g.strokeStyle=SLATE;g.lineWidth=66*q;g.lineCap='round';g.lineJoin='round';const mx=(x0+x1)/2+bend*q,my=(y0+y1)/2+34*q;g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(mx,my,x1,y1);g.stroke(); el(x1,y1,36*q,36*q,SKIN);el(x1+(bend>0?-20:20)*q,y1-18*q,13*q,17*q,SKIN); }
const PARTES={
  cuerpo(o){ rr(-116,140,232,230,40,'#f37021'); g.fillStyle='#fdf0a0';g.fillRect(-76,140,26,230);g.fillRect(50,140,26,230);g.fillRect(-116,252,232,30); g.fillStyle=SLATE;g.fillRect(-25,140,50,230); },
  piernas(){ [-1,1].forEach(d=>{rr(d*46-34,330,68,160,8,'#876948');rr(d*46-(d>0?36:48),474,84,40,[18,18,12,12],'#57342a')}); rr(-108,316,216,30,6,'#4a3226');rr(-18,313,36,36,7,'#d9b765'); },
  orejas(){ el(-120,12,25,28,SKIN2);el(120,12,25,28,SKIN2); },
  lapiz(o){ g.fillStyle='#f5c542';g.save();g.translate(112,-14);g.rotate(-.26+(o.pencil||0));g.fillRect(0,-7,60,14);g.fillStyle='#e6b98d';g.beginPath();g.moveTo(60,-7);g.lineTo(82,0);g.lineTo(60,7);g.fill();el(80,0,4,3,INK);g.restore(); },
  barba(k){ g.fillStyle=BEARD;g.beginPath();g.moveTo(-117,-30);g.lineTo(117,-30);g.lineTo(117+k*14,70);g.bezierCurveTo(115+k*26,150,70,184,0,184);g.bezierCurveTo(-70,184,-115-k*26,150,-117-k*14,70);g.fill(); },
  cara(){ g.fillStyle=SKIN;g.beginPath();g.moveTo(-108,-52);g.lineTo(108,-52);g.lineTo(108,6);g.bezierCurveTo(106,54,62,62,0,62);g.bezierCurveTo(-62,62,-106,54,-108,6);g.fill(); },
  mofletes(t,k){ if(k>0.02){ const w=k>.3?Math.sin(t*17)*2.5*k:0; [-1,1].forEach(d=>{const cx=d*(66+44*k),cy=78+w*d,r=22+56*k; el(cx,cy+3,r+3,r*.93+3,SKIN2);el(cx,cy,r,r*.93,SKIN);el(cx+d*r*.2,cy+r*.12,r*.46,r*.34,'rgba(226,96,80,.42)');el(cx-r*.3,cy-r*.42,r*.2,r*.13,'rgba(255,255,255,.35)')}); } },
  ojos(t,o){ const bl=(o.wide||o.glasses>0)?0:(((t+.4)%3.1)<.13?1:0), R=27+(o.wide||0)*9, lk=o.look||[0,0];
  [-40,40].forEach((e,i)=>{ el(e,0,R,R*(bl?.08:(1-(o.squint||0)*.75)),'#fff'); if(!bl)el(e+lk[0]*11,lk[1]*11,13-(o.wide||0)*4,(13-(o.wide||0)*4)*(1-(o.squint||0)*.6),INK); g.save();g.translate(e,-38-(o.brow||0)*14);g.rotate((i?1:-1)*(o.browR||0));rr(-24,-6,48,12,6,'#5f2f1b');g.restore(); }); },
  nariz(){ el(0,36,20,16,SKIN2); },
  boca(t,o){ const m=o.mouth||'smile', my=96; if(m==='smile'){g.fillStyle='#fff';g.beginPath();g.moveTo(-38,my-14);g.lineTo(38,my-14);g.quadraticCurveTo(34,my+26,0,my+26);g.quadraticCurveTo(-34,my+26,-38,my-14);g.fill()}
  else if(m==='o'){el(0,my+8,25,32,'#4a0f1a');el(0,my+26,15,10,'#c9525a')} else if(m==='open'){el(0,my+6,38,30,'#4a0f1a');el(0,my+22,24,12,'#c9525a')}
  else if(m==='chew'){const a=Math.sin(t*17);g.strokeStyle='#4a1a10';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(-19+a*4,my+4);g.quadraticCurveTo(a*6,my+4+a*9,19+a*4,my+4);g.stroke()}
  else if(m==='flat'){rr(-22,my,44,9,5,'#4a1a10')} else if(m==='smirk'){g.strokeStyle='#fff';g.lineWidth=13;g.lineCap='round';g.beginPath();g.moveTo(-26,my+4);g.quadraticCurveTo(8,my+22,36,my-8);g.stroke()} },
  casco(){ g.fillStyle='#f4f2ea';g.beginPath();g.moveTo(-114,-56);g.bezierCurveTo(-112,-210,112,-210,114,-56);g.fill(); g.save();g.clip();g.fillStyle=GREEN;g.fillRect(-130,-108,260,27);g.fillStyle='rgba(0,0,0,.06)';g.fillRect(50,-220,90,180);g.restore(); rr(-14,-176,28,66,12,'rgba(0,0,0,.05)'); rr(-136,-66,272,27,13,'#d9d7cc'); },
  gorro(o){ if(o.hat!==undefined&&o.hat>0){ const q=o.hat; g.save();g.translate(30,-164-(1-q)*620);g.rotate(.16+(1-cl(q))*2+(o.hatW||0)); g.fillStyle=lin(-50,0,50,0,'#d93d55','#f0637a');g.beginPath();g.moveTo(-52,12);g.lineTo(0,-124);g.lineTo(52,12);g.quadraticCurveTo(0,28,-52,12);g.fill();g.save();g.clip();g.strokeStyle='#ffd166';g.lineWidth=13;for(let i=0;i<4;i++){g.beginPath();g.moveTo(-70,-6-i*38);g.lineTo(70,-36-i*38);g.stroke()}g.restore();for(let i=0;i<7;i++){const a=i/7*TAU;el(Math.cos(a)*13,-128+Math.sin(a)*13,11,11,'#fff3c4')}g.restore(); } },
  gafas(o){ if(o.glasses>0){ g.save();g.translate(0,-(1-o.glasses)*520); rr(-82,-24,74,50,[8,8,24,24],'#101018');rr(8,-24,74,50,[8,8,24,24],'#101018');rr(-104,-24,208,13,6,'#101018');g.fillStyle='rgba(255,255,255,.5)';[-66,24].forEach(q=>{g.beginPath();g.moveTo(q,-12);g.lineTo(q+16,-12);g.lineTo(q+4,16);g.lineTo(q-8,16);g.fill()});
    const gl=o.brillo||0;if(gl>0&&gl<1){g.save();g.translate(68,-20);g.rotate(gl*2);g.globalAlpha=Math.sin(gl*Math.PI);g.fillStyle='#fff';for(let i=0;i<4;i++){g.rotate(Math.PI/2);g.beginPath();g.moveTo(-6,0);g.lineTo(0,-52);g.lineTo(6,0);g.fill()}g.restore()}g.restore(); } },
  matasuegras(o){ const my=96; if(o.blow>0){ const L=300*o.blow; rr(12,my-4,40,18,6,'#ffd166'); g.save();g.translate(50,my+5);g.rotate(-.12);for(let i=0;i<L;i+=22)g.fillStyle=(i/22)%2?'#7ee0c3':'#d93d55',g.fillRect(i,-13,Math.min(22,L-i),26);el(L,0,22-14*o.blow,22-14*o.blow,'#d93d55');g.restore(); } },
  pajarita(){ g.fillStyle=GOLD;[-1,1].forEach(d=>{g.beginPath();g.moveTo(0,0);g.lineTo(d*50,-27);g.quadraticCurveTo(d*60,0,d*50,27);g.fill()});el(0,0,14,15,'#c9a24e'); },
};
function toni(t,o){ const {x,y,s=1.25}=o, k=o.cheeks||0, P=PARTES, br=Math.sin(t*2.6)*2.5; if(o.dePie)el(x,y+514*s,165*s,20*s,'rgba(50,30,40,.28)');
  g.save();g.translate(x,y);g.scale(s,s);
  if(o.dePie)P.piernas();
  g.save();g.translate(0,br); if(o.dePie){g.beginPath();g.rect(-140,120,280,206);g.clip()} P.cuerpo(o); g.restore();
  g.save();g.translate(0,br*1.6+(o.hop||0));g.rotate(o.tilt||0); const sq=o.squash||0;g.scale(1+sq,1-sq);
  P.orejas(); P.lapiz(o); P.barba(k); P.cara(); P.mofletes(t,k); P.ojos(t,o); P.nariz(); P.boca(t,o);
  g.save();g.translate(0,o.helmet||0); P.casco(); P.gorro(o); g.restore();
  P.gafas(o); P.matasuegras(o); g.restore();
  if(o.pajarita!==false){g.save();g.translate(0,br+192);P.pajarita();g.restore()}
  g.restore();
  const L=o.L||[-190,1310],Rr=o.R||[190,1310],b=o.bend||60;
  arm(x-118*s,y+205*s,x+L[0],L[1],-b,s); if(o.itemL)o.itemL(x+L[0],L[1]); if(o.item)o.item(x+Rr[0],Rr[1]); arm(x+118*s,y+205*s,x+Rr[0],Rr[1],b,s); if(o.itemF)o.itemF(x+Rr[0],Rr[1]); }

// EXPRESIONES listas para usar:  toni(t, {x,y, ...EXPR.susto})
const EXPR={
  contento:{mouth:'smile'}, picaro:{mouth:'smirk',brow:.2}, susto:{mouth:'o',wide:1,brow:1.2}, congelado:{mouth:'flat',wide:1,brow:1.2},
  hablando:{mouth:'open',brow:.4}, masticando:{mouth:'chew',cheeks:.35}, atiborrado:{mouth:'chew',cheeks:1.05,wide:1,brow:.9},
  fiesta:{mouth:'chew',cheeks:1.05,squint:.6,brow:.6}, chulo:{mouth:'smirk',glasses:1}, cansado:{mouth:'flat',squint:.75,look:[0,.6]},
};
// POSES sentado a la mesa (s=1.25, y=965). De pie usa dePie:true, s:1, y:980 y manos hacia y≈1290
const POSE={
  mesa:{L:[-190,1315],R:[195,1315]}, brazosArriba:{L:[-385,800],R:[385,800],bend:250}, senalaCasco:{L:[-205,860],R:[195,1315]},
  saluda:{L:[-190,1315],R:[300,1000]}, brinda:{L:[-190,1315],R:[265,1120]}, ensenaMovil:{L:[-190,1315],R:[245,1180]},
  dePie:{dePie:true,s:1,L:[-140,1290],R:[140,1290]}, dePieSusto:{dePie:true,s:1,L:[-230,1060],R:[230,1060],bend:110}, dePiePaleta:{dePie:true,s:1,L:[-140,1290],R:[235,1055]},
};
