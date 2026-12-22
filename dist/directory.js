'use strict';
(()=>{
  const select=(selector,node=document)=>node.querySelector(selector);
  const many=(selector,node=document)=>Array.from(node.querySelectorAll(selector));
  const carousel=select('.showcase');
  const panels=many('.slide',carousel);
  const controls=many('[data-show]',carousel);
  const format=n=>String(n).padStart(2,'0');
  const track=select('.slides',carousel);
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const [back,rotation,forward]=many('.slideNav .circle');
  const duration=8000;
  let index=0, timer=0, started=0, remaining=duration;
  let onScreen=true, paused=false, hovering=false;
  const noMotion=()=>reduced.matches||document.documentElement.classList.contains('still');
  function updateRotation(){
    const stopped=paused||noMotion();
    const play=!stopped&&onScreen&&!hovering&&!document.hidden&&!select('#quick').open;
    if(timer){
      clearTimeout(timer);
      remaining=Math.max(0,remaining-performance.now()+started);
      timer=0;
    }
    rotation.hidden=noMotion();
    rotation.setAttribute('aria-label',paused?'Play slideshow':'Pause slideshow');
    rotation.title=rotation.getAttribute('aria-label');
    select('use',rotation).setAttribute('href',paused?'#play':'#pause');
    track.setAttribute('aria-live',stopped?'polite':'off');
    carousel.classList.toggle('timing',play);
    carousel.classList.toggle('manual',stopped);
    if(play){
      started=performance.now();
      timer=setTimeout(()=>{timer=0;feature(index+1,false)},remaining);
    }
  }
  function feature(i,manual=true){
    if(timer)clearTimeout(timer);
    timer=0;
    if(manual)paused=true;
    const nextIndex=(i+panels.length)%panels.length;
    carousel.style.setProperty('--entry',i<index?'-1':'1');
    if(nextIndex!==index)remaining=duration;
    index=nextIndex;
    carousel.dataset.current=index;
    track.setAttribute('aria-live',paused?'polite':'off');
    panels.forEach((slide,n)=>{
      slide.hidden=n!==index;
      controls[n].setAttribute('aria-pressed',String(n===index));
    });
    updateRotation();
  }
  controls.forEach((b,i)=>b.onclick=()=>feature(i));
  back.onclick=()=>feature(index-1);
  forward.onclick=()=>feature(index+1);
  rotation.onclick=()=>{paused=!paused;updateRotation()};
  carousel.addEventListener('focusin',e=>{
    if(e.target!==rotation && (e.target.matches(':focus-visible') || track.contains(e.target))){
      paused=true;updateRotation();
    }
  });
  track.addEventListener('pointerover',e=>{
    if(e.pointerType==='mouse'&&e.target.closest('a')&&!hovering){hovering=true;updateRotation()}
  });
  track.addEventListener('pointerout',e=>{
    if(hovering&&!e.relatedTarget?.closest?.('.slides a')){hovering=false;updateRotation()}
  });
  carousel.addEventListener('pointermove',e=>{
    if(e.pointerType!=='mouse'||noMotion())return;
    const r=track.getBoundingClientRect();
    carousel.style.setProperty('--cursor-x',((e.clientX-r.left)/r.width-.5)*13+'px');
    carousel.style.setProperty('--cursor-y',((e.clientY-r.top)/r.height-.5)*8+'px');
  });
  carousel.addEventListener('pointerleave',()=>{
    carousel.style.setProperty('--cursor-x','0px');
    carousel.style.setProperty('--cursor-y','0px');
  });
  document.addEventListener('visibilitychange',updateRotation);
  document.addEventListener('motionchange',updateRotation);
  if('IntersectionObserver' in window)new IntersectionObserver(([e])=>{
    onScreen=e.intersectionRatio>=.32;updateRotation();
  },{threshold:[0,.32]}).observe(carousel);
  new MutationObserver(updateRotation).observe(select('#quick'),{attributes:true,attributeFilter:['open']});
  updateRotation();
  function arrows(event,prev,next){
    if(event.altKey||event.ctrlKey||event.metaKey)return;
    if(event.key==='ArrowLeft'){event.preventDefault();prev.click()}
    if(event.key==='ArrowRight'){event.preventDefault();next.click()}
  }
  select('.slideNav').onkeydown=e=>arrows(e,back,forward);
  let start=null;
  carousel.addEventListener('touchstart',event=>{
    start=event.touches.length===1?event.touches[0]:null;
    if(start){hovering=true;updateRotation()}
  },{passive:true});
  carousel.addEventListener('touchend',event=>{
    hovering=false;updateRotation();
    if(!start)return;
    const end=event.changedTouches[0],dx=end.clientX-start.clientX,dy=end.clientY-start.clientY;
    start=null;
    if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.6)feature(index+(dx<0?1:-1));
  },{passive:true});

  carousel.addEventListener('touchcancel',()=>{start=null;hovering=false;updateRotation()});
  const modal=select('#quick');
  const cards=many('#project-list .project');
  const details=many('.quickPanel',modal);
  const [prev,next]=many('.quickFooter button',modal);
  const opener=select('.exitQuick',modal);
  const list=select('#project-list');
  let visible=[],pos=0;
  function preview(n){
    pos=(n+visible.length)%visible.length;
    const selected=visible[pos];
    details.forEach((panel,i)=>panel.hidden=cards[i]!==selected);
    select('.quickFooter .position').textContent=format(pos+1)+' / '+format(visible.length);
    modal.setAttribute('aria-label',select('h3',selected).textContent+' quick view');
    prev.disabled=next.disabled=visible.length===1;
    select('.quickBody').scrollTop=0;
  }
  cards.forEach(card=>select('.inspect',card).onclick=()=>{
    visible=cards.filter(item=>!item.hidden);
    preview(visible.indexOf(card));
    modal.showModal();
  });
  prev.onclick=()=>preview(pos-1);
  next.onclick=()=>preview(pos+1);
  opener.onclick=()=>modal.close();
  modal.onkeydown=e=>arrows(e,prev,next);
  modal.addEventListener('click',event=>{
    if(event.target!==modal)return;
    const r=modal.getBoundingClientRect();
    if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)modal.close();
  });
  const input=select('.view input');
  const compact=matchMedia('(max-width: 520px)');
  const promptSearch=()=>input.placeholder=compact.matches?'Search projects':'Search by name or tool';
  compact.addEventListener('change',promptSearch);
  promptSearch();
  const hint=document.createElement('kbd');
  hint.textContent='/';
  hint.setAttribute('aria-hidden','true');
  input.after(hint);
  input.setAttribute('aria-keyshortcuts','/');
  document.addEventListener('keydown',e=>{
    if(e.key!=='/'||modal.open||e.altKey||e.metaKey||e.ctrlKey||e.target.closest('input,textarea,[contenteditable]'))return;
    e.preventDefault();input.focus({preventScroll:true});input.select();
    select('.gallery').scrollIntoView({block:'start'});
  });
  function refresh(){
    const total=Number(select('#total').textContent);
    list.classList.toggle('two-results',total===2);
  }
  new MutationObserver(refresh).observe(select('#total'),{childList:true});
  refresh();
})();
