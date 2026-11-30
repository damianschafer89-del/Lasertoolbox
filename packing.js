/* GPL-3.0-or-later. V11 multi-strategy MaxRects packing. */
function packParts(parts,W,H,m,gap,rot){
 const eps=1e-7, area=p=>p.w*p.h, long=p=>Math.max(p.w,p.h), short=p=>Math.min(p.w,p.h);
 const orders=[area,long,short,p=>p.w,p=>p.h,p=>p.w+p.h]; let best=null;
 function split(f,u){if(u.x>=f.x+f.w-eps||u.x+u.w<=f.x+eps||u.y>=f.y+f.h-eps||u.y+u.h<=f.y+eps)return [f];let a=[];if(u.x>f.x+eps)a.push({x:f.x,y:f.y,w:u.x-f.x,h:f.h});if(u.x+u.w<f.x+f.w-eps)a.push({x:u.x+u.w,y:f.y,w:f.x+f.w-u.x-u.w,h:f.h});if(u.y>f.y+eps)a.push({x:f.x,y:f.y,w:f.w,h:u.y-f.y});if(u.y+u.h<f.y+f.h-eps)a.push({x:f.x,y:u.y+u.h,w:f.w,h:f.y+f.h-u.y-u.h});return a}
 const contains=(a,b)=>a.x<=b.x+eps&&a.y<=b.y+eps&&a.x+a.w>=b.x+b.w-eps&&a.y+a.h>=b.y+b.h-eps;
 const fresh=()=>({free:[{x:m,y:m,w:W-2*m+gap,h:H-2*m+gap}],items:[],right:m,bottom:m});
 const cmp=(a,b)=>{for(let i=0;i<a.length;i++){if(Math.abs(a[i]-b[i])>eps)return a[i]-b[i]}return 0};
 for(const order of (parts.length>300?orders.slice(0,2):orders))for(const mode of (parts.length>300?[0,1]:[0,1,2,3])){
  const sheets=[];for(const p of [...parts].sort((a,b)=>order(b)-order(a)||area(b)-area(a))){let choice=null;
   for(let i=0;i<=sheets.length;i++){if(i===sheets.length&&choice)break;const sh=sheets[i]||fresh();for(const f of sh.free)for(const turn of rot?[false,true]:[false]){const w=(turn?p.h:p.w)+gap,h=(turn?p.w:p.h)+gap;if(w>f.w+eps||h>f.h+eps)continue;const a=f.w-w,b=f.h-h,s=Math.min(a,b),l=Math.max(a,b),waste=f.w*f.h-w*h;const rank=mode===0?[s,l,waste,f.y,f.x]:mode===1?[waste,s,l,f.y,f.x]:mode===2?[f.y+h,f.x,s,l]:[l,s,waste,f.y,f.x];if(!choice||cmp(rank,choice.rank)<0)choice={sh,i,turn,rank,u:{x:f.x,y:f.y,w,h}};}}
   if(!choice)throw Error('Mindestens eine Bauteilgruppe ist grösser als die Platte.');const {sh,i,turn,u}=choice;if(i===sheets.length)sheets.push(sh);sh.items.push({p,x:u.x,y:u.y,turn});sh.right=Math.max(sh.right,u.x+u.w-gap);sh.bottom=Math.max(sh.bottom,u.y+u.h-gap);const free=sh.free.flatMap(f=>split(f,u));sh.free=free.filter((f,j)=>!free.some((g,k)=>k!==j&&contains(g,f)&&(!contains(f,g)||k<j)));
  }
  const rank=[sheets.length,sheets.reduce((s,p)=>s+(p.right-m)*(p.bottom-m),0),sheets.reduce((s,p)=>s+p.bottom-m,0)];if(!best||cmp(rank,best.rank)<0)best={sheets,rank};
 }
 return best.sheets;
}
if(typeof module!=='undefined')module.exports=packParts;
