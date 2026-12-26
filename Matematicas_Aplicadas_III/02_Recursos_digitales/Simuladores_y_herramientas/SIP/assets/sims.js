(()=>{const R=String.raw,{num}=M,B='#5cc0ee',A='#f5b544',G='#4fd1a1',Z='#f58a9b',I='#e3e9f4',D='#8b9ab8';
const r=(id,label,min,max,step,value,d=2)=>({id,label,min,max,step,value,fmt:v=>v.toFixed(d)}),f=(v,d=4)=>v.toFixed(d);
const Q=(q,opts,right,ok)=>[{parts:[{q,opts}],right,ok}],loop=(g,n=200)=>Array.from({length:n+1},(_,i)=>g(2*Math.PI*i/n,i));
const mul=(m,x,y)=>[m[0]*x+m[1]*y,m[2]*x+m[3]*y],S={};
const arrow=(a,p,c)=>{a.line(0,0,p[0],p[1],c,{w:2.6});a.dot(p[0],p[1],c,5)};

S.condicionamiento={title:'Condicionamiento y sensibilidad',short:'Columnas casi paralelas amplifican el error de los datos.',
eq:[R`\begin{bmatrix}1&1\\1&1+\varepsilon\end{bmatrix}x=\begin{bmatrix}2\\2+\delta\end{bmatrix}`,R`\kappa_2(A)=\sigma_{\max}/\sigma_{\min}`],
controls:[r('e',R`Separación $\varepsilon$`,.005,1,.005,.1,3),r('d',R`Perturbación $\delta$`,-.2,.2,.005,.02,3)],
cases:[['Bien condicionado',{e:1}],['Casi singular',{e:.01}]],anim:['e',1,.005,-.01],delay:80,
calc:({e,d})=>{const x2=d/e,x1=2-x2,t=2+(1+e)**2+1,q=Math.sqrt(t*t-4*e*e),k=Math.sqrt((t+q)/(t-q));return{x1,x2,k}},
views:[{tab:'Cruce de rectas',xlab:'$x_1$',ylab:'$x_2$',note:'La solución es el cruce. Arrastra el punto para cambiar δ.',legend:[[B,'ecuación 1'],[A,'ecuación 2'],[D,'sin perturbar','dash']],
scene:({x1,x2},{e})=>({x:[-1,5],y:[-2.5,3],handles:[{x:x1,y:x2,c:I,drag:(u,v)=>({d:v*e})}],draw:a=>{a.fn(x=>2-x,B);a.fn(x=>2/(1+e)-x/(1+e),D,{dash:'4 5'});a.fn(x=>(2+e*x2-x)/(1+e),A);a.dot(2,0,D,4);a.dot(x1,x2,I,6)}})},
{tab:'κ frente a ε',xlab:R`$\varepsilon$`,ylab:R`$\log_{10}\kappa_2$`,scene:({k},{e})=>({x:[0,1],y:[0,3.2],draw:a=>{a.fn(t=>{if(t<=0)return NaN;const s=2+(1+t)**2+1,q=Math.sqrt(s*s-4*t*t);return Math.log10(Math.sqrt((s+q)/(s-q)))},B);a.dot(e,Math.log10(k),A,6)}})}],
values:d=>[[R`$x_1$`,f(d.x1)],[R`$x_2$`,f(d.x2)],[R`$\kappa_2$`,num(d.k)]],
msg:(d,{e})=>`El cambio en la solución es $\\delta/\\varepsilon$: cada unidad de error en $b_2$ se multiplica por $${num(1/e,1)}$ en $x_2$.`,
quiz:Q(R`Si $\varepsilon$ se reduce a la mitad con el mismo $\delta$, ¿qué le pasa a $x_2$?`,['Se duplica','Se reduce a la mitad','No cambia'],0,R`$x_2=\delta/\varepsilon$.`),
notes:[R`Un determinante pequeño no mide por sí solo el condicionamiento; $\kappa_2$ sí compara los estiramientos extremos.`]};

const tik=(l,n)=>{const b=.08+n,x=1/(1+l),y=.08*b/(.0064+l);return{x,y,res:Math.hypot(x-1,.08*y-b),nor:Math.hypot(x,y),err:Math.hypot(x-1,y-1)}};
const path=(n,k)=>Array.from({length:201},(_,i)=>k(tik(10**(-5+i/40),n),-5+i/40));
S.regularizacion={title:'Regularización de Tikhonov',short:'La penalización frena la amplificación de la componente débil.',
eq:[R`\min_x\|Ax-b\|^2+\lambda\|x\|^2`,R`A=\mathrm{diag}(1,\;0.08)`],
controls:[r('l',R`Regularización $\lambda$`,0,1,.001,.05,3),r('n','Ruido en el dato débil',-.5,.5,.01,.1)],anim:['l',0,1,.005],delay:80,
calc:({l,n})=>tik(l,n),
views:[{tab:'Trayectoria de la solución',xlab:'$x_1$',ylab:'$x_2$',legend:[[B,'soluciones al variar λ'],[G,'solución exacta','dot'],[A,'actual','dot']],
scene:(d,{n})=>({x:[-.2,1.6],y:[-6,9],draw:a=>{a.poly(path(n,t=>[t.x,t.y]),B);a.dot(1,1,G,6);a.dot(d.x,d.y,A,7)}})},
{tab:'Curva L',xlab:'residuo',ylab:'norma',scene:(d,{n})=>({x:[0,.65],y:[0,8],draw:a=>{a.poly(path(n,t=>[t.res,t.nor]),B);a.dot(d.res,d.nor,A,7)}})},
{tab:'Error',xlab:R`$\log_{10}\lambda$`,ylab:'error',scene:(d,{l,n})=>({x:[-5,0],y:[0,8],draw:a=>{a.poly(path(n,(t,u)=>[u,t.err]),Z);a.dot(Math.log10(Math.max(l,1e-5)),d.err,A,7)}})}],
values:d=>[[R`$\hat x_1$`,f(d.x)],[R`$\hat x_2$`,f(d.y)],['Residuo',f(d.res)],['Error',f(d.err)]],
msg:(d,{l})=>`Filtro de la componente débil: $\\sigma_2^2/(\\sigma_2^2+\\lambda)=${f(.0064/(.0064+l),3)}$.`,
quiz:Q('Al aumentar λ, la norma de la solución…',['disminuye','aumenta','no cambia'],0,'La penalización encoge la solución, a costa de más residuo.'),
notes:['El error usa la solución exacta (1,1), que en un problema real no se conoce.']};

let seed=20261219;const rnd=()=>{seed=(1664525*seed+1013904223)>>>0;return(seed+.5)/4294967296};
const Zs=Array.from({length:108},()=>{const p=Math.sqrt(-2*Math.log(rnd())),u=p*Math.cos(2*Math.PI*rnd()),q=Math.sqrt(-2*Math.log(rnd()));return[u,q*Math.sin(2*Math.PI*rnd())]});
S.pca={title:'PCA y direcciones principales',short:'Ejes que resumen la variabilidad de una nube.',
eq:[R`C=\tfrac{1}{n-1}X^TX`,R`Cv_i=\lambda_iv_i`],
controls:[r('p',R`Correlación $\rho$`,-.95,.95,.01,.8),r('s','Dispersión en y',.15,1.5,.05,.6),r('k','Proyectar sobre PC1',0,1,.05,0)],anim:['k',0,1,.05],delay:70,
calc:({p,s})=>{const P=Zs.map(([u,v])=>[u,s*(p*u+Math.sqrt(1-p*p)*v)]),n=P.length,mx=P.reduce((t,q)=>t+q[0],0)/n,my=P.reduce((t,q)=>t+q[1],0)/n;let a=0,b=0,c=0;const X=P.map(([x,y])=>[x-mx,y-my]);for(const[x,y]of X){a+=x*x/(n-1);b+=x*y/(n-1);c+=y*y/(n-1)}const q=Math.hypot(a-c,2*b),l1=(a+c+q)/2,l2=(a+c-q)/2,t=.5*Math.atan2(2*b,a-c);return{X,l1,l2,v:[Math.cos(t),Math.sin(t)],rho:b/Math.sqrt(a*c)}},
views:[{tab:'Nube y componentes',xlab:'$x$',ylab:'$y$',legend:[[B,'datos','dot'],[A,'PC1'],[G,'PC2']],note:'Anima la proyección para ver qué información se pierde.',
scene:({X,l1,l2,v},{k})=>({x:[-3.5,3.5],y:[-3,3],equal:true,draw:a=>{for(const[x,y]of X){const t=x*v[0]+y*v[1],u=x+(t*v[0]-x)*k,w=y+(t*v[1]-y)*k;if(k)a.line(x,y,u,w,D,{w:1,op:.5});a.dot(u,w,B,3.5)}const s=2*Math.sqrt(l1),q=2*Math.sqrt(l2);a.line(-s*v[0],-s*v[1],s*v[0],s*v[1],A,{w:3});a.line(q*v[1],-q*v[0],-q*v[1],q*v[0],G,{w:3})}})}],
values:d=>[[R`$\lambda_1$`,f(d.l1)],[R`$\lambda_2$`,f(d.l2)],['Varianza en PC1',f(100*d.l1/(d.l1+d.l2),1)+'%'],['Correlación muestral',f(d.rho,3)]],
msg:d=>`Al proyectar sobre PC1 se pierde una varianza $\\lambda_2=${f(d.l2)}$.`,
quiz:Q('¿Qué dirección minimiza el error cuadrático de proyección?',['PC1','PC2','El eje x'],0,'Maximizar la varianza proyectada equivale a minimizar el error.'),
notes:['Semilla fija: la nube es reproducible. La covarianza usa divisor n−1.']};

S.proyecciones_ajuste={title:'Mínimos cuadrados y residuos',short:'El ajuste es una proyección sobre el espacio columna.',
eq:[R`A^T(A\hat x-b)=0`,R`y=0.8+mx+\text{ruido}`],
controls:[r('z','Ruido',0,1.2,.05,.35),r('s','Pendiente real',.3,2.5,.05,1.4)],anim:['z',0,1.2,.03],delay:90,
calc:({z,s})=>{const x=Array.from({length:18},(_,i)=>i/2),y=x.map((u,i)=>.8+s*u+z*(Math.sin(i*12.3)*.65+Math.cos(i*4.7)*.35)),av=v=>v.reduce((p,q)=>p+q,0)/v.length,xm=av(x),ym=av(y),m=x.reduce((p,u,i)=>p+(u-xm)*(y[i]-ym),0)/x.reduce((p,u)=>p+(u-xm)**2,0),b=ym-m*xm,e=y.map((v,i)=>v-m*x[i]-b),ss=e.reduce((p,q)=>p+q*q,0);return{x,y,e,m,b,rmse:Math.sqrt(ss/18),r2:1-ss/y.reduce((p,q)=>p+(q-ym)**2,0)}},
views:[{tab:'Datos y recta',xlab:'$x$',ylab:'$y$',legend:[[B,'recta ajustada'],[A,'datos','dot'],[Z,'residuos']],
scene:({x,y,m,b})=>({x:[-.5,9.5],y:[Math.min(...y,b)-1,Math.max(...y,9*m+b)+1],draw:a=>{x.forEach((u,i)=>a.line(u,y[i],u,m*u+b,Z,{w:2}));a.fn(u=>m*u+b,B);x.forEach((u,i)=>a.dot(u,y[i],A,5))}})},
{tab:'Residuos',xlab:'$x$',ylab:'$r$',scene:({x,e})=>({x:[-.5,9.5],y:[-1.5,1.5],draw:a=>{a.hline(0,D);x.forEach((u,i)=>{a.line(u,0,u,e[i],Z,{w:3});a.dot(u,e[i],Z,4)})}})}],
values:d=>[[R`$\hat m$`,f(d.m)],[R`$\hat b$`,f(d.b)],['RMSE',f(d.rmse)],[R`$R^2$`,f(d.r2)]],
msg:d=>`Comprobación de ortogonalidad: $\\sum r_i=${num(d.e.reduce((p,q)=>p+q,0))}$.`,
quiz:Q('El residuo óptimo es ortogonal a…',['las columnas de A','el vector x','el eje y'],0,'Es la condición de las ecuaciones normales.'),
notes:['Sin ruido, b pertenece al espacio columna y el residuo es cero.']};

const sym=({a,b,t})=>{const c=Math.cos(t*Math.PI/180),s=Math.sin(t*Math.PI/180);return{c,s,m:[a*c*c+b*s*s,(a-b)*c*s,(a-b)*c*s,a*s*s+b*c*c]}};
S.espectro_iterativo={title:'Valores propios y diagonalización',short:'Una matriz simétrica estira el círculo en sus ejes propios.',
eq:[R`A=Q\Lambda Q^T`,R`Av_i=\lambda_iv_i`],
controls:[r('a',R`$\lambda_1$`,-2.5,2.5,.1,2,1),r('b',R`$\lambda_2$`,-2.5,2.5,.1,.7,1),r('t','Rotación (grados)',0,180,1,30,0),r('u','Ángulo del vector de prueba',0,360,3,70,0)],anim:['u',0,360,3],delay:60,
calc:sym,
views:[{tab:'Círculo e imagen',xlab:'$x$',ylab:'$y$',note:'Anima $x$: cuando $Ax$ queda alineado con $x$, es una dirección propia. Arrastra el punto ámbar para girar los ejes.',legend:[[D,'círculo'],[B,'imagen'],[A,'$v_1$'],[G,'$v_2$'],[I,'$x$'],[Z,'$Ax$']],
scene:({c,s,m},{a:l,b:k,t,u})=>({x:[-3,3],y:[-3,3],equal:true,handles:[{x:l*c,y:l*s,c:A,drag:(x,y)=>({t:(Math.atan2(y,x)*180/Math.PI+180)%180})}],draw:g=>{g.poly(loop(q=>[Math.cos(q),Math.sin(q)]),D);g.poly(loop(q=>mul(m,Math.cos(q),Math.sin(q))),B);arrow(g,[l*c,l*s],A);arrow(g,[-k*s,k*c],G);const q=u*Math.PI/180;arrow(g,[Math.cos(q),Math.sin(q)],I);arrow(g,mul(m,Math.cos(q),Math.sin(q)),Z)}})}],
values:({m},{a,b})=>[[R`$a_{11}$`,f(m[0],3)],[R`$a_{12}$`,f(m[1],3)],[R`$a_{22}$`,f(m[3],3)],[R`$\det A$`,f(a*b,3)]],
msg:(d,{a,b})=>a*b<0?'El determinante negativo indica que se invierte la orientación.':Math.abs(a-b)<.05?'Valores iguales: toda dirección es propia.':'Las direcciones propias son ortogonales.',
quiz:Q(R`Si $\lambda_1=\lambda_2$, ¿cuántas direcciones propias hay?`,['Todas','Dos','Ninguna'],0,R`Entonces $A=\lambda I$.`),
notes:['El signo de λ invierte el sentido sobre su eje.']};

const svd=({a,b,c,d})=>{const p=a*a+c*c,q=a*b+c*d,s=b*b+d*d,w=Math.hypot(p-s,2*q),s1=Math.sqrt((p+s+w)/2),s2=s1>1e-9?Math.abs(a*d-b*c)/s1:0,h=.5*Math.atan2(2*q,p-s),v1=[Math.cos(h),Math.sin(h)],v2=[-v1[1],v1[0]];const u1=s1>1e-9?mul([a,b,c,d],...v1).map(z=>z/s1):[1,0],u2=s2>1e-9?mul([a,b,c,d],...v2).map(z=>z/s2):[-u1[1],u1[0]];return{v1,v2,u1,u2,s1,s2,det:a*d-b*c}};
S.espectro_svd={title:'SVD en 2D',short:'Girar, estirar y volver a girar.',
eq:[R`A=U\Sigma V^T`,R`A=\begin{bmatrix}a&b\\c&d\end{bmatrix}`],
controls:[r('k','Etapa (0 a 3)',0,3,.05,0),r('a','$a$',-2,2,.05,1.3),r('b','$b$',-2,2,.05,.5),r('c','$c$',-2,2,.05,-.2),r('d','$d$',-2,2,.05,.8)],anim:['k',0,3,.05],delay:60,
cases:[['Círculo',{k:0}],['Vᵀ',{k:1}],['ΣVᵀ',{k:2}],[String.raw`$U\Sigma V^T$`,{k:3}]],
calc:svd,
views:[{tab:'Composición animada',xlab:'$x$',ylab:'$y$',legend:[[B,'curva'],[A,'imagen de $e_1$'],[G,'imagen de $e_2$']],note:'Las posiciones intermedias son una interpolación visual entre etapas.',
scene:({v1,v2,u1,u2,s1,s2},{a,b,c,d,k})=>{const st=[[1,0,0,1],[v1[0],v1[1],v2[0],v2[1]],[s1*v1[0],s1*v1[1],s2*v2[0],s2*v2[1]],[a,b,c,d]],i=Math.min(2,Math.floor(k)),t=k-i,turn=()=>{const M0=st[1],det=M0[0]*M0[3]-M0[1]*M0[2],ang=Math.atan2(M0[2],M0[0]);if(det>0){const q=ang*t;return[Math.cos(q),-Math.sin(q),Math.sin(q),Math.cos(q)]}const q=ang/2*t,c=Math.cos(2*q),s=Math.sin(2*q),ax=Math.cos(Math.PI*t);const R0=[Math.cos(ang*t),-Math.sin(ang*t),Math.sin(ang*t),Math.cos(ang*t)];return[R0[0],R0[1]*ax,R0[2],R0[3]*ax]},last=()=>{const flip=u1[0]*u2[1]-u1[1]*u2[0]<0,q=Math.atan2(u1[1],u1[0])*t,f=flip?Math.cos(Math.PI*t):1,C_=Math.cos(q),Sn=Math.sin(q),M=st[2];return[C_*M[0]-Sn*f*M[2],C_*M[1]-Sn*f*M[3],Sn*M[0]+C_*f*M[2],Sn*M[1]+C_*f*M[3]]},m=t>0&&t<1&&i===0?turn():t>0&&t<1&&i===2?last():st[i].map((z,j)=>z+(st[i+1][j]-z)*t),L=Math.max(1.4,s1*1.2);return{x:[-L,L],y:[-L,L],equal:true,draw:g=>{g.poly(loop(q=>[Math.cos(q),Math.sin(q)]),D,{dash:'3 5'});g.poly(loop(q=>mul(m,Math.cos(q),Math.sin(q))),B);arrow(g,[m[0],m[2]],A);arrow(g,[m[1],m[3]],G)}}}}],
values:d=>[[R`$\sigma_1$`,f(d.s1,3)],[R`$\sigma_2$`,f(d.s2,3)],[R`$\kappa_2$`,d.s2<1e-9?'∞':f(d.s1/d.s2,3)],[R`$\det A$`,f(d.det,3)]],
msg:(d,{k})=>['Círculo unitario.',(d.v1[0]*d.v2[1]-d.v1[1]*d.v2[0]<0?'Vᵀ voltea y gira el círculo sin cambiar longitudes.':'Vᵀ gira el círculo sin cambiar longitudes.'),'Σ estira los ejes.',(d.u1[0]*d.u2[1]-d.u1[1]*d.u2[0]<0?'U voltea y gira la elipse; no cambia su forma.':'U gira la elipse sin cambiar su forma.')][Math.round(k)],
quiz:Q('¿Qué factor cambia las longitudes?',['Σ','U','Vᵀ'],0,'U y Vᵀ son ortogonales.'),
notes:['Los valores singulares no son, en general, los valores propios de A.']};
const dot=(a,b)=>a.reduce((t,x,i)=>t+x*b[i],0),sc=(a,k)=>a.map(x=>x*k),ad=(a,b)=>a.map((x,i)=>x+b[i]),len=v=>Math.hypot(...v);
const P3=(az,el=22)=>{const c=Math.cos(az*Math.PI/180),s=Math.sin(az*Math.PI/180),ce=Math.cos(el*Math.PI/180),se=Math.sin(el*Math.PI/180);return([x,y,z])=>[c*x-s*y,ce*z+se*(s*x+c*y)]};
const seg3=(g,h,p,q,col,o)=>{const a=h(p),b=h(q);g.line(a[0],a[1],b[0],b[1],col,o)};
const vec=(g,h,v,col,t)=>{seg3(g,h,[0,0,0],v,col,{w:2.6});const p=h(v);g.dot(p[0],p[1],col,5);if(t)g.text(t,p[0],p[1],col,'tag',12,-12)};
const axes=(g,h)=>[[1,0,0],[0,1,0],[0,0,1]].forEach((e,i)=>{seg3(g,h,sc(e,-2),sc(e,2),D,{w:1,dash:'3 5'});const p=h(sc(e,2.15));g.text('xyz'[i],p[0],p[1],D)});
const RAMP3=[[41,58,140],[36,112,180],[38,170,170],[118,200,112],[238,208,78],[240,138,54],[206,56,74]];
const tone=(t,a,l=1)=>{t=Math.max(0,Math.min(.999,t))*(RAMP3.length-1);const i=Math.floor(t),u=t-i;return`rgba(${RAMP3[i].map((c,j)=>Math.round(Math.min(255,(c+(RAMP3[i+1][j]-c)*u)*l)))},${a})`};
const plane=(g,h,u,w,k)=>{const n=12,pt=(i,j)=>ad(sc(u,(2*i/n-1)*k),sc(w,(2*j/n-1)*k)),top=Math.max(.3,...[[0,0],[n,0],[0,n],[n,n]].map(([i,j])=>Math.abs(pt(i,j)[2])));
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){const q=[pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)],z=q.reduce((t,v)=>t+v[2],0)/4;g.poly(q.map(h),'rgba(255,255,255,.16)',{close:true,fill:tone(.5+z/(2*top),.52),w:.6})}
 g.poly([pt(0,0),pt(n,0),pt(n,n),pt(0,n)].map(h),'#dbe8ff',{close:true,w:1.8})};
