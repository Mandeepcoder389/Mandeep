'use strict';
(()=>{
  const nav=document.querySelector('.skillsNav');
  if(!nav)return;
  const tabs=[...nav.querySelectorAll('a')];
  const panels=tabs.map(a=>document.getElementById(a.hash.slice(1)));
  const hashIndex=()=>Math.max(0,tabs.findIndex(t=>t.hash===location.hash));
  nav.setAttribute('role','tablist');
  nav.setAttribute('aria-label','Skills');
  nav.setAttribute('aria-orientation','vertical');
  tabs.forEach((t,i)=>{
    t.setAttribute('role','tab');
    t.setAttribute('aria-controls',panels[i].id);
    panels[i].setAttribute('role','tabpanel');
    panels[i].setAttribute('aria-labelledby',t.id);
    panels[i].tabIndex=0;
  });
  function select(i,record=false){
    tabs.forEach((t,n)=>{
      t.tabIndex=i===n?0:-1;
      t.setAttribute('aria-selected',String(i===n));
      panels[n].hidden=i!==n;
    });
    if(record&&location.hash!==tabs[i].hash)history.replaceState(null,'',tabs[i].hash);
  }
  function bringIntoView(){
    const box=nav.getBoundingClientRect();
    if(box.top<document.querySelector('header').offsetHeight||box.bottom>innerHeight-160)
      nav.scrollIntoView({block:'start'});
  }
  tabs.forEach((t,i)=>{
    t.addEventListener('click',e=>{
      if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
      e.preventDefault();select(i,true);bringIntoView();
    });
    t.onkeydown=e=>{
      const end=tabs.length-1;
      let k={Home:0,End:end,ArrowDown:i===end?0:i+1,ArrowRight:i===end?0:i+1,ArrowUp:i===0?end:i-1,ArrowLeft:i===0?end:i-1,' ':i}[e.key];
      if(k===undefined)return;
      e.preventDefault();select(k,true);tabs[k].focus({preventScroll:true});bringIntoView();
    };
  });
  select(hashIndex());
  window.addEventListener('hashchange',()=>select(hashIndex()));
})();
