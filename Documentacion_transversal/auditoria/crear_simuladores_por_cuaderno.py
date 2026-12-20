from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Cada modo tiene un modelo y una pregunta didáctica propios. El motor y los
# estilos se comparten; la experiencia matemática, el estado y los controles no.
SIMS = {
    "III": [
        ("subespacios", "Cuaderno 2. Independencia y subespacios fundamentales", "subspace", "¿Cómo cambia el subespacio generado cuando cambia la dirección de una columna?", "a", 1.0, "b", 0.8),
        ("ortogonalizacion", "Cuaderno 3. Ortogonalidad, proyecciones y QR", "qr", "Compara las columnas originales con la base ortonormal construida por Gram–Schmidt.", "a", 1.2, "b", 0.7),
        ("proyeccion", "Cuaderno 4. Mínimos cuadrados y proyecciones", "projection", "Mueve la observación y observa su proyección sobre el espacio de modelos.", "a", 1.0, "b", 0.6),
        ("espectro_iterativo", "Cuaderno 6. Valores propios y diagonalización", "power", "Observa la convergencia del método de potencias y compárala con los valores propios de la matriz.", "a", 1.4, "b", 0.55),
        ("iteraciones_espectrales", "Cuaderno 8. Métodos numéricos para valores propios", "gershgorin", "Compara las iteraciones del método de potencias con los discos de Gershgorin.", "a", 1.4, "b", 0.55),
        ("gauss_newton", "Cuaderno 10. Mínimos cuadrados no lineales", "nonlinearfit", "Explora cómo los parámetros modifican el ajuste y el residuo de un modelo exponencial.", "a", 1.0, "b", 0.25),
        ("campos_integrales", "Cuaderno 12. Campos vectoriales e integrales de línea y superficie", "vectorfield", "Explora un campo plano, sus curvas de flujo y el balance entre circulación y expansión.", "a", 0.7, "b", 0.25),
    ],
    "IV": [
        ("problema_valor_inicial", "Cuaderno 1. Introducción a las ecuaciones diferenciales ordinarias", "pvi", "Cambia el dato inicial y el parámetro para comparar la solución con su aproximación numérica.", "a", -0.6, "b", 1.0),
        ("modelos_pvi", "Cuaderno 2. Modelos de EDO y problemas de valor inicial", "cooling", "Ajusta el ambiente y la constante de enfriamiento; interpreta el equilibrio y el tiempo de respuesta.", "a", 0.35, "b", 22),
        ("ecuaciones_lineales", "Cuaderno 4. Ecuaciones diferenciales lineales de primer orden", "linearode", "Modifica los coeficientes de una EDO lineal y observa el efecto del factor integrante.", "a", -0.5, "b", 0.8),
        ("sistemas_lineales", "Cuaderno 6. Sistemas de ecuaciones diferenciales de primer orden", "linearsystem", "Explora cómo los valores propios organizan el movimiento de un sistema lineal plano.", "a", -0.4, "b", 1.2),
        ("retratos_fase_lineales", "Cuaderno 7. Sistemas lineales planos", "phaseportrait", "Clasifica nodos, sillas, centros y focos mediante el retrato de fase del sistema.", "a", -0.4, "b", 1.2),
        ("euler_vectorial", "Cuaderno 8. Método de Euler para sistemas diferenciales", "eulervector", "Compara Euler, Heun y RK4 en un oscilador y cambia el tamaño del paso.", "a", 0.25, "b", 0.2),
        ("estabilidad_sistemas", "Cuaderno 9. Estabilidad de sistemas lineales canónicos", "stability", "Observa cómo el signo de la parte real de los valores propios determina la estabilidad local.", "a", -0.4, "b", 1.2),
        ("masa_resorte", "Cuaderno 10. Sistemas masa–resorte", "spring", "Cambia amortiguamiento y rigidez para distinguir respuestas subamortiguadas y sobreamortiguadas.", "a", 0.35, "b", 1.0),
        ("linealizacion", "Cuaderno 13. Linealización de sistemas no lineales", "linearize", "Compara la trayectoria no lineal con su aproximación lineal alrededor del equilibrio.", "a", 1.0, "b", 0.25),
        ("modelos_poblacionales", "Cuaderno 14. Modelos poblacionales no lineales", "population", "Modifica las tasas de interacción y sigue las órbitas del modelo depredador–presa.", "a", 1.0, "b", 0.7),
    ],
}