/* cilindro sólido: color por altura, pared lejana primero */
const cyl=(g,h,q,H,az,el=22)=>{const s=Math.sin(az*Math.PI/180),c=Math.cos(az*Math.PI/180),N=36,M_=8,at=(o,z)=>h([q*Math.cos(o),q*Math.sin(o),z]),cap=z=>Array.from({length:N},(_,i)=>at(i*2*Math.PI/N,z)),
 sides=Array.from({length:N},(_,i)=>{const o=i*2*Math.PI/N,u=(i+1)*2*Math.PI/N,m=(o+u)/2;return{o,u,f:-(s*Math.cos(m)+c*Math.sin(m))}}).sort((a,b)=>a.f-b.f),low=el>0?-H:H;
 g.poly(cap(low),'none',{close:true,fill:tone(low>0?.95:.08,.75)});
 for(const{o,u,f}of sides){const l=.72+.38*Math.max(0,f*.8+.3*Math.abs(f));for(let j=0;j<M_;j++){const z0=-H+2*H*j/M_,z1=z0+2*H/M_;g.poly([at(o,z0),at(u,z0),at(u,z1),at(o,z1)],'rgba(255,255,255,.12)',{close:true,fill:tone((j+.5)/M_,f>0?.5:.78,l),w:.6})}}
 g.poly(cap(-low),'#ffe6c2',{close:true,fill:tone(low>0?.08:.95,.45),w:2});g.poly(cap(low),'rgba(255,255,255,.5)',{close:true,w:1})};
const view3=(tab,draw,legend)=>({tab,legend,xlab:'',ylab:'',scene:(d,p)=>({x:[-3,3],y:[-2.4,2.4],equal:true,noX:true,noY:true,rot3:true,draw:g=>{const h=P3(p.az,p.el);axes(g,h);draw(g,h,d,p)}})});

S.proyeccion={title:'Proyección y mínimos cuadrados',short:'La proyección depende del plano, no de la base.',
eq:[R`p=A\hat c,\quad A^T(b-p)=0`,R`A=[u\;\;su+w],\; w=(0,\cos\theta,\sin\theta)`],
controls:[r('x',R`$b_x$`,-2,2,.05,1.2),r('y',R`$b_y$`,-2,2,.05,1),r('z',R`$b_z$`,-2,2,.05,1.4),r('n','Desplazamiento normal $d$',-1.5,1.5,.05,0),r('t',R`Inclinación $\theta$`,-80,80,1,25,0),r('s','Cizalla $s$',-3,3,.1,.4,1),r('az','Girar vista',-180,180,2,35,0)],
cases:[['Cambiar la base',{s:2.8,n:0,t:25}],['Mover en la normal',{n:1.2,s:.4,t:25}],['Girar el plano',{t:-55,n:0,s:.4}]],anim:['n',-1.5,1.5,.05],delay:70,
calc:({x,y,z,n,t,s})=>{const a=t*Math.PI/180,u=[1,0,0],w=[0,Math.cos(a),Math.sin(a)],N=[0,-w[2],w[1]],b=ad([x,y,z],sc(N,n)),beta=dot(b,w),p=ad(sc(u,b[0]),sc(w,beta)),rr=ad(b,sc(p,-1));return{u,w,b,p,r:rr,c:[b[0]-s*beta,beta],k:(s*s+2+Math.sqrt((s*s+2)**2-4))/2,a2:ad(sc(u,s),w)}},
views:[view3('Geometría en ℝ³',(g,h,d)=>{plane(g,h,d.u,d.w,2);vec(g,h,d.u,D,'a_1');vec(g,h,d.a2,D,'a_2');vec(g,h,d.p,G,'p');vec(g,h,d.b,A,'b');seg3(g,h,d.p,d.b,Z,{w:3,dash:'6 4'})},[[B,'col(A)'],[A,'b'],[G,'p'],[Z,'residuo']]),
{tab:'Coeficientes al cambiar s',xlab:'$s$',ylab:'coeficiente',legend:[[B,R`$c_1$`],[G,R`$c_2$`]],scene:({c,b},{s})=>({x:[-3,3],y:[-8,8],draw:g=>{g.fn(q=>b[0]-q*c[1],B);g.hline(c[1],G,{});g.vline(s,A);g.dot(s,c[0],B,6);g.dot(s,c[1],G,6)}})}],
values:d=>[[R`$\|r\|_2$`,f(len(d.r))],[R`$c_1$`,f(d.c[0],3)],[R`$c_2$`,f(d.c[1],3)],[R`$\mathrm{cond}_2(A)$`,f(d.k,3)]],
msg:d=>`Pitágoras: $\\|b\\|^2-\\|p\\|^2-\\|r\\|^2=${num(dot(d.b,d.b)-dot(d.p,d.p)-dot(d.r,d.r))}$.`,
quiz:[...Q('Si cambia s pero el plano no cambia…',['p y r permanecen; cambian los coeficientes','cambian p y r','p pasa a ser b'],0,'La proyección depende del subespacio.'),...Q('Si b se mueve en la dirección normal…',['p no cambia y cambia la distancia','p se mueve igual','r deja de ser ortogonal'],0,'La componente en el plano no se altera.'),...Q('Si θ gira el plano con b fija…',['cambian el plano y, en general, p y r','solo cambian los coeficientes','nada cambia'],0,'Cambia col(A).')],
notes:['Primero mueve b en la normal; después varía s y compara p con los coeficientes.']};

