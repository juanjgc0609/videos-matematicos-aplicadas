/* Motor de gráficas: ejes, cuadrícula, rótulos en LaTeX, arrastrar, rueda, pellizco y zoom. */
(()=>{
const cache=new Map();
const K=s=>{let h=cache.get(s);if(!h){h=katex.renderToString(s,{throwOnError:false,strict:false});if(cache.size>4000)cache.clear();cache.set(s,h)}return h};
const T=str=>String(str).split('$').map((p,i)=>i%2?K(p):p).join('');
/* número legible en LaTeX */
const num=(v,d=4)=>{if(!Number.isFinite(v))return '\\text{no definido}';if(v===0)return '0';const a=Math.abs(v);if(a<1e-3||a>=1e5){const[m,e]=v.toExponential(2).split('e');return `${m}\\times10^{${+e}}`}return String(+v.toFixed(d))};
const nice=span=>{const p=10**Math.floor(Math.log10(span)),f=span/p;return(f<1.5?1:f<3.5?2:f<7.5?5:10)*p};
function ticks(a,b,px,gap,log){let s=nice((b-a)/Math.max(2,px/gap));if(log)s=Math.max(1,Math.round(s));const out=[];for(let i=Math.ceil(a/s-1e-9);i*s<=b+s*1e-9;i++)out.push(i*s);return{s,out}}
const label=(v,s,log)=>{if(log)return `10^{${Math.round(v)}}`;if(Math.abs(v)<s/1e6)return '0';if(Math.abs(v)>=1e5||s<1e-4){const[m,e]=v.toExponential(2).split('e');return `${+m}\\times10^{${+e}}`}return v.toFixed(Math.max(0,-Math.floor(Math.log10(s)+1e-9)))};
let uid=0;
/* mapa de calor: azul lo bajo, rojo lo alto */
const RAMP=[[41,58,140],[36,112,180],[38,170,170],[118,200,112],[238,208,78],[240,138,54],[206,56,74]];
const ramp=t=>{t=Math.max(0,Math.min(.9999,t))*(RAMP.length-1);const i=Math.floor(t),u=t-i;return RAMP[i].map((c,j)=>c+(RAMP[i+1][j]-c)*u)};
class Chart{
 constructor(el){this.el=el;this.id='c'+(uid++);this.user=null;this.scene=null;
  el.innerHTML='<div class="ylab"></div><div class="plot"><svg></svg><div class="labs"></div><div class="read"></div></div><div class="xlab"></div>';
  this.plot=el.querySelector('.plot');this.svg=el.querySelector('svg');this.labs=el.querySelector('.labs');this.read=el.querySelector('.read');
  new ResizeObserver(()=>this.draw()).observe(this.plot);this.bind()}
 set(scene){this.scene=scene;const q=s=>this.el.querySelector(s);q('.ylab').innerHTML=scene.ylab?'<span>'+T(scene.ylab)+'</span>':'';q('.xlab').innerHTML=T(scene.xlab||'');this.draw()}
 reset(){this.user=null;this.scene?.rotate?.reset?.();this.draw();this.onwindow?.()}
 /* ventana en coordenadas del eje (en ejes logarítmicos son exponentes) */
 window(){return this.user||{x:this.scene.x.slice(),y:this.scene.y.slice()}}
 zoom(f,px,py){if(!this.scene||this.scene.message)return;const v=this.window(),g=this.g;px??=g.L+g.W/2;py??=g.T+g.H/2;
  const cx=g.ix(px),cy=g.iy(py),sp=g.xb-g.xa;f=Math.min(Math.max(f,sp>1e6?1:0),1e3);if((sp<1e-9&&f<1)||(sp>1e6&&f>1))return;
  this.user={x:[cx+(g.xa-cx)*f,cx+(g.xb-cx)*f],y:[cy+(g.ya-cy)*f,cy+(g.yb-cy)*f]};this.draw();this.onwindow?.()}
 pan(dx,dy){const g=this.g,ux=dx*(g.xb-g.xa)/g.W,uy=dy*(g.yb-g.ya)/g.H;this.user={x:[g.xa-ux,g.xb-ux],y:[g.ya+uy,g.yb+uy]};this.draw();this.onwindow?.()}
 data(px,py){const g=this.g,x=g.ix(px),y=g.iy(py);return[g.xlog?10**x:x,g.ylog?10**y:y]}
 /* qué hay bajo el puntero: un asa (punto o línea guía) o nada */
 hit(px,py,touch){const g=this.g,k=touch?1.6:1;let best=null,bd=1e9;for(const h of this.scene.handles||[]){const hx=g.sx(h.x),hy=g.sy(h.y);let d;
   if(h.mode==='vx')d=(px>=g.L&&py<=g.T+g.H)?Math.abs(px-hx)+6:1e9;else if(h.mode==='hy')d=(px>=g.L&&py<=g.T+g.H)?Math.abs(py-hy)+6:1e9;else d=Math.hypot(px-hx,py-hy);
   if(d<(h.mode?14:18)*k&&d<bd){bd=d;best=h}}return best}
 bind(){const p=this.plot,pts=new Map();let gap=0,grab=null;
  const at=e=>{const r=p.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
  const move=()=>{const g=this.g,n=grab.now,[x,y]=this.data(Math.max(g.L,Math.min(g.L+g.W,n[0])),Math.max(g.T,Math.min(g.T+g.H,n[1])));if(grab.h)grab.h.drag(x,y);else grab.br.move(x,y)};
  const edge=()=>{if(!grab)return;const g=this.g,[x,y]=grab.now,[sx,sy]=grab.start,m=18,mode=grab.h?.mode;
   const push=(v,s,lo,hi)=>v>hi-m&&v-s>10?Math.min(1,(v-hi+m)/40):v<lo+m&&s-v>10?-Math.min(1,(lo+m-v)/40):0;
   const kx=mode==='hy'?0:push(x,sx,g.L,g.L+g.W),ky=mode==='vx'?0:push(y,sy,g.T,g.T+g.H);
   if(kx||ky){const u=this.user,dx=kx*(u.x[1]-u.x[0])*.018,dy=-ky*(u.y[1]-u.y[0])*.018;this.user={x:[u.x[0]+dx,u.x[1]+dx],y:[u.y[0]+dy,u.y[1]+dy]};grab.panned=true;this.draw();this.onwindow?.();move()}
   grab.raf=requestAnimationFrame(edge)};
  p.addEventListener('wheel',e=>{e.preventDefault();const[x,y]=at(e);this.zoom(Math.exp(e.deltaY*.0015),x,y)},{passive:false});
  p.addEventListener('dblclick',()=>this.reset());
  p.addEventListener('pointerdown',e=>{if(e.button>0||!this.g||this.scene.message)return;try{p.setPointerCapture(e.pointerId)}catch{}const now=at(e);pts.set(e.pointerId,now);gap=0;
   if(pts.size===1){const h=this.hit(...now,e.pointerType==='touch');let br=null;if(!h&&this.scene.brush&&this.scene.brush.start(...this.data(...now),now,this))br=this.scene.brush;
    if(!h&&!br&&this.scene.rotate){const r=this.scene.rotate;r.start();grab={rot:r,id:e.pointerId,start:now,now};p.classList.add('grab');return}
    if(h||br){const had=this.user;this.user=this.window();if(!had&&!this.scene.equal)this.user={x:[this.g.xa,this.g.xb],y:[this.g.ya,this.g.yb]};grab={h,br,had,id:e.pointerId,start:now,now};p.classList.add('grab');return}}
   p.classList.add('drag')});
  const up=e=>{if(!pts.delete(e.pointerId))return;gap=0;if(grab&&grab.id===e.pointerId){const g=grab;grab=null;cancelAnimationFrame(g.raf);p.classList.remove('grab');if(g.rot)return;if(!g.panned||this.follows)this.user=g.had;g.br?.end?.();this.draw()}if(!pts.size)p.classList.remove('drag')};
  p.addEventListener('pointerup',up);p.addEventListener('pointercancel',up);
  p.addEventListener('pointerleave',()=>this.read.textContent='');
  p.addEventListener('pointermove',e=>{if(!this.g||!this.scene||this.scene.message)return;const now=at(e),old=pts.get(e.pointerId),g=this.g;
   if(!old){const x=g.ix(now[0]),y=g.iy(now[1]);this.read.innerHTML=(!(this.scene.noX&&this.scene.noY)&&now[0]>=g.L&&now[1]<=g.T+g.H)?K(`(${g.xlog?'10^{'+x.toFixed(2)+'}':num(x,3)},\\;${g.ylog?'10^{'+y.toFixed(2)+'}':num(y,3)})`):'';
    p.classList.toggle('over',!!(this.hit(...now)||this.scene.brush?.near(...this.data(...now),now,this)));return}
   pts.set(e.pointerId,now);
   if(grab){if(grab.id===e.pointerId){if(grab.rot){grab.rot.move(now[0]-grab.start[0],now[1]-grab.start[1]);return}grab.now=now;move();if(!grab.raf)grab.raf=requestAnimationFrame(edge)}return}
   if(pts.size===2){const[a,b]=[...pts.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(gap&&d)this.zoom(gap/d,(a[0]+b[0])/2,(a[1]+b[1])/2);gap=d}
   else this.pan(now[0]-old[0],now[1]-old[1])})}
 draw(){const sc=this.scene,w=this.plot.clientWidth,h=this.plot.clientHeight;if(!sc||w<40||h<40)return;
  this.svg.setAttribute('viewBox',`0 0 ${w} ${h}`);this.svg.setAttribute('width',w);this.svg.setAttribute('height',h);
  if(sc.message){this.svg.innerHTML='';this.labs.innerHTML=`<p class="msg">${T(sc.message)}</p>`;return}
  const L=sc.noY?12:48,R=12,TP=12,B=28,W=w-L-R,H=h-TP-B,v=this.window();let[xa,xb]=v.x,[ya,yb]=v.y;
  if(sc.equal){const u=Math.max((xb-xa)/W,(yb-ya)/H),mx=(xa+xb)/2,my=(ya+yb)/2;xa=mx-u*W/2;xb=mx+u*W/2;ya=my-u*H/2;yb=my+u*H/2}
  const xlog=!!sc.xlog,ylog=!!sc.ylog,fx=xlog?Math.log10:x=>x,fy=ylog?Math.log10:y=>y;
  const ax=u=>L+(u-xa)/(xb-xa)*W,ay=u=>TP+H-(u-ya)/(yb-ya)*H,clamp=u=>Math.max(-1e5,Math.min(1e5,u));
  const g=this.g={L,T:TP,W,H,xa,xb,ya,yb,xlog,ylog,sx:x=>ax(xlog?Math.log10(x):x),sy:y=>ay(ylog?Math.log10(y):y),ix:p=>xa+(p-L)/W*(xb-xa),iy:p=>ya+(TP+H-p)/H*(yb-ya)};
  let out='',back='',labs='';
  const X=x=>clamp(ax(fx(x))),Y=y=>clamp(ay(fy(y))),ok=(x,y)=>Number.isFinite(fx(x))&&Number.isFinite(fy(y));
  const F=n=>n.toFixed(2);
  const lab=(tex,px,py,cls='',color='')=>{labs+=`<span class="${cls}" style="left:${F(px)}px;top:${F(py)}px${color?';color:'+color:''}">${tex}</span>`};
  const halo=(c,o)=>g.heat&&c[0]==='#'&&(o.w??2.4)>=1.3;
  const line=(x1,y1,x2,y2,c,o={})=>{if(halo(c,o)&&o.w>1.6)out+=`<line x1="${F(x1)}" y1="${F(y1)}" x2="${F(x2)}" y2="${F(y2)}" stroke="#0a0f1c" stroke-width="${(o.w||1.5)+2.6}" stroke-linecap="round" opacity=".6" ${o.dash?`stroke-dasharray="${o.dash}"`:''}/>`;out+=`<line x1="${F(x1)}" y1="${F(y1)}" x2="${F(x2)}" y2="${F(y2)}" stroke="${c}" stroke-width="${o.w||1.5}" ${o.dash?`stroke-dasharray="${o.dash}"`:''} opacity="${o.op??1}"/>`};
  const path=(d,c,o={})=>{if(halo(c,o))out+=`<path d="${d}" fill="none" stroke="#0a0f1c" stroke-width="${(o.w??2.4)+2.8}" stroke-linejoin="round" stroke-linecap="round" opacity=".6" ${o.dash?`stroke-dasharray="${o.dash}"`:''}/>`;out+=`<path d="${d}" fill="${o.fill||'none'}" stroke="${c}" stroke-width="${o.w??2.4}" stroke-linejoin="round" stroke-linecap="round" ${o.dash?`stroke-dasharray="${o.dash}"`:''}/>`};
  const trace=list=>{let d='',pen=false;for(const[x,y]of list){if(!ok(x,y)){pen=false;continue}d+=(pen?'L':'M')+F(X(x))+' '+F(Y(y));pen=true}return d};
  const samples=(f,a,b,n=600)=>Array.from({length:n+1},(_,i)=>{const u=a+(b-a)*i/n,x=xlog?10**u:u;return[x,f(x)]});
  const api={xr:[xlog?10**xa:xa,xlog?10**xb:xb],yr:[ylog?10**ya:ya,ylog?10**yb:yb],X,Y,
   fn:(f,c,o={})=>{const lo=o.from!==undefined?Math.max(xa,fx(o.from)):xa,hi=o.to!==undefined?Math.min(xb,fx(o.to)):xb;if(hi>lo)path(trace(samples(f,lo,hi)),c,o)},
   area:(f,a,b,fill,base=0)=>{const list=samples(f,fx(a),fx(b),200);path('M'+F(X(a))+' '+F(Y(base))+trace(list).replace('M','L')+'L'+F(X(b))+' '+F(Y(base))+'Z','none',{fill,w:0})},
   poly:(list,c,o={})=>path(trace(list)+(o.close?'Z':''),c,o),
   line:(x1,y1,x2,y2,c,o)=>line(X(x1),Y(y1),X(x2),Y(y2),c,o),
   rect:(x1,y1,x2,y2,fill,c='none',o={})=>{const a=X(x1),b=X(x2),p=Y(y1),q=Y(y2);out+=`<rect x="${F(Math.min(a,b))}" y="${F(Math.min(p,q))}" width="${F(Math.max(o.minw||0,Math.abs(b-a)))}" height="${F(Math.abs(q-p))}" fill="${fill}" stroke="${c}" stroke-width="${o.w??1.4}"/>`},
   band:(x1,x2,fill)=>{const a=X(x1),b=X(x2);out+=`<rect x="${F(a)}" y="${TP}" width="${F(Math.max(1,b-a))}" height="${H}" fill="${fill}"/>`},
   vline:(x,c,o={dash:'5 4'})=>line(X(x),TP,X(x),TP+H,c,o),hline:(y,c,o={dash:'5 4'})=>line(L,Y(y),L+W,Y(y),c,o),
   dot:(x,y,c,r=5,shape)=>{if(!ok(x,y))return;const p=X(x),q=Y(y);if(shape==='square')out+=`<rect x="${F(p-r)}" y="${F(q-r)}" width="${2*r}" height="${2*r}" fill="${c}"/>`;else out+=`<circle cx="${F(p)}" cy="${F(q)}" r="${r}" fill="${c}" stroke="var(--plot)" stroke-width="1.5"/>`},
   text:(tex,x,y,c,cls='tag',dx=0,dy=0)=>{if(!ok(x,y))return;const p=X(x)+dx,q=Y(y)+dy;if(p>=L-2&&p<=L+W+2&&q>=TP-2&&q<=TP+H+2)lab(String(tex).includes('$')?T(tex):K(tex),p,q,cls,c)},
   px:(x,y)=>[X(x),Y(y)],
   arrow:(x1,y1,x2,y2,c,o={})=>{const a=X(x1),b=Y(y1),p=X(x2),q=Y(y2),n=Math.hypot(p-a,q-b);line(a,b,p,q,c,o);if(n<3)return;const s=Math.min(o.head||8,n*.45),ux=(p-a)/n,uy=(q-b)/n;path(`M${F(p-ux*s-uy*s*.55)} ${F(q-uy*s+ux*s*.55)}L${F(p)} ${F(q)}L${F(p-ux*s+uy*s*.55)} ${F(q-uy*s-ux*s*.55)}`,c,{w:o.w||1.5})}};
  api.contour=(f,L_,c='rgba(255,255,255,.45)',w_=1)=>{const n=80,x0=xa,y0=ya,dx=(xb-xa)/n,dy=(yb-ya)/n,z=Array.from({length:n+1},(_,i)=>Array.from({length:n+1},(_,j)=>f(x0+i*dx,y0+j*dy)));let d='';
   for(let i=0;i<n;i++)for(let j=0;j<n;j++){const q=[[0,0],[1,0],[1,1],[0,1]].map(([u,v])=>[x0+(i+u)*dx,y0+(j+v)*dy,z[i+u][j+v]]);for(const l of L_){const h=[];for(let k=0;k<4;k++){const a=q[k],b=q[(k+1)%4];if((a[2]-l)*(b[2]-l)<0){const t=(l-a[2])/(b[2]-a[2]);h.push([X(a[0]+t*(b[0]-a[0])),Y(a[1]+t*(b[1]-a[1]))])}}if(h.length>1)d+=`M${F(h[0][0])} ${F(h[0][1])}L${F(h[1][0])} ${F(h[1][1])}`}}if(d)path(d,c,{w:w_})};
  api.heat=(f,o={})=>{window.M.usedHeat=true;if(window.M.noHeat)return;g.heat=true;const nx=Math.max(2,Math.ceil(W/3)),ny=Math.max(2,Math.ceil(H/3)),v=new Float64Array(nx*ny),all=[];
   for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const u=xa+(i+.5)/nx*(xb-xa),w=yb-(j+.5)/ny*(yb-ya),z=f(xlog?10**u:u,ylog?10**w:w);v[j*nx+i]=z;if(Number.isFinite(z))all.push(z)}
   if(!all.length)return;all.sort((a,b)=>a-b);const lo=o.lo??all[0],hi=o.hi??all[Math.floor((all.length-1)*(o.cut??.985))],span=hi-lo||1,
    warp=t=>o.scale==='log'?Math.log1p(60*t)/Math.log(61):o.scale==='sqrt'?Math.sqrt(t):t;
   const c=document.createElement('canvas');c.width=nx;c.height=ny;const q=c.getContext('2d'),img=q.createImageData(nx,ny);
   for(let k=0;k<v.length;k++){if(!Number.isFinite(v[k]))continue;const[r,g_,b]=ramp(warp(Math.max(0,Math.min(1,(v[k]-lo)/span))));img.data.set([r,g_,b,255],k*4)}
   q.putImageData(img,0,0);out+=`<image href="${c.toDataURL()}" x="${L}" y="${TP}" width="${W}" height="${H}" opacity="${o.op??.72}" preserveAspectRatio="none"/>`;
   if(o.bar===false)return;const bh=Math.min(120,H*.42),bx=L+10,by=TP+30,id=this.id+'r';
   const fmt=z=>{const a=Math.abs(z);if(a<span*2e-3)return '0';if(a>=1e4||a<1e-2){const[m,e]=z.toExponential(1).split('e');return `${+m}\\cdot10^{${+e}}`}return String(+z.toPrecision(3))};
   out+=`<rect x="${bx-6}" y="${by-26}" width="56" height="${bh+36}" rx="6" fill="#0e1424" opacity=".82"/><linearGradient id="${id}" x1="0" y1="1" x2="0" y2="0">${Array.from({length:9},(_,i)=>{const t=i/8,s0=o.scale==='log'?(Math.expm1(t*Math.log(61))/60):o.scale==='sqrt'?t*t:t;return `<stop offset="${s0}" stop-color="rgb(${ramp(t).map(Math.round)})"/>`}).join('')}</linearGradient><rect x="${bx}" y="${by}" width="9" height="${bh}" rx="3" fill="url(#${id})"/>`;
   lab(K(fmt(hi)),bx+13,by+5,'cb');lab(K(fmt(lo)),bx+13,by+bh-5,'cb');if(o.name)lab(T(o.name),bx-1,by-14,'cb')};
  /* cuadrícula */
  const grid=(a,b,px,gp,log,vert)=>{const{s,out:major}=ticks(a,b,px,gp,log),minor=log?1:s/(Math.round(s/10**Math.floor(Math.log10(s)))===2?4:5);
   if(!log||s>1)for(let i=Math.ceil(a/minor);i*minor<=b;i++){const p=vert?ax(i*minor):ay(i*minor);vert?line(p,TP,p,TP+H,'var(--minor)',{w:1}):line(L,p,L+W,p,'var(--minor)',{w:1})}
   for(const t of major){const p=vert?ax(t):ay(t),zero=!log&&Math.abs(t)<s/1e6;vert?line(p,TP,p,TP+H,zero?'var(--axis)':'var(--grid)',{w:zero?1.4:1}):line(L,p,L+W,p,zero?'var(--axis)':'var(--grid)',{w:zero?1.4:1});
    if(vert&&!sc.noX)lab(K(label(t,s,log)),p,TP+H+6,'tx');if(!vert&&!sc.noY)lab(K(label(t,s,log)),L-7,p,'ty')}};
  if(!(sc.noX&&sc.noY))grid(xa,xb,W,78,xlog,true);if(!sc.noY)grid(ya,yb,H,48,ylog,false);
  back=out;out='';sc.draw(api);
  this.svg.innerHTML=`<defs><clipPath id="${this.id}"><rect x="${L}" y="${TP}" width="${W}" height="${H}"/></clipPath></defs><rect x="${L}" y="${TP}" width="${W}" height="${H}" rx="6" fill="var(--plot)"/>${back}<g clip-path="url(#${this.id})">${out}</g>${this.grips(sc)}`;
  this.labs.innerHTML=labs}
 grips(sc){const g=this.g;let o='';for(const h of sc.handles||[]){const x=g.sx(h.x),y=g.sy(h.y),inx=x>=g.L-1&&x<=g.L+g.W+1,iny=y>=g.T-1&&y<=g.T+g.H+1;
   if(h.mode==='vx'){if(inx)o+=`<rect class="grip" data-h x="${(x-6).toFixed(2)}" y="${g.T+g.H-20}" width="12" height="20" rx="6" fill="${h.c}"/><path d="M${x-2} ${g.T+g.H-14}v8M${x+2} ${g.T+g.H-14}v8" stroke="var(--plot)" stroke-width="1.2"/>`}
   else if(h.mode==='hy'){if(iny)o+=`<rect class="grip" data-h x="${g.L+g.W-22}" y="${(y-6).toFixed(2)}" width="20" height="12" rx="6" fill="${h.c}"/>`}
   else if(inx&&iny)o+=(g.heat?`<circle cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" r="11" fill="none" stroke="#0a0f1c" stroke-width="4.5"/>`:'')+`<circle class="ring" data-h cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" r="11" fill="${h.c}" fill-opacity=".16" stroke="${h.c}" stroke-width="1.5"/>`}return o}
}
window.M={Chart,T,K,num};
})();
