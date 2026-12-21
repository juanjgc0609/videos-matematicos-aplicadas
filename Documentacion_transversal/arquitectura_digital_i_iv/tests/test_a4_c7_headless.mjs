import fs from 'node:fs';
import vm from 'node:vm';

const html = fs.readFileSync(new URL('../../../Matematicas_Aplicadas_IV/02_Recursos_digitales/Simuladores_y_herramientas/simulador_retratos_fase_lineales.html', import.meta.url), 'utf8');
const script = html.match(/<script>\s*([\s\S]*?)<\/script>/)?.[1];
if (!script) throw new Error('No se encontró el script A4-C7.');
const ids = ['pedagogical-contract','challenge','question','choices','predict','hint','feedback','trace','det','x0','y0','duration','trace-v','det-v','x0-v','y0-v','duration-v','play','step','reset','motion-note','matrix','diagnostic','phase','phase-summary','plane','plane-summary','eigen','disc','kind','state','meaning','run-status'];
const errors=[],logs=[];
class MockContext {clearRect(){}fillRect(){}beginPath(){}moveTo(){}lineTo(){}stroke(){}fill(){}arc(){}closePath(){}setLineDash(){}setTransform(){}fillText(){}}
class MockElement {
 constructor(id=''){this.id=id;this.listeners={};this.value='';this.textContent='';this.innerHTML='';this.disabled=false;this.dataset={};this.width=id==='plane'?560:800;this.height=570;this.ctx=new MockContext();this.checkedValue=null;this.children=[]}
 addEventListener(type,fn){(this.listeners[type]??=[]).push(fn)} dispatch(type,extra={}){for(const fn of this.listeners[type]??[])fn({target:this,preventDefault(){},...extra})}
 querySelector(sel){return sel==='input:checked'&&this.checkedValue!==null?{value:String(this.checkedValue)}:null}append(...x){this.children.push(...x)}getBoundingClientRect(){return{width:this.id==='plane'?560:800,height:570}}getContext(){return this.ctx}
}
const els=Object.fromEntries(ids.map(id=>[id,new MockElement(id)]));
els['pedagogical-contract'].textContent=html.match(/<script id="pedagogical-contract" type="application\/json">([\s\S]*?)<\/script>/)?.[1]??'';
const document={getElementById:id=>els[id]??null,createElement:tag=>new MockElement(tag)};
const frames=new Map();let frameId=1;
const context={document,window:{devicePixelRatio:1,matchMedia:()=>({matches:false}),addEventListener(){}},requestAnimationFrame:fn=>{const id=frameId++;frames.set(id,fn);return id},cancelAnimationFrame:id=>frames.delete(id),console:{log(...a){logs.push(a.join(' '))},info(...a){logs.push(a.join(' '))},error(...a){errors.push(a.join(' '))}},Math,Number,String,Array,Object,JSON,URL,Date,Infinity,NaN};
vm.runInNewContext(script,context,{filename:'simulador_retratos_fase_lineales.html',timeout:8000});
const assert=(ok,msg)=>{if(!ok)throw new Error(msg)};
assert(errors.length===0,`errores al cargar: ${errors.join('; ')}`);for(const id of ['zero-eigenvalue-boundary','repeated-root-boundary','small-time-finite'])assert(logs.some(s=>s.includes(`[A4-C7 prueba:${id}] OK`)),`sin regresión de frontera ${id}`);
assert(logs.some(s=>s.includes('8/8 correctas')),`autopruebas fallidas: ${logs.join(' | ')}`);
const contract=JSON.parse(els['pedagogical-contract'].textContent);
for(const claim of contract.claims)for(const test of claim.tests)assert(logs.some(s=>s.includes(`[A4-C7 prueba:${test}] OK`)),`claim ${claim.id} sin prueba ${test}`);
for(const [challenge,answer,expect] of [['saddle',1,'Silla'],['center',0,'Centro lineal'],['repeat',1,'Nodo impropio']]){els.challenge.value=challenge;els.challenge.dispatch('change');els.choices.checkedValue=answer;els.predict.dispatch('click');assert(els.feedback.innerHTML.includes('Predicción correcta'),`predicción no validada en ${challenge}`);assert(els.kind.textContent.includes(expect),`clasificación incorrecta en ${challenge}`);assert(els['phase-summary'].textContent.includes('órbitas exactas'),'resumen no describe las órbitas');els.step.dispatch('click');assert(els.state.textContent.slice(1,-1).split(',').every(x=>Number.isFinite(Number(x))),'estado temporal no renderizado')}
els.challenge.value='saddle';els.challenge.dispatch('change');els.choices.checkedValue=0;els.predict.dispatch('click');assert(els.feedback.innerHTML.includes('no coincide')&&els.feedback.innerHTML.includes('δ=0'),'feedback no explica el autovalor nulo');els.hint.dispatch('click');assert(els.feedback.children.some(x=>x.textContent.startsWith('Pista 1:')),'no entregó primera pista');
for(const [id,value] of [['trace',2.5],['det',-2],['x0',-2],['y0',2],['duration',5]]){const old=els[id].value;els[id].value=String(value);els[id].dispatch('input');assert(els['phase-summary'].textContent.length>40,`resumen vacío al cambiar ${id}`);els[id].value=old;els[id].dispatch('input')}
els.trace.value='2.5';els.det.value='-2';els.x0.value='2';els.y0.value='2';els.duration.value='5';for(const id of ['trace','det','x0','y0','duration'])els[id].dispatch('input');assert(els['phase-summary'].textContent.includes('salen del marco visible'),'no se avisó del recorte de órbita');els.challenge.value='free';els.challenge.dispatch('change');els.play.dispatch('click');let [fid,cb]=[...frames.entries()][0];assert(cb,'no inició reproducción');frames.delete(fid);cb(1000);[fid,cb]=[...frames.entries()][0];frames.delete(fid);cb(1050);assert(els['run-status'].textContent.startsWith('Tiempo'),'no avanzó el tiempo');els.play.dispatch('click');
assert(errors.length===0,`errores de interacción: ${errors.join('; ')}`);
console.log('A4-C7 headless: PASS; 5 autopruebas; 5 controles extremos; 3 retos; clasificación, órbitas exactas, paso/reproducción y pistas.');