const house=A0=>{const Rm=A0.map(v=>[...v]),Qm=[[1,0,0],[0,1,0],[0,0,1]];for(let k=0;k<3;k++){const x=Rm.slice(k).map(v=>v[k]),nx=len(x);if(!nx)continue;x[0]+=Math.sign(x[0]||1)*nx;const nv=len(x),u=sc(x,1/nv);for(let j=k;j<3;j++){let t=0;for(let i=k;i<3;i++)t+=u[i-k]*Rm[i][j];for(let i=k;i<3;i++)Rm[i][j]-=2*u[i-k]*t}for(const row of Qm){let t=0;for(let j=k;j<3;j++)t+=row[j]*u[j-k];for(let j=k;j<3;j++)row[j]-=2*t*u[j-k]}}return{Q:[0,1,2].map(j=>Qm.map(v=>v[j])),R:[0,1,2].map(j=>Rm.map(v=>v[j]))}};
const gs=(C,mod)=>{const q=[],Rc=[];for(const a of C){let v=[...a];const col=[0,0,0];q.forEach((e,i)=>{col[i]=dot(e,mod?v:a);v=ad(v,sc(e,-col[i]))});const n=len(v);col[q.length]=n;q.push(n>Number.EPSILON*len(a)?sc(v,1/n):[0,0,0]);Rc.push(col)}return{Q:q,R:Rc}};
const qr=e=>{const C=[[1,1,1],[1,1+e,1],[1,1,1+e]];return{C,m:[['Clásico',gs(C,false)],['Modificado',gs(C,true)],['Householder',house(C)]].map(([n,{Q:q,R:t}])=>{let o=0,rec=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++){o+=(dot(q[i],q[j])-(i===j))**2;rec+=(C[j][i]-q.reduce((z,c,k)=>z+c[i]*t[j][k],0))**2}return{n,o:Math.sqrt(o),rec:Math.sqrt(rec)/len(C.flat())}})}};
const lg=v=>Math.log10(Math.max(v,1e-17));let sweep;const curves=()=>sweep??=Array.from({length:138},(_,i)=>{const x=-14+i*.1;return[x,qr(10**x).m]});
const COL=[Z,A,G],leg=[[Z,'clásico'],[A,'modificado'],[G,'Householder']];
const errView=(tab,key,ylab)=>({tab,ylab,xlab:R`$\log_{10}\varepsilon$`,legend:leg,scene:(d,{e})=>({x:[-14.3,0],y:[-18,2],draw:g=>{COL.forEach((c,i)=>g.poly(curves().map(([x,m])=>[x,lg(m[i][key])]),c));g.vline(e,I);d.m.forEach((m,i)=>g.dot(e,lg(m[key]),COL[i],5))}})});
S.ortogonalizacion={title:'Ortogonalización y QR',short:'Reconstruir bien no garantiza una base ortogonal.',
eq:[R`A=\begin{bmatrix}1&1&1\\1&1+\varepsilon&1\\1&1&1+\varepsilon\end{bmatrix}=QR`,R`\det A=\varepsilon^2`],
controls:[{...r('e',R`Separación $\varepsilon$`,-14,-.3,.05,-6),fmt:v=>'10^{'+v.toFixed(2)+'}'},r('az','Girar vista',-180,180,2,35,0)],
cases:[['Bien separadas',{e:-.3}],['Casi dependientes',{e:-8}],['Límite numérico',{e:-14}]],anim:['e',-.3,-14,-.15],delay:70,
calc:({e})=>qr(10**e),
views:[errView('Pérdida de ortogonalidad','o',R`$\log_{10}\|Q^TQ-I\|_F$`),errView('Error de reconstrucción','rec',R`$\log_{10}$ error relativo`),view3('Columnas de A',(g,h,d)=>d.C.forEach((c,i)=>vec(g,h,c,COL[i],'a_'+(i+1))),[]),
{tab:'Tabla',table:d=>[['Método',R`$\|A-QR\|_F/\|A\|_F$`,R`$\|Q^TQ-I\|_F$`],d.m.map(m=>[m.n,m.rec.toExponential(2),m.o.toExponential(2)])]}],
values:d=>d.m.map(m=>[m.n,m.o.toExponential(2)]),
msg:()=>'Las tarjetas muestran la pérdida de ortogonalidad de cada método.',
quiz:[...Q('¿Qué medida revela que Q dejó de ser ortogonal?',[R`$\|Q^TQ-I\|_F$`,R`$\|A-QR\|_F$`,'El determinante'],0,'Mide la propiedad directamente.'),...Q('Un error de reconstrucción pequeño significa que…',['los factores reproducen A','Q es exactamente ortogonal','A está bien condicionada'],0,'No mide sensibilidad ni ortogonalidad.'),...Q(R`Cuando $\varepsilon\to0$…`,['A se acerca a perder rango','mejora el condicionamiento','solo cambia el dibujo'],0,R`$\det A=\varepsilon^2$.`)],
notes:['Las curvas se calculan en aritmética de doble precisión; los valores por debajo de 10⁻¹⁷ se dibujan en ese piso.']};

S.subespacios={title:'Cuatro subespacios fundamentales',short:'Qué cambia cuando cambia el rango.',
eq:[R`A=[u\;v],\;u=(1,0,0),\;v=(\alpha,\varepsilon,\varepsilon/2)`,R`\dim N(A)=2-r,\;\;\dim N(A^T)=3-r`],
controls:[r('a',R`Componente paralela $\alpha$`,-1.5,1.5,.01,.7),{...r('q',R`Separación $\varepsilon$`,-12,-.3,.05,-.3),fmt:v=>'10^{'+v.toFixed(2)+'}'},{id:'x',label:'Columnas',options:[[0,'Según ε'],[1,'Dependencia exacta']],value:0},r('az','Girar vista',-180,180,2,35,0)],
anim:['q',-.3,-12,-.15],delay:70,
calc:({a,q,x})=>{const e=x?0:10**q,u=[1,0,0],v=[a,e,e/2],t=1+dot(v,v),disc=Math.hypot(1-dot(v,v),2*a),smax=Math.sqrt((t+disc)/2),smin=len([0,-v[2],v[1]])/smax,rank=smin>1e-10*smax?2:1;return{u,v,rank,smin,smax}},
views:[view3('Codominio ℝ³',(g,h,d)=>{const w=[0,2/Math.sqrt(5),1/Math.sqrt(5)],m=[0,-w[2],w[1]];if(d.rank===2){plane(g,h,d.u,w,1.7);seg3(g,h,sc(m,-1.7),sc(m,1.7),Z,{w:3})}else{seg3(g,h,[-2,0,0],[2,0,0],B,{w:6});plane(g,h,[0,1,0],[0,0,1],1.3)}vec(g,h,d.u,A,'u');vec(g,h,d.v,G,'v')},[[B,'Col(A) o sus complementos'],[A,'u'],[G,'v'],[Z,'N(Aᵀ)']]),
{tab:'Dominio ℝ²',xlab:R`$x_1$`,ylab:R`$x_2$`,legend:[[B,'Fil(A)'],[Z,'N(A)']],scene:(d,{a})=>({x:[-2,2],y:[-1.5,1.5],equal:true,draw:g=>{if(d.rank===2){g.rect(-4,-3,4,3,'#5cc0ee22');g.dot(0,0,Z,7)}else{g.line(-3,-3*a,3,3*a,B,{w:3});g.line(3*a,-3,-3*a,3,Z,{w:3})}}})},
{tab:'Dimensiones',table:d=>[['Subespacio','Dimensión','Ambiente'],[['Col(A)',d.rank,3],['Fil(A)',d.rank,2],['N(A)',2-d.rank,2],['N(Aᵀ)',3-d.rank,3]].map(v=>v.map(String))]}],
values:d=>[['rango',String(d.rank)],[R`$\sigma_{\min}/\sigma_{\max}$`,num(d.smin/d.smax)],[R`$\mathrm{cond}_2$`,d.rank<2?'∞':num(d.smax/d.smin)]],
msg:d=>d.rank===2?'Columnas independientes: Col(A) es un plano y N(A) solo tiene el cero.':'Rango 1: Col(A) es una recta, N(Aᵀ) un plano y N(A) una recta.',
quiz:[...Q('Con dependencia exacta, ¿cuál es el rango?',['1','2','0'],0,'Queda una sola dirección columna.'),...Q('Con rango 1, ¿qué dimensión tiene N(A)?',['1','0','2'],0,R`$\mathrm{rango}+\dim N(A)=2$.`),...Q(R`Un $\sigma_{\min}/\sigma_{\max}$ muy pequeño indica…`,['columnas casi dependientes','rango exactamente 1','que Col(A) sale de ℝ³'],0,'Casi dependencia no es dependencia exacta.')],
notes:['Se considera rango 1 cuando la razón de valores singulares no supera 10⁻¹⁰.']};
const eig=(a,b,c,d)=>{const t=a+d,q=t*t-4*(a*d-b*c),s=Math.sqrt(Math.abs(q))/2;return q>=0?[[t/2+s,0],[t/2-s,0]]:[[t/2,s],[t/2,-s]]};
const power=({a,b,c,d,g})=>{let v=[Math.cos(g*Math.PI/180),Math.sin(g*Math.PI/180)];const h=[];for(let k=0;k<=60;k++){const w=mul([a,b,c,d],...v),rho=v[0]*w[0]+v[1]*w[1];h.push({v,res:Math.hypot(w[0]-rho*v[0],w[1]-rho*v[1])/(Math.hypot(a,b,c,d)||1),rho});const n=Math.hypot(...w);if(n<1e-12)break;v=[w[0]/n,w[1]/n]}return{h,l:eig(a,b,c,d)}};
const at=(d,k)=>d.h[Math.min(Math.round(k),d.h.length-1)];
S.iteraciones_espectrales={title:'Método de potencias y Gershgorin',short:'¿Hacia dónde se va la iteración?',
eq:[R`v_{k+1}=\dfrac{Av_k}{\|Av_k\|}`,R`A=\begin{bmatrix}a&b\\c&d\end{bmatrix}`],
controls:[r('a','$a_{11}$',-3,3,.05,1.4),r('b','$a_{12}$',-3,3,.05,.7),r('c','$a_{21}$',-3,3,.05,.7),r('d','$a_{22}$',-3,3,.05,.55),r('g',R`Ángulo de $v_0$ (grados)`,-180,180,1,14,0),r('k','Iteración $k$',0,60,1,0,0)],
cases:[['Dominante negativo',{a:.4,b:.7,c:.7,d:-1.6,g:45,k:0}],['Sin componente dominante',{a:2,b:0,c:0,d:.5,g:90,k:0}],['Par complejo',{a:.9,b:-1.4,c:1.4,d:.9,g:25,k:0}]],anim:['k',0,60,1],delay:250,
calc:power,
views:[{tab:'Vectores',xlab:'$x$',ylab:'$y$',legend:[[A,'$v_0$'],[B,'$v_k$'],[D,'anteriores']],note:'Arrastra el punto ámbar para elegir desde dónde empezar.',scene:(d,{g,k})=>({x:[-1.6,1.6],y:[-1.4,1.4],equal:true,handles:[{x:Math.cos(g*Math.PI/180),y:Math.sin(g*Math.PI/180),c:A,drag:(x,y)=>({g:Math.atan2(y,x)*180/Math.PI})}],draw:p=>{p.poly(loop(q=>[Math.cos(q),Math.sin(q)]),D,{dash:'3 5'});d.h.slice(0,Math.round(k)).forEach(s=>p.dot(...s.v,D,3));arrow(p,d.h[0].v,A);arrow(p,at(d,k).v,B)}})},
{tab:'Discos y valores propios',xlab:R`$\mathrm{Re}$`,ylab:R`$\mathrm{Im}$`,legend:[[B,'disco fila 1'],[G,'disco fila 2'],[Z,'valores propios']],note:'Arrastra un centro para cambiar la diagonal. Los discos no garantizan convergencia.',scene:(d,{a,b,c,d:e})=>({x:[-6,6],y:[-4,4],equal:true,handles:[{x:a,y:0,c:B,drag:x=>({a:x})},{x:e,y:0,c:G,drag:x=>({d:x})}],draw:p=>{[[a,Math.abs(b),B],[e,Math.abs(c),G]].forEach(([m,q,col])=>p.poly(loop(t=>[m+q*Math.cos(t),q*Math.sin(t)]),col));d.l.forEach(z=>p.dot(...z,Z,6))}})},
{tab:'Residuo',xlab:'$k$',ylab:'$\\log_{10}$ residuo relativo',scene:(d,{k})=>({x:[0,60],y:[-17,2],draw:p=>{p.poly(d.h.map((s,i)=>[i,lg(s.res)]),B);p.dot(Math.round(k),lg(at(d,k).res),A,6)}})}],
values:(d,{k})=>[[R`$\lambda_1$`,d.l[0][1]?f(d.l[0][0],3)+'+'+f(d.l[0][1],3)+'i':f(d.l[0][0],3)],[R`$\lambda_2$`,d.l[1][1]?f(d.l[1][0],3)+'-'+f(-d.l[1][1],3)+'i':f(d.l[1][0],3)],[R`$\rho_k$`,f(at(d,k).rho)],['Residuo relativo',num(at(d,k).res)]],
msg:d=>{const[m,n]=d.l.map(z=>Math.hypot(...z));return d.l[0][1]?'Par complejo: no hay dirección propia real a la cual converger.':Math.abs(m-n)<1e-9?'Los módulos empatan: no se garantiza un límite.':'Domina el valor propio de mayor módulo, si $v_0$ tiene componente en su dirección.'},
quiz:[...Q('¿Qué valor propio controla el límite?',['El de mayor módulo','El mayor algebraico','El menor'],0,'Importa el módulo, no el signo.'),...Q(R`Si $v_0$ no tiene componente dominante…`,['las iteraciones exactas no la crean','aparece al normalizar','la matriz cambia'],0,'Normalizar no cambia la dirección.'),...Q('Con un par complejo dominante…',['la dirección sigue girando','converge a un eje','Gershgorin asegura convergencia'],0,'No hay vector propio real.')],
notes:['En el computador, el redondeo puede introducir una componente que en teoría es cero.']};

