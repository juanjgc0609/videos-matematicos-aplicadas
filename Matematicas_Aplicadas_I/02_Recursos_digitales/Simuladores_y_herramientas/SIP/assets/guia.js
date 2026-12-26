/* Guía para quien llega por primera vez: idea, qué probar, reto, pistas y palabras. */
(()=>{const R={};window.GUIA=R;
const G=(n,idea,prueba,reto,ok,pistas)=>{R[n]={idea,prueba,reto,ok,pistas};const s=window.SIMS&&SIMS[n];if(!s||!s.quiz)return;(pistas||[]).forEach((t,i)=>{const q=s.quiz[i];if(q&&!q.hints)q.pista=t})};
window.PALABRAS=[['derivada|pendiente','Pendiente o derivada','qué tan inclinada está la curva en un punto.'],['tangente','Tangente','la recta que apenas toca la curva y sigue su misma inclinación.'],['iteraci','Iteración','cada repetición del mismo procedimiento.'],['converge','Converger','acercarse cada vez más a un valor.'],['tolerancia','Tolerancia','el error que se acepta para detenerse.'],['residuo','Residuo','lo que falta para cumplir la ecuación o ajustar el dato.'],['orden','Orden','qué tan rápido baja el error al seguir avanzando.'],['integral','Integral','el área o volumen acumulado.'],['gradiente','Gradiente','la flecha que apunta hacia donde más se sube.'],['jacobiano','Jacobiano','cuánto se agranda o encoge un pedacito al cambiar de coordenadas.'],['hessian','Hessiana','las segundas derivadas; describen cómo se curva la función.'],['determinante','Determinante','el factor por el que cambia el área.'],['valor(es)? propio|autovalor|autovector|vector(es)? propio','Valor y vector propio','una dirección que la matriz solo estira, y cuánto la estira.'],['singular','Valor singular','cuánto estira la matriz en sus direcciones principales.'],['condicion','Condicionamiento','cuánto puede amplificarse un error pequeño en los datos.'],['proyecci','Proyección','la sombra perpendicular de un punto sobre una recta o plano.'],['rango','Rango','cuántas direcciones distintas producen las columnas.'],['equilibrio','Equilibrio','un estado que, si se alcanza, ya no cambia.'],['estable','Estable','si se aparta un poco, no se aleja.'],['nulclina','Nulclina','línea donde una de las cantidades deja de cambiar.'],['bifurcaci','Bifurcación','un cambio brusco de comportamiento al mover un parámetro.'],['varianza','Varianza','qué tan dispersos están los datos.'],['error estándar','Error estándar','cuánto suele variar la estimación entre muestras.'],['curvas? de nivel|mapa de nivel','Curva de nivel','puntos que están a la misma altura.']];
G('convergencia_error','Tres formas de acercarse a un número. Unas avanzan mucho más rápido que otras.','Elige «Sin pregunta», anima y mira qué línea baja primero.','Con «Sin pregunta», haz que Newton falle de entrada: el primer paso no se puede dar.',p=>Math.abs(p.x0)<.005);
G('cuadratura_avanzada','Para medir un área, el computador mira más de cerca donde la curva cambia rápido.','Mueve el pico y mira hacia dónde se van las marcas.','Lleva el pico cerca del borde derecho y pide la máxima exigencia.',p=>p.c>.85&&p.tol<=-6.5,['Mira dónde se amontonan las marcas cuando mueves el pico.']);
G('cuadratura_comparada','Hay varias formas de rellenar el área bajo una curva con figuras. Unas fallan menos que otras.','Deja fijo $n$ y cambia solo la regla.','Usa la regla de Simpson con muy pocos tramos (6 o menos).',p=>p.method==='simp'&&p.n<=6,['Elige «izquierdos» y mira si las barras sobresalen de la curva o no llegan.']);
G('derivacion_implicita','Aunque la curva no sea una función, en casi todos sus puntos tiene una inclinación.','Arrastra el punto por la curva y busca dónde la tangente queda acostada o parada.','Pon la tangente casi vertical.',p=>Math.abs(p.x0)>1.97,['Arrastra el punto hasta un extremo y lee el valor de $F_y$.']);
G('derivada','La inclinación en un punto se puede estimar con otro punto muy cercano.','Acerca el segundo punto y compara las dos rectas.','En «Secante y tangente», usa la diferencia centrada con $h$ menor que $0.01$.',p=>p.method==='central'&&p.logh<-2,['Elige el pico, usa la diferencia centrada y compara las pendientes de cada lado.']);
G('diferencias_finitas','Acercar los dos puntos mejora la estimación, hasta que el computador ya no distingue la resta.','Baja $h$ poco a poco y mira la gráfica en forma de U.','Encuentra un $h$ tan pequeño que el redondeo arruine el resultado.',p=>p.logh<=-12);
G('edo_separable','Un tanque se vacía: entre menos agua queda, más despacio sale.','Cambia la altura inicial y mira cuánto tarda en vaciarse.','Haz que el tanque se vacíe en menos de 2 horas.',p=>2*Math.sqrt(p.h0)/p.k<2,['Duplica $h_0$ y divide el tiempo nuevo entre el anterior.']);
G('integral_definida','La energía gastada es el área que queda bajo la curva de potencia.','Arrastra el tiempo final y mira crecer el área y la curva de abajo.','Lleva el tiempo final más allá de 20 horas.',p=>p.t>20,['Deforma $P$ para que suba en línea recta y mira la forma de la curva de abajo.']);
G('interpolacion','Con unos pocos puntos se arma una curva suave que intenta adivinar la original.','Sube el número de puntos con la función de Runge y mira los bordes.','Reproduce la función exactamente (usa el polinomio cúbico).',p=>p.fun==='poly'&&p.n>=4);
G('optimizacion_1d','Buscas la decisión que da el mejor resultado.','Mueve tu punto hacia donde indica la flecha.','Consigue que el mejor punto quede justo en el borde y llega a él.',p=>(p.model!=='benefit')&&p.center>10.5&&p.x>=9.95);
G('raices','Buscas el punto donde la curva cruza el cero.','Elige dos extremos, uno a cada lado del cruce, y avanza paso a paso.','Con bisección, llega a 15 iteraciones partiendo de $[1,2]$.',p=>p.method==='bis'&&p.it>=15&&p.a===1&&p.b===2,['Cuenta cuánto mide el intervalo después de cada paso.']);
G('seccion_dorada','Para hallar el punto más bajo, se van descartando pedazos donde no puede estar.','Avanza las iteraciones y mira cómo se encoge la franja verde.','Engaña al método: que la función tenga varios valles y avanza 10 pasos.',p=>p.model==='multimodal'&&p.n>=10);
G('sucesiones_series','Sumar infinitos números a veces da un valor fijo y a veces crece sin parar.','Cambia $r$ y mira si las sumas se estabilizan.','Haz que la serie alterne y aun así se estabilice.',p=>p.model==='geo'&&p.r<0&&p.r>-1&&p.n>=20,['Cambia a la serie armónica y mira los términos y las sumas a la vez.']);
G('sumas_riemann','El área bajo una curva se aproxima sumando muchas figuras delgadas.','Aumenta $n$ y mira cuánto sobra o falta.','Con 6 tramos o menos, encuentra la regla que más acierta.',p=>p.method==='mid'&&p.n<=6);
G('tangente_newton','Para hallar un cruce con cero, se sigue la recta tangente hasta donde corta el eje.','Arrastra el punto de partida y avanza un paso.','Haz que el primer salto se vaya muy lejos.',p=>Math.abs(p.x0)<.25&&p.x0!==0,['Pon el punto donde la curva esté casi plana y mira dónde corta la tangente.']);
SIMS.sucesiones_series.controls.find(x=>x.id==='r').show=p=>p.model==='geo';

const R_=String.raw,view=(n,tab)=>SIMS[n].views.find(v=>v.tab===tab)||SIMS[n].views[tab],ctl=(n,id)=>SIMS[n].controls.find(c=>c.id===id);
/* dibuja algo más sobre una vista existente */
const over=(n,tab,fn,back)=>{const v=view(n,tab),sc=v.scene;v.scene=(d,p,st)=>{const s=sc(d,p,st),dr=s.draw;s.draw=a=>{if(back)fn(a,d,p,st);dr(a);if(!back)fn(a,d,p,st)};return s}};
const nota=(n,tab,t)=>{const v=view(n,tab);v.note=(v.note?v.note+' ':'')+t};

view('seccion_dorada','Función e intervalo').legend.push(['#4fd1a188','franjas de arriba: intervalos anteriores']);
nota('cuadratura_comparada','Área aproximada','Con el mismo $n$, Gauss evalúa la función dos veces por tramo: compara con eso en mente.');
nota('cuadratura_avanzada','Área y muestras','Cada marca es un punto donde se evaluó la curva: donde hay muchas, el método está trabajando más.');
nota('diferencias_finitas','Error según h','«Redondeo» es la pérdida de decimales al restar dos números casi iguales.');
over('diferencias_finitas','Error según h',a=>{const x=u=>10**(a.xr[0]+(a.xr[1]-a.xr[0])*u),y=10**(a.yr[0]+(a.yr[1]-a.yr[0])*.08);a.text(R_`\text{aquí manda el redondeo}`,x(.22),y,'#8b9ab8','tag',0,0);a.text(R_`\text{aquí, el paso grande}`,x(.82),y,'#8b9ab8','tag',0,0)});
over('sumas_riemann','Área aproximada',(a,d,p)=>{const P=t=>2+.5*t+.08*t*t,h=10/p.n;for(let i=0;i<p.n;i++){const u=i*h,xs=Array.from({length:9},(_,k)=>u+h*k/8),top=t=>p.method==='trap'?P(u)+(P(u+h)-P(u))*(t-u)/h:P(p.method==='left'?u:p.method==='right'?u+h:u+h/2);
 for(let k=0;k<8;k++){const s=xs[k],t=xs[k+1],m=(s+t)/2,over_=top(m)>P(m);a.poly([[s,P(s)],[t,P(t)],[t,top(t-1e-9)],[s,top(s+1e-9)]],'none',{close:true,fill:over_?'rgba(245,138,155,.55)':'rgba(79,209,161,.55)',w:0})}}});
view('sumas_riemann','Área aproximada').legend.push(['#f58a9b','sobra','box'],['#4fd1a1','falta','box']);

const casos=(n,l)=>l.forEach((c,i)=>{const q=SIMS[n].quiz?.[i];if(q&&c&&!q.set)q.set=c});

casos('derivada',[{kind:'cusp',method:'central',x0:0,logh:-.3}]);
casos('diferencias_finitas',[{logh:-14},{logh:-2}]);
casos('cuadratura_avanzada',[{c:.35,tol:-5}]);
casos('cuadratura_comparada',[{method:'left',n:4}]);
casos('derivacion_implicita',[{branch:1,x0:1.95}]);
casos('edo_separable',[{h0:2,k:.4}]);
casos('integral_definida',[{t:6}]);
casos('interpolacion',[{fun:'runge',n:11}]);
casos('optimizacion_1d',[{model:'cost',center:6,x:2}]);
casos('raices',[{method:'bis',a:1,b:2,it:6}]);
casos('sucesiones_series',[{model:'harmonic',n:40}]);
casos('sumas_riemann',[{method:'left',n:4},{method:'mid',n:8}]);
casos('tangente_newton',[{x0:.6}]);
casos('seccion_dorada',[{model:'multimodal',a:-1.5,b:1.5,n:1}]);
ctl('raices','it').value=6;
over('tangente_newton',0,(a,d,p,st)=>{(st.trail||[]).slice(-6).forEach((x,i,l)=>a.text(`x_{${st.trail.length-l.length+i}}`,x,0,'#f5b544','tag',0,16+14*(i%2)))});
over('interpolacion','Función y polinomio',(a,d)=>{for(let k=0;k<=200;k++){const x=-1+k/100,y=d.P(x);if(y>a.yr[1]||y<a.yr[0]){a.text(R_`p(x)\text{ sigue fuera de la vista}`,0,a.yr[1]-(a.yr[1]-a.yr[0])*.07,'#f5b544','tag',0,0);break}}});
{const s=SIMS.convergencia_error;s.init=st=>{st.shown=true;st.n=20;st.first=null};window.GUIA.convergencia_error.prueba='Anima y mira qué línea baja primero. Luego prueba las preguntas.'}
window.GUIA.integral_definida.idea+=' Es lo mismo que cobra el recibo de la luz.';
/* el tanque, con su propio control de tiempo arrastrable */
SIMS.edo_separable.views.push({tab:'Tanque',xlab:R_`tiempo $t$ (min)`,ylab:R_`altura $h$ (m)`,note:'Arrastra la línea amarilla para avanzar el tiempo y mira bajar el agua.',legend:[['#5cc0ee','agua']],
scene:(d,p,st)=>{st.tt??=2;const H=Math.max(3.2,p.h0*1.12),h=d.ex(st.tt);return{x:[-6,10.4],y:[-.2,H],handles:[{mode:'vx',x:st.tt,y:0,c:'#f5b544',drag:u=>{st.tt=Math.max(0,Math.min(10,u))}}],draw:a=>{a.rect(-5,0,-1.5,h,'rgba(92,192,238,.55)','#5cc0ee');a.line(-5,0,-5,p.h0,'#e3e9f4',{w:3});a.line(-1.5,0,-1.5,p.h0,'#e3e9f4',{w:3});a.line(-5,0,-1.5,0,'#e3e9f4',{w:3});a.text(`h=${h.toFixed(2)}`,-3.25,Math.min(h+H*.07,H*.95),'#e3e9f4','tag',0,0);a.fn(d.ex,'#5cc0ee',{from:0,to:10});a.vline(st.tt,'#f5b544');a.dot(st.tt,h,'#f5b544',6)}}}});

})();
