// EJEMPLO mínimo (6 s, sin sonido): copia este archivo para empezar un capítulo nuevo.
window.DUR=6;
window.draw=t=>{ g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  exterior(t,'tarde','asfalto');
  const ab=eio(seg(t,1.6,2.2));                                  // puertas de la furgoneta
  furgoneta(680,1440,{abierta:ab,carga:()=>bocadillo(0,-160,t,1.05)});
  const e=t<1.8?EXPR.contento:EXPR.susto;                         // cambia de cara al abrir
  toni(t,{x:250,y:960,...(t<1.8?POSE.dePie:POSE.dePieSusto),...e,pajarita:false,look:[.8,0]});
  title(t,.1,1.6,[['Toni abre la furgoneta.',INK]],290,76);
  bubble(t,3,5.8,120,300,700,'Tu gestoría',['¿Eso es de octubre?'],[620,60,520]);
};
