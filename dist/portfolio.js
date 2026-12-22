'use strict';
const get = s => document.querySelector(s);
const icon = id => '<svg aria-hidden="true"><use href="#'+id+'"/></svg>';
const root = document.documentElement;
const menu = get('#open-nav');
const nav = get('#navigation');
function setMenu(open) {
  nav.classList.toggle('expanded',open);
  menu.setAttribute('aria-expanded',String(open));
  menu.setAttribute('aria-label',open?'Close navigation':'Open navigation');
  menu.innerHTML=icon(open?'cross':'menu');
}
menu.onclick=e=>{
  const opening=!nav.classList.contains('expanded');
  setMenu(opening);
  if(opening&&e.detail===0)nav.querySelector('a').focus();
};
document.addEventListener('click',e=>{
  if(nav.classList.contains('expanded')&&!e.composedPath().includes(menu))setMenu(false);
});
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&nav.classList.contains('expanded')){setMenu(false);menu.focus()}
});
document.addEventListener('focusin',e=>{
  if(nav.classList.contains('expanded')&&!get('header').contains(e.target))setMenu(false);
});
const appearance=get('#appearance');
function setTheme(light){
  root.classList.toggle('light',light);
  appearance.innerHTML=icon(light?'moon':'sun');
  appearance.title=light?'Switch to dark mode':'Switch to light mode';
  appearance.setAttribute('aria-label',appearance.title);
  get('meta[name="theme-color"]').content=light?'#ffffff':'#060d12';
}
setTheme(root.classList.contains('light'));
appearance.onclick=()=>{
  setTheme(!root.classList.contains('light'));
  try { localStorage.setItem('mm-appearance',root.classList.contains('light')?'light':'dark') } catch {}
};
const params=new URLSearchParams(location.search);
if(get('.collection')){
  const collection=get('.collection');
  const projects=Array.from(collection.children);
  const choices=Array.from(get('.choices').children);
  const input=get('input[type=search]');
  const layout=Array.from(get('.modes').children);
  const reset=get('.reset');
  if(params.get('type')==='AI & ML')params.set('type','Python');
  let group=choices.find(b=>b.textContent===params.get('type'))||choices[0];
  input.value=params.get('q')||'';
  const batch=8;
  const pager=get('.more-projects'),more=get('#more');
  const shown=get('#shown'),progress=pager.querySelector('progress');
  let limit=[16,24].includes(Number(params.get('show')))?Number(params.get('show')):batch;
  let matched=[];
  function update(write=true,expand=false){
    const onlyLive=group.textContent==='Live';
    collection.classList.toggle('live-only',onlyLive);
    const title=get('#gallery-title');
    if(title)title.textContent=onlyLive?'Live':'All';
    const terms=input.value.toLowerCase().trim().split(/\s+/);
    choices.forEach(b=>b.setAttribute('aria-pressed',String(b===group)));
    matched=projects.filter(card=>(group===choices[0]||(onlyLive?card.dataset.live==='true':card.dataset.kind===group.textContent))&&terms.every(term=>card.dataset.query.includes(term)));
    const n=matched.length;
    const subset=matched.slice(0,limit);
    projects.forEach(card=>card.hidden=!subset.includes(card));
    get('#total').textContent=n;
    const unit=get('#project-unit');
    if(unit)unit.textContent=n===1?'project':'projects';
    const announcement='Showing '+subset.length+' of '+n+(n===1?' project':' projects');
    get('#match').textContent=announcement;
    shown.textContent=announcement;
    pager.hidden=n<=batch;
    more.querySelector('span').textContent=limit>=n?'Show less':'See more';
    more.classList.toggle('collapse',limit>=n);
    progress.max=n||1;progress.value=subset.length;
    reset.hidden=n!==0;
    if(write){
      if(!expand)collection.dispatchEvent(new Event("filtered"));
      if(input.value)params.set('q',input.value);else params.delete('q');
      if(group!==choices[0])params.set('type',group.textContent);else params.delete('type');
      if(limit>batch)params.set('show',String(limit));else params.delete('show');
      const query=params.toString();
      history.replaceState(null,'',location.pathname+(query?'?'+query:'')+location.hash);
    }
  }
  more.onclick=e=>{
    const oldLimit=limit;
    const expanding=limit<matched.length;
    limit=expanding?limit+batch:batch;
    update(true,expanding);
    if(expanding){
      const first=matched[oldLimit];
      if(e.detail===0)first.querySelector('h3 a').focus({preventScroll:true});
      if(first.getBoundingClientRect().top>innerHeight*.55)first.scrollIntoView({block:'start'});
    }else{
      if(e.detail===0)group.focus({preventScroll:true});
      get('#projects').scrollIntoView({block:'start'});
    }
  };
  function setView(isList){
    collection.classList.toggle('list',isList);
    layout.forEach((b,i)=>b.setAttribute('aria-pressed',String(isList===(i===1))));
  }
  layout.forEach((b,i)=>b.onclick=()=>{
    setView(i===1);
    try{sessionStorage.setItem('mm-layout',i===1?'list':'grid')}catch{}
  });
  try{setView(sessionStorage.getItem('mm-layout')==='list')}catch{}
  choices.forEach(b=>b.onclick=()=>{group=b;limit=batch;update()});
  input.oninput=()=>{limit=batch;update()};
  reset.querySelector('button').onclick=()=>{input.value='';group=choices[0];limit=batch;update();input.focus()};
  update(false);
}
let timer;
function notice(message){
  const toast=get('#toast');
  clearTimeout(timer);toast.textContent=message;toast.hidden=false;
  timer=setTimeout(()=>toast.hidden=true,2600);
}
async function copyText(text,label){
  try{await navigator.clipboard.writeText(text);notice(label);return}
  catch{
    const temp=document.createElement('textarea');
    temp.value=text;temp.style='position:fixed;top:0;left:0;opacity:0';
    document.body.append(temp);temp.select();
    let ok=false;
    try{ok=document.execCommand('copy')}catch{}
    temp.remove();
    if(ok)notice(label);else window.prompt('Select and copy this text',text);
  }
}
const copy=get('.copy');
if(copy)copy.onclick=()=>copy.dataset.copy==='url'?copyText(location.href,'Project link copied'):copyText(get('.address a').textContent,'Email address copied');
const form=get('#compose');
if(form){
  const address=get('.address a').textContent;
  const subject=get('#subject');
  const message=form.elements.message;
  if(params.get('project'))subject.value=('Question about '+params.get('project').replace(/[\r\n]/g,' ')).slice(0,115);
  const topics=Array.from(form.querySelectorAll('[data-topic]'));
  const projectSubject=subject.value;
  if(projectSubject)topics[2].dataset.topic=projectSubject;
  const markTopic=button=>{
    topics.forEach(b=>b.setAttribute('aria-pressed',String(button===b)));
    message.placeholder=button?.dataset.hint||'Hi Mandeep, …';
  };
  if(projectSubject)markTopic(topics[2]);
  topics.forEach(button=>button.onclick=()=>{
    const auto=!subject.value.trim()||topics.some(t=>t.dataset.topic===subject.value);
    if(auto)subject.value=button.dataset.topic;
    markTopic(button);
    get('#draftinfo').hidden=true;
  });
  form.addEventListener('input',()=>get('#draftinfo').hidden=true);
  const body=()=>message.value.trim()+'\r\n\r\n'+form.elements.sender.value.trim();
  function validate(){
    message.setCustomValidity(message.value.trim()?'':'Please write a message.');
    return form.reportValidity();
  }
  message.oninput=()=>message.setCustomValidity('');
  form.onsubmit=e=>{
    e.preventDefault();
    if(!validate())return;
    const url='mailto:'+address+'?subject='+encodeURIComponent(subject.value.trim())+'&body='+encodeURIComponent(body());
    const note=get('#draftinfo');
    note.textContent='If your email app didn’t open, copy the draft and send it to '+address+'.';
    note.hidden=false;
    location.href=url;
  };
  get('#copydraft').onclick=()=>{
    if(validate())copyText('To: '+address+'\nSubject: '+subject.value.trim()+'\n\n'+body(),'Email draft copied');
  };
  const clock=new Intl.DateTimeFormat('en-IN',{hour:'numeric',minute:'2-digit',hour12:true,timeZone:'Asia/Kolkata'});
  const tick=()=>get('#time').textContent=clock.format(new Date())+' IST';
  tick();setInterval(tick,15000);
}

