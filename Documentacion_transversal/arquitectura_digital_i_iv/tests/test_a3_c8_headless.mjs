import fs from 'node:fs';
import vm from 'node:vm';

const htmlPath = new URL('../../../Matematicas_Aplicadas_III/02_Recursos_digitales/Simuladores_y_herramientas/simulador_iteraciones_espectrales.html', import.meta.url);
const html = fs.readFileSync(htmlPath, 'utf8');
const eigenReference = JSON.parse(fs.readFileSync(new URL('./reference_eigs_a3_c8.json', import.meta.url), 'utf8'));
const script = html.match(/<script>\s*([\s\S]*?)<\/script>/)?.[1];
if (!script) throw new Error('No se encontró el script autocontenido del simulador.');

const ids = ['pedagogical-contract','a','b','c','d','angle','max-k','challenge','challenge-question','prediction-options','check-prediction','hint-button','prediction-feedback','angle-value','max-k-value','play','step','reset','speed','motion-note','formula','interpretation','share-state','state-canvas','spectrum-canvas','error-canvas','state-summary','spectrum-summary','metric-k','metric-rho','metric-residual','metric-relative','metric-cost','history','rate-note','run-status'];
const errors=[],logs=[];
class MockContext {
  constructor(){this.calls=0}
  clearRect(){this.calls++} fillRect(){this.calls++} beginPath(){} moveTo(){} lineTo(){} stroke(){} fill(){} arc(){} closePath(){} setLineDash(){} setTransform(){} fillText(){}
}
class MockElement {
  constructor(id=''){this.id=id;this.listeners={};this.value='';this.textContent='';this.innerHTML='';this.disabled=false;this.dataset={};this.style={};this.attributes={};this.checkedValue=null;this.ctx=new MockContext();this.width=400;this.height=400}
  addEventListener(type,fn){(this.listeners[type]??=[]).push(fn)}
  dispatch(type){for(const fn of this.listeners[type]??[])fn({target:this})}
  querySelector(sel){return sel==='input:checked'&&this.checkedValue!==null?{value:String(this.checkedValue)}:null}
  append(...items){this.appended=(this.appended??[]).concat(items)}
  setAttribute(k,v){this.attributes[k]=v}
  removeAttribute(k){delete this.attributes[k]}
  getBoundingClientRect(){return {width:480,height:this.id==='error-canvas'?230:480}}
  getContext(){return this.ctx}
}
const els=Object.fromEntries(ids.map(id=>[id,new MockElement(id)]));
els['pedagogical-contract'].textContent=html.match(/<script id="pedagogical-contract" type="application\/json">([\s\S]*?)<\/script>/)?.[1]??'';
for(const [id,value] of Object.entries({a:'0.40',b:'0.70',c:'0.70',d:'-1.60',angle:'45','max-k':'40',challenge:'negative',speed:'1'}))els[id].value=value;
const document={getElementById:id=>els[id]??null,createElement:tag=>new MockElement(tag)};
const location={hash:'',pathname:'/simulador_iteraciones_espectrales.html',search:'',href:'http://local/simulador_iteraciones_espectrales.html'};
const frames=new Map();let nextFrame=1;
const context={document,location,history:{replaceState(_s,_t,url){const u=new URL(url,'http://local');location.hash=u.hash;location.href=u.href}},window:{matchMedia:()=>({matches:false}),addEventListener(){}},requestAnimationFrame:fn=>{const id=nextFrame++;frames.set(id,fn);return id},cancelAnimationFrame:id=>frames.delete(id),console:{log(...a){logs.push(a.join(' '))},info(...a){logs.push(a.join(' '))},error(...a){errors.push(a.join(' '))}},Math,Number,String,Array,Object,JSON,URL,Date,Infinity,NaN};
vm.runInNewContext(script,context,{filename:'simulador_iteraciones_espectrales.html',timeout:5000});
const highScale=context.eig2Stable({a:1e8,b:1,c:1,d:2e-8}).map((z)=>z.re).sort((x,y)=>y-x);
if(Math.abs(highScale[0]-Number(eigenReference.eigenvalues[0]))>3e-8||Math.abs(highScale[1]-Number(eigenReference.eigenvalues[1]))>1e-22)throw new Error('stable eigenvalue routine disagrees with persisted high-precision reference');
const assert=(ok,message)=>{if(!ok)throw new Error(message)};
assert(errors.length===0,`errores de consola durante carga: ${errors.join('; ')}`);
assert(logs.some(x=>x.includes('9/9 correctas')),`las autopruebas numéricas no pasaron todas: ${logs.join(' | ')}`);
const contract=JSON.parse(els['pedagogical-contract'].textContent);
for(const claim of contract.claims)for(const id of claim.tests)assert(logs.some(x=>x.includes(`[A3-C8 prueba:${id}] OK`)),`claim ${claim.id} no está enlazado a una prueba pasada: ${id}`);
assert(contract.predictions.every(p=>p.evaluator==='dominantEigenvalueByModulus'||p.evaluator==='initialProjectionOnDominantEigenvector'||p.evaluator==='realEigenvalueExistence'),'hay evaluador declarado que no tenga implementación');
assert(els['metric-rho'].textContent==='—'&&els.history.innerHTML.includes('Registra primero'),'el reto mostró cálculos antes de registrar la predicción');
assert(/^#a-[pn]\d{3}-b-[pn]\d{3}-c-[pn]\d{3}-d-[pn]\d{3}-t-\d{3}-k-\d{2}$/.test(location.hash),'el estado de URL no cumple el formato compartible');

for(const id of ['a','b','c','d','angle','max-k']){
  const el=els[id],old=el.value,oldHash=location.hash;
  const output=()=>[els['angle-value'].textContent,els['max-k-value'].textContent,els['metric-rho'].textContent,els['metric-residual'].textContent,els.formula.textContent].join('|');
  const min=id==='angle'?-180:id==='max-k'?1:-3;
  const max=id==='angle'?180:id==='max-k'?60:3;
  const initial=output();el.value=String(min);el.dispatch('input');const h1=location.hash,omin=output();
  el.value=String(max);el.dispatch('input');const h2=location.hash,omax=output();
  assert(h1!==h2,`el control ${id} no produjo estados distintos en los extremos`);
  assert(omin!==omax||omin!==initial,`el control ${id} no cambió ninguna representación observada`);
  assert(!/NaN|Infinity/.test(els.formula.textContent+els.interpretation.textContent+els['metric-rho'].textContent),`estado no finito al llevar ${id} a extremos`);
  el.value=old;el.dispatch('input');assert(location.hash===oldHash,`el estado no se restauró tras mover ${id}`);
}

for(const [id,answer] of [['negative',1],['orthogonal',1],['complex',1]]){
  els.challenge.value=id;els.challenge.dispatch('change');
  assert(els['challenge-question'].textContent.length>10,`falta la pregunta del reto ${id}`);
  els['prediction-options'].checkedValue=answer;els['check-prediction'].dispatch('click');
  assert(els['prediction-feedback'].innerHTML.includes('Predicción correcta'),`falló la retroalimentación de ${id}`);
  assert(els['metric-rho'].textContent!=='—'&&els['metric-relative'].textContent!=='—'&&els['metric-cost'].textContent.includes('4 mult.'),`no se revelaron métricas cuantitativas en ${id}`);
  assert(els['state-summary'].textContent.includes('Iteración 0')&&els['spectrum-summary'].textContent.includes('Valores propios'),'faltan alternativas textuales para las gráficas');
  assert(!els.play.disabled,'play no se habilitó luego de revelar');
  els.step.dispatch('click');assert(els['metric-k'].textContent==='1',`avance paso a paso falló en ${id}`);
}

els.challenge.value='negative';els.challenge.dispatch('change');els['prediction-options'].checkedValue=0;els['check-prediction'].dispatch('click');
assert(els['prediction-feedback'].innerHTML.includes('no coincide'),'la retroalimentación no detectó una predicción incorrecta');assert(els['prediction-feedback'].innerHTML.includes('signo de λ'),'la retroalimentación explica el error específico de signo frente a módulo');
els.step.dispatch('click');
assert(els['metric-cost'].textContent.includes('8 mult.'),'el costo acumulado no avanzó al primer paso');

els.challenge.value='negative';els.challenge.dispatch('change');els['prediction-options'].checkedValue=1;els['check-prediction'].dispatch('click');
els['hint-button'].disabled=false;els.challenge.value='complex';els.challenge.dispatch('change');els['hint-button'].dispatch('click');assert(els['prediction-feedback'].appended?.some(x=>String(x.textContent).startsWith('Pista 1:')),'el sistema de pistas progresivas no respondió');
els.challenge.value='negative';els.challenge.dispatch('change');els.a.value='3.5';els.a.dispatch('input');assert(els.interpretation.textContent.includes('se limitó'),'un valor fuera del rango se recortó sin mensaje');
els.challenge.value='negative';els.challenge.dispatch('change');
els['prediction-options'].checkedValue=1;els['check-prediction'].dispatch('click');
els.speed.value='2';els.speed.dispatch('change');els.play.dispatch('click');
const [fid,callback]=[...frames.entries()][0];assert(callback,'no se solicitó un frame al reproducir');frames.delete(fid);callback(1000);const [fid2,callback2]=[...frames.entries()][0];assert(callback2,'no se programó el siguiente frame');frames.delete(fid2);callback2(1350);assert(Number(els['metric-k'].textContent)>0,'la reproducción no avanzó iteraciones');
els.play.dispatch('click');
assert(errors.length===0,`errores de consola tras interacciones: ${errors.join('; ')}`);
console.log('A3-C8 headless: PASS; 6 controles continuos extremos; 3 retos; paso/reproducción; hash y ausencia de NaN/errores.');
