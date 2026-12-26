/* Guía para quien llega por primera vez: idea, qué probar, reto, pistas y palabras. */
(()=>{const R={};window.GUIA=R;
const G=(n,idea,prueba,reto,ok,pistas)=>{R[n]={idea,prueba,reto,ok,pistas};const s=window.SIMS&&SIMS[n];if(!s||!s.quiz)return;(pistas||[]).forEach((t,i)=>{const q=s.quiz[i];if(q&&!q.hints)q.pista=t})};
window.PALABRAS=[['derivada|pendiente','Pendiente o derivada','qué tan inclinada está la curva en un punto.'],['tangente','Tangente','la recta que apenas toca la curva y sigue su misma inclinación.'],['iteraci','Iteración','cada repetición del mismo procedimiento.'],['converge','Converger','acercarse cada vez más a un valor.'],['tolerancia','Tolerancia','el error que se acepta para detenerse.'],['residuo','Residuo','lo que falta para cumplir la ecuación o ajustar el dato.'],['orden','Orden','qué tan rápido baja el error al seguir avanzando.'],['integral','Integral','el área o volumen acumulado.'],['gradiente','Gradiente','la flecha que apunta hacia donde más se sube.'],['jacobiano','Jacobiano','cuánto se agranda o encoge un pedacito al cambiar de coordenadas.'],['hessian','Hessiana','las segundas derivadas; describen cómo se curva la función.'],['determinante','Determinante','el factor por el que cambia el área.'],['valor(es)? propio|autovalor|autovector|vector(es)? propio','Valor y vector propio','una dirección que la matriz solo estira, y cuánto la estira.'],['singular','Valor singular','cuánto estira la matriz en sus direcciones principales.'],['condicion','Condicionamiento','cuánto puede amplificarse un error pequeño en los datos.'],['proyecci','Proyección','la sombra perpendicular de un punto sobre una recta o plano.'],['rango','Rango','cuántas direcciones distintas producen las columnas.'],['equilibrio','Equilibrio','un estado que, si se alcanza, ya no cambia.'],['estable','Estable','si se aparta un poco, no se aleja.'],['nulclina','Nulclina','línea donde una de las cantidades deja de cambiar.'],['bifurcaci','Bifurcación','un cambio brusco de comportamiento al mover un parámetro.'],['varianza','Varianza','qué tan dispersos están los datos.'],['error estándar','Error estándar','cuánto suele variar la estimación entre muestras.'],['curvas? de nivel|mapa de nivel','Curva de nivel','puntos que están a la misma altura.']];
G('calibracion_dinamica','Se ajusta una curva de crecimiento a unas mediciones y se comprueba con datos nuevos.','Mueve $r$ y $K$ y mira los errores.','Acerca la curva a los datos: $r$ entre 0.6 y 0.7 y $K$ cercano a 100.',p=>p.r>=.6&&p.r<=.69&&Math.abs(p.K-100)<=3,['Pon $r$ muy bajo y mira el signo de los errores al comienzo.']);
G('ecuaciones_lineales','Una cantidad entra a ritmo fijo y sale según cuánta hay.','Cambia $a$ de negativo a positivo y mira el destino.','Haz que la solución se estabilice en un valor cercano a 1.',p=>p.a>0&&Math.abs(p.b/p.a-1)<.06,['Pon $a$ positivo y mira hacia qué valor se acerca la curva.']);
G('edo_campos','Las flechas dicen hacia dónde va la solución en cada punto.','Arrastra el punto inicial por encima y por debajo de $K$.','Empieza por encima de la capacidad.',p=>p.y0>p.K+5,['Arrastra el punto inicial por encima de la línea $K$.']);
G('estabilidad_sistemas','Un equilibrio puede atraer, repeler o simplemente dejar dando vueltas.','Cambia el signo de cada valor y mira las trayectorias.','Consigue que todo caiga al origen.',p=>p.fam==='diagonal'&&p.l1<0&&p.l2<0,['Sigue una trayectoria que empiece muy cerca del origen.','Elige «Autovalor cero defectivo» y avanza el tiempo.','Elige «Centro lineal» y mira si la órbita se acerca.']);
G('euler_vectorial','Simular paso a paso acumula errores; el tamaño del paso importa.','Agranda el paso $h$ y mira la órbita.','Usa un paso de 0.05 o menos.',p=>p.h<=.05,['Mira la gráfica de energía con un paso grande.']);
G('heun_rk4','Hay métodos que con los mismos pasos se equivocan mucho menos.','Duplica los pasos y compara cuánto baja cada error.','Haz que Euler se vuelva inestable.',p=>p.k*3/p.n>2||p.k*4/p.n>2);
G('linealizacion','Para ángulos pequeños, el péndulo real se comporta casi como uno ideal.','Sube el ángulo inicial y mira cuándo se separan las dos curvas.','Suelta el péndulo desde más de 2.5 radianes.',p=>p.th>2.5);
G('lyapunov_bifurcaciones','La bolita rueda hacia los valles: esos son los equilibrios estables.','Cambia $\\mu$ de negativo a positivo y cuenta los valles.','Crea dos valles y deja la bolita en el izquierdo.',p=>p.mu>.3&&p.x0<-.3,['Mueve $\\mu$ a través del cero y mira el fondo del potencial.']);
G('masa_resorte','Un resorte con freno puede oscilar o volver despacio sin pasarse.','Aumenta el freno $c$ hasta que deje de oscilar.','Encuentra el freno justo en el que deja de oscilar.',p=>Math.abs(p.c*p.c-4*p.kk)<.25);
G('modelos_poblacionales','Presas y depredadores suben y bajan persiguiéndose.','Cambia cuántos hay al inicio y mira el ciclo.','Casi detén el ciclo: empieza cerca del equilibrio.',p=>Math.abs(p.x0-1)<.15&&Math.abs(p.y0-p.a)<.15,['Sigue una órbita y busca qué expresión no cambia.']);
G('modelos_pvi','Una bebida caliente se enfría rápido al principio y luego cada vez más despacio.','Cambia la temperatura del ambiente.','Haz que la bebida se caliente en vez de enfriarse.',p=>p.Ta>p.T0+5,['Lleva el tiempo a $1/k$ y compara la diferencia con la inicial.']);
G('no_lineal','Las líneas donde una población deja de cambiar se cruzan en el equilibrio.','Mueve los parámetros y mira desplazarse las líneas.','Lleva el equilibrio de depredadores por debajo de 6.',p=>p.a/p.b<6,['Sube $\\beta$ y mira hacia dónde se mueve la línea horizontal.']);
G('problema_valor_inicial','La misma regla produce curvas distintas según dónde empieces.','Arrastra el valor inicial sin tocar $r$.','Haz que la población se reduzca.',p=>p.r<-.2,['Cambia solo $y_0$ y mira qué sigue igual.']);
G('retratos_fase_lineales','Dos números de la matriz deciden la forma del movimiento.','Arrastra el punto del mapa traza y determinante.','Consigue un centro: órbitas cerradas.',p=>Math.abs(p.trace)<.05&&p.det>.2,['Cruza $\\det A=0$ y mira los signos de los autovalores.','Con determinante positivo, lleva la traza a cero.','Ubica el punto sobre la parábola del mapa.']);
G('rigidez','Si algo cambia muy rápido, un paso grande hace estallar el cálculo aunque el resto sea lento.','Agranda el paso $h$ y mira cuándo se descontrola.','Usa el método implícito con un paso de 0.2 o más.',p=>p.m==='i'&&p.h>=.2,['Calcula $2/\\lambda$ y compáralo con cada opción.']);
G('sistemas_lineales','La matriz empuja el punto, y una fuerza externa puede correr el equilibrio.','Activa la fuerza externa y busca el nuevo punto de reposo.','Haz que las trayectorias giren alejándose del origen.',p=>p.a>.2&&p.w>.5,['Con $a$ negativo, avanza el tiempo y mira la distancia al origen.','Pon una fuerza distinta de cero y busca dónde se detiene.','Elige «Matriz singular» y sigue la trayectoria.']);

const R_=String.raw,view=(n,tab)=>SIMS[n].views.find(v=>v.tab===tab)||SIMS[n].views[tab],ctl=(n,id)=>SIMS[n].controls.find(c=>c.id===id);
/* dibuja algo más sobre una vista existente */
const over=(n,tab,fn,back)=>{const v=view(n,tab),sc=v.scene;v.scene=(d,p,st)=>{const s=sc(d,p,st),dr=s.draw;s.draw=a=>{if(back)fn(a,d,p,st);dr(a);if(!back)fn(a,d,p,st)};return s}};
const nota=(n,tab,t)=>{const v=view(n,tab);v.note=(v.note?v.note+' ':'')+t};

ctl('ecuaciones_lineales','a').value=.5;
const first=(n,tab)=>{const v=SIMS[n].views,i=v.findIndex(o=>o.tab===tab);if(i>0)v.unshift(...v.splice(i,1))};
first('modelos_pvi','Taza y termómetro');first('masa_resorte','Resorte');
for(const n of['heun_rk4','euler_vectorial']){const v=SIMS[n].views[1];if(v)v.note=(v.note||'')+' Si la escala es logarítmica, cada marca es diez veces la anterior.'}
for(const n of['modelos_poblacionales','no_lineal']){const v=view(n,'Ecosistema');if(v?.text)v.text('Puntos: presas; triángulos: depredadores. Cada grupo usa su propia escala.')}
{const s=SIMS.calibracion_dinamica,v=s.values;s.values=(d,p,st)=>v(d,p,st).map(([l,x])=>/Mejor ajuste/.test(l)&&!(Math.abs(p.r-.65)<.06&&Math.abs(p.K-100)<6)?[l,'Por descubrir']:[l,x])}

const casos=(n,l)=>l.forEach((c,i)=>{const q=SIMS[n].quiz?.[i];if(q&&c&&!q.set)q.set=c});

casos('calibracion_dinamica',[{r:.4,K:100}]);
casos('ecuaciones_lineales',[{a:.8,b:.8}]);
casos('edo_campos',[{K:100,y0:140}]);
casos('estabilidad_sistemas',[{fam:'diagonal',l1:-.5,l2:.4},{fam:'jordan'},{fam:'complex'}]);
casos('euler_vectorial',[{h:.3}]);
casos('heun_rk4',[{k:1,n:12},{k:4,n:12}]);
casos('linealizacion',[{th:2.5,c:0}]);
casos('lyapunov_bifurcaciones',[{mu:.8}]);
casos('masa_resorte',[{c:.5,kk:1},{c:.8},{c:.5,kk:3}]);
casos('modelos_poblacionales',[{x0:2,y0:1}]);
casos('modelos_pvi',[{k:.5,t:2}]);
casos('no_lineal',[{b:.2}]);
casos('problema_valor_inicial',[{y0:2}]);
casos('retratos_fase_lineales',[{det:-.5,trace:1},{det:1,trace:-1},{det:1,trace:2}]);
casos('rigidez',[{l:40,h:.06,m:'x'}]);
casos('sistemas_lineales',[{a:-.6,bx:0,by:0},{a:-.6,bx:.5,by:.5},{a:0,w:0,bx:.5,by:.5}]);
over('problema_valor_inicial','Solución',(a,d,p)=>{for(const y0 of[.8,1.6,2.4])if(Math.abs(y0-p.y0)>.15)a.fn(t=>t>=0&&t<=5?y0*Math.exp(p.r*t):NaN,'#8b9ab8',{w:1.2,dash:'4 5'})},true);
over('lyapunov_bifurcaciones','Potencial',(a,d,p)=>{const o=d.o;if(!o)return;const q=o.reduce((b,r)=>Math.abs(r[0]-p.t)<Math.abs(b[0]-p.t)?r:b,o[0]),x=q[1],y=a.yr[0]+(a.yr[1]-a.yr[0])*.07;a.line(a.xr[0],y,a.xr[1],y,'#8b9ab8',{w:2});a.line(x,y,x,-p.mu*x*x/2+x**4/4,'#f5b544',{dash:'3 4',w:1.2});a.dot(x,y,'#f5b544',6)});

})();
