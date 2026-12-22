"""Featured projects and quick views, exclusive to the projects directory."""
from html import escape as esc

def arrow(reverse=False):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" class="{"back-arrow" if reverse else "next-arrow"}"><path d="M4 12h16m-7-7 7 7-7 7"/></svg>'

def spotlight(projects,icon,live_link):
    features=[
        (3,'Gesture<em>Drive.</em>','gesture-drive','Steer, accelerate and brake with a wave of your hand. I used Python and OpenCV to turn webcam gestures into driving controls.'),
        (2,'Manu <em>AI.</em>','manu-voice','Speak or type a command. My Python personal assistant answers questions, runs desktop tasks and reads replies aloud.'),
        (0,'Quiz<em>Mind.</em>','quizmind-study','Ask questions about your course notes, check answers against the original pages and take quizzes reviewed by your teacher.'),
        (11,'Fast Credit <em>Solution.</em>','fast-credit','Explore loan options, review eligibility information and estimate monthly payments with an interactive EMI calculator.')]
    slides=[]
    selectors=[]
    labels=['GestureDrive','Manu AI','QuizMind','Fast Credit Solution']
    for n,(i,title,asset,text) in enumerate(features):
        p=projects[i]
        if p.get('live'):
            cta=live_link(p,'btn primary')
        elif i==2:
            cta=f'<a class="btn primary" href="{p["url"]}" target="_blank" rel="noopener">{icon("git")}Source code</a>'
        else:
            cta=f'<a class="btn primary" href="{p["path"]}#lab-title">{icon("play")}Try demo</a>'
        slides.append(f'''<div class="slide {asset}" role="group" aria-label="{n+1} of {len(features)}" aria-roledescription="slide" {'' if not n else 'hidden'}>
        <img class="scene" alt="" src="/{asset}.webp" {'fetchpriority="high"' if not n else 'fetchpriority="low"'} draggable="false">
        <div class="wrap presentation">
        <div class="kicker">Project spotlight <span>{n+1:02} / {len(features):02}</span></div>
        <h2>{title}</h2><p>{text}</p>
        <div class="actions">{cta}<a href="{p['path']}" class="btn outline">View project{icon("external")}</a></div>
        </div></div>''')
        selectors.append(f'''<button data-show="{n}" aria-label="Show {labels[n]}" aria-pressed="{str(n==0).lower()}">
            <img alt="" draggable="false" src="/{asset}.webp"><span>{labels[n]}</span><i aria-hidden="true"></i></button>''')
    return f'''<h1 class="sr">Projects by Mandeep Maparu</h1>
    <section class="showcase" aria-roledescription="carousel" aria-label="Featured projects" data-current="0">
    <div class="slides" aria-live="off" aria-atomic="true">{''.join(slides)}</div>
    <div class="spotBar"><div class="wrap slideNav">
    <div class="slideSelectors">{''.join(selectors)}</div>
    <div class="spotControls">
    <button class="circle" aria-label="Previous featured project">{arrow(True)}</button>
    <button class="circle" id="rotation" aria-label="Pause slideshow">{icon("pause")}</button>
    <button class="circle" aria-label="Next featured project">{arrow()}</button></div>
    </div></div></section>'''

def library(github,icon):
    return f'''<div class="libraryHeader"><h2>Project <em>library.</em><sup id="total">20</sup></h2>
        <a href="{github}?tab=repositories" target="_blank" rel="noopener" class="repositoryLink">{icon("git")}<span>GitHub repositories</span>{icon("external")}</a></div>'''

def tools(p,icon):
    return f'''<div class="quickActions">
    <button type="button" class="inspect" aria-label="Quick view of {esc(p['name'])}" aria-haspopup="dialog">{icon('eye')}Quick view</button>
    <a href="{p['path']}" class="detailsLink">Details {icon("external")}</a></div>'''

def dialog(ordered,icon,live_link,cover,tags):
    panels=[]
    for p in ordered:
        github=f'<a class="btn outline" href="{p["url"]}" target="_blank" rel="noopener">{icon("git")}GitHub</a>' if p.get('url') else ''
        panels.append(f'''<section hidden class="quickPanel">
        {cover(p)}<div class="quickText"><small>{esc(p['category'])} · {esc(p['focus'])}</small>
        <h2>{esc(p['name'])}</h2><p>{esc(p['detail'])}</p>{tags(p['stack'].split(', '))}
        <div class="actions">{live_link(p,'btn primary')}<a href="{p['path']}" class="btn {'outline' if p.get('live') else 'primary'}">View project{icon('external')}</a>{github}</div></div></section>''')
    return f'''<dialog id="quick" aria-label="Project quick view">
      <button class="circle exitQuick" aria-label="Close quick view" autofocus>{icon("cross")}</button>
      <div class="quickBody" aria-live="polite">{''.join(panels)}</div>
      <div class="quickFooter"><button aria-label="Previous project">{arrow(True)}Previous</button>
      <span class="position"></span><button aria-label="Next project">Next{arrow()}</button></div>
    </dialog>'''