// A low-contrast wave behind the portrait. Pause drawing off screen.
const canvas=get('#waves');
if(canvas){
  const ctx=canvas.getContext('2d'), reduce=matchMedia('(prefers-reduced-motion: reduce)');
  let w=0,h=0,frame=0,active=false,last=0,pointer=0,target=0;
  const renderWave=t=>{
    ctx.clearRect(0,0,w,h);
    const gradient=ctx.createLinearGradient(0,0,w,0);
    const phone=w<=740;
    gradient.addColorStop(0,'rgba(40,185,170,'+(phone?'.45':'0')+')');
    gradient.addColorStop(.34,'rgba(54,205,190,'+(phone?'.27':'0')+')');
    gradient.addColorStop(.53,'rgba(100,230,210,.36)');
    gradient.addColorStop(.67,'rgba(114,146,254,.45)');gradient.addColorStop(.81,'rgba(45,188,227,.42)');
    gradient.addColorStop(1,'rgba(80,240,214,.71)');
    ctx.strokeStyle=gradient;
    ctx.lineWidth=.94;
    for(let i=0;i<33;i++){
      const f=i/32;
      const shift=Math.sin(t+f*2)*.063+pointer*.092;
      ctx.beginPath();
      ctx.moveTo(0,h*(.37+f*.45+shift));
      ctx.bezierCurveTo(.28*w,h*(phone?1.37-f*.46:2-f*.55),.35*w,h*(.36+shift*1.8),.56*w,h*(.62+shift+f*.28));
      ctx.bezierCurveTo(.79*w,h*(.74+f*.29+shift*1.6),.8*w,h*(.16+f*.18+shift),1.03*w,h*(.48-.39*f+shift));
      ctx.stroke();
    }
  };
  function resize(){
    const dpr=Math.min(devicePixelRatio,2);
    w=canvas.clientWidth;h=canvas.clientHeight;
    canvas.width=w*dpr;canvas.height=h*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);renderWave(0);
  }
  const animate=t=>{
    if(t-last>40){pointer+=(target-pointer)*.08;renderWave(t*.00065);last=t}
    frame=requestAnimationFrame(animate);
  };
  function resume(){
    cancelAnimationFrame(frame);
    if(active&&!reduce.matches&&!root.classList.contains('still')&&!document.hidden)frame=requestAnimationFrame(animate);
    else if(reduce.matches)renderWave(0);
  }
  get('.hero').addEventListener('pointermove',e=>{target=e.clientX/window.innerWidth*2-1});
  resize();addEventListener('resize',resize);document.addEventListener('visibilitychange',resume);
  reduce.addEventListener('change',resume);document.addEventListener('motionchange',resume);
  new IntersectionObserver(([entry])=>{active=entry.isIntersecting;resume()}).observe(canvas);
}
