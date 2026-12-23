// MOTOR: lienzo 1080x1920, colores, curvas de animación, textos, bocadillos, fuegos, confeti y transiciones.
// Todo se dibuja en función de t (segundos): nada guarda estado, así que cualquier fotograma sale igual siempre.
// seg(t,a,b) = progreso 0..1 entre a y b · eo = frena al final · eio = suave · back = rebote · rnd(i) = azar fijo
const c=document.getElementById('c'),g=c.getContext('2d');
const TAU=Math.PI*2, cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,p)=>a+(b-a)*p;
const eo=x=>1-Math.pow(1-cl(x),3), eio=x=>{x=cl(x);return x*x*(3-2*x)}, back=x=>{x=cl(x);const k=1.9;return 1+(k+1)*Math.pow(x-1,3)+k*Math.pow(x-1,2)};
const seg=(t,a,b)=>cl((t-a)/(b-a)), rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const SKIN='#d0926b',SKIN2='#b9785a',BEARD='#83452a',SLATE='#4d5761',INK='#2a2030',GOLD='#e8c87a',CREAM='#fffdf6',GREEN='#349a86';
function rr(x,y,w,h,r,f){g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}}
function el(x,y,a,b,f,rot=0){g.beginPath();g.ellipse(x,y,Math.max(0,a),Math.max(0,b),rot,0,TAU);g.fillStyle=f;g.fill()}
function lin(x0,y0,x1,y1,...s){const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach((k,i)=>q.addColorStop(i/(s.length-1),k));return q}
function glow(x,y,r,col,a){const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,col);q.addColorStop(1,'rgba(0,0,0,0)');g.save();g.globalAlpha*=a;g.globalCompositeOperation='lighter';g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function T(s,x,y,sz,f,al='center',w=700,fam='Poppins'){g.font=`${w} ${sz}px ${fam}`;g.textAlign=al;g.textBaseline='alphabetic';g.fillStyle=f;g.fillText(s,x,y)}

// TITULAR: title(t, inicio, fin, [[línea,color],...], y, tamaño)  — entra palabra a palabra
// titular palabra a palabra; líneas [[texto,color]]
function title(t,a,b,lines,y=290,sz=88){ if(t<a||t>b)return; const out=1-seg(t,b-.18,b); let k=0;
  lines.forEach((L,i)=>{ g.font=`700 ${sz}px Poppins`; const ws=L[0].split(' '),sp=g.measureText(' ').width; const W=ws.map(w=>g.measureText(w).width);
    let x=540-(W.reduce((p,q)=>p+q,0)+sp*(ws.length-1))/2;
    ws.forEach((w,j)=>{ const p=seg(t,a+k*.07,a+k*.07+.28),s=back(p); k++; g.save(); g.globalAlpha=cl(p*3)*out; g.translate(x+W[j]/2,y+i*sz*1.14+(1-eo(p))*30); g.scale(.6+.4*s,.6+.4*s);
      T(w,0,5,sz,'rgba(8,8,25,.45)'); T(w,0,0,sz,L[1]||'#fff'); g.restore(); x+=W[j]+sp; }); }); }

// BOCADILLO: bubble(t, inicio, fin, x, y, ancho, cabecera, [líneas], [puntaX, puntaY hacia abajo, baseX], color)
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


// ---------- marca y transición ----------
function logo(x,y,s,p=1){ g.save();g.translate(x,y);g.scale(s,s); [[3,3,1],[18,3,0],[3,18,0],[18,18,0]].forEach((q,i)=>{const a=back(seg(p,i*.18,i*.18+.4));if(a<=0)return;g.save();g.translate(q[0]+5.5-16,q[1]+5.5-16);g.scale(a,a);g.beginPath();g.roundRect(-5.5,-5.5,11,11,2.5);if(q[2]){g.fillStyle=GOLD;g.fill()}else{g.strokeStyle=GOLD;g.lineWidth=1.5;g.stroke()}g.restore()});g.restore(); }
function dark(){ g.fillStyle='#0f0f13';g.fillRect(0,0,1080,1920);g.strokeStyle='rgba(255,255,255,.03)';g.lineWidth=1;for(let i=0;i<1920;i+=60){g.beginPath();g.moveTo(0,i);g.lineTo(1080,i);g.stroke();if(i<1080){g.beginPath();g.moveTo(i,0);g.lineTo(i,1920);g.stroke()}}glow(1000,120,760,'#e8c87a',.2); }
function check(x,y,p,r=26){const s=back(p);if(p<=0)return;g.save();g.translate(x,y);g.scale(s,s);el(0,0,r,r,'#7ec47e');g.strokeStyle='#0f0f13';g.lineWidth=r*.22;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(-r*.4,0);g.lineTo(-r*.08,r*.34);g.lineTo(r*.44,-r*.32);g.stroke();g.restore()}
function iris(p){ if(p>=1)return; const r=Math.max(0,p)*1300; g.fillStyle='#14101f';g.beginPath();g.rect(0,0,1080,1920);g.arc(540,980,r,0,TAU,true);g.fill('evenodd'); }