const solve=(Am,b)=>{const n=3,T=Am.map((v,i)=>[...v,b[i]]);for(let k=0;k<n;k++){let p=k;for(let i=k+1;i<n;i++)if(Math.abs(T[i][k])>Math.abs(T[p][k]))p=i;if(Math.abs(T[p][k])<1e-16)return null;[T[k],T[p]]=[T[p],T[k]];const q=T[k][k];for(let j=k;j<=n;j++)T[k][j]/=q;for(let i=0;i<n;i++)if(i!==k){const e=T[i][k];for(let j=k;j<=n;j++)T[i][j]-=e*T[k][j]}}return T.map(v=>v[n])};
const NOISE=[.015,-.022,.01,.018,-.012,.026,-.018,.01,-.014,.017,-.02,.012];
const data=(T,o)=>NOISE.map((e,i)=>{const t=T*i/11;return{t,y:.22+1.35*Math.exp(-.48*t)+e+(i===8?o:0)}});
const mdl=(p,t)=>p[2]+p[0]*Math.exp(-p[1]*t);
const loss=(e,h)=>{const a=Math.abs(e);return!h||a<=.12?[e*e,1]:[.24*a-.0144,.12/a]};
const obj=(p,D0,h)=>D0.reduce((s,q)=>s+loss(mdl(p,q.t)-q.y,h)[0],0);
const fit=(D0,start,h,lm,mu0)=>{let p=[...start],mu=mu0;const rows=[];for(let it=0;it<=22;it++){const H=[[0,0,0],[0,0,0],[0,0,0]],g=[0,0,0];let cost=0;for(const q of D0){const e=mdl(p,q.t)-q.y,x=Math.exp(-p[1]*q.t),J=[x,-p[0]*q.t*x,1],[rho,w]=loss(e,h);cost+=rho;for(let i=0;i<3;i++){g[i]+=w*J[i]*e;for(let j=0;j<3;j++)H[i][j]+=w*J[i]*J[j]}}const grad=Math.max(...g.map(Math.abs));rows.push({p:[...p],cost,grad,mu});if(grad<1e-9||it===22)break;const ok=z=>z[0]>.001&&z[1]>.002&&z[1]<3&&obj(z,D0,h)<cost,neg=g.map(v=>-v);let done=false;if(!lm){const s=solve(H,neg);if(s)for(let j=0,al=1;j<10;j++,al*=.5){const z=p.map((v,i)=>v+al*s[i]);if(ok(z)){p=z;done=true;break}}}else{const dg=H.map((v,i)=>Math.max(v[i],1e-8));for(let t=0;t<16;t++){const s=solve(H.map((v,i)=>v.map((u,j)=>u+(i===j?mu*dg[i]:0))),neg);if(!s)break;const z=p.map((v,i)=>v+s[i]);if(ok(z)){p=z;mu=Math.max(1e-12,mu*.35);done=true;break}mu=Math.min(1e12,mu*8)}}if(!done)break}return rows};
const row=(a,k)=>a[Math.min(Math.round(k),a.length-1)];
S.gauss_newton={title:'Gauss–Newton y Levenberg–Marquardt',short:'Ajustar una exponencial paso a paso.',
eq:[R`y(t)=c+ae^{-kt}`,R`(J^TJ+\mu\,\mathrm{diag}(J^TJ))\Delta=-J^Tr`],
controls:[r('o','Dato atípico',-1,2,.01,.25),r('T','Duración observada $T$',.5,8,.05,5),{id:'h',label:'Pérdida',options:[[0,'$L^2$'],[1,'Huber']],value:0},r('a','$a_0$',.1,4,.01,2.3),r('q','$k_0$',.05,2.9,.01,1.55),r('c','$c_0$',-.5,1.5,.01,.02),r('m',R`$\mu_0$`,.001,1,.001,.08,3),r('k','Iteración',0,22,1,0,0)],
cases:[['Paso y amortiguamiento',{o:.25,T:5,h:0,a:2.3,q:1.55,c:.02,m:.08,k:0}],['Dato atípico',{o:1.35,T:5,h:1,a:2.1,q:1.3,c:.05,m:.04,k:0}],['Identificabilidad',{o:.8,T:.65,h:0,a:2,q:1.4,c:.05,m:.05,k:0}]],anim:['k',0,22,1],delay:500,
calc:({o,T,h,a,q,c,m},off)=>{const D0=data(T,o).map((z,i)=>off?.[i]?{t:z.t,y:z.y+off[i]}:z);return{D0,gn:fit(D0,[a,q,c],h,false,m),lm:fit(D0,[a,q,c],h,true,m)}},
views:[{tab:'Datos y curvas',xlab:'$t$',ylab:'$y$',legend:[[A,'Gauss–Newton'],[B,'LM'],[Z,'atípico','dot']],note:'Arrastra el punto rojo (atípico) o el ámbar (inicio de la curva).',scene:(d,{T,a,c,k})=>({x:[-.05*T,1.05*T],y:[-.5,3.5],handles:[{x:d.D0[8].t,y:d.D0[8].y,c:Z,drag:(x,y)=>({o:y-data(T,0)[8].y})},{x:0,y:a+c,c:A,drag:(x,y)=>({a:y-c,k:0})}],draw:p=>{p.fn(t=>mdl(row(d.gn,k).p,t),A);p.fn(t=>mdl(row(d.lm,k).p,t),B,{dash:'7 4'});d.D0.forEach((q,i)=>p.dot(q.t,q.y,i===8?Z:I,5))}})},
{tab:'Residuos',xlab:'$t$',ylab:'$r$',legend:[[A,'Gauss–Newton','dot'],[B,'LM','dot']],scene:(d,{T,k})=>({x:[-.05*T,1.05*T],y:[-2,2],draw:p=>{p.hline(0,D);d.D0.forEach(q=>{p.dot(q.t,mdl(row(d.gn,k).p,q.t)-q.y,A,5);p.dot(q.t,mdl(row(d.lm,k).p,q.t)-q.y,B,4)})}})},
{tab:'Costo',xlab:'iteración',ylab:R`$\log_{10}$ costo`,legend:[[A,'Gauss–Newton'],[B,'LM']],scene:(d,{k})=>({x:[0,22],y:[-4,2],draw:p=>{p.poly(d.gn.map((s,i)=>[i,lg(s.cost)]),A);p.poly(d.lm.map((s,i)=>[i,lg(s.cost)]),B);p.vline(Math.round(k),I)}})}],
values:(d,{k})=>{const x=row(d.gn,k),y=row(d.lm,k);return[['GN $(a,k,c)$',x.p.map(v=>f(v,2)).join(', ')],['LM $(a,k,c)$',y.p.map(v=>f(v,2)).join(', ')],['Costo GN',f(x.cost)],['Costo LM',f(y.cost)],[R`$\mu$`,num(y.mu)]]},
msg:(d,{k})=>k>=Math.max(d.gn.length,d.lm.length)-1?'Ambos métodos ya se detuvieron.':'Cada paso solo se acepta si reduce el costo.',
quiz:[...Q('Desde un inicio lejano, LM…',['ajusta μ y solo acepta pasos que reducen el costo','no revisa el costo','es idéntico a GN'],0,'Si el paso no mejora, aumenta μ.'),...Q('Con un dato atípico, Huber…',['limita su influencia','lo elimina','cambia el modelo'],0,'Crece linealmente para residuos grandes.'),...Q('En un intervalo muy corto, k es difícil de estimar porque…',['su columna del jacobiano cambia poco','no hay jacobiano','k vale cero'],0,R`Mira $-ate^{-kt}$.`)],
notes:[R`$J=\big(e^{-kt},\,-ate^{-kt},\,1\big)$. Huber usa umbral $0.12$.`]};