CSS = r"""
:root{font-family:Inter,system-ui,-apple-system,Segoe UI,sans-serif;color:#17283c;background:#f4f7fa;--ink:#17283c;--muted:#596c80;--line:#d5dee8;--blue:#285f9e;--teal:#087e83;--orange:#d56c32;--purple:#744fba}
*{box-sizing:border-box}body{margin:0}.app{max-width:1200px;margin:auto;padding:24px}.head{margin-bottom:18px}.eyebrow{text-transform:uppercase;letter-spacing:.08em;color:var(--teal);font-weight:750;font-size:.76rem}.head h1{font-size:clamp(1.4rem,3vw,2.15rem);margin:.3rem 0}.head p,.muted{color:var(--muted);line-height:1.55}.layout{display:grid;grid-template-columns:minmax(250px,330px) 1fr;gap:16px}.card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px;box-shadow:0 2px 10px #263b5010}.card h2{font-size:1rem;margin:0 0 12px}.control{margin:18px 0}.control label{display:flex;justify-content:space-between;gap:10px;font-weight:650}.control input{width:100%;accent-color:var(--blue)}.canvaswrap{border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff}canvas{width:100%;height:430px;display:block;touch-action:none}.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(125px,1fr));gap:8px;margin-top:12px}.metric{padding:10px;background:#f0f5f9;border-radius:9px}.metric span{display:block;color:var(--muted);font-size:.76rem}.metric strong{display:block;margin-top:3px;font-size:1rem}.equation{padding:12px;background:#f7f9fc;border-left:3px solid var(--teal);border-radius:4px;overflow-x:auto}.note{font-size:.88rem;color:var(--muted);line-height:1.55}.actions{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}button{border:0;border-radius:8px;padding:9px 12px;background:var(--blue);color:#fff;font-weight:650;cursor:pointer}button.secondary{background:#e9eff5;color:var(--ink)}:focus-visible{outline:3px solid #d8873e;outline-offset:2px}@media(max-width:780px){.app{padding:13px}.layout{grid-template-columns:1fr}canvas{height:340px}}
"""

