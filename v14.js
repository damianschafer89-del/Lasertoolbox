/* GPL-3.0-or-later. Fixed workspace and preview controls. */
(()=>{
const right=right11,left=left11,host=$('preview'),bar=document.querySelector('.previewbar13'),prefs=document.querySelector('.previewSettings13');
const heading=right.querySelector('h2');heading.textContent='Laservorschau';
const fit=[...bar.querySelectorAll('button')].find(b=>b.textContent==='Einpassen');const full=[...bar.querySelectorAll('button')].find(b=>b.textContent==='Vollbild');
const top=document.createElement('div');top.className='top14';top.append($('render'),fit);right.insertBefore(top,host);actions11.remove();
const frame=document.createElement('div');frame.className='frame14';right.insertBefore(frame,top);frame.append(top,host,bar,$('plates'));const exports=right.querySelectorAll('.buttons');const exportArea=document.createElement('div');exportArea.className='exports14';exports.forEach(e=>exportArea.append(e));right.querySelectorAll('.fold11').forEach(e=>{if(!e.children.length||e.children.length===1)e.remove()});frame.after(prefs,exportArea);
const info=document.createElement('div');info.className='info14';info.append($('status'),plateNote12,$('size'),$('shareStatus'));exportArea.after(info);
const secondary=document.createElement('details');secondary.className='secondary14';secondary.innerHTML='<summary>Montageansicht und Hinweise</summary>';right.append(secondary);for(const n of [...right.children])if(![heading,frame,prefs,exportArea,info,secondary].includes(n))secondary.append(n);
const oldShow=showPlates;showPlates=function(item){oldShow(item);const box=$('plates'),sel=box.querySelector('select');if(!sel)return;const prev=document.createElement('button'),next=document.createElement('button');prev.textContent='‹';next.textContent='›';prev.title='Vorherige Platte';next.title='Nächste Platte';prev.setAttribute('aria-label',prev.title);next.setAttribute('aria-label',next.title);function sync(){prev.disabled=sel.selectedIndex<=0;next.disabled=sel.selectedIndex>=sel.options.length-1}function step(d){sel.selectedIndex+=d;sel.dispatchEvent(new Event('change'));sync()}prev.onclick=()=>step(-1);next.onclick=()=>step(1);sel.addEventListener('change',sync);box.prepend(prev);sel.after(next);sync()};
function setFull(on){document.body.classList.toggle('workspaceFull14',on);full.textContent=on?'Vollbild verlassen':'Vollbild';full.setAttribute('aria-pressed',String(on));}full.onclick=()=>setFull(!document.body.classList.contains('workspaceFull14'));document.addEventListener('keydown',e=>{if(e.key==='Escape')setFull(false)});
// On narrow screens keep the preview above the independently scrolling parameters.
const mq=matchMedia('(max-width:800px)');function mobile(){document.body.classList.toggle('mobile14',mq.matches)}mq.addEventListener('change',mobile);mobile();
})();
