"""Components for the home page and the interactive project samples."""
from urllib.parse import quote

def rail():
    marks=[
      ('Python','<path fill="#599ce1" d="M6 7V4Q6 1 12 1T18 4V9Q18 12 15 12H8Q5 12 5 16V18H4Q1 18 1 12T4 6H12V5H6Z"/><circle fill="#091825" cx="9" cy="3.4" r=".95"/><g transform="rotate(180 12 12)"><path fill="#ffcf50" d="M6 7V4Q6 1 12 1T18 4V8Q18 11 15 11H8Q5 11 5 15V18H4Q1 18 1 12T4 6H12V5H6Z"/><circle fill="#091825" cx="9" cy="3.4" r=".95"/></g>'),
      ('OpenCV','<g fill="none" stroke-width="3.3"><path stroke="#ff655d" d="M10 9a4 4 0 1 1 4 0"/><path stroke="#6ed58a" d="M4 14a4 4 0 1 0 4 0"/><path stroke="#5f8eff" d="M16 14a4 4 0 1 1-2 3.46"/></g>'),
      ('Flask','<g stroke="#e2f1fa" fill="none" stroke-width="1.7"><path d="M8 2h8M10 2v8L4 19q-2 3 2 3h12q4 0 2-3l-6-9V2M7 14c3-2 6 2 10 0"/></g><circle fill="#91eeda" cx="11" cy="18" r="1.5"/>'),
      ('JavaScript','<rect x="1" y="1" width="22" height="22" rx="2" fill="#ffda43"/><text x="5" y="19.5" fill="#071012" style="font:bold 12px DM,Arial">JS</text>'),
      ('Gemini','<path fill="#88adff" d="M12 0Q13 11 24 12Q13 13 12 24Q11 13 0 12Q11 11 12 0"/>'),
      ('HTML','<path fill="#f57643" d="M2 1H22L20 21L12 23L4 21Z"/><path fill="white" d="M6 5H18L17.7 8H9L9.3 10H17.4L16.7 17L12 18.5L7.2 17L7 14H10L10.1 15L12 15.7L14 15L14.3 12.5H6.7Z"/>'),
      ('MySQL','<g fill="none" stroke-width="1.7" stroke="#6cc9f3"><ellipse cx="12" cy="5" rx="8.7" ry="3.4"/><path d="M3.3 5v14c0 4.5 17.4 4.5 17.4 0V5M3.3 12c0 4.5 17.4 4.5 17.4 0"/></g>'),
      ('NumPy','<path fill="#70c4fb" d="M1 6 6 3.5 11 6 6 8.5ZM7 3 12 .5 17 3 12 5.5ZM7 9l5-2.5L17 9l-5 2.5ZM13 6l5-2.5L23 6l-5 2.5Z"/><path fill="#6990d3" d="M1 7l4.5 2.3v5L1 12Zm5.5 2.8L11 12v5l-4.5-2.2zM1 13l4.5 2.3v5L1 18zm5.5 2.8L11 18v5l-4.5-2.2zM13 12l3-1.6 4 4V8.5L23 7v11l-3 1.5-4-4V21l-3 2Z"/>'),
      ('Bootstrap','<rect x="1" y="3" width="22" height="18" fill="#986afa" rx="4"/><text x="6.5" y="18" fill="#fff" style="font:bold 16px DM,Arial">B</text>'),
      ('Pandas','<path fill="#8f93ff" d="M1 6h3v13H1zM7 1h3v6H7zM7 12h3v6H7zM14 6h3v6h-3zM14 17h3v6h-3zM20 5h3v13h-3z"/><path fill="#ffcb3b" d="M7 8h3v3H7z"/><path fill="#ff5796" d="M14 13h3v3h-3z"/>')]
    def mark(name,path):
        return f'<a href="/projects.html?q={quote(name)}" aria-label="Projects using {name}"><svg aria-hidden="true" viewBox="0 0 24 24">{path}</svg>{name}</a>'
    return '<div role="navigation" class="rail" aria-label="Explore projects by technology"><div class="rail-run"><div class="marks">'+''.join(mark(n,p) for n,p in marks)+'</div></div></div>'

def scene():
    return '''<svg class="orbit" viewBox="0 0 1536 1024" aria-hidden="true" preserveAspectRatio="none">
    <defs>
      <radialGradient id="spark"><stop stop-color="#fff"/><stop offset=".18" stop-color="#9dfff4"/><stop offset=".48" stop-color="#58f4eb" stop-opacity=".27"/><stop offset="1" stop-color="#3be4df" stop-opacity="0"/></radialGradient>
      <linearGradient id="arc" x2="0" y2="1"><stop stop-color="#58cfff" stop-opacity=".09"/><stop offset=".6" stop-color="#62d8ee" stop-opacity=".65"/><stop offset="1" stop-color="#4ae7cb" stop-opacity=".03"/></linearGradient>
      <pattern id="dots" width="35" height="35" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.35" fill="#85cdef" opacity=".39"/></pattern>
      <mask id="around"><path fill="white" d="M0 0H1536V1024H0Z"/><path fill="black" d="M520 1024L567 774 589 688 640 647 765 600 780 541 690 439 658 207 694 111 823 15 1007 14 1080 147 1056 423 1007 495 1091 552 1320 649 1448 1024Z"/></mask>
    </defs>
    <g mask="url(#around)">
      <path fill="url(#dots)" d="M0 0H1536V830H0Z"/>
      <circle cx="873" cy="406" r="377" stroke="url(#arc)" stroke-width="1.6"/>
      <circle cx="873" cy="406" r="415" stroke="#77cde3" stroke-dasharray="1 13" opacity=".56" stroke-width="2"/>
      <circle cx="873" cy="406" r="461" stroke="url(#arc)" opacity=".5" stroke-width="1.4"/>
      <g class="turn cw"><circle cx="873" cy="406" r="377" stroke="#76fff1" stroke-width="2.2" opacity=".72" stroke-dasharray="107 1077"/><circle cx="1250" cy="406" r="24" fill="url(#spark)"/><circle cx="496" cy="406" r="17" fill="url(#spark)"/></g>
      <g class="turn ccw"><circle cx="873" cy="406" r="461" stroke="#86cfff" stroke-width="2" opacity=".59" stroke-dasharray="72 1376"/><circle cx="1334" cy="406" r="20" fill="url(#spark)"/><circle cx="412" cy="406" r="22" fill="url(#spark)"/></g>
      <g class="fireflies">'''+''.join(f'<circle cx="{(i*151)%1280+226}" cy="{(i*i*31+17)%655+60}" r="{1.2+(i%5)*.47:.2f}" style="--lag:-{i%13*.4:.1f}s"/>' for i in range(44))+'''</g></g></svg>'''