JS = r"""
(()=>{
const root=document.querySelector('[data-mode]'), mode=root.dataset.mode, canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d');
const a=document.querySelector('#a'),b=document.querySelector('#b'),av=document.querySelector('#av'),bv=document.querySelector('#bv'),out=document.querySelector('#diagnostic');
const W=canvas.width,H=canvas.height, C={grid:'#e4eaf0',axis:'#93a2b2',blue:'#285f9e',teal:'#087e83',orange:'#d56c32',purple:'#744fba',gray:'#98a7b6'};
function axes(xmin=-4,xmax=4,ymin=-3,ymax=3){ctx.clearRect(0,0,W,H);ctx.fillStyle='#fff';ctx.fillRect(0,0,W,H);let X=x=>40+(x-xmin)/(xmax-xmin)*(W-70),Y=y=>H-36-(y-ymin)/(ymax-ymin)*(H-65);ctx.strokeStyle=C.grid;ctx.lineWidth=1;for(let i=Math.ceil(xmin);i<=xmax;i++){ctx.beginPath();ctx.moveTo(X(i),22);ctx.lineTo(X(i),H-36);ctx.stroke()}for(let j=Math.ceil(ymin);j<=ymax;j++){ctx.beginPath();ctx.moveTo(40,Y(j));ctx.lineTo(W-30,Y(j));ctx.stroke()}ctx.strokeStyle=C.axis;ctx.beginPath();ctx.moveTo(X(0),22);ctx.lineTo(X(0),H-36);ctx.moveTo(40,Y(0));ctx.lineTo(W-30,Y(0));ctx.stroke();return {X,Y,xmin,xmax,ymin,ymax}}
function line(g,pts,color=C.blue,width=2){ctx.beginPath();pts.forEach(([x,y],i)=>{i?ctx.lineTo(g.X(x),g.Y(y)):ctx.moveTo(g.X(x),g.Y(y))});ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke()}
function dot(g,x,y,color=C.orange,r=5){ctx.beginPath();ctx.arc(g.X(x),g.Y(y),r,0,Math.PI*2);ctx.fillStyle=color;ctx.fill()}
function metric(id,value){const e=document.querySelector('#'+id);if(e)e.textContent=value}
function draw(){let A=+a.value,B=+b.value;av.value=A.toFixed(2);bv.value=B.toFixed(2);let g;
 if(mode==='subspace'||mode==='qr'||mode==='projection'){
  g=axes(-3.5,3.5,-3,3);let u=[A,1.25],v=[1.35,B],d=u[0]*v[1]-u[1]*v[0],dotuv=u[0]*v[0]+u[1]*v[1],norm=u[0]**2+u[1]**2,coef=dotuv/norm,p=[coef*u[0],coef*u[1]];
  if(mode==='subspace'){let pts=[[-1.5*u[0]-1.5*v[0],-1.5*u[1]-1.5*v[1]],[1.5*u[0]-1.5*v[0],1.5*u[1]-1.5*v[1]],[1.5*u[0]+1.5*v[0],1.5*u[1]+1.5*v[1]],[-1.5*u[0]+1.5*v[0],-1.5*u[1]+1.5*v[1]]];ctx.fillStyle='rgba(8,126,131,.12)';ctx.beginPath();pts.forEach((p,i)=>i?ctx.lineTo(g.X(p[0]),g.Y(p[1])):ctx.moveTo(g.X(p[0]),g.Y(p[1])));ctx.closePath();ctx.fill();line(g,[[0,0],u],C.blue,3);line(g,[[0,0],v],C.orange,3);metric('m1',Math.abs(d)<.08?'Rango 1':'Rango 2');metric('m2','det(A) = '+d.toFixed(3));out.textContent=Math.abs(d)<.08?'Las columnas casi son dependientes; el espacio generado se aproxima a una recta.':'Las columnas generan el plano.'}
  else if(mode==='qr'){let q1=u.map(x=>x/Math.hypot(...u)),res=v.map((x,i)=>x-(dotuv/norm)*u[i]),nr=Math.hypot(...res),q2=res.map(x=>x/(nr||1));line(g,[[0,0],u],C.blue,3);line(g,[[0,0],v],C.orange,3);line(g,[[0,0],q1],C.teal,2);line(g,[[0,0],q2],C.purple,2);metric('m1','q₁·q₂ = '+(q1[0]*q2[0]+q1[1]*q2[1]).toFixed(4));metric('m2','‖q₁‖ = '+Math.hypot(...q1).toFixed(3));out.textContent='La proyección de v sobre u se retira; el residuo normalizado forma la segunda columna de Q.'}
  else{let q=[1.2,2.3],coef=(q[0]*A+q[1]*1.25)/(A*A+1.25*1.25),pr=[coef*A,coef*1.25];line(g,[[0,0],[A,1.25]],C.blue,3);line(g,[[0,0],q],C.orange,3);line(g,[[0,0],pr],C.teal,3);line(g,[pr,q],C.gray,1.5);dot(g,...q,C.orange);metric('m1','‖r‖ = '+Math.hypot(q[0]-pr[0],q[1]-pr[1]).toFixed(3));metric('m2','aᵀr = '+((A*(q[0]-pr[0])+1.25*(q[1]-pr[1])).toFixed(4)));out.textContent='La proyección minimiza la distancia y deja un residuo ortogonal al espacio columna.'}
 }else if(mode==='power'||mode==='gershgorin'){
  g=axes(-2.3,2.3,-2.3,2.3);let m11=A,m12=.7,m21=.7,m22=B, v=[1,.25],path=[];for(let i=0;i<18;i++){let n=[m11*v[0]+m12*v[1],m21*v[0]+m22*v[1]],z=Math.hypot(...n)||1;v=n.map(x=>x/z);path.push(v)}if(mode==='gershgorin'){ctx.setLineDash([5,4]);ctx.strokeStyle=C.orange;for(const [center,radius] of [[A,.7],[B,.7]]){ctx.beginPath();ctx.ellipse(g.X(center),g.Y(0),Math.abs(g.X(center+radius)-g.X(center)),Math.abs(g.Y(radius)-g.Y(0)),0,0,2*Math.PI);ctx.stroke()}ctx.setLineDash([])}line(g,[[0,0],...path],C.blue,2.5);path.forEach((p,i)=>dot(g,...p,i===path.length-1?C.orange:C.teal,i===path.length-1?6:2.5));let tr=m11+m22,det=m11*m22-m12*m21,disc=Math.sqrt(Math.max(0,tr*tr-4*det)),lam=(tr+disc)/2;metric('m1','λ dominante ≈ '+lam.toFixed(3));metric('m2','Iteraciones: '+path.length);out.textContent=mode==='gershgorin'?'Discos de Gershgorin en naranja y aproximaciones del método de potencias en azul.':'La dirección se aproxima al autovector dominante cuando el autovalor dominante está separado.';
 }else if(mode==='nonlinearfit'){
  g=axes(0,8,-.1,1.8);let xs=[0,.6,1.2,1.8,2.4,3,3.6,4.2,4.8,5.4,6,6.6,7.2],ys=xs.map(x=>.18+1.25*Math.exp(-.34*x)+.055*Math.sin(2.3*x));let curve=xs.map(x=>[x,A*Math.exp(-B*x)]);line(g,curve,C.blue,3);xs.forEach((x,i)=>dot(g,x,ys[i],C.orange,4));let s=xs.reduce((q,x,i)=>q+(A*Math.exp(-B*x)-ys[i])**2,0);metric('m1','Suma de residuos² = '+s.toFixed(4));metric('m2','Parámetros = ('+A.toFixed(2)+', '+B.toFixed(2)+')');out.textContent='Los puntos son observaciones; la curva cambia con amplitud y tasa de decaimiento.';
 }else if(mode==='pvi'||mode==='linearode'||mode==='cooling'){
  g=axes(0,8,0,mode==='cooling'?40:4);let y0=mode==='cooling'?38:1.2,env=B,rate=mode==='cooling'?A:-A;let exact=[],num=[],y=y0,dt=.1;for(let i=0;i<=80;i++){let t=i*dt,yy=mode==='cooling'?env+(y0-env)*Math.exp(-rate*t):y0*Math.exp(A*t)+(Math.abs(A)<1e-8?B*t:B/A*(Math.exp(A*t)-1));exact.push([t,yy]);if(i%4===0)num.push([t,y]);y+=dt*(mode==='cooling'?-rate*(y-env):A*y+B)}line(g,exact,C.blue,3);line(g,num,C.orange,1.8);metric('m1','Dato inicial = '+y0.toFixed(2));metric('m2','Tasa/coeficiente = '+A.toFixed(2));out.textContent=mode==='cooling'?'Azul: solución del modelo de enfriamiento. Naranja: aproximación de Euler.':'Azul: solución de referencia. Naranja: Euler explícito con h = 0.1.';
 }else if(mode==='eulervector'){
  g=axes(-1.7,1.7,-1.7,1.7);let h=B,T=10,N=Math.ceil(T/h),paths=[[],[],[]];for(let j=0;j<3;j++){let x=A,v=0;for(let i=0;i<N;i++){paths[j].push([x,v]);let f=(q,w)=>[w,-q],k1=f(x,v),k2=f(x+h*k1[0]/2,v+h*k1[1]/2),k3=f(x+h*k2[0]/2,v+h*k2[1]/2),k4=f(x+h*k3[0],v+h*k3[1]),q2=[x+h*k1[0],v+h*k1[1]],h2=f(q2[0],q2[1]);if(j===0){x+=h*k1[0];v+=h*k1[1]}else if(j===1){x+=h*(k1[0]+h2[0])/2;v+=h*(k1[1]+h2[1])/2}else{x+=h*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6;v+=h*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6}}}for(let j=0;j<3;j++)line(g,paths[j],[C.orange,C.teal,C.blue][j],j===2?2.7:1.8);let exact=[A*Math.cos(T),-A*Math.sin(T)],err=paths.map(p=>Math.hypot(p.at(-1)[0]-exact[0],p.at(-1)[1]-exact[1]));metric('m1','Error Euler = '+err[0].toExponential(2));metric('m2','Heun / RK4 = '+err[1].toExponential(1)+' / '+err[2].toExponential(1));out.textContent='Oscilador x″+x=0 integrado hasta t=10. Compara la deriva del retrato de fase al variar h.';
 }else if(mode==='spring'){
  g=axes(-2.5,2.5,-2.5,2.5);let x=1,v=0,dt=.04,pts=[];for(let i=0;i<200;i++){pts.push([x,v]);let aa=-B*x-A*v;v+=dt*aa;x+=dt*v}line(g,pts,C.blue,2.5);dot(g,...pts[0],C.orange,6);metric('m1','Pasos = 200');metric('m2','c = '+A.toFixed(2)+' · k = '+B.toFixed(2));out.textContent='Retrato de fase del oscilador amortiguado; modifica c y k para comparar su respuesta.';
 }else if(mode==='linearsystem'||mode==='stability'){
  g=axes(-3,3,-3,3);let rate1=A,omega=B;for(let [x0,y0] of [[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,1]]){let x=x0,y=y0,p=[];for(let i=0;i<120;i++){p.push([x,y]);let dx=rate1*x-omega*y,dy=omega*x+rate1*y;x+=.025*dx;y+=.025*dy;if(Math.hypot(x,y)>4)break}line(g,p,C.blue,1.7)}metric('m1','Re(λ) = '+rate1.toFixed(2));metric('m2',rate1<0?'Equilibrio asintóticamente estable':'Equilibrio inestable');out.textContent='La parte real controla crecimiento o decaimiento; la parte imaginaria produce rotación.';
 }else if(mode==='phaseportrait'){
  g=axes(-3,3,-3,3);let tr=A,det=B,disc=tr*tr-4*det;for(let [x0,y0] of [[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,1],[1,-1],[-1,-1]]){let x=x0,y=y0,p=[];for(let i=0;i<150;i++){p.push([x,y]);let dx=-det*y,dy=x+tr*y;x+=.018*dx;y+=.018*dy;if(Math.hypot(x,y)>4)break}line(g,p,C.blue,1.5)}let kind=det<0?'Silla':disc<0?'Foco o centro':tr<0?'Nodo estable':'Nodo inestable';metric('m1','tr(A) = '+tr.toFixed(2));metric('m2','det(A) = '+det.toFixed(2)+' · '+kind);out.textContent='El retrato se clasifica mediante traza y determinante; revisa los casos frontera con los valores propios.';
 }else if(mode==='linearize'){
  g=axes(-2,2,-1.8,2.3);let xstar=0,lambda=A,pts=[],lin=[];for(let i=0;i<=80;i++){let t=i*.05,x=.9*Math.exp(lambda*t)/(1+.9*(Math.exp(lambda*t)-1));pts.push([t/2,x]);lin.push([t/2,1-.1*Math.exp(-lambda*t)])}line(g,pts,C.blue,3);line(g,lin,C.orange,2);metric('m1','Equilibrio x* = 1');metric('m2','Tasa local = '+lambda.toFixed(2));out.textContent='Azul: dinámica logística no lineal; naranja: aproximación lineal local. La aproximación pierde validez lejos del equilibrio.';
 }else if(mode==='vectorfield'){
  g=axes(-3,3,-3,3);let R=B,circulation=0,flux=0;for(let x=-2.5;x<=2.5;x+=.5)for(let y=-2.5;y<=2.5;y+=.5){let u=-y+A*x,v=x+A*y,m=Math.hypot(u,v)||1,px=g.X(x),py=g.Y(y),scale=10;ctx.strokeStyle=C.teal;ctx.beginPath();ctx.moveTo(px,py);ctx.lineTo(px+scale*u/m,py-scale*v/m);ctx.stroke()}for(let t=0;t<=2*Math.PI;t+=.02){let x=R*Math.cos(t),y=R*Math.sin(t),u=-y+A*x,v=x+A*y;circulation+=(-u*Math.sin(t)+v*Math.cos(t))*R*.02;flux+=(u*Math.cos(t)+v*Math.sin(t))*R*.02}let circle=[];for(let t=0;t<=2*Math.PI;t+=.03)circle.push([R*Math.cos(t),R*Math.sin(t)]);line(g,circle,C.orange,2.5);metric('m1','Circulación ≈ '+circulation.toFixed(3));metric('m2','Flujo ≈ '+flux.toFixed(3));out.textContent='La parte rotacional produce circulación; el parámetro a controla el flujo radial a través del círculo.';
 }else if(mode==='population'){
  g=axes(0,4,0,4);let x=1.8,y=1.5,dt=.012,pts=[];for(let i=0;i<900;i++){pts.push([x,y]);let dx=x*(1-y),dy=y*(A*x-B);x+=dt*dx;y+=dt*dy;if(x<0||y<0||x>5||y>5)break}line(g,pts,C.teal,2.5);dot(g,...pts[0],C.orange,6);metric('m1','Tasa de encuentro = '+A.toFixed(2));metric('m2','Consumo = '+B.toFixed(2));out.textContent='Una órbita cerrada idealizada representa oscilaciones acopladas, no una predicción universal de poblaciones reales.';
 }
}
a.addEventListener('input',draw);b.addEventListener('input',draw);document.querySelector('#reset').addEventListener('click',()=>{a.value=root.dataset.a;b.value=root.dataset.b;draw()});draw();
})();
"""

