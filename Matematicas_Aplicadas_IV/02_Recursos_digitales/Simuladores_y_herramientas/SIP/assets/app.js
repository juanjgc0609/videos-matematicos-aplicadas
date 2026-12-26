/* Armazón común: panel, vistas, arrastre, animación, preguntas y laboratorio de curvas. */
(()=>{
const{Chart,T,K,num}=M,name=document.body.dataset.sim,sim=SIMS[name],ORDER=Object.keys(SIMS);
const SEQ=window.SIP_ORDER||Object.keys(SIMS);
const el=(t,c,h,par)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;if(par)par.append(e);return e};
const btn=(par,h,fn,c)=>{const b=el('button',c,h,par);b.type='button';b.onclick=fn;return b};
/* valores de los simuladores → LaTeX */
const tex=s=>{s=String(s);if(s.includes('$'))return T(s);if(/^(?!x\^)[A-Za-zÁÉÍÓÚáéíóú¿]{2}/.test(s)&&!/^NaN/.test(s))return s;
 return K(s.replace(/NaN/g,'\\text{no definido}').replace(/Infinity|∞/g,'\\infty').replace(/—/g,'\\text{—}').replace(/\(cota ([^)]*)\)/,'\\;(\\text{cota }$1)').replace(/(-?[\d.]+)e([+-]?\d+)/g,(m,a,b)=>`${a}\\times10^{${+b}}`).replace(/ (kWh|kW|min|m)$/,'\\ \\text{$1}'))};

/* ───── estructura ───── */
const P={},st={};sim.controls.forEach(c=>P[c.id]=c.value);sim.init?.(st);
const i0=SEQ.indexOf(name),link=(k,t)=>SEQ[k]?`<a href="${SEQ[k]}/index.html" title="${SIMS[SEQ[k]].title}">${t}</a>`:'';
el('header','top',`<a href="index.html">‹ Simuladores</a><h1>${sim.title}</h1><p>${document.body.dataset.owner ? document.body.dataset.owner + " · " : ""}${T(sim.short)}</p><nav>${link(i0-1,'‹ Anterior')}${link(i0+1,'Siguiente ›')}</nav>`,document.body);
const board=el('main','board',null,document.body),stage=el('section','stage',null,board),side=el('aside','side',null,board);
const view=el('div','view',null,stage),vhead=el('div','vhead',null,view),vtabs=el('div','tabs',null,vhead),tools=el('div','tools',null,vhead),cap=el('div','cap',null,view),panes=el('div','panes',null,view),bar=el('div','bar',null,view),values=el('div','values',null,stage);
vtabs.setAttribute('role','tablist');values.setAttribute('aria-live','polite');
const stabs=el('div','tabs',null,side),spanes=el('div','panes',null,side);
const[pEx,pQ,pN]=['Explorar','Pregunta','Notas'].map(()=>el('section','pane',null,spanes));
const sbtn=['Explorar','Pregunta','Notas'].map((t,i)=>btn(stabs,t,()=>openSide(i)));
function openSide(i){sbtn.forEach((b,j)=>{b.setAttribute('aria-selected',i===j);if(i===j)b.classList.remove('dot')});[pEx,pQ,pN].forEach((p,j)=>p.classList.toggle('on',i===j))}

/* ───── panel Explorar ───── */
el('div','eq',sim.eq.map(e=>katex.renderToString(e,{displayMode:true,throwOnError:false})).join(''),pEx);
const simBox=el('div',null,null,pEx),labBox=el('div',null,null,pEx),now=el('div','now',null,pEx);
const casesBox=el('div','cases',null,simBox),widgets={};
(sim.cases||[]).forEach(([label,set])=>{const b=btn(casesBox,T(label),()=>{stop();resetViews();apply(set,true);casesBox.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))});b.setAttribute('aria-pressed','false')});
const unpress=()=>casesBox.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed','false'));
function slider(par,label,min,max,step,value,oninput){const box=el('div','control',null,par),head=el('label',null,`<span>${T(label)}</span><output></output>`,box),i=el('input',null,null,box);i.type='range';i.min=min;i.max=max;i.step=step;i.value=value;i.setAttribute('aria-label',label.replace(/\$|\\/g,''));i.oninput=()=>oninput(+i.value);return{i,out:head.querySelector('output')}}
sim.controls.forEach(c=>{if(c.options){const box=el('div','control',`<label><span>${T(c.label)}</span></label>`,simBox),g=el('div','seg',null,box);g.dataset.id=c.id;
  widgets[c.id]={c,buttons:c.options.map(([v,l])=>{const b=btn(g,T(l),()=>{stop();unpress();apply({[c.id]:v},true)});b.dataset.v=v;return[v,b]})}}
 else{const w=slider(simBox,c.label,c.min,c.max,c.step,c.value,v=>{stop();unpress();apply({[c.id]:v},true)});w.i.dataset.id=c.id;widgets[c.id]={c,...w}}});