def sample(i,icon):
    if i==0:
        return f'''<div class="console quiz">
        <div class="caption">{icon('brain')} QuizMind <small id="quiz-step">Question 1 of 3</small></div>
        <div id="quiz-content"></div><p class="answer-note" role="status"></p>
        <button id="quiz-next" type="button" class="btn primary" hidden>Next question</button></div>'''
    if i==3:
        return f'''<div class="console drive">
        <div class="caption">{icon('eye')} GestureDrive <output id="direction" for="steer">Straight</output></div>
        <svg class="road" viewBox="0 0 510 183" aria-hidden="true">
        <defs><linearGradient id="evening" x2="0" y2="1"><stop stop-color="#0d172a"/><stop offset=".65" stop-color="#25407b"/><stop offset="1" stop-color="#f39787"/></linearGradient>
        <linearGradient id="dusk" x2="0" y2="1"><stop stop-color="#ffead1"/><stop offset="1" stop-color="#ff7646"/></linearGradient></defs>
        <path fill="url(#evening)" d="M0 0h510v98H0z"/>
        <circle cx="255" cy="91" r="54" fill="url(#dusk)"/>
        <path fill="#162442" d="M0 12l84 58 42-33 40 34 38 6 42 21H0ZM510 22l-38 31-34-19-24 34-25-11-32 22-15-7-74 26h242z"/>
        <path fill="#091524" d="M0 61l93 5 52 21 25-8 38 15 115-6 62-7 54-17 71-22V183H0z"/>
        <g class="track"><path id="asphalt" fill="#213044"/><path id="edges" stroke="#73efea" stroke-width="3"/><path id="lane" stroke="white" stroke-dasharray="12 14" stroke-width="4"/></g>
        <g class="wheel" stroke="#becddb" stroke-width="5"><circle cx="255" cy="172" r="48" stroke="#07111c" stroke-width="17"/><circle cx="255" cy="172" r="48" stroke-width="2"/><path d="M210 158l45 14 45-14m-45 15v46" stroke-width="9"/><circle cx="255" cy="172" r="15" fill="#122230"/><path stroke="#56ffe0" d="M255 117v13"/></g></svg>
        <label for="steer">Drag to steer</label><input type="range" min="-100" max="100" value="0" id="steer">
        <button class="small-btn" id="center" type="button">Center steering</button></div>'''
    return f'''<div class="console checklist">
    <div class="caption">{icon('tick')} TaskMaster <output id="task-count"></output></div>
    <progress id="progress" max="3" value="1" aria-label="Task completion"></progress>
    <div class="tasks"></div>
    <form id="new-task"><label class="sr" for="task-input">Add a task</label><input id="task-input" maxlength="55" placeholder="New task" required pattern=".*\\S.*"><button type="submit" class="btn primary">Add</button></form>
    <button class="small-btn" type="button" id="task-reset">Reset sample</button></div>'''

def lab(projects,icon,which=None):
    demos=[(0,'QuizMind','Test your ML basics','QuizMind creates questions from a PDF and lets a teacher review them. Try three sample questions about machine learning and see why each answer works.'),
           (3,'GestureDrive','Steer a virtual car','The full project reads hand gestures from a webcam. Here, a slider stands in for your hand so you can see how the steering responds without using a camera.'),
           (13,'TaskMaster','Plan a project launch','Try adding a task, checking it off, or removing it. This sample keeps your list only while the page is open. The full app also includes priorities and a calendar.')]
    if which!=None:
        demos=[d for d in demos if d[0]==which]
        if not demos:return ''
    single=which!=None
    selectors=''.join(f'<button type="button" aria-pressed="{str(index==0).lower()}" aria-controls="sample-{i}" data-select="{i}">{name}</button>' for index,(i,name,*_) in enumerate(demos))
    panels=''
    for index,(i,name,title,desc) in enumerate(demos):
        target=projects[i]['path']
        action=f'<a class="btn outline" href="{target}">{icon("folder")}Explore {name}</a>' if not single else ''
        panels+=f'''<div class="sample" id="sample-{i}" {('hidden' if index else '')}>
        <div class="sample-copy"><h3>{title}</h3><p>{desc}</p>{action}</div>{sample(i,icon)}</div>'''
    title='Try a <em>sample.</em>' if single else 'Project <em>playground.</em>'
    choices='' if single else f'<div class="switcher" role="group" aria-label="Choose an interactive example">{selectors}</div>'
    return f'''<section class="lab" aria-labelledby="lab-title"><div class="{'wrap' if not single else 'solo'}"><div class="lab-head"><div><div class="kicker">Interactive samples</div><h2 id="lab-title">{title}</h2></div>{choices}</div>{panels}</div></section>'''
