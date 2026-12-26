(()=>{const id=document.body.dataset.sim,L=window.RETOS[id],done=L.map(()=>false),box=document.createElement('div');box.className='retos';
const paint=()=>{box.innerHTML='<strong>Retos</strong>'+L.map((r,i)=>`<p class="${done[i]?'ok':''}">${done[i]?'★':'☆'} ${r[0]}</p>`).join('')};paint();
window.onState=(d,p,st)=>{const q=document.querySelectorAll('.side .pane')[1];if(q&&!box.isConnected)q.prepend(box);L.forEach((r,i)=>{if(!done[i]&&r[1](p,d,st)){done[i]=true;paint()}})};
dispatchEvent(new Event('resize'));document.querySelector('.vhead .tabs button').click()})();