const ci=(p)=>{const g=p.g*Math.PI/180,A0=p.s*p.R*p.R;return{circ:A0*p.w*g,flux:A0*p.a*g,closed:p.s*(2*p.a+p.k)*Math.PI*p.R*p.R*2*p.H}};
S.campos_integrales={title:'Circulación y flujo',short:'Qué acumula la frontera: giro o fuentes.',
eq:[R`F=(-\omega y+ax,\;\omega x+ay,\;\kappa z)`,R`\nabla\times F=(0,0,2\omega),\;\;\nabla\cdot F=2a+\kappa`],
controls:[r('w',R`Rotación $\omega$`,-1.5,1.5,.05,.8),r('a','Expansión $a$',-1.5,1.5,.05,.3),r('k',R`Fuente vertical $\kappa$`,-1.5,1.5,.05,.4),r('R','Radio $R$',.4,2,.05,1.2),r('H','Semialtura $H$',.3,1.5,.05,.8),{id:'s',label:'Orientación',options:[[1,'Positiva'],[-1,'Invertida']],value:1},r('g','Ángulo recorrido (grados)',0,360,2,90,0),r('az','Girar vista',-180,180,2,35,0)],
cases:[['Solo rotación',{w:1,a:0,k:0}],['Solo expansión',{w:0,a:1,k:0}],['Solo fuente vertical',{w:0,a:0,k:1}]],anim:['g',0,360,4],delay:60,
calc:ci,
views:[{tab:'Campo y borde',xlab:'$x$',ylab:'$y$',legend:[[D,'campo'],[B,'borde'],[Z,'$F$'],[G,'tangente'],[A,'normal']],note:'Arrastra el punto ámbar para cambiar el radio y el blanco para recorrer el borde.',scene:(d,{w,a,R:q,g,s})=>{const t=s*g*Math.PI/180,x=q*Math.cos(t),y=q*Math.sin(t),F=(u,v)=>[-w*v+a*u,w*u+a*v];return{x:[-3,3],y:[-2.4,2.4],equal:true,handles:[{x:-q,y:0,c:A,drag:(u,v)=>({R:Math.hypot(u,v)})},{x,y,c:I,drag:(u,v)=>({g:(s*Math.atan2(v,u)*180/Math.PI+360)%360})}],draw:p=>{for(let u=-3;u<=3;u+=.6)for(let v=-2.4;v<=2.4;v+=.6){const z=F(u,v);p.line(u,v,u+z[0]*.14,v+z[1]*.14,D,{w:1.4});p.dot(u+z[0]*.14,v+z[1]*.14,D,2)}p.poly(loop(o=>[q*Math.cos(o),q*Math.sin(o)]),B);p.poly(loop(o=>[q*Math.cos(o*g/360*s),q*Math.sin(o*g/360*s)]),A,{w:4});const v=(z,col)=>{p.line(x,y,x+z[0]*.5,y+z[1]*.5,col,{w:3});p.dot(x+z[0]*.5,y+z[1]*.5,col,4)};v(F(x,y),Z);v([-s*Math.sin(t),s*Math.cos(t)],G);v([s*Math.cos(t),s*Math.sin(t)],A)}}}},
view3('Cilindro 3D',(p,h,d,{R:q,H,a,w,k,az,el})=>{cyl(p,h,q,H,az,el);for(let i=0;i<8;i++){const o=i*Math.PI/4,x=q*Math.cos(o),y=q*Math.sin(o);for(const z of[-H,0,H])p.arrow(...h([x,y,z]),...h([x+.25*(a*x-w*y),y+.25*(w*x+a*y),z+.25*k*z]),Z,{w:2,head:8})}},[[B,'cilindro'],[Z,'campo']]),
{tab:'Acumulado',xlab:'ángulo (grados)',ylab:'integral',legend:[[G,'circulación'],[A,'flujo plano']],scene:(d,p0)=>({x:[0,360],y:[-40,40],draw:p=>{const line=key=>p.poly(Array.from({length:73},(_,i)=>[i*5,ci({...p0,g:i*5})[key]]),key==='circ'?G:A);line('circ');line('flux');p.dot(p0.g,d.circ,G,6);p.dot(p0.g,d.flux,A,6)}})}],
values:d=>[[R`$\int F\cdot dr$`,f(d.circ,3)],[R`$\int F\cdot n\,ds$`,f(d.flux,3)],[R`$\oiint F\cdot n\,dS$`,f(d.closed,3)]],
msg:(d,{g})=>g>=360?'Vuelta completa: coincide con los teoremas de Stokes y de la divergencia.':'Completa la vuelta para obtener las integrales cerradas en el plano.',
quiz:[...Q(R`Con $\omega\ne0$ y $a=\kappa=0$…`,['hay circulación y los flujos son cero','solo hay flujo','todo es cero'],0,'El giro es tangente al borde.'),...Q(R`Con $a>0$ y $\omega=\kappa=0$…`,['circulación cero y flujos positivos','solo circulación','flujo negativo'],0,'El campo apunta hacia fuera.'),...Q(R`Con solo $\kappa>0$…`,['hay flujo cerrado, aunque el plano dé cero','todo es cero','hay circulación'],0,'El flujo sale por las tapas.')],
notes:['La vista plana corresponde a z = 0.']};
window.SIMS=S})();
(()=>{const E={"campos_integrales": {"q": [{"q": "Con ω distinto de cero y a=κ=0, ¿qué ocurre al completar el borde y cerrar el cilindro?", "choices": ["La circulación es cero y los dos flujos son positivos.", "La circulación no es cero; el flujo radial y el flujo cerrado se anulan.", "Las tres integrales son cero."], "predictionId": "rotation", "hints": ["Compara giro con la tangente y con la normal.", "El campo gira alrededor del eje; no empuja hacia fuera ni hacia arriba."]}, {"q": "Con a>0 y ω=κ=0, ¿qué balance queda?", "choices": ["Hay circulación, pero los flujos son cero.", "Circulación cero y flujo radial y cerrado positivos.", "El flujo plano es cero y el cerrado negativo."], "predictionId": "radial", "hints": ["El campo apunta hacia fuera en el plano.", "La componente tangencial desaparece; la normal recibe toda la expansión."]}, {"q": "Con κ>0 y ω=a=0, ¿qué ve cada representación?", "choices": ["La circulación y el flujo plano son cero; el cilindro tiene flujo positivo por sus tapas.", "Las tres integrales son cero.", "El plano tiene flujo positivo y el cilindro no tiene flujo."], "predictionId": "vertical", "hints": ["La vista superior omite la componente z.", "Suma el flujo de la tapa superior y la inferior con sus normales exteriores."]}], "t": ["Sigue el campo vectorial alrededor del borde y a través de un cilindro. La vista plana separa circulación y flujo radial; la vista tridimensional muestra cómo las fuentes laterales y verticales determinan el flujo total.", "La escala x/y es 1:1. En el punto móvil se dibujan F, la tangente orientada y la normal asociada a la orientación seleccionada.", "Las aproximaciones usan puntos medios sobre el arco y la superficie; el costo cuenta evaluaciones de F. El sentido invertido cambia el signo de la normal orientada.", "El teorema de Green se aplica a una región plana con frontera cerrada, positivamente orientada, y un campo con derivadas parciales continuas en una región abierta que la contiene. Stokes requiere una superficie suave y orientable, un campo $C^1$ en una vecindad y que la orientación del borde sea la inducida por la normal escogida. El teorema de divergencia requiere un sólido con frontera cerrada, orientable y por tramos suave, más un campo $C^1$ en una vecindad; la normal es exterior. Invertir orientación invierte las integrales orientadas de frontera, pero no cambia la hipótesis de regularidad.", "Min 0–3: pida predecir qué integral responde a giro, expansión radial y fuente vertical. Mantenga los resultados ocultos.", "Min 3–7: avance el punto sobre la circunferencia. Relacione F·t con circulación y F·n con flujo; compare la suma de frontera con el integrando local.", "Min 7–11: rote el cilindro, cambie ω, a y κ por separado y compare Stokes y divergencia. Insista en que cambiar el radio multiplica ambos balances por R².", "Min 11–15: invierta la orientación. Distinga el signo de una integral orientada de la convención de normal exterior; cierre con las hipótesis del teorema que se está usando.", "Errores esperados: confundir la magnitud de F con su componente tangencial o normal; afirmar que circulación y flujo tienen distinta potencia de R; suponer que una integral plana detecta una fuente vertical; olvidar que la orientación fija el signo."]}, "condicionamiento": {"q": [], "t": ["Observa cómo la casi dependencia de columnas amplifica perturbaciones de los datos en un sistema lineal."]}, "espectro_iterativo": {"q": [], "t": ["Observa la acción de una matriz simétrica sobre el círculo unitario. La circunferencia se transforma en una elipse y sus semiejes señalan las direcciones propias; la longitud con signo de cada semieje corresponde a su valor propio.", "La matriz se reconstruye como $A=Q\\Lambda Q^T$. Los vectores propios son las direcciones de los semiejes, aun cuando sus longitudes sean iguales."]}, "espectro_svd": {"q": [], "t": ["Observa la composición A=UΣVᵀ en cuatro etapas. Primero Vᵀ gira o refleja el círculo, luego Σ estira cada eje y finalmente U orienta la elipse. Compara los valores singulares con los autovalores de A: describen propiedades distintas."]}, "gauss_newton": {"q": [{"q": "Desde un inicio lejano, ¿qué diferencia observable esperas entre GN y LM?", "a": ["GN siempre reduce el costo en cada paso; LM no verifica el costo.", "LM prueba pasos amortiguados y ajusta μ; un paso aceptado reduce el costo, mientras GN puede necesitar control de paso.", "Los dos métodos son idénticos porque usan JᵀJ."], "right": 1, "hints": ["Compara la regla de aceptación del paso.", "LM aumenta μ si el paso no mejora el costo y lo reduce tras una mejora."]}, {"q": "Con una observación atípica grande, ¿cómo puede Huber afectar el ajuste?", "a": ["Reduce el peso de residuales grandes, limitando su influencia; L2 los eleva al cuadrado.", "Elimina automáticamente la observación.", "Cambia el modelo exponencial para pasar por el punto."], "right": 0, "hints": ["Huber cambia de crecimiento cuadrático a lineal para residuales grandes.", "El punto permanece en los datos; disminuye su peso relativo."]}, {"q": "Al observar solo un intervalo muy corto, ¿por qué puede volverse difícil estimar k?", "a": ["La columna ∂f/∂k cambia poco en el intervalo y se confunde con cambios de amplitud y asintota.", "El Jacobiano deja de existir.", "El parámetro k se vuelve exactamente cero por definición."], "right": 0, "hints": ["Mira la columna −at exp(−kt) del Jacobiano.", "En tiempos pequeños, sus valores son pequeños y poco variados."]}], "t": ["Ajusta y(t)=c+a e−kt a datos observados. Sigue iteraciones reales de Gauss–Newton y Levenberg–Marquardt; compara la curva, el patrón de residuos, el costo y el efecto de una observación atípica.", "Los datos son fijos y reproducibles. El parámetro de escala inicial separa cuánto se amortigua cada coordenada.", "Gauss–Newton resuelve (JᵀJ)Δ=−Jᵀr. LM añade μ diag(JᵀJ), acepta pasos que reducen el costo y ajusta μ según el resultado.", "En GN frente a LM, observe primero el inicio lejano: GN usa una aproximación local sin amortiguamiento; LM regula el paso y lo acepta solo si reduce el costo. Añada un dato atípico y compare L2 con Huber: el ajuste robusto debe reducir la influencia del punto sin eliminarlo. Acorte T: la columna de k en J pierde variación útil y k/c se vuelven menos identificables; revise valores singulares y gradiente antes de declarar convergencia."]}, "iteraciones_espectrales": {"q": [{"q": "La matriz tiene dos valores propios reales. ¿Cuál controla la dirección límite de las iteraciones?", "choices": ["El mayor valor algebraico, aunque su módulo sea menor.", "El valor propio de mayor módulo; al ser negativo, el vector puede cambiar de signo.", "El centro del primer disco de Gershgorin."], "predictionId": "negative-dominance", "hints": ["Compara los módulos de ambos valores propios.", "El signo afecta a la orientación entre pasos, pero no al tamaño del módulo."]}, {"q": "El vector inicial es ortogonal al autovector asociado al valor propio de mayor módulo. ¿Qué ocurre?", "choices": ["Aparece automáticamente una componente dominante por normalizar.", "La iteración permanece en la otra dirección propia.", "La iteración se detiene porque toda matriz diagonal es singular."], "predictionId": "missing-component", "hints": ["Observa que la matriz es diagonal y v₀ apunta al segundo eje.", "Multiplicar y normalizar conserva esa dirección; no crea una componente que vale cero."]}, {"q": "La matriz representa una rotación y un escalamiento. ¿Qué esperar de las direcciones normalizadas?", "choices": ["Convergencia a un vector propio real.", "Rotación persistente; el par propio dominante es complejo.", "Convergencia al centro de un disco de Gershgorin."], "predictionId": "complex-pair", "hints": ["Calcula el discriminante de la ecuación característica.", "Un discriminante negativo da un par conjugado, sin dirección propia real."]}], "t": ["Itera vk+1 = Avk/‖Avk‖. Observa por separado la dirección de los vectores y el espectro complejo. Los discos de Gershgorin acotan los valores propios; no garantizan por sí solos que una iteración converja.", "Entradas reales entre −3 y 3. Los cuatro retos usan matrices calculables exactamente para mostrar el papel del módulo, el vector inicial y los valores complejos.", "La orientación importa: si el valor propio dominante es negativo, el vector puede alternar de signo aunque la recta propia sea la misma.", "Los centros están en el eje real; los radios son las sumas de los valores absolutos fuera de la diagonal de cada fila.", "El residuo relativo se calcula como rₖ/(‖A‖F‖vₖ‖₂), donde rₖ = ‖Avₖ−ρₖvₖ‖₂. Conteo para una matriz densa 2 × 2: 4 multiplicaciones y 2 sumas por producto A·v; no incluye la normalización.", "Una garantía sencilla de convergencia requiere que exista un valor propio dominante único en módulo, |λ₁| > |λ₂|, y que el vector inicial tenga componente no nula en la dirección propia dominante. El cociente de módulos determina la tasa geométrica aproximada; un módulo dominante negativo cambia el signo entre iteraciones sin impedir la convergencia de la dirección.", "Si dos valores propios comparten el módulo dominante, la iteración puede oscilar entre direcciones y no seleccionar una única dirección límite. En matrices defectivas, los bloques de Jordan introducen factores polinómicos en k: la razón de convergencia puede dejar de ser la predicción geométrica simple. Los discos de Gershgorin encierran el espectro, pero solo una separación adecuada permite deducir dominancia; los discos, por sí solos, no prueban convergencia del método.", "Min 0–3: presente la pregunta del reto y solicite una predicción individual antes de revelar el espectro.", "Min 3–7: reproduzca el caso. Pida comparar el vector actual, el valor propio por módulo y el residuo.", "Min 7–11: pruebe el vector inicial ortogonal y el par complejo. Pregunte qué hipótesis del método dejó de cumplirse.", "Min 11–15: compare los valores propios con los discos de Gershgorin. Cierre distinguiendo “cota espectral” de “garantía de convergencia”.", "Errores esperados: elegir el mayor valor algebraico; creer que Gershgorin ordena los valores propios; interpretar el cambio de signo como divergencia; atribuir convergencia a un vector inicial sin componente en la dirección dominante."]}, "ortogonalizacion": {"q": [{"q": "Cuando ε se hace pequeño, ¿qué medida revela directamente si las columnas de Q dejaron de ser ortogonales?", "a": ["‖QᵀQ−I‖F, que mide esa propiedad directamente.", "Solo ‖A−QR‖F, porque ambos errores son equivalentes.", "El determinante, que mide por sí solo el error de redondeo."], "right": 0, "hints": ["Reconstrucción y ortogonalidad son propiedades distintas.", "Comprueba QᵀQ directamente en la tabla."]}, {"q": "¿Qué significa que ‖A−QR‖F/‖A‖F sea pequeño?", "a": ["Que Q es ortogonal con error necesariamente cero.", "Que los factores calculados reconstruyen A con poco error relativo.", "Que A está bien condicionada."], "right": 1, "hints": ["Es una medida de reconstrucción, no de sensibilidad.", "Revisa por separado ortogonalidad y condición."]}, {"q": "Si ε disminuye hacia cero, ¿qué ocurre con la matriz?", "a": ["Aumenta su determinante y mejora el condicionamiento.", "Se aproxima a pérdida de rango; sus columnas se hacen casi dependientes.", "Solo cambia la escala del dibujo."], "right": 1, "hints": ["det(A)=ε².", "Cerca de det(A)=0, pequeñas perturbaciones pueden tener gran efecto."]}], "t": ["Al acercar las columnas de una matriz a la dependencia lineal, Gram–Schmidt puede perder precisión. Compara Gram–Schmidt clásico, su variante modificada y Householder sobre la misma matriz. Distingue error de reconstrucción de pérdida de ortogonalidad.", "A = [[1, 1, 1], [1, 1+ε, 1], [1, 1, 1+ε]]. Al disminuir ε, det(A)=ε² se acerca a cero: las columnas se vuelven casi dependientes. El control logarítmico permite explorar varios órdenes de magnitud.", "Sigue una misma matriz en ambas visualizaciones. Si disminuye ε, observa por separado la condición de A, el residuo QR y la ortogonalidad de Q. ¿Qué propiedad se degrada primero en cada algoritmo?", "Pida distinguir exactitud de reconstrucción de calidad de la base calculada. Al disminuir ε, la matriz se vuelve mal condicionada. Compare GS clásico con MGS y Householder; los detalles dependen del redondeo IEEE-754, por lo que no hay un umbral universal. En ε=0, A pierde rango completo."]}, "pca": {"q": [], "t": ["Modifica la correlación y la dispersión y observa cómo PCA resume la variabilidad de una nube de datos."]}, "proyeccion": {"q": [{"q": "Si s cambia pero el plano col(A) no cambia, ¿qué afirmación es correcta?", "a": ["Cambian p y r porque la matriz cambia.", "p y r permanecen; los coeficientes c y el condicionamiento de la base pueden cambiar.", "La proyección pasa a ser la observación b."], "right": 1, "hints": ["Compara col(A) antes y después de la cizalla.", "La proyección depende del subespacio, no de la base elegida."]}, {"q": "Si b se mueve en la dirección normal del plano, ¿qué ocurre con la proyección?", "a": ["p permanece igual y cambia la distancia ‖r‖.", "p se mueve en la misma dirección normal.", "r deja de ser ortogonal al plano."], "right": 0, "hints": ["Descompón b=p+r.", "Sumar un múltiplo normal no cambia la componente en el plano."]}, {"q": "Si θ gira el plano manteniendo b fija, ¿qué debe cambiar?", "a": ["Solo los coeficientes; el plano permanece fijo.", "El plano y, en general, p y r.", "Nada: la proyección no depende del subespacio."], "right": 1, "hints": ["θ cambia la dirección w=(0,cosθ,sinθ).", "La proyección cambia cuando cambia col(A)."]}], "t": ["Proyecta una observación b∈ℝ³ sobre un plano de modelos. Gira el plano, cambia la base dentro del mismo plano y comprueba que la proyección geométrica permanece, aunque los coeficientes y el condicionamiento de A cambien.", "El control d suma d n a b, con n normal al plano. Arrastra el plano 3D con ratón o tacto; los botones de giro también admiten teclado.", "Al cambiar s, ¿por qué la proyección p no cambia mientras que los coeficientes c pueden variar mucho? Relaciona la respuesta con la transformación de coordenadas, las ecuaciones normales y el número de condición.", "Primero cambie la componente normal de b: el pie de proyección no debe moverse dentro del plano, pero el residuo sí. Después varíe s manteniendo θ y b: A cambia de base sin cambiar col(A), por eso p permanece mientras c cambia. Para cerrar, gire θ y explique que ahora sí cambia el subespacio y la proyección. Pida verificar Aᵀr=0 y la identidad pitagórica."]}, "proyecciones_ajuste": {"q": [], "t": ["Explora cómo un ajuste lineal resume datos y cómo los residuos describen la parte no explicada por el modelo."]}, "regularizacion": {"q": [], "t": ["Explora cómo el parámetro de Tikhonov controla la amplificación de componentes débilmente observadas.", "Cada punto corresponde a un λ; la curva muestra el costo del ajuste y la estabilidad."]}, "subespacios": {"q": [{"q": "En la configuración actual, ¿cuál es el rango de A?", "a": ["Rango 1: las columnas son dependientes.", "Rango 2: las columnas son independientes."], "hints": ["Compara la separación ε con cero.", "El rango uno corresponde a una sola dirección columna."]}, {"q": "En la configuración actual, ¿qué dimensión tiene N(A)?", "a": ["0: solo el vector cero.", "1: una recta en R²."], "hints": ["Usa rango(A)+dim N(A)=2.", "Si las columnas son dependientes, queda una dirección nula."]}, {"q": "¿Qué indica que σmín/σmáx sea muy pequeño?", "a": ["Las columnas son casi dependientes y la inversión amplifica perturbaciones.", "La matriz tiene necesariamente rango exacto 1.", "El espacio columna deja de estar en R³."], "right": 0, "hints": ["Compara valor singular pequeño con cero exacto.", "El número de condición es σmáx/σmín."]}], "t": ["Para una matriz A de 3×2, contrasta el espacio columna y el espacio fila con los espacios nulos de A y Aᵀ. El control reduce la separación entre columnas; una opción fuerza dependencia exacta para comparar rango uno y dos.", "Las columnas son u=(1,0,0) y v=(α,ε,ε/2). Al aproximar ε a cero, el espacio columna se aplana; en dependencia exacta, rango(A)=1.", "Un valor singular pequeño indica casi dependencia, no rango exactamente menor en aritmética real. Usa «Forzar dependencia exacta» para comparar la dimensión de los cuatro espacios en el caso singular.", "El espacio columna vive en R³; su ortogonal complementario es N(Aᵀ). El espacio fila y N(A) viven en R². Cambiar la base de columnas no altera el subespacio si se conserva el rango; hacer ε=0 provoca una pérdida exacta de rango en este ejemplo. No confundir un umbral numérico de rango con dependencia exacta matemática."]}},S=window.SIMS,esc=t=>t.replace(/\$/g,'');
for(const n in E){const s=S[n],{q,t}=E[n];if(!s)continue;
 const full=q.filter(o=>(o.a||o.choices)&&Number.isInteger(o.right));
 if(full.length)s.quiz=[...full.map(o=>({parts:[{q:esc(o.q),opts:(o.a||o.choices).map(esc)}],right:o.right,ok:esc((o.hints||[]).join(' '))})),...(full.length<q.length?s.quiz||[]:[])];
 q.forEach(o=>(o.hints||[]).forEach(h=>s.notes.push('Pista: '+esc(h))));
 t.forEach(x=>{if(!s.notes.includes(x))s.notes.push(esc(x))})}
const g=S.gauss_newton,fx=v=>v.toFixed(4),R='$\\|J^Tr\\|_\\infty$';
g.views.push({tab:'Historial',table:d=>[['Método','$k$','$a$','$k_{dec}$','$c$','Costo',R,'$\\mu$'],[['GN',d.gn],['LM',d.lm]].flatMap(([m,h])=>h.map((x,i)=>[m,String(i),...x.p.map(fx),fx(x.cost),x.grad.toExponential(2),m==='LM'?x.mu.toExponential(2):'—']))]},
{tab:'Jacobiano',table:(d,p)=>{const i=Math.min(Math.round(p.k),d.lm.length-1),[a,k]=d.lm[i].p;return[['$t$','$\\partial a$','$\\partial k$','$\\partial c$'],d.D0.map(q=>{const e=Math.exp(-k*q.t);return[fx(q.t),fx(e),fx(-a*q.t*e),'1']})]}})})();
(()=>{const S=window.SIMS,C='#f5b544',G='#4fd1a1',W='#e3e9f4',B='#5cc0ee';
const hook=(name,tab,fn,note)=>{const v=S[name].views[tab],f=v.scene;v.scene=(d,p,st)=>{const sc=f(d,p,st);sc.handles=[...(sc.handles||[]),...fn(d,p,st||{},sc)];return sc};v.note=note};
const nearest=(n,key,x,y,sx,sy)=>{let best=0,m=1e9;for(let i=0;i<=200;i++){const l=10**(-5+i/40),b=.08+n,t={x:1/(1+l),y:.08*b/(.0064+l)};t.res=Math.hypot(t.x-1,.08*t.y-b);t.nor=Math.hypot(t.x,t.y);const [u,v]=key(t),q=Math.hypot((u-x)/sx,(v-y)/sy);if(q<m){m=q;best=l}}return{l:best}};
hook('regularizacion',0,(d,{n})=>[{x:d.x,y:d.y,c:C,drag:(x,y)=>nearest(n,t=>[t.x,t.y],x,y,1.8,15)}],'Arrastra el punto ámbar por la trayectoria para cambiar $\\lambda$.');
hook('regularizacion',1,(d,{n})=>[{x:d.res,y:d.nor,c:C,drag:(x,y)=>nearest(n,t=>[t.res,t.nor],x,y,.65,8)}],'Arrastra el punto para recorrer la curva L.');
hook('espectro_svd',0,(d,{a,b,c,d:e,k})=>k<2.99?[]:[{x:a,y:c,c:C,drag:(x,y)=>({a:x,c:y})},{x:b,y:e,c:G,drag:(x,y)=>({b:x,d:y})}],'Lleva la etapa a 3 y arrastra las puntas de $Ae_1$ y $Ae_2$.');
S.espectro_svd.controls[0].value=3;
for(const i of[0,1])hook('ortogonalizacion',i,(d,{e})=>[{mode:'vx',x:e,y:-8,c:W,drag:x=>({e:x})}],'Arrastra la línea vertical para cambiar $\\varepsilon$.');
const tip=(az,v)=>{const c=Math.cos(az*Math.PI/180),s=Math.sin(az*Math.PI/180);return{c,s,X:c*v[0]-s*v[1],Y:.92*v[2]+.38*(s*v[0]+c*v[1])}};
hook('proyeccion',1,(d,{s})=>[{mode:'vx',x:s,y:0,c:W,drag:x=>({s:x})}],'Arrastra la línea vertical para cambiar $s$.');
/* mínimos cuadrados: deformar datos */
const s=S.proyecciones_ajuste,calc=s.calc;
s.controls.push({id:'u',label:'Herramienta',options:[[0,'Punto'],[1,'Colina'],[2,'Triángulo'],[3,'Meseta']],value:0},{id:'cmd',label:'Deformación',options:[[1,'Deshacer'],[2,'Restaurar datos']],value:0});
const zero=()=>Array(18).fill(0);
s.calc=(p,st={})=>{const d=calc(p),off=st.off||zero();const x=d.x,y=d.y.map((v,i)=>v+off[i]),av=v=>v.reduce((a,b)=>a+b,0)/18,xm=av(x),ym=av(y),m=x.reduce((a,u,i)=>a+(u-xm)*(y[i]-ym),0)/x.reduce((a,u)=>a+(u-xm)**2,0),b=ym-m*xm,e=y.map((v,i)=>v-m*x[i]-b),ss=e.reduce((a,v)=>a+v*v,0);return{x,y,e,m,b,rmse:Math.sqrt(ss/18),r2:1-ss/y.reduce((a,v)=>a+(v-ym)**2,0)}};
s.edit=(st,id,p)=>{if(id!=='cmd')return;st.hist||=[];if(p.cmd===1)st.off=st.hist.pop()||zero();if(p.cmd===2){st.hist.push(st.off||zero());st.off=zero()}p.cmd=0};
hook('proyecciones_ajuste',0,(d,p,st)=>d.x.map((u,i)=>({x:u,y:d.y[i],c:C,drag:(_,v)=>{st.off||=zero();st.hist||=[];const now=Date.now();if(now-(st.t||0)>400||st.i!==i)st.hist.push([...st.off]);st.t=now;st.i=i;const dy=v-d.y[i];st.off=st.off.map((o,j)=>{const q=Math.abs(j-i);return o+dy*[q?0:1,Math.exp(-q*q/4.5),Math.max(0,1-q/4),q<=2?1:0][p.u]});d.y=calc(p).y.map((z,j)=>z+st.off[j])}})),'Arrastra los datos. Elige una herramienta para mover uno o varios a la vez.');
})();
/* ───── manipulación directa: asas, datos y escalas ───── */
(()=>{const R=String.raw,S=window.SIMS,{num}=M,B='#5cc0ee',A='#f5b544',G='#4fd1a1',Z='#f58a9b',I='#e3e9f4',D='#8b9ab8';
const rad=Math.PI/180,clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),f=(v,n=3)=>v.toFixed(n);
const hook=(name,tab,fn,note)=>{const v=S[name].views[tab],g=v.scene;v.scene=(d,p,st)=>{const sc=g(d,p,st);fn(sc,d,p,st);return sc};if(note!==undefined)v.note=note};
const add=(sc,...h)=>{sc.handles=[...(sc.handles||[]),...h]};
const span=(vals,pad=.12,min=1)=>{let lo=Math.min(...vals),hi=Math.max(...vals);if(hi-lo<min){const m=(hi+lo)/2;lo=m-min/2;hi=m+min/2}const q=(hi-lo)*pad;return[lo-q,hi+q]};
/* proyección 3D y sus direcciones de pantalla */
const view=p=>{const c=Math.cos(p.az*rad),s=Math.sin(p.az*rad),el=(p.el??22)*rad,ce=Math.cos(el),se=Math.sin(el);
 const h=([x,y,z])=>[c*x-s*y,ce*z+se*(s*x+c*y)];return{h,right:[c,-s,0],up:[se*s,se*c,ce]}};
const solve2=(a,b,u,v)=>{const det=a[0]*b[1]-a[1]*b[0];return Math.abs(det)<.08?null:[(u*b[1]-v*b[0])/det,(a[0]*v-a[1]*u)/det]};

/* condicionamiento: se agarra el cruce, la recta 2 y la curva κ */
hook('condicionamiento',0,(sc,d,p)=>{const dl=p.d,e=p.e;add(sc,{x:0,y:(2+dl)/(1+e),c:A,drag:(_,y)=>y>.3?{e:(2+dl)/y-1}:{e:1}})},
 'La solución es el cruce. Arrastra el punto claro para cambiar $\\delta$ y el ámbar para inclinar la recta 2.');
hook('condicionamiento',1,(sc,d,p)=>add(sc,{mode:'vx',x:p.e,y:0,c:A,drag:x=>({e:x})}),'Arrastra la línea para recorrer la curva.');

/* Tikhonov: escalas que siguen a los datos */
const tik=(l,n)=>{const b=.08+n,x=1/(1+l),y=.08*b/(.0064+l);return{x,y,res:Math.hypot(x-1,.08*y-b),nor:Math.hypot(x,y),err:Math.hypot(x-1,y-1)}};
const all=n=>Array.from({length:201},(_,i)=>tik(10**(-5+i/40),n));
hook('regularizacion',0,(sc,d,p)=>{const q=all(p.n);sc.x=[-.15,1.35];sc.y=span([0,1,...q.map(t=>t.y),tik(0,p.n).y],.1,2);const s=tik(0,p.n);
 const old=sc.draw;sc.draw=g=>{old(g);g.text(R`\text{sin regularizar}`,s.x,s.y,D,'tag',-60,0)};add(sc,{x:s.x,y:s.y,c:Z,drag:(_,y)=>({n:.08*y-.08})})},
 'Arrastra el punto ámbar para cambiar $\\lambda$ y el rojo (solución sin regularizar) para cambiar el ruido.');
hook('regularizacion',1,(sc,d,p)=>{const q=all(p.n);sc.x=[0,Math.max(.2,...q.map(t=>t.res))*1.08];sc.y=[0,Math.max(1.5,...q.map(t=>t.nor))*1.1]});
hook('regularizacion',2,(sc,d,p)=>{const q=all(p.n);sc.y=[0,Math.max(1,...q.map(t=>t.err))*1.12];const set=x=>({l:10**x});
 add(sc,{mode:'vx',x:Math.log10(Math.max(p.l,1e-5)),y:0,c:A,drag:set})},'Arrastra la línea para cambiar $\\lambda$ y busca el error mínimo.');

/* PCA: mover puntos y probar una dirección propia */
{const s=S.pca,calc=s.calc,init=s.init;
s.init=st=>{init?.(st);st.off={};st.th=0};
s.calc=(p,st={})=>{const d=calc(p),off=st.off||{};if(!Object.keys(off).length)return d;
 const X0=d.X.map(([x,y],i)=>off[i]?[x+off[i][0],y+off[i][1]]:[x,y]),n=X0.length,mx=X0.reduce((t,q)=>t+q[0],0)/n,my=X0.reduce((t,q)=>t+q[1],0)/n;let a=0,b=0,c=0;const X=X0.map(([x,y])=>[x-mx,y-my]);
 for(const[x,y]of X){a+=x*x/(n-1);b+=x*y/(n-1);c+=y*y/(n-1)}const q=Math.hypot(a-c,2*b),l1=(a+c+q)/2,l2=(a+c-q)/2,t=.5*Math.atan2(2*b,a-c);return{X,l1,l2,v:[Math.cos(t),Math.sin(t)],rho:b/Math.sqrt(a*c)}};
const along=(d,th)=>{const c=Math.cos(th),s=Math.sin(th);return d.X.reduce((t,[x,y])=>t+(x*c+y*s)**2,0)/(d.X.length-1)};
const vals=s.values;s.values=(d,p,st)=>[...vals(d,p,st),[R`Varianza en tu dirección`,f(along(d,st?.th||0),4)]];
s.msg=(d,p,st)=>{const t=along(d,st?.th||0);return t>d.l1-.004?'Tu dirección ya es PC1: ninguna otra junta más varianza.':`Gira la línea punteada: su varianza $${f(t)}$ nunca pasa de $\\lambda_1=${f(d.l1)}$.`};
s.actions=[['Restaurar puntos',st=>{st.off={}}]];
hook('pca',0,(sc,d,p,st)=>{const th=st.th||0,c=Math.cos(th),sn=Math.sin(th),old=sc.draw;
 sc.draw=g=>{g.line(-2.6*c,-2.6*sn,2.6*c,2.6*sn,I,{w:1.6,dash:'6 5'});old(g)};
 add(sc,{x:2.3*c,y:2.3*sn,c:I,drag:(x,y)=>{st.th=Math.atan2(y,x)}});
 let i=-1,from;sc.brush={near:(x,y,px,ch)=>d.X.some(q=>Math.hypot(ch.g.sx(q[0])-px[0],ch.g.sy(q[1])-px[1])<14),
  start(x,y,px,ch){let best=14;i=-1;d.X.forEach((q,j)=>{const r=Math.hypot(ch.g.sx(q[0])-px[0],ch.g.sy(q[1])-px[1]);if(r<best){best=r;i=j}});if(i<0)return false;from=[x,y,...(st.off?.[i]||[0,0])];return true},
  move(x,y){st.off||={};st.off[i]=[from[2]+x-from[0],from[3]+y-from[1]]}}},
 'Arrastra cualquier punto y mira cómo giran los ejes. Gira la línea punteada para buscar la dirección de máxima varianza.');
s.views[0].legend.push([I,'tu dirección','dash'])}

/* mínimos cuadrados: datos deformables y recta propia */
{const s=S.proyecciones_ajuste,i=s.controls.findIndex(c=>c.id==='cmd');s.controls.splice(i,1);delete s.edit;
const zero=()=>Array(18).fill(0),init=s.init;
s.init=st=>{init?.(st);st.off=zero();st.hist=[];st.ml=[1,8]};
s.actions=[['↶ Deshacer',st=>{st.off=st.hist?.pop()||zero()}],['Restaurar datos',st=>{(st.hist||=[]).push(st.off||zero());st.off=zero()}]];
s.controls.push({id:'mine',label:'Mi recta',options:[[0,'Ocultar'],[1,'Probar']],value:0});
const sse=(d,m,b)=>d.x.reduce((t,u,j)=>t+(d.y[j]-m*u-b)**2,0),line=st=>{const[a,c]=st.ml||[1,8],m=(c-a)/8;return{a,c,m,b:a-.5*m}};
const vals=s.values;s.values=(d,p,st)=>{const v=vals(d,p,st);if(p.mine){const l=line(st);v.push([R`$\sum r_i^2$ mínima`,f(sse(d,d.m,d.b),3)],[R`$\sum r_i^2$ de tu recta`,f(sse(d,l.m,l.b),3)])}return v};
const msg=s.msg;s.msg=(d,p,st)=>{if(!p.mine)return msg(d,p,st);const l=line(st),x=sse(d,l.m,l.b)-sse(d,d.m,d.b);return x<.05?'Tu recta ya casi coincide con la de mínimos cuadrados.':`Tu recta acumula $${f(x,2)}$ más de error al cuadrado que la óptima. Ajusta sus extremos.`};
hook('proyecciones_ajuste',0,(sc,d,p,st)=>{if(!p.mine)return;const l=line(st),old=sc.draw;
 sc.draw=g=>{old(g);d.x.forEach((u,j)=>g.line(u+.07,d.y[j],u+.07,l.m*u+l.b,G,{w:1.6,dash:'3 3'}));g.fn(u=>l.m*u+l.b,G,{w:2.6})};
 sc.handles=[...[[.5,'0'],[8.5,'1']].map(([x,k])=>({x,y:k==='0'?l.a:l.c,c:G,drag:(_,y)=>{st.ml=[...(st.ml||[1,8])];st.ml[+k]=y}})),...(sc.handles||[])]},
 'Arrastra los datos con la herramienta elegida. Activa «Probar» en Mi recta e intenta ganarle a mínimos cuadrados.');
s.views[0].legend.push([G,'tu recta','dot']);
hook('proyecciones_ajuste',1,(sc,d,p,st)=>{sc.y=span([0,...d.e],.2,1.6);add(sc,...d.x.map((u,j)=>({x:u,y:d.e[j],c:Z,drag:(_,v)=>{st.off||=zero();st.hist||=[];const now=Date.now();if(now-(st.t||0)>400||st.i!==j)st.hist.push([...st.off]);st.t=now;st.i=j;const dy=v-d.e[j];st.off=st.off.map((o,k)=>{const q=Math.abs(k-j);return o+dy*[q?0:1,Math.exp(-q*q/4.5),Math.max(0,1-q/4),q<=2?1:0][p.u]});const n=s.calc(p,st);d.y=n.y;d.e=n.e}})))},
 'Arrastra un residuo: se mueve su dato y la recta se vuelve a ajustar.')}

/* valores propios: se agarran los dos ejes y el vector de prueba */
hook('espectro_iterativo',0,(sc,d,p)=>{const{c,s}=d,l=p.a,k=p.b,u=p.u*rad;
 const axis=(x,y,shift,key)=>{const t=((Math.atan2(y,x)/rad-shift)%180+180)%180,q=(t+shift)*rad;return{t,[key]:x*Math.cos(q)+y*Math.sin(q)}};
 sc.handles=[{x:l*c,y:l*s,c:A,drag:(x,y)=>Math.hypot(x,y)<.15?{a:0}:axis(x,y,0,'a')},{x:-k*s,y:k*c,c:G,drag:(x,y)=>Math.hypot(x,y)<.15?{b:0}:axis(x,y,90,'b')},{x:Math.cos(u),y:Math.sin(u),c:I,drag:(x,y)=>({u:(Math.atan2(y,x)/rad+360)%360})}]},
 'Arrastra las puntas $v_1$, $v_2$ (giran y estiran) y el vector $x$. Cuando $Ax$ queda alineado con $x$, es una dirección propia.');

/* potencias: columnas de A, discos y residuo */
hook('iteraciones_espectrales',0,(sc,d,p)=>{const{a,b,c,d:e}=p,L=Math.max(1.4,Math.abs(a),Math.abs(c),Math.abs(b),Math.abs(e))*1.15,old=sc.draw;sc.x=[-L,L];sc.y=[-L,L];
 sc.draw=g=>{for(const[x,y,n,q]of[[a,c,'Ae_1',B],[b,e,'Ae_2',G]]){g.arrow(0,0,x,y,q,{w:1.8,dash:'5 4'});g.text(n,x,y,q,'tag',14,-12)}old(g)};
 add(sc,{x:a,y:c,c:B,drag:(x,y)=>({a:x,c:y})},{x:b,y:e,c:G,drag:(x,y)=>({b:x,d:y})})},
 'Arrastra $v_0$ para elegir el inicio, o las puntas de $Ae_1$ y $Ae_2$ para cambiar la matriz.');
hook('iteraciones_espectrales',1,(sc,d,p)=>{const{a,b,c,d:e}=p,rb=Math.abs(b),rc=Math.abs(c),sb=Math.sign(b)||1,sc_=Math.sign(c)||1;
 sc.x=span([a-rb,a+rb,e-rc,e+rc,...d.l.map(z=>z[0])],.1,2);const H=Math.max(rb,rc,...d.l.map(z=>Math.abs(z[1])),.6)*1.2;sc.y=[-H,H];
 add(sc,{x:a,y:rb,c:I,drag:(_,y)=>({b:sb*Math.abs(y)})},{x:e,y:-rc,c:I,drag:(_,y)=>({c:sc_*Math.abs(y)})})},
 'Arrastra un centro (diagonal) o el borde de un disco (término fuera de la diagonal). Los discos no garantizan convergencia.');
hook('iteraciones_espectrales',2,(sc,d,p)=>add(sc,{mode:'vx',x:p.k,y:0,c:A,drag:x=>({k:x})}),'Arrastra la línea para recorrer las iteraciones.');

/* QR: lupa sobre columnas casi iguales */
S.ortogonalizacion.views[2].note='Las tres columnas casi coinciden cuando $\\varepsilon$ es pequeño: la lupa muestra en qué se diferencian. Arrastra la punta de $a_2$ y gira el fondo.';
hook('ortogonalizacion',2,(sc,d,p)=>{sc.x=[-2,2];sc.y=[-.9,2.4];const e0=p.e,e=10**p.e,{h}=view(p),old=sc.draw,tip=h([1,1+e,1]),dir=h([0,1,0]),len=Math.hypot(...dir)||1;
 sc.draw=g=>{old(g);if(e<.2){const o=h([1,1,1]);for(const[w,n,q]of[[[1,2,1],R`(a_2-a_1)/\varepsilon`,A],[[1,1,2],R`(a_3-a_1)/\varepsilon`,G]]){const t=h(w);g.arrow(...o,...t,q,{w:2.4,dash:'5 4'});g.text(n,t[0],t[1],q,'tag',46,-10)}}};
 add(sc,{x:tip[0],y:tip[1],c:A,drag:(u,v)=>({e:e0+((u-tip[0])*dir[0]+(v-tip[1])*dir[1])/len*6})})});

/* proyección: punta de b, base a2 e inclinación del plano */
const P=S.proyeccion;P.controls.slice(0,3).forEach(c=>{c.min=-3;c.max=3});
P.views[0].scene=(g=>(d,p,st)=>{const sc=g(d,p,st),{h,right,up}=view(p),x0=p.x,y0=p.y,z0=p.z,s0=p.s,t0=p.t,tb=h(d.b),ta=h(d.a2),w0=h(d.w.map(q=>2*q));
 const e1=h([1,0,0]);
 add(sc,{x:tb[0],y:tb[1],c:A,drag:(u,v)=>{const du=u-tb[0],dv=v-tb[1];return{x:x0+du*right[0]+dv*up[0],y:y0+du*right[1]+dv*up[1],z:z0+du*right[2]+dv*up[2]}}},
  {x:ta[0],y:ta[1],c:I,drag:(u,v)=>({s:s0+((u-ta[0])*e1[0]+(v-ta[1])*e1[1])/(e1[0]**2+e1[1]**2||1)})},
  {x:w0[0],y:w0[1],c:B,drag:(u,v)=>{let best=t0,m=1e9;for(let t=-80;t<=80;t++){const q=h([0,2*Math.cos(t*rad),2*Math.sin(t*rad)]),r=Math.hypot(q[0]-u,q[1]-v);if(r<m){m=r;best=t}}return{t:best}}});return sc})(P.views[0].scene);
P.views[0].note='Arrastra la punta de $b$, la de $a_2$ (cambia la base) o el borde azul (inclina el plano). Arrastra el fondo para girar.';

/* subespacios */
const Su=S.subespacios;
Su.views[0].legend=[[B,R`$\mathrm{Col}(A)$`],[Z,R`$N(A^T)$`],[A,'$u$'],[G,'$v$']];
const col0=Su.views[0].scene;Su.views[0].scene=(d,p,st)=>{const sc=col0(d,p,st),{h}=view(p),t=h(d.v),X=h([1,0,0]),Y=h([0,1,.5]),exact=p.x,q0=p.q;
 const old=sc.draw;sc.draw=g=>{old(g);if(d.rank<2){const n=h([0,1.3,1.3]);g.text(R`N(A^T)`,n[0],n[1],B,'tag')}};
 add(sc,{x:t[0],y:t[1],c:G,drag:(u,v)=>{const r=solve2(X,Y,u,v);if(!r)return{};return exact?{a:r[0]}:{a:r[0],q:r[1]>1e-12?Math.log10(r[1]):-12}}});return sc};
Su.views[0].note='Arrastra la punta de $v$: al bajarla hacia $u$ el plano se cierra sobre una recta. Arrastra el fondo para girar.';
const nA=(d,x,y)=>Math.hypot(x+d.v[0]*y,d.v[1]*y,d.v[2]*y),xs=st=>st.xv||[.4,.9];
Su.init=(i=>st=>{i?.(st);st.xv=[.4,.9]})(Su.init);
Su.views[1].legend=[[B,R`$\mathrm{Fil}(A)$`],[Z,R`$N(A)$`],[A,R`$\|Ax\|=1$`],[I,'$x$']];
Su.views[1].note='Arrastra $x$. La curva ámbar son los $x$ con $\\|Ax\\|=1$: se alarga cuando las columnas se vuelven dependientes. Arrastra el punto verde para cambiar $\\alpha$.';
Su.views[1].scene=(d,p,st)=>{const a=p.a,[x,y]=xs(st),two=d.rank===2;return{x:[-3,3],y:[-2.2,2.2],xlab:'$x_1$',ylab:'$x_2$',equal:true,
 handles:[{x,y,c:I,drag:(u,v)=>{st.xv=[u,v]}},{x:1,y:a,c:G,drag:(u,v)=>({a:v/Math.max(.2,u)})}],
 draw:g=>{if(two){g.rect(-30,-30,30,30,'#5cc0ee14');g.dot(0,0,Z,7);g.poly(Array.from({length:721},(_,i)=>{const t=i*rad/2,c=Math.cos(t),s=Math.sin(t),r=Math.min(40,1/nA(d,c,s));return[r*c,r*s]}),A)}
  else{g.line(-9,-9*a,9,9*a,B,{w:3});g.line(9*a,-9,-9*a,9,Z,{w:3});const k=1/(1+a*a);for(const s of[1,-1]){const cx=s*k,cy=s*a*k;g.line(cx+9*a,cy-9,cx-9*a,cy+9,A)}
   const t=(x+a*y)*k;g.line(0,0,t,a*t,B,{w:2,dash:'5 4'});g.line(t,a*t,x,y,Z,{w:2,dash:'5 4'})}
  g.line(1,-9,1,9,D,{w:1,dash:'2 6'});g.arrow(0,0,x,y,I,{w:2.6})}}};
const sv=Su.values;Su.values=(d,p,st)=>[...sv(d,p,st),[R`$\|Ax\|$`,num(nA(d,...xs(st||{})))]];

/* ajuste exponencial: los tres valores iniciales y todos los datos */
const gn=S.gauss_newton,gc=gn.calc,gi=gn.init;
gn.init=st=>{gi?.(st);st.off=Array(12).fill(0)};
gn.calc=(p,st={})=>gc(p,st.off);
gn.actions=[['Restaurar datos',st=>{st.off=Array(12).fill(0)}]];
hook('gauss_newton',0,(sc,d,p,st)=>{const{a,q,c,T}=p,init=t=>c+a*Math.exp(-q*t),t1=T*.3,old=sc.draw;
 sc.y=span([0,...d.D0.map(o=>o.y),a+c,init(T)],.1,3);
 sc.draw=g=>{g.fn(init,D,{dash:'3 5',w:1.6});old(g)};
 sc.handles=[sc.handles[0],{x:0,y:a+c,c:D,drag:(_,y)=>({a:y-c,k:0})},{x:t1,y:init(t1),c:D,drag:(_,y)=>({q:y>c+.02?clamp(-Math.log((y-c)/a)/t1,.05,2.9):2.9,k:0})},{x:T,y:init(T),c:D,drag:(_,y)=>({c:y-a*Math.exp(-q*T),k:0})}];
 let i=-1,o0,y0;const near=(px,ch)=>d.D0.findIndex((o,j)=>j!==8&&Math.hypot(ch.g.sx(o.t)-px[0],ch.g.sy(o.y)-px[1])<14);
 sc.brush={near:(x,y,px,ch)=>near(px,ch)>=0,start(x,y,px,ch){i=near(px,ch);if(i<0)return false;st.off||=Array(12).fill(0);o0=st.off[i];y0=y;return true},move(x,y){st.off[i]=o0+y-y0}}},
 'Curva gris: valores iniciales. Arrastra sus tres puntos grises, el dato rojo o cualquier otro dato.');
gn.views[0].legend.push([D,'inicio','dash']);
hook('gauss_newton',1,(sc,d,p)=>{const r=h=>{const x=h[Math.min(Math.round(p.k),h.length-1)].p;return d.D0.map(o=>x[2]+x[0]*Math.exp(-x[1]*o.t)-o.y)};sc.y=span([0,...r(d.gn),...r(d.lm)],.15,.2)});
hook('gauss_newton',2,(sc,d,p)=>{const n=Math.max(d.gn.length,d.lm.length),all=[...d.gn,...d.lm].map(s=>Math.log10(Math.max(s.cost,1e-17)));sc.x=[0,Math.max(5,n)];sc.y=span(all,.12,.5);add(sc,{mode:'vx',x:p.k,y:0,c:A,drag:x=>({k:x})})},
 'Arrastra la línea vertical para recorrer las iteraciones.');

/* circulación y flujo */
const C=S.campos_integrales;
C.views[0].scene=(d,p)=>{const{w,a,R:q,g:ang,s}=p,t=s*ang*rad,x=q*Math.cos(t),y=q*Math.sin(t),F=(u,v)=>[-w*v+a*u,w*u+a*v];
 return{x:[-3,3],y:[-2.4,2.4],equal:true,handles:[{x:-q,y:0,c:A,drag:(u,v)=>({R:Math.hypot(u,v)})},{x,y,c:I,drag:(u,v)=>({g:(s*Math.atan2(v,u)/rad+360)%360})},{x:-2.4+F(-2.4,1.8)[0]*.14,y:1.8+F(-2.4,1.8)[1]*.14,c:D,drag:(u,v)=>{const dx=(u+2.4)/.14,dy=(v-1.8)/.14,n=2.4**2+1.8**2;return{a:(-2.4*dx+1.8*dy)/n,w:(-1.8*dx-2.4*dy)/n}}}],
 draw:o=>{for(let u=-3;u<=3.01;u+=.6)for(let v=-2.4;v<=2.41;v+=.6){const z=F(u,v);o.arrow(u,v,u+z[0]*.14,v+z[1]*.14,D,{w:1.4,head:6})}
  o.poly(Array.from({length:121},(_,i)=>[q*Math.cos(i*3*rad),q*Math.sin(i*3*rad)]),B);o.poly(Array.from({length:121},(_,i)=>{const h=i/120*ang*s*rad;return[q*Math.cos(h),q*Math.sin(h)]}),A,{w:4});
  for(const[z,col]of[[F(x,y),Z],[[-s*Math.sin(t),s*Math.cos(t)],G],[[s*Math.cos(t),s*Math.sin(t)],A]])o.arrow(x,y,x+z[0]*.5,y+z[1]*.5,col,{w:3})}}};
C.views[0].note='Arrastra el punto ámbar (radio), el claro (recorre el borde) o la flecha gris de arriba a la izquierda (cambia todo el campo).';
C.views[1].scene=(g=>(d,p,st)=>{const sc=g(d,p,st),{h}=view(p),H=p.H,t=h([p.R,0,H]),X=h([1,0,0]),Zz=h([0,0,1]);
 add(sc,{x:t[0],y:t[1],c:A,drag:(u,v)=>{const r=solve2(X,Zz,u,v);return r?{R:Math.abs(r[0]),H:Math.abs(r[1])}:{H:Math.abs(v)}}});return sc})(C.views[1].scene);
C.views[1].note='Arrastra el punto del borde superior para cambiar radio y altura. Arrastra el fondo para girar.';
hook('campos_integrales',2,(sc,d,p)=>{const A0=p.R*p.R*2*Math.PI;sc.y=span([0,A0*p.w*p.s,A0*p.a*p.s],.15,1);add(sc,{mode:'vx',x:p.g,y:0,c:I,drag:x=>({g:x})})},'Arrastra la línea vertical para recorrer el borde.');
})();
(()=>{const R=String.raw;
const P=[
['A=Q\\Lambda Q^T',R`A=Q\Lambda Q^T`],['A=UΣVᵀ',R`A=U\Sigma V^T`],['b=p+r',`b=p+r`],['w=(0,cosθ,sinθ)',R`w=(0,\cos\theta,\sin\theta)`],['b∈ℝ³',R`b\in\mathbb R^3`],['col(A)',R`\mathrm{col}(A)`],['Col(A)',R`\mathrm{Col}(A)`],['d n a b',`dn\\text{ a }b`],['‖r‖',R`\|r\|`],['10⁻¹⁷','10^{-17}'],['10⁻¹⁰','10^{-10}'],['QᵀQ',`Q^TQ`],
['det(A)=ε²',R`\det A=\varepsilon^2`],['det(A)=0',R`\det A=0`],['A = [[1, 1, 1], [1, 1+ε, 1], [1, 1, 1+ε]]',R`A=\begin{bmatrix}1&1&1\\1&1+\varepsilon&1\\1&1&1+\varepsilon\end{bmatrix}`],['‖QᵀQ−I‖F',R`\|Q^TQ-I\|_F`],['‖A−QR‖F/‖A‖F',R`\|A-QR\|_F/\|A\|_F`],['‖A−QR‖F',R`\|A-QR\|_F`],
['rango(A)+dim N(A)=2',R`\mathrm{rango}(A)+\dim N(A)=2`],['rango(A)=1',R`\mathrm{rango}(A)=1`],['σmín/σmáx',R`\sigma_{\min}/\sigma_{\max}`],['σmáx/σmín',R`\sigma_{\max}/\sigma_{\min}`],['u=(1,0,0)',`u=(1,0,0)`],['v=(α,ε,ε/2)',R`v=(\alpha,\varepsilon,\varepsilon/2)`],['3×2',R`3\times2`],['2 × 2',R`2\times2`],['N(Aᵀ)',`N(A^T)`],['N(A)',`N(A)`],['Aᵀ',`A^T`],['ℝ³',R`\mathbb R^3`],['ℝ²',R`\mathbb R^2`],['ε=0',R`\varepsilon=0`],
['vk+1 = Avk/‖Avk‖',R`v_{k+1}=Av_k/\|Av_k\|`],['rₖ/(‖A‖F‖vₖ‖₂)',R`r_k/(\|A\|_F\|v_k\|_2)`],['rₖ = ‖Avₖ−ρₖvₖ‖₂',R`r_k=\|Av_k-\rho_kv_k\|_2`],['A·v',R`Av`],['|λ₁| > |λ₂|',R`|\lambda_1|>|\lambda_2|`],['−3 y 3',`-3\\text{ y }3`],['v₀','v_0'],
['y(t)=c+a e−kt',`y(t)=c+ae^{-kt}`],['(JᵀJ)Δ=−Jᵀr',R`(J^TJ)\Delta=-J^Tr`],['μ diag(JᵀJ)',R`\mu\,\mathrm{diag}(J^TJ)`],['JᵀJ','J^TJ'],['−at exp(−kt)',`-ate^{-kt}`],['∂f/∂k',R`\partial f/\partial k`],['F·t',R`F\cdot t`],['F·n',R`F\cdot n`],['R²','R^2'],['z = 0','z=0'],
['Vᵀ','V^T'],['Σ',R`\Sigma`],['λ',R`\lambda`],['μ',R`\mu`],['ε',R`\varepsilon`],['θ',R`\theta`],['ω',R`\omega`],['κ',R`\kappa`],['α',R`\alpha`],['n−1','n-1']];
const M=new Map(P),re=new RegExp([...M.keys()].sort((a,b)=>b.length-a.length).map(k=>k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|'),'g');
const EXTRA=[[/Las aproximaciones usan puntos medios[^.]*\.\s*/,''],[/; revise valores singulares y gradiente antes de/,'; revise el gradiente antes de'],[/antes de revelar el espectro/,'antes de abrir la pestaña de discos'],[/\s*Mantenga los resultados ocultos\./,''],['A^Tr=0','A^Tr=0'],['AᵀR','AᵀR'],['Aᵀr=0','$A^Tr=0$'],['R³','$\\mathbb R^3$'],['R²;','$\\mathbb R^2$;'],['R². ','$\\mathbb R^2$. ']];
const fix=t=>EXTRA.reduce((u,[a,b])=>u.replace(a,()=>b),t).replace('«Forzar dependencia exacta»','«Dependencia exacta»').replace('Los cuatro retos usan','Los casos predefinidos usan').replace('Arrastra el plano 3D con ratón o tacto; los botones de giro también admiten teclado.','Usa «Girar vista» para ver el plano desde otro ángulo.');
const tex=t=>fix(t).split(/(\$[^$]*\$)/).map((s,i)=>i%2?s:s.replace(re,k=>'$'+M.get(k)+'$')).join('');
for(const s of Object.values(window.SIMS)){s.short=tex(s.short);(s.views||[]).forEach(v=>{v.tab=tex(v.tab);(v.legend||[]).forEach(l=>l[1]=tex(l[1]))});(s.cases||[]).forEach(c=>c[0]=tex(c[0]));s.controls.forEach(c=>(c.options||[]).forEach(o=>o[1]=tex(o[1])));if(s.views)s.views.forEach(v=>{if(v.legend)v.legend.forEach(l=>{if(l[1]==='u'||l[1]==='v')l[1]='$'+l[1]+'$'})})}
for(const s of Object.values(window.SIMS)){s.notes=s.notes.map(tex);(s.quiz||[]).forEach(q=>{q.ok=tex(q.ok);q.parts.forEach(p=>{p.q=tex(p.q);p.opts=p.opts.map(tex)})})}})();

(()=>{const s=window.SIMS.espectro_svd,v=s.values;s.values=(d,p)=>{const t=p.a+p.d,q=t*t-4*d.det,h=Math.sqrt(Math.abs(q))/2,m=t/2,ev=q>=0?(m+h).toFixed(3)+', '+(m-h).toFixed(3):m.toFixed(3)+'\\pm '+h.toFixed(3)+'i';
const rec=Math.hypot(...[[p.a,0,0],[p.b,0,1],[p.c,1,0],[p.d,1,1]].map(([x,i,j])=>x-d.s1*d.u1[i]*d.v1[j]-d.s2*d.u2[i]*d.v2[j]));
return[...v(d,p),['Autovalores de $A$',ev],['$\\|A-U\\Sigma V^T\\|_F$',rec.toExponential(2)]]}})();
;(()=>{const S=window.SIMS;
/* ───── mapas de calor ───── */
{const R=String.raw,soft='rgba(255,255,255,.45)';
const under=(name,tab,paint)=>{const v=S[name].views[tab];if(!v)throw new Error(name+' '+tab);const sc0=v.scene;v.scene=(d,p,st)=>{const sc=sc0.call(v,d,p,st),dr=sc.draw;sc.draw=a=>{paint(a,d,p);dr.call(sc,a)};return sc}};
under('regularizacion',0,(a,d,p)=>{const J=(x,y)=>(x-1)**2+(.08*y-.08-p.n)**2+p.l*(x*x+y*y),m=J(d.x,d.y);a.heat(J,{scale:'sqrt',name:'$J_\\lambda$',cut:.97,op:.66});a.contour(J,[m*1.3+.002,m*2.5+.01,m*5+.04,m*10+.12,m*20+.3],soft)});
under('condicionamiento',0,(a,d,p)=>a.heat((x,y)=>Math.hypot(x+y-2,x+(1+p.e)*y-2-p.d),{scale:'sqrt',name:'$\\|r\\|$',op:.55}));
under('subespacios',1,(a,d,p)=>{const F=(x,y)=>Math.hypot(x+d.v[0]*y,d.v[1]*y,d.v[2]*y);if(d.rank===2)a.heat(F,{name:'$\\|Ax\\|$',op:.6})});
}
})();
;(()=>{const g=window.SIMS.gauss_newton,v=g.views.find(v=>v.tab==='Residuos'),sc0=v.scene;
v.scene=(d,p,st)=>{const sc=sc0(d,p,st),k=Math.min(Math.round(p.k),d.gn.length-1),q=d.gn[k].p;if(!st.off||!st.off.some(o=>o))st.ry=null;if(st.ry)sc.y=st.ry;
 sc.handles=d.D0.map((o,i)=>{const r=q[2]+q[0]*Math.exp(-q[1]*o.t)-o.y;return{x:o.t,y:r,c:'#f5b544',drag:(_,y)=>{st.off||=Array(12).fill(0);st.ry||=[Math.min(sc.y[0],-2),Math.max(sc.y[1],2)];st.off[i]-=y-r}}});return sc};
v.note='Arrastra un residuo: cambia ese dato y el ajuste responde.'})();