GEOGEBRA = {
    "III": {
        2: ["https://www.geogebra.org/classic/tkprwbnj"],
        3: ["https://www.geogebra.org/classic/svupghzp"],
        4: ["https://www.geogebra.org/classic/gjbn9c35"],
        6: ["https://www.geogebra.org/m/JP2XZpzV"],
        7: ["https://www.geogebra.org/m/hwxadfhh", "https://www.geogebra.org/m/vjnjjgdw"],
    },
    "IV": {12: ["https://www.geogebra.org/m/vabxytnc"]},
}

OWNERS = {
    "III": {
        1: ("condicionamiento", "Sistemas lineales, residuo y condicionamiento"),
        2: ("subespacios", "Independencia y subespacios fundamentales"),
        3: ("ortogonalizacion", "Ortogonalidad, proyecciones y QR"),
        4: ("proyeccion", "Mínimos cuadrados y proyecciones"),
        5: ("proyecciones_ajuste", "Ajuste de datos y validación"),
        6: ("espectro_iterativo", "Valores propios y diagonalización"),
        7: ("espectro_svd", "Diagonalización ortogonal y SVD"),
        8: ("iteraciones_espectrales", "Métodos numéricos para valores propios"),
        9: ("regularizacion", "Problemas inversos y regularización"),
        10: ("gauss_newton", "Mínimos cuadrados no lineales"),
        11: ("pca", "PCA, covarianza y validación"),
        12: ("campos_integrales", "Campos vectoriales e integrales de línea y superficie"),
    },
    "IV": {
        1: ("problema_valor_inicial", "Introducción a las ecuaciones diferenciales ordinarias"),
        2: ("modelos_pvi", "Modelos de EDO y problemas de valor inicial"),
        3: ("edo_campos", "Campos de direcciones"),
        4: ("ecuaciones_lineales", "Ecuaciones diferenciales lineales de primer orden"),
        5: ("heun_rk4", "Aplicaciones de EDO y métodos de orden superior"),
        6: ("sistemas_lineales", "Sistemas de ecuaciones diferenciales de primer orden"),
        7: ("retratos_fase_lineales", "Sistemas lineales planos"),
        8: ("euler_vectorial", "Método de Euler para sistemas de ecuaciones diferenciales"),
        9: ("estabilidad_sistemas", "Estabilidad de sistemas lineales canónicos"),
        10: ("masa_resorte", "Sistemas masa–resorte"),
        11: ("rigidez", "Estabilidad numérica, rigidez y métodos implícitos"),
        12: ("no_lineal", "Sistemas de ecuaciones diferenciales no lineales"),
        13: ("linealizacion", "Linealización de sistemas no lineales planos"),
        14: ("modelos_poblacionales", "Modelos poblacionales no lineales"),
        15: ("lyapunov_bifurcaciones", "Sistemas hamiltonianos, disipativos y funciones de Lyapunov"),
        16: ("calibracion_dinamica", "Calibración y validación de modelos dinámicos"),
    },
}

