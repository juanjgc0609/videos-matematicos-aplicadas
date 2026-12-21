import fs from 'node:fs';
import vm from 'node:vm';

const htmlPath = new URL('../../../Matematicas_Aplicadas_III/02_Recursos_digitales/Simuladores_y_herramientas/simulador_campos_integrales.html', import.meta.url);
const html = fs.readFileSync(htmlPath, 'utf8');
const reference = JSON.parse(fs.readFileSync(new URL('./reference_integrals_a3_c12.json', import.meta.url), 'utf8'));
const script = html.match(/<script>\s*([\s\S]*?)<\/script>/)?.[1];
if (!script) throw new Error('No se encontró el script propio A3-C12.');
const ids = ['pedagogical-contract','challenge','challenge-question','prediction-options','check-prediction','hint-button','prediction-feedback','omega','radial','vertical','radius','height','orientation','progress','speed','omega-value','radial-value','vertical-value','radius-value','height-value','progress-value','play','step','reset','motion-note','share-state','plane-canvas','space-canvas','integral-canvas','plane-summary','space-summary','integral-summary','model-substitution','metric-circ','metric-planar','metric-closed','metric-cost','balances','balance-note','interpretation','run-status','yaw-left','yaw-right','tilt-up','tilt-down','zoom-in','zoom-out','camera-reset'];
const errors=[],logs=[];
class MockContext {clearRect(){}fillRect(){}beginPath(){}moveTo(){}lineTo(){}stroke(){}fill(){}arc(){}closePath(){}setLineDash(){}setTransform(){}fillText(){}}
class MockElement {
 constructor(id=''){this.id=id;this.listeners={};this.value='';this.textContent='';this.innerHTML='';this.disabled=false;this.dataset={};this.attributes={};this.width=id==='integral-canvas'?800:780;this.height=id==='integral-canvas'?300:535;this.ctx=new MockContext();this.checkedValue=null}
 addEventListener(type,fn){(this.listeners[type]??=[]).push(fn)}
 dispatch(type,extra={}){for(const fn of this.listeners[type]??[])fn({target:this,preventDefault(){},...extra})}
 querySelector(sel){return sel==='input:checked'&&this.checkedValue!==null?{value:String(this.checkedValue)}:null}
 append(...items){this.appended=(this.appended??[]).concat(items)}
 setAttribute(k,v){this.attributes[k]=v}removeAttribute(k){delete this.attributes[k]}
 getBoundingClientRect(){return {width:this.id==='integral-canvas'?800:780,height:this.id==='integral-canvas'?300:535,left:0,top:0}}
 getContext(){return this.ctx}setPointerCapture(){}
}
const els=Object.fromEntries(ids.map(id=>[id,new MockElement(id)]));
els['pedagogical-contract'].textContent=html.match(/<script id="pedagogical-contract" type="application\/json">([\s\S]*?)<\/script>/)?.[1]??'';
const document={getElementById:id=>els[id]??null,createElement:tag=>new MockElement(tag)};
const location={hash:'',pathname:'/simulador_campos_integrales.html',search:'',href:'http://local/simulador_campos_integrales.html'};
const frames=new Map();let nextFrame=1;
const context={document,location,history:{replaceState(_s,_t,url){const u=new URL(url,'http://local');location.hash=u.hash;location.href=u.href}},window:{devicePixelRatio:1,matchMedia:()=>({matches:false}),addEventListener(){}},requestAnimationFrame:fn=>{const id=nextFrame++;frames.set(id,fn);return id},cancelAnimationFrame:id=>frames.delete(id),console:{log(...a){logs.push(a.join(' '))},info(...a){logs.push(a.join(' '))},error(...a){errors.push(a.join(' '))}},Math,Number,String,Array,Object,JSON,URL,Date,Infinity,NaN};
vm.runInNewContext(script,context,{filename:'simulador_campos_integrales.html',timeout:8000});
const assert=(ok,msg)=>{if(!ok)throw new Error(msg)};
assert(errors.length===0,`errores al cargar: ${errors.join('; ')}`);
assert(logs.some(s=>s.includes('9/9 correctas')),`autopruebas fallidas: ${logs.join(' | ')}`);
const contract=JSON.parse(els['pedagogical-contract'].textContent);
for(const claim of contract.claims)for(const test of claim.tests)assert(logs.some(s=>s.includes(`[A3-C12 prueba:${test}] OK`)),`claim ${claim.id} no tiene prueba pasada ${test}`);
assert(els['metric-circ'].textContent==='—'&&els.balances.innerHTML.includes('Registra primero'),'se revelaron balances antes de la predicción');
for(const [challenge,answer] of [['rotation',1],['radial',1],['vertical',0]]){
 els.challenge.value=challenge;els.challenge.dispatch('change');assert(els['challenge-question'].textContent.length>10,`sin pregunta para ${challenge}`);
 els['prediction-options'].checkedValue=answer;els['check-prediction'].dispatch('click');assert(els['prediction-feedback'].innerHTML.includes('Predicción correcta'),`evaluación falló en ${challenge}`);
 assert(els['metric-circ'].textContent!=='—'&&els['space-summary'].textContent.includes('Flujo lateral')&&els['space-summary'].textContent.includes('tapa superior')&&els['space-summary'].textContent.includes('tapa inferior'),'summary 3D no separa lateral/tapas');
 els.step.dispatch('click');assert(Number(els['progress-value'].textContent.replace('°',''))===15,`avance angular falló en ${challenge}`);
}
const setAndDispatch=(id,value,type='input')=>{els[id].value=String(value);els[id].dispatch(type)};
els.challenge.value='free';els.challenge.dispatch('change');
for(const [key,value] of [['omega',.7],['radial',-.4],['vertical',.2],['radius',1.4],['height',.8]])setAndDispatch(key,value);
setAndDispatch('progress',360);
const close=(actual,expected,id)=>assert(Math.abs(Number(actual)-Number(expected))<1e-4,`${id}: ${actual} no coincide con referencia independiente ${expected}`);
close(els['metric-circ'].textContent,reference.cases[0].circulation,'circulación mixed');close(els['metric-planar'].textContent,reference.cases[0].planar_flux,'flujo plano mixed');close(els['metric-closed'].textContent,reference.cases[0].closed_flux,'flujo cerrado mixed');
els.challenge.value='radial';els.challenge.dispatch('change');els['prediction-options'].checkedValue=0;els['check-prediction'].dispatch('click');assert(els['prediction-feedback'].innerHTML.includes('no coincide')&&els['prediction-feedback'].innerHTML.includes('produce flujo plano'),'feedback incorrecto indica el término responsable');els['hint-button'].dispatch('click');assert(els['prediction-feedback'].appended?.some(x=>String(x.textContent).startsWith('Pista 1:')),'no añadió la pista gradual');
for(const id of ['omega','radial','vertical','radius','height','orientation','progress']){
 const el=els[id],old=el.value,oldHash=location.hash;
 if(id==='orientation'){el.value='-1';el.dispatch('input');const h1=location.hash;el.value='1';el.dispatch('input');assert(h1!==location.hash,'orientación no cambió estado compartible')}
 else{const min=id==='progress'?0:id==='radius'?.4:id==='height'?.3:-1.5,max=id==='progress'?360:id==='radius'?2:id==='height'?1.5:1.5;el.value=String(min);el.dispatch('input');const a=location.hash;el.value=String(max);el.dispatch('input');assert(a!==location.hash,`extremos sin estado distinto para ${id}`)}
 el.value=old;el.dispatch('input');assert(location.hash===oldHash,`el estado de ${id} no volvió a su hash previo`);
}
els['yaw-left'].dispatch('click');els['yaw-right'].dispatch('click');els['tilt-up'].dispatch('click');els['tilt-down'].dispatch('click');els['zoom-in'].dispatch('click');els['zoom-out'].dispatch('click');els['camera-reset'].dispatch('click');
els.challenge.value='rotation';els.challenge.dispatch('change');els['prediction-options'].checkedValue=1;els['check-prediction'].dispatch('click');els.progress.value='360';els.progress.dispatch('input');assert(els.balances.innerHTML.includes('Stokes')&&els.balances.innerHTML.includes('Divergencia'),'los teoremas no se compararon al completar la frontera');
els.challenge.value='rotation';els.challenge.dispatch('change');els['prediction-options'].checkedValue=1;els['check-prediction'].dispatch('click');els.speed.value='2';els.speed.dispatch('change');els.play.dispatch('click');let [fid,cb]=[...frames.entries()][0];assert(cb,'no frame de animación');frames.delete(fid);cb(1000);[fid,cb]=[...frames.entries()][0];assert(cb,'no se programó siguiente frame');frames.delete(fid);cb(1050);assert(Number(els['progress-value'].textContent.replace('°',''))>0,'reproducción no avanzó');els.play.dispatch('click');
assert(errors.length===0,`errores durante interacciones: ${errors.join('; ')}`);
console.log('A3-C12 headless: PASS; 9 autopruebas; 7 controles; 3 retos; cámara, orientación, paso/reproducción y claims.');