if(sim.actions){const row=el('div','row actions',null,simBox);sim.actions.forEach(([l,fn])=>btn(row,T(l),()=>{stop();unpress();fn(st,P);update()}))}
if(sim.controls.length>=6)simBox.classList.add('dense');
function sync(){for(const{c,i,out,buttons}of Object.values(widgets)){if(buttons)buttons.forEach(([v,b])=>b.setAttribute('aria-pressed',v===P[c.id]));else{i.parentElement.hidden=!!c.show&&!c.show(P);if(+i.value!==P[c.id])i.value=P[c.id];out.innerHTML=K(String(c.fmt(P[c.id])))}}}
/* cambia parámetros: ajusta al rango y al paso de cada control */
function apply(obj,edit){for(let[id,v]of Object.entries(obj||{})){const c=widgets[id]?.c;if(!c)continue;
  if(c.options){const o=c.options.find(o=>o[0]==v);if(!o)continue;v=o[0]}else if(edit!=='raw'){if(!Number.isFinite(+v))continue;const dec=(String(c.step).split('.')[1]||'').length;v=Math.min(c.max,Math.max(c.min,+(c.min+Math.round((v-c.min)/c.step)*c.step).toFixed(dec)))}
  const changed=P[id]!==v;P[id]=v;if(edit===true&&(changed||obj===P))sim.edit?.(st,id,P)}update()}

/* ───── vistas ───── */
let cur=0;const views=sim.views.map((v,i)=>{const pane=el('section','pane',null,panes),o={v,pane,i};
 if(v.lab){pane.classList.add('lab');o.lab=v.lab==='ode'?odeLab(pane):makeLab(v.lab,pane)}else if(v.table)pane.classList.add('tablepane');else if(v.canvas){const c=el('canvas','scene',null,pane);o.cv=c;new ResizeObserver(()=>paint(o)).observe(pane);let on=false;const at=e=>{const r=c.getBoundingClientRect();stop();apply(v.drag((e.clientX-r.left)/r.width,(e.clientY-r.top)/r.height,P),true)};if(v.drag){c.style.cursor='grab';c.style.touchAction='none';c.onpointerdown=e=>{on=true;c.setPointerCapture(e.pointerId);at(e)};c.onpointermove=e=>on&&at(e);c.onpointerup=c.onpointercancel=()=>on=false}}else{const c=el('div','chart',null,pane);o.chart=new Chart(c)}
 o.tab=btn(vtabs,T(v.tab),()=>show(i));return o});
function paint(o){const c=o.cv,w=c.parentNode.clientWidth,h=c.parentNode.clientHeight,k=devicePixelRatio||1;if(w<40||h<40)return;c.width=w*k;c.height=h*k;c.style.width=w+'px';c.style.height=h+'px';const g=c.getContext('2d');g.scale(k,k);o.v.canvas(g,w,h,sim.calc(P,st),P)}
function resetViews(){views.forEach(o=>{if(o.chart)o.chart.user=null})}
function show(i){cur=i;const o=views[i];views.forEach(x=>{x.pane.classList.toggle('on',x===o);x.tab.setAttribute('aria-selected',x===o)});
 const lab=!!o.lab;simBox.hidden=lab;labBox.hidden=!lab;pEx.querySelector('.eq').hidden=false;bar.hidden=lab||!(sim.step||sim.anim);values.dataset.lab=lab;if(lab){stop();[...labBox.children].forEach(c=>c.hidden=c!==o.lab.box)}
 tools.innerHTML='';
 if(!o.v.table&&!o.v.canvas){const charts=lab?o.lab.charts:[o.chart];
  if(sim.follow&&!lab){const f=btn(tools,'Seguir',()=>{st.follow=!st.follow;f.setAttribute('aria-pressed',st.follow);o.chart.user=null;update()},'follow');f.setAttribute('aria-pressed',!!st.follow);f.title='La ventana persigue lo que estás calculando'}
  btn(tools,K('+'),()=>charts.forEach(c=>c.zoom(.7))).title='Acercar';btn(tools,K('-'),()=>charts.forEach(c=>c.zoom(1.4))).title='Alejar';btn(tools,'⟲',()=>charts.forEach(c=>c.reset())).title='Vista inicial (o doble clic)'}
 const keys=(o.v.legend||o.lab?.legend||[]).map(([c,l,k])=>`<span><i class="${k||''}" style="--k:${c}"></i>${T(l)}</span>`).join('');
 cap.innerHTML=o.v.table?'':`<p>${T(o.v.note||o.lab?.note||'')}</p><div class="keys">${keys}</div>`;
 update()}
