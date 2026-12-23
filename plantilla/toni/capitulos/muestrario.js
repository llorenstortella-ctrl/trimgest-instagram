// MUESTRARIO: una lámina por segundo. 0 expresiones · 1 poses · 2 obra de día · 3 furgoneta llena de noche · 4 bocadillo al amanecer · 5 salón y objetos
window.DUR=6;
window.draw=t=>{ g.setTransform(1,0,0,1,0,0);g.globalAlpha=1; const n=Math.floor(t);
  if(n===0){ g.fillStyle='#3a4886';g.fillRect(0,0,1080,1920); Object.entries(EXPR).forEach(([k,e],i)=>{const x=200+(i%3)*340,y=220+Math.floor(i/3)*440; g.save();g.beginPath();g.rect(x-168,y-200,336,440);g.clip();toni(1,{x,y,s:.85,L:[-150,y+420],R:[150,y+420],...e});g.restore();T(k,x,y+275,36,GOLD)}) }
  else if(n===1){ g.fillStyle='#3a4886';g.fillRect(0,0,1080,1920); Object.entries(POSE).forEach(([k,p],i)=>{const cx=180+(i%3)*360,cy=Math.floor(i/3)*620; g.save();g.translate(cx,cy+40);g.scale(.42,.42);g.translate(-540,-460);toni(1,{x:540,y:965,...p});g.restore();T(k,cx,cy+590,34,GOLD)}) }
  else if(n===2){ exterior(t,'dia'); pared(440,1470,19); toni(1,{x:250,y:980,...POSE.dePiePaleta,pajarita:false,itemL:null,item:(x,y)=>paleta(x,y)}); calendario(900,250,'OCTUBRE',null,1,-.05) }
  else if(n===3){ exterior(t,'noche','asfalto'); furgoneta(690,1440,{noche:1,abierta:1,carga:()=>montonFacturas(0,-150,620,520,70)}); toni(1,{x:240,y:980,...POSE.dePieSusto,...EXPR.susto,pajarita:false}); montonFacturas(620,1900,1200,460,110) }
  else if(n===4){ exterior(t,'amanecer'); furgoneta(690,1440,{abierta:1,carga:()=>bocadillo(0,-160,t,1.05)}); toni(1,{x:240,y:980,dePie:true,s:1,L:[-60,1130],R:[150,1170],pajarita:false,itemL:(x,y)=>taza(x,y-20),itemF:(x,y)=>phone(x,y-20,.1,1,.8)}) }
  else { room(t,{reloj:.3}); toni(1,{x:540,y:965,...POSE.mesa}); table(t); glass(190,1430,t); plate(540,1420,()=>true,t,0); phone(895,1410,.1,1); sopa(300,1640,t); factura(720,1690,.2,1,1); calendario(540,170,'DICIEMBRE',31,.9) }
};
