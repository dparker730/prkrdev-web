window.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments)};
document.getElementById('yr').textContent=new Date().getFullYear();
// intro: after the CSS slash, type the name at a steady 70 ms behind a blinking cursor, then clear the cursor; skipped for reduced-motion users
if(!matchMedia('(prefers-reduced-motion:reduce)').matches){
const el=document.querySelector('h1 span'),cur='<u class="cur">_</u>',draw=n=>el.innerHTML=(n<4?'<b>'+'PRKR'.slice(0,n)+'</b>':'<b>PRKR</b><i>'+'dev'.slice(0,n-4)+'</i>')+cur;
draw(0);
for(let n=1;n<=7;n++)setTimeout(()=>draw(n),700+(n-1)*70);
setTimeout(()=>el.querySelector('.cur').remove(),700+6*70+1500);
}
const cards=[...document.querySelectorAll('.card')],name=c=>[...c.querySelector('strong').childNodes].find(n=>n.nodeType==3).textContent.trim();
// status dots: no-cors fetch resolves (opaque) when the site answers; only a network error marks it down
cards.forEach(c=>{const d=document.createElement('u');d.className='dot';d.setAttribute('role','img');d.setAttribute('aria-label','status unknown');c.querySelector('strong').prepend(d);
const ac=new AbortController(),t=setTimeout(()=>ac.abort(),8000);
fetch(c.href,{mode:'no-cors',cache:'no-store',signal:ac.signal}).then(()=>{d.className='dot ok';d.setAttribute('aria-label','reachable')}).catch(e=>{if(e.name!='AbortError'){d.className='dot down';d.setAttribute('aria-label','unreachable')}}).finally(()=>clearTimeout(t))});
// card tilt (pointer devices, no reduced motion)
if(matchMedia('(hover:hover) and (prefers-reduced-motion:no-preference)').matches)cards.forEach(c=>{
c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(700px) rotateX(${-y*4}deg) rotateY(${x*4}deg)`});
c.addEventListener('pointerleave',()=>c.style.transform='')});
// copy email
const cp=document.getElementById('cp');
if(navigator.clipboard){cp.hidden=false;cp.onclick=()=>navigator.clipboard.writeText('prkrdev@proton.me').then(()=>{cp.textContent='copied_';setTimeout(()=>cp.textContent='copy',1500)})}
// command prompt: additive, the page works without it
const f=document.getElementById('t'),q=document.getElementById('q'),o=document.getElementById('o');f.hidden=false;
const T=[['mono','#ffffff'],['green','#3ddc84'],['amber','#ffb347'],['violet','#a78bfa']];let ti=0;
const C={help:()=>'apps  tools  follow  contact  about  open <1-3>  clear\n\u2191 history  tab completes  / focuses',
tools:()=>[...document.querySelectorAll('.tool strong')].map(e=>e.firstChild.textContent.trim()).join('  '),
apps:()=>cards.map((c,i)=>(i+1)+'  '+name(c)).join('\n'),
follow:()=>[...document.querySelectorAll('ul a')].map(a=>a.textContent).join('  '),
contact:()=>'prkrdev@proton.me',
about:()=>document.getElementById('ab').textContent,
clear:()=>''};
// easter eggs: not listed in help or tab-complete
const E={whoami:()=>'visitor',ls:()=>'cortana-mcc/  detcoins/  sans/',date:()=>new Date().toDateString(),
theme:()=>{ti=(ti+1)%T.length;document.documentElement.style.setProperty('--acc',T[ti][1]);return 'theme: '+T[ti][0]}};
const names=[...Object.keys(C),'open'],hist=[];let hi=0;
// vercel custom events need a paid plan; only known command names are sent, never raw input
const track=n=>window.va&&window.va('event',{name:'command',data:{cmd:n}});
f.onsubmit=e=>{e.preventDefault();const v=q.value.trim().toLowerCase();q.value='';if(!v)return;
hist.push(v);hi=hist.length;
const m=v.match(/^open\s+([1-9])$/);
if(m&&cards[m[1]-1]){track('open');o.textContent='opening '+name(cards[m[1]-1])+'...';cards[m[1]-1].click()}
else if(C[v]){track(v);o.textContent=C[v]()}
else if(E[v]){track('egg');o.textContent=E[v]()}
else if(v.startsWith('sudo')){track('egg');o.textContent='nice try.'}
else{track('unknown');o.textContent='command not found: '+v+' (try help)'}};
q.addEventListener('keydown',e=>{
if(e.key=='ArrowUp'||e.key=='ArrowDown'){e.preventDefault();hi=Math.max(0,Math.min(hist.length,hi+(e.key=='ArrowUp'?-1:1)));q.value=hist[hi]||''}
else if(e.key=='Tab'&&q.value&&!e.shiftKey){const v=q.value.toLowerCase(),m=names.filter(n=>n.startsWith(v));
if(m.length==1){e.preventDefault();q.value=m[0]=='open'?'open ':m[0]}else if(m.length){e.preventDefault();o.textContent=m.join('  ')}}});
// "/" jumps to the prompt
document.addEventListener('keydown',e=>{if(e.key=='/'&&!e.target.closest('input,textarea')&&!e.ctrlKey&&!e.metaKey&&!e.altKey){e.preventDefault();q.focus()}});