def make_page(course: str, item: tuple) -> str:
    slug,title,mode,description,l1,v1,l2,v2=item
    la,lb="Parámetro 1","Parámetro 2"
    bmin,bmax,bstep="0.1","2","0.05"
    formula={"subspace":r"A=[\mathbf{u}\;\mathbf{v}],\quad \operatorname{rango}(A)\leq 2",
             "qr":r"A=QR,\quad Q^{T}Q=I",
             "projection":r"A^{T}(A\mathbf{x}^{*}-\mathbf{b})=\mathbf{0}",
             "power":r"A\mathbf{v}=\lambda\mathbf{v}",
             "gershgorin":r"\lambda(A)\subseteq \bigcup_i D_i(A)",
             "nonlinearfit":r"y(t)=a e^{-bt}",
             "pvi":r"y'=ay+b,\quad y(0)=y_0",
             "linearode":r"y'+a y=f(t)",
             "cooling":r"T'=-k(T-T_a)",
             "linearsystem":r"\mathbf{x}'=A\mathbf{x}",
             "phaseportrait":r"\mathbf{x}'=A\mathbf{x},\quad \operatorname{tr}(A),\det(A)",
             "stability":r"\mathbf{x}'=A\mathbf{x},\quad \Re(\lambda_i)\lessgtr 0",
             "eulervector":r"\mathbf{x}_{n+1}=\mathbf{x}_n+h f(t_n,\mathbf{x}_n)",
             "spring":r"m x''+c x'+k x=0",
             "linearize":r"F(\mathbf{x})\approx J(\mathbf{x}^{*})(\mathbf{x}-\mathbf{x}^{*})",
             "population":r"x'=x(1-y),\quad y'=y(ax-b)",
             "vectorfield":r"\mathbf{F}(x,y)=(-y+ax,\;x+ay)"}.get(mode,r"\text{Modelo interactivo del cuaderno}")
    amin,amax,astep="-1.5","2","0.05"
    if mode=="cooling": la,lb,amin,amax,bmin,bmax,bstep="Constante de enfriamiento k","Temperatura ambiente","0.05","1.5","5","35","1"
    elif mode in {"pvi","linearode"}: la,lb="Coeficiente a","Forzamiento b"
    elif mode in {"linearsystem","stability"}: la,lb="Parte real de los valores propios","Frecuencia"
    elif mode=="phaseportrait": la,lb,bmin,bmax,bstep="Traza de A","Determinante de A","-2","2","0.05"
    elif mode=="eulervector": la,lb,amin,amax,bmin,bmax,bstep="Dato inicial x(0)","Tamaño de paso h","0.1","1","0.02","0.5","0.01"
    elif mode=="spring": la,lb,amin,amax="Amortiguamiento c","Rigidez k","0.01","1.5"
    elif mode=="population": la,lb,amin,amax="Tasa de interacción a","Tasa de consumo b","0.1","1.5"
    elif mode in {"power","gershgorin"}: la,lb="Entrada diagonal a₁₁","Entrada diagonal a₂₂"
    elif mode=="nonlinearfit": la,lb="Amplitud","Tasa de decaimiento"
    elif mode=="vectorfield": la,lb="Parte radial a","Radio de la curva R"
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{description}"><title>{title} | Simulador interactivo</title><style>{CSS}</style><script>window.MathJax={{tex:{{inlineMath:[["$","$"],["\\\\(","\\\\)"]],displayMath:[["\\\\[","\\\\]"]],processEscapes:true}}}};</script><script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script></head><body><main class="app" data-mode="{mode}" data-a="{v1}" data-b="{v2}"><header class="head"><div class="eyebrow">Matemáticas Aplicadas {course} · simulador del cuaderno</div><h1>{title}</h1><p>{description}</p></header><div class="layout"><section class="card"><h2>Controles del modelo</h2><div class="control"><label for="a">{la} <output id="av">{v1}</output></label><input id="a" type="range" min="{amin}" max="{amax}" step="{astep}" value="{v1}"></div><div class="control"><label for="b">{lb} <output id="bv">{v2}</output></label><input id="b" type="range" min="{bmin}" max="{bmax}" step="{bstep}" value="{v2}"></div><div class="equation">${formula}$</div><p class="note" id="diagnostic" aria-live="polite"></p><button id="reset" class="secondary" type="button">Restablecer valores</button><p class="note">Arrastra el control deslizante con el ratón, el tacto o las flechas del teclado. La exploración complementa la explicación del cuaderno; no sustituye sus hipótesis.</p></section><section class="card"><h2>Representación y respuesta del modelo</h2><div class="canvaswrap"><canvas width="900" height="470" role="img" aria-label="Gráfica interactiva del modelo"></canvas></div><div class="metrics"><div class="metric"><span>Indicador 1</span><strong id="m1">—</strong></div><div class="metric"><span>Indicador 2</span><strong id="m2">—</strong></div></div><p class="muted">Utiliza la representación para formular una predicción, cambiar un parámetro y explicar qué cambió en el resultado.</p></section></div></main><script>{JS}</script></body></html>'''

