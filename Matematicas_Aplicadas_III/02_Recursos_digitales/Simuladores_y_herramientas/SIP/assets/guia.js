/* Guía para quien llega por primera vez: idea, qué probar, reto, pistas y palabras. */
(()=>{const R={};window.GUIA=R;
const G=(n,idea,prueba,reto,ok,pistas)=>{R[n]={idea,prueba,reto,ok,pistas};const s=window.SIMS&&SIMS[n];if(!s||!s.quiz)return;(pistas||[]).forEach((t,i)=>{const q=s.quiz[i];if(q&&!q.hints)q.pista=t})};
window.PALABRAS=[['derivada|pendiente','Pendiente o derivada','qué tan inclinada está la curva en un punto.'],['tangente','Tangente','la recta que apenas toca la curva y sigue su misma inclinación.'],['iteraci','Iteración','cada repetición del mismo procedimiento.'],['converge','Converger','acercarse cada vez más a un valor.'],['tolerancia','Tolerancia','el error que se acepta para detenerse.'],['residuo','Residuo','lo que falta para cumplir la ecuación o ajustar el dato.'],['orden','Orden','qué tan rápido baja el error al seguir avanzando.'],['integral','Integral','el área o volumen acumulado.'],['gradiente','Gradiente','la flecha que apunta hacia donde más se sube.'],['jacobiano','Jacobiano','cuánto se agranda o encoge un pedacito al cambiar de coordenadas.'],['hessian','Hessiana','las segundas derivadas; describen cómo se curva la función.'],['determinante','Determinante','el factor por el que cambia el área.'],['valor(es)? propio|autovalor|autovector|vector(es)? propio','Valor y vector propio','una dirección que la matriz solo estira, y cuánto la estira.'],['singular','Valor singular','cuánto estira la matriz en sus direcciones principales.'],['condicion','Condicionamiento','cuánto puede amplificarse un error pequeño en los datos.'],['proyecci','Proyección','la sombra perpendicular de un punto sobre una recta o plano.'],['rango','Rango','cuántas direcciones distintas producen las columnas.'],['equilibrio','Equilibrio','un estado que, si se alcanza, ya no cambia.'],['estable','Estable','si se aparta un poco, no se aleja.'],['nulclina','Nulclina','línea donde una de las cantidades deja de cambiar.'],['bifurcaci','Bifurcación','un cambio brusco de comportamiento al mover un parámetro.'],['varianza','Varianza','qué tan dispersos están los datos.'],['error estándar','Error estándar','cuánto suele variar la estimación entre muestras.'],['curvas? de nivel|mapa de nivel','Curva de nivel','puntos que están a la misma altura.']];
G('campos_integrales','Se mide cuánto gira un flujo alrededor de un borde y cuánto sale de él.','Deja encendida una sola parte: giro, expansión o fuente.','Consigue circulación nula con expansión encendida.',p=>Math.abs(p.w)<.01&&Math.abs(p.a)>.5,['Deja solo el giro y mira si las flechas cruzan el borde o lo siguen.','Deja solo la expansión y mira hacia dónde apuntan las flechas.','Deja solo la fuente vertical y mira las tapas del cilindro.']);
G('condicionamiento','Si dos rectas son casi paralelas, un error mínimo mueve muchísimo su cruce.','Junta las rectas y luego mueve un poco el dato.','Logra que el cruce se vaya más de 10 veces lo que moviste el dato.',p=>p.e<.099&&Math.abs(p.d)>0&&1/p.e>10,['Anota $x_2$, reduce $\\varepsilon$ a la mitad y compara.']);
G('espectro_iterativo','Hay direcciones especiales que la matriz solo estira, sin girarlas.','Gira $x$ hasta que quede alineado con $Ax$.','Haz que todas las direcciones sean especiales.',p=>Math.abs(p.a-p.b)<.03,['Iguala los dos estiramientos y gira $x$ por todo el círculo.']);
G('espectro_svd','Cualquier transformación del plano es: girar, estirar y volver a girar.','Lleva la etapa de 0 a 3 y mira qué cambia en cada tramo.','Aplasta el círculo en un segmento (etapa 3).',p=>p.k>=2.99&&Math.abs(p.a*p.d-p.b*p.c)<.03,['Recorre las tres etapas y mira en cuál cambia el tamaño del círculo.']);
G('gauss_newton','Se ajusta una curva a unos datos corrigiéndola paso a paso.','Parte lejos y compara los dos métodos.',null,null,['Avanza paso a paso y mira si el costo de cada método siempre baja.','Activa la pérdida de Huber y mueve un dato muy lejos.','Recorta el intervalo observado y mira cuánto cambian las curvas.']);
G('iteraciones_espectrales','Aplicar la misma matriz una y otra vez termina señalando una dirección.','Aumenta las repeticiones $k$ y mira hacia dónde se va el vector.',null,null,['Elige «Dominante negativo» y compara los tamaños de los dos valores.','Pon el vector inicial justo sobre la otra dirección.','Elige «Par complejo» y avanza varios pasos.']);
G('ortogonalizacion','Se convierten columnas casi iguales en direcciones perpendiculares, y el redondeo estorba.','Haz las columnas casi idénticas y compara los tres métodos.','Lleva $\\varepsilon$ al límite numérico.',p=>p.e<=-12,['Mira qué gráfica empeora al bajar $\\varepsilon$ y cuál se queda abajo.','Compara la gráfica de reconstrucción con la de ortogonalidad.','Abre «Columnas de A» y junta las columnas.']);
G('pca','Se busca la línea que mejor resume una nube de puntos.','Gira la dirección y busca dónde los puntos quedan más repartidos.','Arma una nube casi en línea recta.',p=>Math.abs(p.p)>=.93,['Gira la dirección y mira dónde las distancias a la línea son más cortas.']);
G('proyeccion','La sombra de un punto sobre un plano es lo más cercano que se puede llegar.','Mueve el punto y mira su sombra.','Cambia la base del plano sin mover la sombra.',p=>Math.abs(p.s-.4)>1,['Mueve $s$ y mira si el plano o la sombra se mueven.','Empuja $b$ en la dirección perpendicular al plano.','Gira el plano sin tocar $b$ y mira la sombra.']);
G('proyecciones_ajuste','La mejor recta es la que deja los errores más pequeños en conjunto.','Activa «Mi recta» y trata de ganarle a la del computador.',null,null,['Mira hacia dónde apunta el vector de errores respecto al plano.']);
G('regularizacion','Cuando los datos amplifican el ruido, se penalizan las soluciones exageradas.','Sube $\\lambda$ y mira cómo se encoge la solución.','Con ruido fuerte, frena la solución con $\\lambda$ mayor que $0.3$.',p=>Math.abs(p.n)>.3&&p.l>.3,['Lleva $\\lambda$ de cero al máximo y sigue el punto de la solución.']);
G('subespacios','Una matriz de dos columnas llena un plano, o solo una línea si las columnas se repiten.','Acerca las columnas y fuerza la dependencia exacta.','Haz que el plano se aplaste en una línea.',p=>String(p.x)==='1');
window.PLEGADOS={campos_integrales:['R','H','s','g'],gauss_newton:['T','h','c','m'],proyeccion:['n','s','az']};
{const s=SIMS.subespacios;let seen=0;s.quiz=s.quiz.filter(q=>!/sigma|σ/.test(q.parts[0].q)||!seen++)}

const R_=String.raw,view=(n,tab)=>SIMS[n].views.find(v=>v.tab===tab)||SIMS[n].views[tab],ctl=(n,id)=>SIMS[n].controls.find(c=>c.id===id);
/* dibuja algo más sobre una vista existente */
const over=(n,tab,fn,back)=>{const v=view(n,tab),sc=v.scene;v.scene=(d,p,st)=>{const s=sc(d,p,st),dr=s.draw;s.draw=a=>{if(back)fn(a,d,p,st);dr(a);if(!back)fn(a,d,p,st)};return s}};
const nota=(n,tab,t)=>{const v=view(n,tab);v.note=(v.note?v.note+' ':'')+t};

ctl('proyecciones_ajuste','mine').value=1;ctl('gauss_newton','k').value=1;
over('regularizacion','Curva L',a=>{const x=u=>a.xr[0]+(a.xr[1]-a.xr[0])*u,y=u=>a.yr[0]+(a.yr[1]-a.yr[0])*u;a.text(R_`\lambda\text{ pequeño: arriba}`,x(.25),y(.93),'#8b9ab8','tag',0,0);a.text(R_`\lambda\text{ grande: abajo}`,x(.75),y(.08),'#8b9ab8','tag',0,0)});
nota('ortogonalizacion','Error de reconstrucción','Valores cercanos a $10^{-16}$ son cero para el computador.');
nota('iteraciones_espectrales','Discos y valores propios','Cada disco es una zona donde tiene que haber un valor propio.');

const casos=(n,l)=>l.forEach((c,i)=>{const q=SIMS[n].quiz?.[i];if(q&&c&&!q.set)q.set=c});

casos('campos_integrales',[{w:.8,a:0,k:0},{w:0,a:.6,k:0},{w:0,a:0,k:.6}]);
casos('condicionamiento',[{e:.2,d:.02}]);
casos('espectro_iterativo',[{a:1.5,b:1.5}]);
casos('espectro_svd',[{a:1.3,b:.5,c:-.2,d:.8,k:2}]);
casos('gauss_newton',[{k:1},{o:1.5,h:0},{T:1}]);
casos('iteraciones_espectrales',[{a:-2,b:0,c:0,d:1,k:6},{a:2,b:0,c:0,d:1,g:90,k:6},{a:0,b:-1,c:1,d:0,k:6}]);
casos('ortogonalizacion',[{e:-8},{e:-6},{e:-2}]);
casos('pca',[{p:.8,s:.6}]);
casos('proyeccion',[{s:.4},{n:.8},{t:55}]);
casos('regularizacion',[{l:.4}]);
casos('subespacios',[{x:0,q:-4},{x:1},{x:1}]);
over('espectro_iterativo',0,(a,d,p)=>{const{c,s,m}=d;if(!m)return;const q=p.u*Math.PI/180,v=[Math.cos(q),Math.sin(q)],w=[m[0]*v[0]+m[1]*v[1],m[2]*v[0]+m[3]*v[1]],n=Math.hypot(...w);if(n>1e-6&&Math.abs(v[0]*w[1]-v[1]*w[0])/n<.035)a.text(R_`\text{alineados: dirección propia}`,0,a.yr[1]*.85,'#4fd1a1','tag',0,0)});
SIMS.condicionamiento.views.push({tab:'Lupa del cruce',xlab:'$x_1$',ylab:'$x_2$',note:'La misma gráfica, muy de cerca: el cruce entre las dos rectas.',legend:view('condicionamiento','Cruce de rectas').legend,
scene:({x1,x2},{e})=>({x:[x1-.25,x1+.25],y:[x2-.25,x2+.25],equal:true,handles:[{x:x1,y:x2,c:'#e3e9f4',drag:(u,v)=>({d:v*e})}],draw:a=>{a.fn(x=>2-x,'#5cc0ee');a.fn(x=>(2+e*x2-x)/(1+e),'#f5b544');a.dot(x1,x2,'#e3e9f4',6)}})});
{const v=view('ortogonalizacion','Columnas de A'),sc=v.scene;v.scene=(d,p,st)=>({...sc(d,p,st),x:[-2.6,2.6],y:[-2,3]})}
nota('proyecciones_ajuste',0,'Que la suma de los errores sea casi cero significa que la recta queda equilibrada entre los puntos.');

})();
