/* Guía para quien llega por primera vez: idea, qué probar, reto, pistas y palabras. */
(()=>{const R={};window.GUIA=R;
const G=(n,idea,prueba,reto,ok,pistas)=>{R[n]={idea,prueba,reto,ok,pistas};const s=window.SIMS&&SIMS[n];if(!s||!s.quiz)return;(pistas||[]).forEach((t,i)=>{const q=s.quiz[i];if(q&&!q.hints)q.pista=t})};
window.PALABRAS=[['derivada|pendiente','Pendiente o derivada','qué tan inclinada está la curva en un punto.'],['tangente','Tangente','la recta que apenas toca la curva y sigue su misma inclinación.'],['iteraci','Iteración','cada repetición del mismo procedimiento.'],['converge','Converger','acercarse cada vez más a un valor.'],['tolerancia','Tolerancia','el error que se acepta para detenerse.'],['residuo','Residuo','lo que falta para cumplir la ecuación o ajustar el dato.'],['orden','Orden','qué tan rápido baja el error al seguir avanzando.'],['integral','Integral','el área o volumen acumulado.'],['gradiente','Gradiente','la flecha que apunta hacia donde más se sube.'],['jacobiano','Jacobiano','cuánto se agranda o encoge un pedacito al cambiar de coordenadas.'],['hessian','Hessiana','las segundas derivadas; describen cómo se curva la función.'],['determinante','Determinante','el factor por el que cambia el área.'],['valor(es)? propio|autovalor|autovector|vector(es)? propio','Valor y vector propio','una dirección que la matriz solo estira, y cuánto la estira.'],['singular','Valor singular','cuánto estira la matriz en sus direcciones principales.'],['condicion','Condicionamiento','cuánto puede amplificarse un error pequeño en los datos.'],['proyecci','Proyección','la sombra perpendicular de un punto sobre una recta o plano.'],['rango','Rango','cuántas direcciones distintas producen las columnas.'],['equilibrio','Equilibrio','un estado que, si se alcanza, ya no cambia.'],['estable','Estable','si se aparta un poco, no se aleja.'],['nulclina','Nulclina','línea donde una de las cantidades deja de cambiar.'],['bifurcaci','Bifurcación','un cambio brusco de comportamiento al mover un parámetro.'],['varianza','Varianza','qué tan dispersos están los datos.'],['error estándar','Error estándar','cuánto suele variar la estimación entre muestras.'],['curvas? de nivel|mapa de nivel','Curva de nivel','puntos que están a la misma altura.']];
G('funciones_varias_variables','Una superficie es como un terreno: el mapa muestra sus alturas vistas desde arriba.','Mueve el punto del mapa y mira los dos cortes.',null,null,['Busca en el mapa los puntos de altura cero y mira qué figura forman.','Pon $x=1$ y mira si el corte en $x$ sube o baja al avanzar.','Abre «Cortes» y mira hacia dónde abre cada curva.','Cambia a la silla y compara los dos cortes.']);
G('gradiente_superficies','La flecha del gradiente apunta hacia donde el terreno sube más rápido.','Gira la dirección $u$ y mira cuándo la subida es máxima, nula o negativa.',null,null,['Gira $u$ hasta que la pendiente sea la mayor y mira dónde quedó.','Pon $u$ a lo largo de la curva de nivel y lee el valor.','Apunta $u$ en contra del gradiente y mira la altura.']);
G('integracion_multiple','Un volumen se aproxima levantando muchas columnas delgadas.','Aumenta $n$ y mira cómo las columnas se ajustan a la superficie.',null,null,['Cuenta las columnas con $n=2$ y con $n=4$.','Anota el error, duplica $n$ y divide un error entre el otro.']);
G('integrales_dobles_regiones','Un volumen se puede armar sumando rebanadas, en un sentido o en el otro.','Arrastra el corte y mira cómo se va llenando el volumen.',null,null,['Mira dónde empieza y termina un corte vertical.','Piensa qué necesita la función para que sumar en otro orden no cambie nada.']);
G('integrales_triples_cambio','Al medir con radios y ángulos, los bloques no tienen todos el mismo tamaño.','Aleja el bloque del centro y mira cómo crece.',null,null,['Cambia a esféricas y mueve primero el radio y luego el ángulo $\\varphi$.','Aleja el bloque del eje y mira cuánto crece.','En esféricas, lleva $\\varphi$ cerca de cero.']);
G('jacobiano_hessiano','Cerca de un punto, una función complicada se parece a una mucho más simple.','Reduce $h$ y compara qué tan bien aciertan las aproximaciones.',null,null,['Elige el caso «Silla» y recorre el mapa en dos direcciones.','Anota el error, reduce $h$ a la mitad y compara.','Mira si el origen queda más bajo o más alto que sus vecinos.']);
G('markov','Un equipo pasa de un estado a otro con ciertas probabilidades. A la larga aparece un reparto típico.','Sube los pasos $k$ y mira cuándo las curvas dejan de cambiar.',null,null,['En «Diagrama», busca las flechas que salen de Alerta.','Suma una columna en la pestaña «Matriz».','Haz que los estados casi nunca cambien y mira cuánto tarda en estabilizarse.']);
G('monte_carlo','Lanzar puntos al azar sirve para estimar un área: cuenta cuántos caen dentro.','Cambia el número de puntos y repite la muestra.',null,null,['Compara el error estándar con $N=1000$ y con $N=4000$.','Abre «Repeticiones» y piensa qué pasa al repetir muchas veces el experimento.']);
G('newton_multivariable','Se busca el punto más bajo de un valle curvo, dando saltos calculados.','Arrastra el punto de partida y anima.',null,null,['Da un solo paso y compara la altura antes y después.','Piensa cuánto se parece una parábola a su aproximación de segundo grado.']);
G('optimizacion_multivariable','Bajar por un terreno buscando el punto más bajo, a veces obligado a quedarse sobre una línea.','Cambia el tamaño del paso y mira si llega, salta o se escapa.',null,null,['Activa la restricción y mira las curvas de nivel en el punto óptimo.','Sube el paso poco a poco hasta que se escape.']);
G('transformaciones','Una matriz estira, gira o voltea todo el plano.','Arrastra las dos flechas y mira qué le pasa a la cuadrícula.',null,null,['Elige «Invierte» y mira el orden de las dos flechas.','Pon las dos flechas sobre la misma línea.']);
if(window.RETOS){RETOS.markov=[['Haz que tarde mucho en estabilizarse: que $|\\lambda_2|$ pase de 0.9',(p,d)=>d.l2>.9]];RETOS.monte_carlo=[['Baja el error estándar de 0.03',(p,d)=>d.se<.03]]}
{const c=SIMS.integracion_multiple.controls;c.forEach(x=>{if(['px','py','alt'].includes(x.id))x.show=p=>p.model==='hill'})}

const R_=String.raw,view=(n,tab)=>SIMS[n].views.find(v=>v.tab===tab)||SIMS[n].views[tab],ctl=(n,id)=>SIMS[n].controls.find(c=>c.id===id);
/* dibuja algo más sobre una vista existente */
const over=(n,tab,fn,back)=>{const v=view(n,tab),sc=v.scene;v.scene=(d,p,st)=>{const s=sc(d,p,st),dr=s.draw;s.draw=a=>{if(back)fn(a,d,p,st);dr(a);if(!back)fn(a,d,p,st)};return s}};
const nota=(n,tab,t)=>{const v=view(n,tab);v.note=(v.note?v.note+' ':'')+t};

ctl('funciones_varias_variables','x0').value=1;ctl('funciones_varias_variables','y0').value=.5;
view('funciones_varias_variables','Cortes').xlab='variable que se recorre';
nota('jacobiano_hessiano','Aproximaciones','Para una función de una sola salida, el Jacobiano es la fila que forma el gradiente.');
nota('markov','Evolución','La severidad vale 0 en Normal, 1 en Mantenimiento y 3 en Alerta.');
nota('monte_carlo','Repeticiones','El ancho de la campana es el error estándar.');
over('transformaciones',0,(a,d,p)=>{const t=p.t??1,M=(x,y)=>[(1+(p.a-1)*t)*x+p.b*t*y,p.c*t*x+(1+(p.d-1)*t)*y],F=[[.15,.1],[.15,.9],[.65,.9],[.65,.72],[.35,.72],[.35,.58],[.55,.58],[.55,.42],[.35,.42],[.35,.1]].map(q=>M(...q));a.poly(F,'#f5b544',{close:true,fill:'rgba(245,181,68,.35)',w:1.6})});
over('optimizacion_multivariable','Curvas de nivel',(a,d,p)=>{if(!d.c)return;const s=(a.xr[1]-a.xr[0])*.14,arrow=(vx,vy,c,t)=>{const m=Math.hypot(vx,vy);if(m<1e-6)return;const e=[d.x+vx/m*s,d.y+vy/m*s];a.arrow(d.x,d.y,...e,c,{w:2.4});a.text(t,...e,c,'tag',14,-10)};arrow(d.g[0],d.g[1],'#e3e9f4',R_`\nabla f`);arrow(1,1,'#f58a9b',R_`\nabla g`)});

const casos=(n,l)=>l.forEach((c,i)=>{const q=SIMS[n].quiz?.[i];if(q&&c&&!q.set)q.set=c});

casos('funciones_varias_variables',[{fun:'saddle',x0:1,y0:1},{fun:'bowl',x0:1},{fun:'bowl'},{fun:'saddle'}]);
casos('gradiente_superficies',[{model:'bowl',x:.5,y:.5,theta:45},{theta:135},{theta:225}]);
casos('integracion_multiple',[{model:'quad',n:2},{model:'quad',n:6}]);
casos('integrales_dobles_regiones',[{order:'v',s:.6},{order:'h',s:.4}]);
casos('integrales_triples_cambio',[{system:'sph',rho:.7,phi:1.2},{system:'cyl',rho:.3},{system:'sph',phi:.3}]);
casos('jacobiano_hessiano',[{model:'mixed'},{h:.8},{model:'quad',x0:0,y0:0}]);
casos('markov',[{chain:'absorbing',steps:30},null,{chain:'regular',aa:.97,bb:.97,steps:40}]);
casos('monte_carlo',[{n:1000},{n:1000,run:1}]);
casos('newton_multivariable',[{x0:-1.2,y0:1,mode:'full'}]);
casos('optimizacion_multivariable',[{con:'yes',method:'gd',rate:.18},{con:'no',method:'gd',rate:.55}]);
casos('transformaciones',[{a:-1,b:0,c:0,d:1,t:1},{a:1,b:2,c:.5,d:1,t:1}]);
SIMS.newton_multivariable.controls.push({id:'ghost',label:'Recorrido anticipado',options:[['no','Oculto'],['si','Mostrar']],value:'no'});

})();