def insert_simulator(nb: dict, course: str, number: int, relpath: str, title: str) -> None:
    cells=nb.setdefault("cells",[])
    cells[:]=[c for c in cells if not (c.get("cell_type")=="markdown" and "simulador_" in "".join(c.get("source",[])).lower())]
    geos=GEOGEBRA.get(course,{}).get(number,[])
    block=["### Exploración interactiva\n\n",f"[Abrir el simulador del Cuaderno {number}: {title}]({relpath})\n\n", "Modifica los parámetros, interpreta la gráfica y registra una predicción antes de cambiar cada control.\n"]
    if geos:
        block += ["\n### Exploración complementaria con GeoGebra\n\n", "Applet original recuperado del repositorio fuente; permite manipular la representación geométrica y contrastar la exploración del cuaderno.\n\n"]
        for u in geos:
            eid=u.rstrip("/").split("/")[-1]
            block += [f'<iframe src="{u}?embed" width="100%" height="500" style="border:0" title="Applet de GeoGebra {eid}" loading="lazy" allowfullscreen></iframe>\n\n',f"[Abrir el applet de GeoGebra {eid} en una pestaña nueva]({u})\n\n"]
    cell={"cell_type":"markdown","metadata":{},"source":block}
    ref=next((i for i,c in enumerate(cells) if c.get("cell_type")=="markdown" and any(w in "".join(c.get("source",[])).lower() for w in ["referencias", "bibliografía", "bibliografia"])),len(cells))
    cells.insert(ref,cell)

def main():
    for course,items in SIMS.items():
        root=ROOT/f"Matematicas_Aplicadas_{course}"
        folder=root/"02_Recursos_digitales"/"Simuladores_y_herramientas"
        folder.mkdir(parents=True,exist_ok=True)
        for item in items:
            slug,title,*_=item
            (folder/f"simulador_{slug}.html").write_text(make_page(course,item),encoding="utf-8",newline="\n")
        for folder_nb in (root/"03_Experimentos_de_aprendizaje"/"Notebooks").rglob("Cuaderno_*.ipynb"):
            name=folder_nb.name
            number=int(name.split("_")[1])
            slug,title=OWNERS[course][number]
            item=next((x for x in items if x[0]==slug),None)
            nb=json.loads(folder_nb.read_text(encoding="utf-8"))
            rel=f"../../../02_Recursos_digitales/Simuladores_y_herramientas/simulador_{slug}.html"
            insert_simulator(nb,course,number,rel,title)
            folder_nb.write_text(json.dumps(nb,ensure_ascii=False,indent=1)+"\n",encoding="utf-8",newline="\n")

if __name__=="__main__": main()
