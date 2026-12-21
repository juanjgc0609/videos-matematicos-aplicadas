import fs from 'node:fs';
import vm from 'node:vm';

const htmlUrl = new URL('../../../Matematicas_Aplicadas_I/02_Recursos_digitales/Simuladores_y_herramientas/simulador_convergencia_error.html', import.meta.url);
const html = fs.readFileSync(htmlUrl, 'utf8');
const reference = JSON.parse(fs.readFileSync(new URL('./reference_sqrt2_a1_c7.json', import.meta.url), 'utf8'));
const script = html.match(/<script>\s*([\s\S]*?)<\/script>/)?.[1];
if (!script) throw new Error('No se encontró el script propio A1-C7.');
const ids = ['pedagogical-contract','challenge','challenge-question','prediction-options','check-prediction','hint-button','prediction-feedback','x0','alpha','max-k','tolerance','speed','x0-value','alpha-value','max-k-value','play','step','reset','motion-note','formula-now','interpretation','share-state','error-canvas','error-summary','order-canvas','order-summary','bracket-canvas','bracket-summary','metric-error','metric-relative','metric-residual','metric-cost','methods','rate-note','run-status'];
const errors=[],logs=[];
class MockContext { clearRect(){} fillRect(){} beginPath(){} moveTo(){} lineTo(){} stroke(){} fill(){} arc(){} closePath(){} setLineDash(){} setTransform(){} fillText(){} rect(){} }
class MockElement {
  constructor(id=''){this.id=id;this.listeners={};this.value='';this.textContent='';this.innerHTML='';this.disabled=false;this.dataset={};this.tagName=['challenge','tolerance','speed'].includes(id)?'SELECT':'INPUT';this.width=['order-canvas'].includes(id)?650:800;this.height=id==='bracket-canvas'?245:390;this.ctx=new MockContext();this.checkedValue=null;this.children=[]}
  addEventListener(type,fn){(this.listeners[type]??=[]).push(fn)}
  dispatch(type,extra={}){for(const fn of this.listeners[type]??[])fn({target:this,preventDefault(){},...extra})}
  querySelector(sel){return sel==='input:checked'&&this.checkedValue!==null?{value:String(this.checkedValue)}:null}
  append(...items){this.children.push(...items)}
  getBoundingClientRect(){return {width:this.id==='order-canvas'?650:800,height:this.id==='bracket-canvas'?245:390}}
  getContext(){return this.ctx}
}
const els=Object.fromEntries(ids.map(id=>[id,new MockElement(id)]));
els['pedagogical-contract'].textContent=html.match(/<script id="pedagogical-contract" type="application\/json">([\s\S]*?)<\/script>/)?.[1]??'';
const document={getElementById:id=>els[id]??null,createElement:tag=>new MockElement(tag)};
const location={hash:'',pathname:'/simulador_convergencia_error.html',search:'',href:'http://local/simulador_convergencia_error.html'};
const frames=new Map();let frameId=1;
const context={document,location,history:{replaceState(_s,_t,url){const u=new URL(url,'http://local');location.hash=u.hash;location.href=u.href}},window:{devicePixelRatio:1,matchMedia:()=>({matches:false}),addEventListener(){}},requestAnimationFrame:fn=>{const id=frameId++;frames.set(id,fn);return id},cancelAnimationFrame:id=>frames.delete(id),console:{log(...a){logs.push(a.join(' '))},info(...a){logs.push(a.join(' '))},error(...a){errors.push(a.join(' '))}},Math,Number,String,Array,Object,JSON,URL,Date,Infinity,NaN};
vm.runInNewContext(script,context,{filename:'simulador_convergencia_error.html',timeout:8000});
const assert=(ok,msg)=>{if(!ok)throw new Error(msg)};
assert(errors.length===0,`errores al cargar: ${errors.join('; ')}`);
assert(logs.some(s=>s.includes('9/9 correctas')),`autopruebas fallidas: ${logs.join(' | ')}`);
const contract=JSON.parse(els['pedagogical-contract'].textContent);
for(const claim of contract.claims)for(const test of claim.tests)assert(logs.some(s=>s.includes(`[A1-C7 prueba:${test}] OK`)),`claim ${claim.id} sin prueba pasada ${test}`);
assert(els['metric-error'].textContent==='—','se revelaron resultados antes de predecir');
for(const [challenge,answer] of [['near',1],['far',1],['break',0]]){
  els.challenge.value=challenge;els.challenge.dispatch('change');assert(els['challenge-question'].textContent.length>15,`sin consigna ${challenge}`);
  els['prediction-options'].checkedValue=answer;els['check-prediction'].dispatch('click');assert(els['prediction-feedback'].innerHTML.includes('Predicción correcta'),`evaluación falló: ${challenge}`);
  assert(els['metric-error'].textContent!=='—'&&els['error-summary'].textContent.includes('Error Newton'),'no se revelaron resultados tras predecir');
  els.step.dispatch('click');assert(els['formula-now'].innerHTML.includes('<math'),'paso no actualizó fórmula');
}
els.challenge.value='near';els.challenge.dispatch('change');els['prediction-options'].checkedValue=0;els['check-prediction'].dispatch('click');assert(els['prediction-feedback'].innerHTML.includes('no coincide'),'no detectó predicción errónea');els['hint-button'].dispatch('click');assert(els['prediction-feedback'].children.some(x=>x.textContent.startsWith('Pista 1:')),'no añadió pista gradual');
els.challenge.value='free';els.challenge.dispatch('change');
for(const [id,value] of [['x0',3],['alpha',1],['max-k',32],['tolerance','1e-12']]){els[id].value=String(value);els[id].dispatch(id==='tolerance'?'change':'input');assert(location.hash.length>12,`estado compartible no cambió con ${id}`)}
els.x0.value='0';els.x0.dispatch('input');els.step.dispatch('click');assert(els['methods'].innerHTML.includes('f′(x)=0'),'el caso de derivada nula no se informa en la tabla');
els.challenge.value='near';els.challenge.dispatch('change');els['prediction-options'].checkedValue=1;els['check-prediction'].dispatch('click');els.speed.value='2';els.speed.dispatch('change');els.play.dispatch('click');let [id,cb]=[...frames.entries()][0];assert(cb,'no inició reproducción');frames.delete(id);cb(1000);[id,cb]=[...frames.entries()][0];assert(cb,'no programó el siguiente frame');frames.delete(id);cb(1050);[id,cb]=[...frames.entries()][0];assert(cb,'no programó el tercer frame');frames.delete(id);cb(1300);assert(els['run-status'].textContent.includes('Iteración'),'la reproducción no actualizó el estado');els.play.dispatch('click');
const root=Number(reference.sqrt2);assert(Math.abs(root-Math.SQRT2)<1e-15,'referencia de alta precisión inválida');
els.x0.value='1.6';els.alpha.value='0.35';els['max-k'].value='20';els.tolerance.value='1e-8';els.x0.dispatch('input');els.alpha.dispatch('input');els['max-k'].dispatch('input');els.tolerance.dispatch('change');
els.challenge.value='free';els.challenge.dispatch('change');for(let k=0;k<8;k++)els.step.dispatch('click');assert(els['methods'].innerHTML.includes('1.4142'),'las iteraciones no se aproximan a la raíz de referencia');
assert(errors.length===0,`errores durante interacciones: ${errors.join('; ')}`);
console.log('A1-C7 headless: PASS; 9 autopruebas; 4 controles; 3 retos; predicción, error/residuo, cota certificada, estados extremos, reproducción y referencia sqrt(2).');
