/* GPL-3.0-or-later. Compact workspace. */
const settings11=document.querySelector('.settings'), left11=document.querySelector('main>section'), right11=document.querySelector('main>section:nth-child(2)');
panel.open=false;
function fold11(title,nodes,parent,before=null){const d=document.createElement('details');d.className='fold11';const s=document.createElement('summary');s.textContent=title;d.append(s);parent.insertBefore(d,before);nodes.forEach(n=>d.append(n));return d}
fold11('Modellübersicht',[$('modelCards')],left11,$('modelCards'));
fold11('Referenzzeichnung & Produktfotos',[$('modelPhoto'),gallery],left11,$('modelPhoto'));
const desc11=$('desc');fold11('Modellbeschreibung',[desc11],left11,desc11);
const actions11=document.createElement('div');actions11.className='renderbar11';left11.insertBefore(actions11,$('render'));actions11.append($('render'));
const plate11=$('plates');right11.insertBefore(plate11,$('preview'));
const exp11=right11.querySelectorAll('.buttons');fold11('Weitere Exportformate',[exp11[1]],right11,exp11[1]);
const sg11=settings11.querySelector('.settingsgrid');for(const l of sg11.children){const n=l.firstChild;if(n.nodeType===3){const span=document.createElement('span');span.textContent=n.textContent;l.replaceChild(span,n)}}
$('kerf').previousElementSibling.textContent='Schnittspalt ges. (mm)';
const mobile11=document.createElement('button');mobile11.textContent='Zur Vorschau ↓';mobile11.className='mobile11';mobile11.onclick=()=>right11.scrollIntoView({behavior:'smooth'});actions11.append(mobile11);
