// CAPÍTULO: «Toni y las uvas» (48 s). Tiempos de cada escena:
//  0.0-4.6 Toni preparado, le cae el gorro   ·  4.6-10.5 come en los cuartos, «Uy»   ·  10.9-26.4 doce campanadas (una cada 1.3 s)
// 26.4-29.6 ¡Feliz 2027!  ·  29.6-33.6 mensaje de la gestoría, silencio, gafas  ·  33.6-37.5 pantalla de TrimGest
// 37.5-42.0 «¿quién eres?»  ·  42.0-48.0 cierre con logo
window.DUR=48;
const BELL0=10.9,BD=1.3,MID=26.4,CUA=[4.9,5.55,6.2,6.85];
const FUEGOS=[...Array(26)].map((_,i)=>MID+.15+i*.62);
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
  room(t,{hit,reloj:seg(t,0,BELL0),fiesta:t>=MID,fuegos:(t>MID&&!(t>29.6&&t<33))?FUEGOS:null});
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
  o.brillo=seg(t,33.05,33.5); toni(t,o); table(t);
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
const ROWS=[['Yesos y Morteros Sol','242,00 €'],['Ferretería La Tuerca','86,40 €'],['Gasoil furgoneta','74,10 €'],['Alquiler andamio','363,00 €'],['Maderas del Norte','158,75 €']];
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
window.draw=t=>{ g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  if(t<33.6||(t>=37.5&&t<42))salon(t); else if(t<37.5)app(t); else outro(t);
  const cuts=[33.6,37.5,42]; for(const k of cuts){ if(t>=k-.22&&t<k)iris(1-eio((t-k+.22)/.22)); if(t>=k&&t<k+.25)iris(eio((t-k)/.25)); }
};