st.follow=false;

/* ───── cálculo y dibujo ───── */
function update(){const d=sim.calc(P,st),o=views[cur];sync();
 const G_=window.GUIA?.[name];if(G_?.el&&!G_.done&&!labBox.offsetParent){let ok=false;try{ok=!!G_.ok(P,d,st)}catch{}if(ok){G_.done=true;G_.el.classList.add('ok');G_.el.querySelector('i').textContent='★'}}
 let vals,msg;
 if(o.lab){o.lab.draw();vals=o.lab.values();msg=o.lab.msg()}else{vals=sim.values(d,P,st);msg=sim.msg(d,P,st);
  if(o.v.canvas)paint(o);else if(o.v.table){const[head,rows]=o.v.table(d,P,st);o.pane.innerHTML=rows.length?`<table><thead><tr>${head.map(h=>`<th>${T(h)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(c=>`<td data-v="${c.replace(/"/g,'&quot;')}">${tex(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`:`<p class="empty">${name==='convergencia_error'?'Responde la pregunta para ver los datos.':'Todavía no hay filas. Usa el botón de paso o sube las iteraciones.'}</p>`}
  else{const sc=o.v.scene(d,P,st);sc.ylab??=o.v.ylab;sc.xlab??=o.v.xlab;sc.handles?.forEach(h=>{const f=h.drag;h.drag=(x,y)=>{stop();unpress();const r=f(x,y);r===undefined?update():apply(r,true)}});o.chart.follows=!!(sim.follow&&st.follow);if(sc.brush){const br=sc.brush,mv=br.move;sc.brush={...br,start:(...a)=>{const ok=br.start(...a);if(ok){stop();unpress()}return ok},move:(x,y)=>{mv(x,y);update()}}}
  M.usedHeat=false;o.chart.set(sc);let hb=tools.querySelector('.colores');if(M.usedHeat&&!hb){hb=btn(tools,'Colores',()=>{M.noHeat=!M.noHeat;update()},'colores');hb.title='Mostrar u ocultar el mapa de calor'}hb?.setAttribute('aria-pressed',!M.noHeat)}}
 values.innerHTML=vals.map(([l,v])=>`<div><span>${T(l)}</span><strong data-v="${v.replace(/"/g,'&quot;')}">${tex(v)}</strong></div>`).join('');values.dataset.n=vals.length;
 now.innerHTML=T(msg);
 liveNote.innerHTML=now.innerHTML}

/* ───── animación ───── */
let timer=null,playBtn=null,noteEl=null,noteT=null;
function notice(t){clearTimeout(noteT);noteEl??=el('span','notice',null,bar);noteEl.innerHTML=t?T(t):'';noteEl.setAttribute('role','status');if(t)noteT=setTimeout(()=>noteEl.innerHTML='',6000)}
function tick(){if(sim.step){const next=sim.step(P,st,sim.calc(P,st));if(next===false)return false;apply(next,'raw');return true}
 const[id,from,to,by]=sim.anim,up=by>0,ended=()=>up?P[id]>=to-1e-9:P[id]<=to+1e-9;if(ended())return false;
 /* salta los valores que no cambiarían nada en pantalla */
 const look=()=>JSON.stringify(sim.values(sim.calc(P,st),P,st)),before=look();do apply({[id]:up?Math.min(to,P[id]+by):Math.max(to,P[id]+by)},true);while(!ended()&&look()===before);return true}
function stop(){clearTimeout(timer);timer=null;if(playBtn)playBtn.textContent='▶ Animar'}
/* Animar parte de donde esté el usuario; si desde ahí ya no queda recorrido, rebobina */
function play(){if(timer){stop();return}unpress();notice('');
 const why=sim.blocked?.(P,st,sim.calc(P,st));if(why){notice(why);return}
 if(sim.anim){const[id,from,to,by]=sim.anim;if((by>0?P[id]>=to-1e-9:P[id]<=to+1e-9)||sim.done?.(P,st,sim.calc(P,st)))apply({[id]:from},true)}
 else if(sim.step(P,{...st,h:st.h&&[...st.h],trail:st.trail&&[...st.trail]},sim.calc(P,st))===false){const r=sim.rewind?.(st,P);if(r)apply(r,'raw')}
 const delay=()=>typeof sim.delay==='function'?sim.delay(P):sim.delay||380;
 const loop=()=>{if(!tick())return stop();timer=setTimeout(loop,delay())};timer=setTimeout(loop,120);playBtn.textContent='❚❚ Pausa'}
if(sim.step||sim.anim){btn(bar,'⟲ Reiniciar',()=>{stop();resetViews();unpress();const r=sim.restart?.(st);if(r)apply(r,false);else{sim.controls.forEach(c=>P[c.id]=c.value);if(!sim.restart)sim.init?.(st);apply(P,false)}});
 playBtn=btn(bar,'▶ Animar',play,'primary');btn(bar,sim.stepName||'Paso ›',()=>{stop();unpress();notice('');const why=sim.blocked?.(P,st,sim.calc(P,st))||(tick()?'':'Ya llegó hasta el final. Animar vuelve a empezar.');if(why)notice(why)})}

/* ───── laboratorio: moldear la curva con el dedo ───── */
function odeLab(pane){const R=String.raw,L=makeLab('deriv',pane),[top,low]=L.charts,base=L.draw,F=L.F;let y0=1;
 top.onwindow=low.onwindow=null;L.box.querySelector('.control').hidden=true;
 const sol=s=>{const o=[[0,s]],h=.02;let y=s;for(let i=1;i<=500;i++){const k1=F(y),k2=F(y+h*k1/2),k3=F(y+h*k2/2),k4=F(y+h*k3);y+=h*(k1+2*k2+2*k3+k4)/6;if(!Number.isFinite(y))break;o.push([i*h,y])}return o};
 L.draw=()=>{base();top.set({...top.scene,x:[-6,6],y:[-4,4],xlab:'$y$',ylab:"$y'=f(y)$",handles:[],draw:a=>{a.line(-8,0,8,0,'#8695bb');a.fn(F,'#5cc0ee');a.dot(y0,F(y0),'#f5b544',6)}});
  low.set({x:[0,10],y:[-6,6],xlab:'$t$',ylab:'$y(t)$',handles:[{x:0,y:y0,c:'#f5b544',drag:(x,y)=>{y0=Math.max(-6,Math.min(6,y));update()}}],draw:a=>{for(let s=-5;s<=5;s++)a.poly(sol(s),'#8b9ab8',{w:1});a.poly(sol(y0),'#f5b544',{w:3});a.dot(0,y0,'#f5b544',6)}})};
 L.values=()=>[['$y(0)$',y0.toFixed(2)],['$f(y(0))$',Number.isFinite(F(y0))?F(y0).toFixed(3):'fuera del dominio'],['$y(10)$',sol(y0).at(-1)[1].toFixed(3)]];
 L.msg=()=>R`Deforma $f$ arriba y mira las soluciones abajo. Donde $f(y)>0$ la solución sube; donde $f(y)<0$, baja; donde $f(y)=0$ hay un equilibrio.`;
 L.note=R`Agarra la curva azul para deformarla. Arrastra $y(0)$ abajo.`;L.legend=[['#5cc0ee','$f(y)$'],['#f5b544','tu solución'],['#8b9ab8','otras soluciones']];return L}
function makeLab(kind,pane){const integral=kind==='integral',a=integral?0:-8,b=integral?24:8,N=integral?961:801,H=(b-a)/(N-1),lo=integral?0:-12,hi=integral?60:12,va=integral?0:-4,vb=integral?10:4;
 const BLUE='#5cc0ee',AMB='#f5b544',GRN='#4fd1a1',VIO='#bda4f5',ROSE='#f58a9b',INK='#e3e9f4',DIM='#8b9ab8';
 const presets=integral?[['Modelo del equipo',t=>2+.5*t],['Constante',()=>4],['Pico a media jornada',t=>2+8*Math.exp(-((t-5)**2)/3)],['Sube y baja',t=>6+4*Math.sin(t)]]
  :[...(name==='edo_campos'?[['Logística',x=>1.6*x*(1-x/3)]]:[]),['Seno',x=>2*Math.sin(x)],['Parábola',x=>.4*x*x-2],['Recta',x=>.7*x],['Con pico',x=>Math.abs(x)-1.5]];
 let tool='hill',touched=false,last=null,ys,ghost,snap,gx=null,gy=0,x0=integral?3:1,w=integral?1.2:.7,hist=[];
 const sample=f=>Float64Array.from({length:N},(_,i)=>f(a+i*H)),xs=i=>a+i*H;
 const at=(arr,x)=>{const u=Math.min(N-1,Math.max(0,(x-a)/H)),i=Math.min(N-2,Math.floor(u));return arr[i]+(arr[i+1]-arr[i])*(u-i)};
 const F=x=>x<a-1e-9||x>b+1e-9?NaN:at(ys,x),D=x=>{if(x<a-1e-9||x>b+1e-9)return NaN;const p=Math.min(b,x+H),m=Math.max(a,x-H);return(at(ys,p)-at(ys,m))/(p-m)};
 let acc;const integrate=()=>{acc=new Float64Array(N);for(let i=1;i<N;i++)acc[i]=acc[i-1]+(ys[i]+ys[i-1])*H/2},E=x=>x<a-1e-9||x>b+1e-9?NaN:at(acc,x);
 ys=sample(presets[0][1]);ghost=ys.slice();integrate();
 const t1=el('div','chart top',null,pane),t2=el('div','chart low',null,pane),top=new Chart(t1),low=new Chart(t2);
 for(const[p,q]of[[top,low],[low,top]])p.onwindow=()=>{q.user=p.user?{x:p.user.x.slice(),y:q.window().y}:null;q.draw()};
 const box=el('div',null,null,labBox);
 const TOOLS=[['hill','Colina','M2 18C9 18 9 5 16 5S23 18 30 18'],['tri','Triángulo','M2 18H6L16 5L26 18H30'],['flat','Meseta','M2 18C8 18 7 6 11 6H21C25 6 24 18 30 18'],['free','Trazo libre','M3 15C7 4 11 4 14 11S22 20 29 6'],['shift','Subir o bajar','M2 17C9 17 9 11 16 11S23 17 30 17M2 10C9 10 9 4 16 4S23 10 30 10']];
 el('div','sub','Herramienta para deformar',box);const tb=el('div','toolset',null,box);
 TOOLS.forEach(([k,l,d])=>{const bt=btn(tb,`<svg viewBox="0 0 32 22" aria-hidden="true"><path d="${d}"/></svg><span>${l}</span>`,()=>{tool=k;[...tb.children].forEach(c=>c.setAttribute('aria-pressed',c===bt));gx=null;update()});bt.setAttribute('aria-pressed',k===tool);bt.title=l;bt.setAttribute('aria-label',l)});
 el('div','sub','Curva inicial',box);const cb=el('div','cases',null,box);
 /* peso de cada punto según la herramienta */
 const weight=q=>{const u=Math.abs(q);return tool==='tri'?Math.max(0,1-u/1.6):tool==='flat'?(u<.8?1:u<1.8?(1+Math.cos(Math.PI*(u-.8)))/2:0):tool==='shift'?1:Math.exp(-q*q)};
 const clip=v=>Math.min(hi,Math.max(lo,v));
 const press=k=>[...cb.children].forEach((c,j)=>c.setAttribute('aria-pressed',j===k));
 presets.forEach(([l,f],k)=>btn(cb,l,()=>{hist.push(ys);ys=sample(f);ghost=ys.slice();integrate();gx=null;top.user=low.user=null;press(k);update()}));press(0);
 const sx=slider(box,integral?'Tiempo final $T$ (h)':'Punto de tangencia $x_0$',integral?.1:-7.9,integral?24:7.9,.05,x0,v=>{x0=v;gx=null;update()});
 const sw=slider(box,'Ancho de la herramienta',integral?.3:.15,integral?3:2,.05,w,v=>{w=v;gx=null;update()});
 const row=el('div','row',null,box);btn(row,'↶ Deshacer',()=>{if(hist.length){ys=hist.pop();integrate();update()}});btn(row,'Restaurar curva',()=>{hist.push(ys);ys=ghost.slice();integrate();gx=null;update()});
 let span;
 /* al soltar un trazo libre se empalma con el resto, sin escalones */
 function splice(){const i0=Math.max(0,Math.round((span[0]-a)/H)),i1=Math.min(N-1,Math.round((span[1]-a)/H)),R=Math.round(.35/H);
  for(const[edge,dir]of[[i0,-1],[i1,1]]){const jump=ys[edge]-snap[edge];for(let k=1;k<=R;k++){const i=edge+dir*k;if(i<0||i>=N)break;ys[i]=clip(snap[i]+jump*(1+Math.cos(Math.PI*k/R))/2)}}
  const from=Math.max(1,i0-R),to=Math.min(N-2,i1+R);for(let p=0;p<12;p++){const c=ys.slice();for(let i=from;i<=to;i++)ys[i]=(c[i-1]+2*c[i]+c[i+1])/4}integrate();update()}
 const brush={end(){if(tool==='free')splice()},near(x,y,px,ch){return x>=a&&x<=b&&Math.abs(px[1]-ch.g.sy(F(x)))<24},
  start(x,y,px,ch){if(x<a||x>b||(tool!=='free'&&!brush.near(x,y,px,ch)))return false;stop();snap=ys.slice();hist.push(snap);if(hist.length>30)hist.shift();gx=x;gy=y;last=[x,y];span=[x,x];touched=true;if(tool==='free')brush.move(x,y);return true},
  move(x,y){if(tool==='free'){const[px,py]=last,l=Math.min(px,x),r=Math.max(px,x);for(let i=Math.max(0,Math.ceil((l-a)/H-.5));i<=Math.min(N-1,Math.floor((r-a)/H+.5));i++){const t=r-l<1e-9?1:Math.min(1,Math.max(0,(xs(i)-px)/(x-px)));ys[i]=clip(py+(y-py)*t)}last=[x,y];span=[Math.min(span[0],x),Math.max(span[1],x)];gx=x}
   else{let d=y-gy;const k=snap.map((v,i)=>weight((xs(i)-gx)/w));/* se frena antes del borde: así no se aplasta la punta */k.forEach((q,i)=>{if(q>.02)d=d>0?Math.min(d,Math.max(0,hi-snap[i])/q):Math.max(d,Math.min(0,lo-snap[i])/q)});ys=snap.map((v,i)=>clip(v+d*k[i]))}integrate();press(-1);update()}};
 const move=u=>{x0=Math.min(integral?24:7.9,Math.max(integral?.1:-7.9,Math.round(u*20)/20));update()};
 function draw(){sx.i.value=x0;sx.out.innerHTML=K(x0.toFixed(2));sw.out.innerHTML=K(w.toFixed(2));
  const y0=F(x0),c=gx??x0;
  top.set({x:[va-(vb-va)*.02,vb+(vb-va)*.02],y:integral?[-1.5,17]:[-4,4],xlab:integral?'tiempo $t$ (h)':'',ylab:integral?'potencia $P(t)$':'$f(x)$',brush,
   handles:integral?[{mode:'vx',x:x0,y:0,c:AMB,drag:move},{x:x0,y:y0,c:AMB,drag:move}]:[{x:x0,y:y0,c:AMB,drag:move}],
   draw:A=>{const base=A.yr[0],h=(A.yr[1]-base)*.11;if(tool!=='free')A.area(x=>base+h*weight((x-c)/w),tool==='shift'?a:Math.max(a,c-3*w),tool==='shift'?b:Math.min(b,c+3*w),'#e3e9f41c',base);if(!touched){const hx=integral?6.8:-2.1;A.text('\\text{agárrame y estira}',hx,F(hx),INK,'hand',0,-26);A.dot(hx,F(hx),INK,6)}
    if(integral)A.area(F,0,x0,'#4fd1a140');A.fn(x=>x<a||x>b?NaN:at(ghost,x),DIM,{dash:'3 5',w:1.3});A.fn(F,BLUE,{from:a,to:b,w:3});
    if(integral)A.vline(x0,AMB);else{const m=D(x0),L=1.3;A.line(x0-L,y0-m*L,x0+L,y0+m*L,AMB,{w:2.4})}A.dot(x0,y0,AMB,5)}});
  if(integral){const top_=Math.max(60,Math.ceil(E(Math.max(vb,x0))*1.15/10)*10);low.set({x:[va-.2,vb+.2],y:[-top_*.08,top_],xlab:'tiempo $t$ (h)',ylab:'energía $E(t)$',handles:[{mode:'vx',x:x0,y:0,c:AMB,drag:move},{x:x0,y:E(x0),c:AMB,drag:move}],
    draw:A=>{A.fn(E,GRN,{from:a,to:b,w:3});A.vline(x0,AMB);A.dot(x0,E(x0),AMB,5);A.text(`E=${E(x0).toFixed(2)}`,x0,E(x0),INK,'tag',x0>8&&x0<=10?-42:42,-12)}})}
  else{const m=D(x0);low.set({x:[va-.16,vb+.16],y:[-4.5,4.5],xlab:'$x$',ylab:"$f'(x)$",handles:[{mode:'vx',x:x0,y:0,c:AMB,drag:move},{x:x0,y:m,c:AMB,drag:move}],
    draw:A=>{A.area(x=>Math.max(0,D(x)),a,b,'#4fd1a130');A.area(x=>Math.min(0,D(x)),a,b,'#f58a9b30');A.fn(D,VIO,{from:a,to:b,w:2.6});A.vline(x0,AMB);A.dot(x0,m,AMB,6);A.text(`f'=${m.toFixed(2)}`,x0,m,INK,'tag',x0>2.8&&x0<=4?-40:40,-12)}})}}
 const corner=()=>{const l=(F(x0)-F(x0-.06))/.06,r=(F(x0+.06)-F(x0))/.06;return Math.abs(l-r)>1.2?[l,r]:null};
 return{box,charts:[top,low],draw,
  note:integral?'Estira la curva de potencia como un hilo: abajo se vuelve a sumar la energía.':'Agarra la curva y estírala como un hilo. Abajo se redibuja su derivada.',
  legend:integral?[[BLUE,'$P(t)$'],[GRN,'$E(t)=\\int_0^t P$'],[AMB,'$T$','dash'],[DIM,'curva de partida','dash']]:[[BLUE,'$f(x)$'],[AMB,'tangente'],[VIO,"$f'(x)$"],[DIM,'curva de partida','dash']],
  F,values:()=>integral?[['Tiempo $T$',`${x0.toFixed(2)}`],['Potencia $P(T)$',`${F(x0).toFixed(2)} kW`],['Energía $E(T)$',`${E(x0).toFixed(2)} kWh`]]
   :[['$f(x_0)$',F(x0).toFixed(3)],["Pendiente $f'(x_0)$",corner()?'No definida':D(x0).toFixed(3)],['En ese punto la curva',corner()?'Tiene un pico':Math.abs(D(x0))<.08?'Está plana':D(x0)>0?'Sube':'Baja']],
  msg:()=>{if(integral)return`La altura de abajo en $T$ es el área pintada de arriba, y la inclinación de $E$ es la potencia: $E'(T)=P(T)=${F(x0).toFixed(2)}$.`;
   const k=corner();if(k)return`Hay un pico: por la izquierda la pendiente es cercana a $${k[0].toFixed(1)}$ y por la derecha a $${k[1].toFixed(1)}$. No hay una sola tangente.`;
   const m=D(x0);return Math.abs(m)<.08?"Tangente plana: $f'(x_0)\\approx0$. Aquí puede haber un máximo o un mínimo.":m>0?"$f'(x_0)>0$: la curva sube y la gráfica de abajo queda sobre el eje.":"$f'(x_0)<0$: la curva baja y la gráfica de abajo queda bajo el eje."}}}

/* ───── Pregunta ───── */
let item=0;
function buildQuiz(){pQ.innerHTML='';const list=sim.quiz||[];
 if(list.length>1||sim.free){const chips=el('div','cases',null,pQ);list.forEach((q,i)=>btn(chips,T(q.name||`Pregunta ${i+1}`),()=>pick(i)).setAttribute('aria-pressed',item===i));
  if(sim.free)btn(chips,'Sin pregunta',()=>{item=-1;sim.free(st);buildQuiz();update()}).setAttribute('aria-pressed',item===-1)}
 const q=list[item];if(!q){el('p','hint','Modo libre: mueve los controles o arrastra los puntos.',pQ);return}
 if(q.set)btn(pQ,'Ver este caso en la gráfica',()=>{stop();unpress();sim.onItem?.(st);resetViews();apply(q.set,true)},'mas');
 const ans=[];let tries=0;q.parts.forEach((part,k)=>{const f=el('fieldset',null,`<legend>${T(part.q)}</legend>`,pQ);part.opts.map((o,j)=>[o,j]).sort(()=>Math.random()-.5).forEach(([o,j])=>{const l=el('label',null,`<input type="radio" name="q${k}"><span>${T(o)}</span>`,f);l.firstChild.onchange=()=>{ans[k]=j;go.disabled=ans.filter(v=>v!==undefined).length<q.parts.length;fb.innerHTML=''}})});
 const go=btn(pQ,'Responder',()=>{let ok,text;if(q.check)[ok,text]=q.check(ans,P,sim.calc(P,st));else{ok=ans[0]===q.right;text=ok?(q.ok||'Correcto.'):q.hints?q.hints[Math.min(tries++,q.hints.length-1)]:q.pista||'Cambia los valores en la gráfica, observa qué pasa y vuelve a responder.'}
   fb.className='feedback '+(ok?'ok':'no');fb.innerHTML=`<b>${ok?'Sí.':'No todavía.'}</b> ${T(text)}`;
   if(sim.onAnswer){const r=sim.onAnswer(st);update();if(r==='play'){stop();play()}}},'ask');go.disabled=true;const fb=el('p','feedback',null,pQ);fb.setAttribute('role','status')}
function pick(i){item=i;stop();const q=sim.quiz[i];sim.onItem?.(st);resetViews();if(q.set){stop();unpress();apply(q.set,true)}buildQuiz();update()}
buildQuiz();

/* ───── Notas ───── */
const liveNote=el('div','now',null,pN);
sim.views.forEach(v=>{if(v.note)el('p',null,`<b>${T(v.tab)}.</b> ${T(v.note)}`,pN)});
sim.notes.forEach(n=>el('div','note',T(n),pN));
el('p','hint','Arrastra los puntos marcados con un aro. Arrastra el fondo para moverte, usa la rueda o dos dedos para ampliar y doble clic para volver.',pN);

/* estado compartible por la dirección */
if(name==='convergencia_error'){const h=location.hash.match(/^#x-(\d+)-a-(\d+)-n-(\d+)-t-(\d+)$/);if(h){apply({x0:h[1]/1000,alpha:h[2]/100,K:+h[3],tol:Number('1e-'+ +h[4])},false);st.shown=true;st.n=P.K;st.first=null;item=-1;buildQuiz()}}
openSide(st.first==='quiz'?1:0);if(st.first!=='quiz'&&sim.quiz?.length)sbtn[1].classList.add('dot');
/* guía, palabras y controles plegables */
const guia=window.GUIA?.[name];
if(guia){const box=el('div','guia',null,null);pEx.prepend(box);el('p','idea',T(guia.idea),box);el('p','prueba',`<b>Prueba:</b> ${T(guia.prueba)} <b>¿Qué cambió y por qué?</b>`,box);
 if(guia.reto&&guia.ok){guia.el=el('p','reto',`<i>☆</i> <span><b>Reto:</b> ${T(guia.reto)}</span>`,box);guia.el.setAttribute('role','status')}}
pEx.append(pEx.querySelector('.eq'));
const plegados=(window.PLEGADOS?.[name]||[]).map(id=>widgets[id]?.i?.parentElement||widgets[id]?.buttons?.[0]?.[1].closest('.control')).filter(Boolean);
if(plegados.length){plegados.forEach(e=>e.classList.add('extra'));const b=btn(simBox,'Más controles',()=>{const on=simBox.classList.toggle('todos');b.textContent=on?'Menos controles':'Más controles';b.setAttribute('aria-expanded',on)},'mas');b.setAttribute('aria-expanded','false')}
const glos=el('details','palabras','<summary>¿Qué significan las palabras?</summary>',pEx),dl=el('dl',null,null,glos);
function palabras(){const t=(document.querySelector('.board').textContent+document.querySelector('.top').textContent).toLowerCase();dl.innerHTML=(window.PALABRAS||[]).filter(([re])=>new RegExp(re,'i').test(t)).map(([,w,d])=>`<dt>${w}</dt><dd>${d}</dd>`).join('');glos.hidden=!dl.innerHTML}
glos.addEventListener('toggle',()=>glos.open&&palabras());
show(0);
document.fonts.ready.then(update);
})();
