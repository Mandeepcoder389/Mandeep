'use strict';
(()=>{
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const still=()=>reduced.matches||root.classList.contains('still');
  const toggle=get('#motion');
  const all=(q,node=document)=>Array.from(node.querySelectorAll(q));
  const refresh=()=>{
    toggle.title=still()?'Resume animations':'Pause animations';
    toggle.setAttribute('aria-label',toggle.title);
    toggle.innerHTML=icon(still()?'play':'pause');
    document.dispatchEvent(new Event('motionchange'));
  };
  toggle.onclick=()=>{
    const paused=root.classList.toggle('still');
    try{localStorage.setItem('mm-pause',paused?'yes':'no')}catch{}
    if(paused) document.getAnimations?.().forEach(a=>{if(a instanceof Animation && a.effect?.target?.classList.contains('project'))a.cancel()});
    refresh();
  };
  refresh();reduced.addEventListener('change',refresh);
  const reading=get('#reading');
  function progress(){
    const height=root.scrollHeight-root.clientHeight;
    reading.style.transform='scaleX('+(height>0?Math.min(1,Math.max(0,scrollY/height)):0)+')';
  }
  addEventListener('scroll',progress,{passive:true});addEventListener('resize',progress);
  if('ResizeObserver' in window)new ResizeObserver(progress).observe(document.body);
  progress();
  const portrait=get('.image img');
  if(portrait){
    const marks=get('.marks'),copy=marks.cloneNode(true);
    copy.setAttribute('aria-hidden','true');
    all('a',copy).forEach(a=>a.tabIndex=-1);marks.after(copy);
  }
  if('IntersectionObserver' in window){
    const suspend=new IntersectionObserver(entries=>{
      entries.forEach(e=>e.target.classList.toggle('suspended',!e.isIntersecting));
    });
    all('.orbit,.rail,.projectArt,.history,.road').forEach(node=>suspend.observe(node));
    document.addEventListener('animationend',e=>{
      if(e.animationName==='reveal')e.target.classList.add('settled');
    });
    const reveal=new IntersectionObserver(entries=>{
      for(const entry of entries)if(entry.isIntersecting){
        const node=entry.target;node.classList.add(still()?'settled':'entered');reveal.unobserve(node);
      }
    },{rootMargin:'0px 0px 36px 0px'});
    const revealSet=all('.overview .blurb,.counts,.studyArt,.studyCopy,.skillHeading,.toolGrid>a,.background .blurb,.now>div,.lab-head,.project,.workTogether,.area,.history>div,.profile,.bio .aboutPhoto,.chronology>section,.note,.conversation,.skillsBody>.lead,.catalog>.lead,.focus>div,.methods>div,.relatedlink,.contactBody>*,.timeline h2,.breadcrumbs');
    revealSet.forEach(node=>{
      let offset=0;
      if(node.matches('.project,.area,.relatedlink,.now>div,.focus>div,.contactBody>*')){
        const list=Array.from(node.parentElement.children);
        const cols=node.matches('.project')?(innerWidth>1220?4:innerWidth>840?3:innerWidth>560?2:1):2;
        offset=(list.indexOf(node)%cols)*.065;
      }
      node.style.setProperty('--wait',offset+'s');
      node.classList.add('reveal');reveal.observe(node);
    });
    addEventListener('beforeprint',()=>revealSet.forEach(n=>n.classList.add('entered')));
  }
  get('.collection')?.addEventListener('filtered',()=>{
    const list=all('.project:not([hidden])');
    list.forEach((item,i)=>{
      item.classList.add('settled');
      if(still()||!item.animate||i>=8)return;
      item.animate([{opacity:.6,translate:'0 10px'},{opacity:1,translate:'0 0'}],{duration:260,easing:'ease-out',delay:i*28,fill:'backwards'});
    });
  });
  if(matchMedia('(hover:hover) and (pointer:fine)').matches){
    all('.project,.projectArt,#compose,.area').forEach(item=>{
      item.addEventListener('pointermove',e=>{
        if(still())return;
        const r=item.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;
        item.style.setProperty('--lx',x+'px');item.style.setProperty('--ly',y+'px');
        if(item.matches('.project')){
          item.style.setProperty('--rx',(0.5-y/r.height)*5+'deg');
          item.style.setProperty('--ry',(x/r.width-0.5)*5+'deg');
        }
      });
    });
  }
  const switches=all('[data-select]');
  switches.forEach(button=>button.onclick=()=>{
    switches.forEach(b=>{
      b.setAttribute('aria-pressed',String(button===b));
      document.getElementById(b.getAttribute('aria-controls')).hidden=button!==b;
    });
  });
  if(get('.quiz')){
    const questions=[
      ['Which task uses labeled training examples?',['Clustering similar songs','Classifying emails as spam or safe','Compressing images with PCA'],1,'A spam classifier learns from emails already labeled as spam or safe.'],
      ['Why keep a separate test set?',['To measure performance on unseen data','To train the model twice','To add more features'],0,'An untouched test set helps estimate how the model will handle new examples.'],
      ['What does precision measure in a spam filter?',['The share of all spam it catches','The total number of emails checked','The share of flagged emails that are spam'],2,'Precision checks how many of the emails flagged as spam really are spam.']
    ];
    const panel=get('#quiz-content'),next=get('#quiz-next'),status=get('.answer-note');
    let pos=0,score=0;
    function ask(focus=false){
      const [question,answers,correct,why]=questions[pos];
      get('#quiz-step').textContent='Question '+(pos+1)+' of '+questions.length;
      panel.innerHTML='<h4 tabindex="-1"></h4><div class="options"></div>';
      panel.firstElementChild.textContent=question;
      next.hidden=true;status.textContent='';
      const opts=panel.lastElementChild;
      answers.forEach((text,i)=>{
        const btn=document.createElement('button');btn.type='button';btn.textContent=text;
        opts.append(btn);
        btn.onclick=()=>{
          let right=i===correct;
          if(right)score++;else btn.classList.add('bad');
          opts.children[correct].classList.add('good');
          all('button',opts).forEach(o=>o.disabled=true);
          status.textContent=(right?'Correct. ':'Answer — '+answers[correct]+'. ')+why;
          if(pos===questions.length-1)get('#quiz-step').textContent='Score '+score+' of '+questions.length;
          next.textContent=pos===questions.length-1?'Try again':'Next question';
          next.hidden=false;next.focus({preventScroll:true});
        };
      });
      if(focus)panel.firstElementChild.focus({preventScroll:true});
    }
    next.onclick=()=>{pos=(pos+1)%questions.length;if(pos===0)score=0;ask(true)};
    ask();
  }
  const steer=get('#steer');
  if(steer){
    const update=()=>{
      const factor=Number(steer.value)/100;
      const bend=factor*116,x=255+bend;
      const path=(a,b)=>'M'+a+' 190 Q'+(255+(a-255)*.18)+' 120 '+(x+b)+' 93';
      get('#asphalt').setAttribute('d',path(47,-7)+' h14 Q292 120 463 190Z');
      get('#edges').setAttribute('d',path(47,-7)+' '+path(463,7));
      get('#lane').setAttribute('d',path(255,0));
      get('.wheel').style.transform='rotate('+(factor*82)+'deg)';
      const direction=!factor?'Straight':(factor<0?'Left ':'Right ')+Math.abs(steer.value)+'%';
      get('#direction').textContent=direction;steer.setAttribute('aria-valuetext',direction);
    };
    steer.oninput=update;
    get('#center').onclick=()=>{steer.value='0';update()};
    update();
  }
  if(get('#new-task')){
    const list=get('.tasks'),field=get('#task-input'),form=get('#new-task');
    function count(){
      const n=list.children.length,c=all('input:checked',list).length;
      get('#task-count').textContent=c+' of '+n+' done';
      get('#progress').max=n||1;get('#progress').value=c;
    }
    function append(title,checked=false){
      const line=document.createElement('div');line.className='task';
      line.innerHTML='<label><input type="checkbox"><span></span></label><button type="button">'+icon('cross')+'</button>';
      const [box,span,remove]=['input','span','button'].map(tag=>line.querySelector(tag));
      span.textContent=title;box.checked=checked;box.onchange=count;
      remove.setAttribute('aria-label','Remove '+title);
      remove.onclick=()=>{
        const focus=line.nextElementSibling||line.previousElementSibling;
        line.remove();count();(focus?.querySelector('button')||field).focus({preventScroll:true});
      };
      list.append(line);
    }
    const reset=()=>{
      list.replaceChildren();field.value='';
      append('Write project notes',true);append('Test the mobile layout');append('Update the README');
      count();
    };
    form.onsubmit=e=>{
      e.preventDefault();const title=field.value.trim();if(!title)return;
      append(title);field.value='';count();list.scrollTop=list.scrollHeight;field.focus({preventScroll:true});
    };
    get('#task-reset').onclick=reset;reset();
  }
})();
