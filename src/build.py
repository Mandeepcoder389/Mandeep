"""Run python3 src/build.py to regenerate the static pages from the local catalog."""
import json
import landing, expertise, scroll_home, directory
from pathlib import Path
from html import escape as esc
from urllib.parse import quote
from collections import Counter
src=Path(__file__).resolve().parent
dest=src.parent/'dist'
projects=json.loads((src/'projects.json').read_text())
icons=(src/'icons.svg').read_text()
github='https://github.com/Mandeepcoder389'
linkedin='https://www.linkedin.com/in/mandeep-maparu-7a60b929a/'
email='mandipmaparupku@gmail.com'
cv='/Mandeep-Maparu-CV.pdf'
sections=[('Home','/'),('About','/about.html'),('Projects','/projects.html'),('Skills','/skills.html'),('Contact','/contact.html')]
def icon(s):
    return f'<svg aria-hidden="true"><use href="#{s}"/></svg>'
def button(target,label,symbol,cl='outline',attrs=''):
    return f'<a class="btn {cl}" href="{target}" {attrs}>{icon(symbol) if symbol else ""}{label}</a>'
def outbound(url,label,symbol,cl=''):
    return f'<a href="{url}" target="_blank" rel="noopener" class="{cl}">{icon(symbol)}{label}</a>'
def socials():
    return f'''<div class="social"><a href="{github}" aria-label="GitHub" title="GitHub" target="_blank" rel="noopener">{icon("git")}</a><a href="{linkedin}" aria-label="LinkedIn" title="LinkedIn" target="_blank" rel="noopener">{icon("in")}</a><a href="mailto:{email}" aria-label="Email Mandeep" title="Email Mandeep">{icon("mail")}</a></div>'''
def heading(kicker,title,about=''):
    return f'<div class="lead"><div class="kicker">{kicker}</div><h1>{title}</h1>'+ (f'<p>{about}</p>' if about else '')+'</div>'
def logo():
    return '<a class="brand" href="/" aria-label="Mandeep Maparu home"><img width="88" height="48" src="/mark.svg" alt="MM"></a>'
def contact_cta():
    return f"""<div class="workTogether wrap"><div><h2>Have a project <em>in mind?</em></h2><p>Tell me about your idea or a role on your team.</p></div>{button('/contact.html','Get in touch','chat','primary')}</div>"""
def page(url,active,title,description,body,kind,cta=True):
    nav=''.join('<a href="'+u+'"'+(' aria-current="page"' if active==n else '')+'>'+n+'</a>' for n,u in sections)
    profile='<link rel="preload" href="/mandeep-angle.webp" as="image">' if kind in ['homepage','about'] else ''
    extras='<link rel="stylesheet" href="/directory.css"><script defer src="/directory.js"></script>' if kind=='directory' else ''
    markup=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(description)}"><meta name="theme-color" content="#060d12">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="https://mandeep-maparu.movingbike257.chatgpt.site/mandeep-angle.webp">
<link rel="icon" href="/favicon.svg">{profile}
<link rel="preload" as="font" type="font/woff" href="/fonts/DMSans_700Bold.woff" crossorigin>
<link rel="preload" as="font" type="font/woff" href="/fonts/italic.woff" crossorigin>
<script>try {{if(localStorage.getItem('mm-appearance')==='light')document.documentElement.classList.add('light');if(localStorage.getItem('mm-pause')==='yes')document.documentElement.classList.add('still')}} catch(e) {{}}</script>
<link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/studio.css"><script defer src="/portfolio.js"></script><script defer src="/studio.js"></script><link rel="stylesheet" href="/portfolio-2026.css"><link rel="stylesheet" href="/profile.css"><link rel="stylesheet" href="/editorial.css"><script defer src="/expertise.js"></script>{extras}</head>
<body class="{kind}" id="top">{icons}<a href="#main" class="skip">Skip to content</a>
<header><div class="wrap bar">{logo()}<nav id="navigation" aria-label="Main navigation">{nav}</nav>
<div class="tools"><button id="motion" aria-label="Pause animations">{icon('pause')}</button><button id="appearance" aria-label="Switch to light mode">{icon('sun')}</button>
{button(cv,'Download CV','download','download','download="Mandeep-Maparu-CV.pdf"')}
<button id="open-nav" aria-label="Open navigation" aria-expanded="false" aria-controls="navigation">{icon('menu')}</button></div>
</div><div id="reading" aria-hidden="true"></div></header>
<main id="main">{body}{contact_cta() if cta else ''}</main>
<footer><div class="wrap footerline">{logo()}<span>© 2026 Mandeep Maparu</span>{socials()}<a class="totop" href="#top">Back to top</a></div></footer>
<div role="status" id="toast" hidden></div></body></html>'''
    filename=dest/('index.html' if url=='/' else url.lstrip('/'))
    filename.parent.mkdir(exist_ok=True)
    filename.write_text(markup)
def cover(p):
    i=p['index']
    if p.get('date'):
        pos=i-16
        return f'<div class="art wpArt" style="--x:{pos%2*100}%;--y:{pos//2*100}%" aria-hidden="true"></div>'
    return f'<div class="art" style="--x:{i%4*100/3:.5f}%;--y:{(i//4)*100/3:.5f}%" aria-hidden="true"></div>'
def tags(items):
    return '<div class="tags">'+''.join(f'<span>{esc(t)}</span>' for t in items)+'</div>'
def project_link(i):
    p=projects[i]
    return f'<a class="under" href="{p["path"]}">{esc(p["name"])}</a>'
def live_link(p,cl):
    if not p.get('live'):return ''
    return f"""<a class="live-link {cl}" href="{esc(p['live'])}" target="_blank" rel="noopener noreferrer" aria-label="View live site for {esc(p['name'])} (opens in a new tab)">View live{icon('external')}</a>"""
def card(p,home):
    cat=esc(p['category'])
    name=esc(p['name'])
    source=f'''<a class="source" title="View on GitHub" aria-label="View {name} on GitHub" href="{p['url']}" target="_blank" rel="noopener">{icon("git")}</a>''' if p.get('url') else '<span class="wpicon" aria-label="WordPress">'+icon('wordpress')+'</span>'
    haystack=esc(' '.join([p.get('repo',''),p['stack'],p.get('date',''),'AI ML machine learning' if p['category']=='Python' else '',p['name'],p['category'],p['detail'],p['summary'],p['focus']]).lower())
    return f'''<article class="project" data-kind="{cat}" data-query="{haystack}" data-live="{str(bool(p.get('live'))).lower()}">
    {cover(p)}
    <div class="cardbody"><div class="row"><h3><a href="{p['path']}">{name}</a></h3>{source}</div>
    <p>{esc(p['summary'])}</p>{tags(p['stack'].split(', ')[:3])}{live_link(p,'live-card')}{'' if home else directory.tools(p,icon)}</div></article>'''
def gallery(home=False):
    counts=Counter(p['category'] for p in ordered)
    filters=''.join(f'<button type="button" aria-pressed="{"true" if c=="All" else "false"}">{esc(c)}</button>' for c in ['All','Live',*counts])
    title='<h2><span id="gallery-title">All</span> <em>projects.</em><sup id="total">20</sup></h2>' if home else directory.library(github,icon)
    return f'''<section class="wrap gallery" id="projects">{title if not home else ''}
    <div class="headrow">{title if home else ''}
    <div class="filters"><div class="choices" role="group" aria-label="Project type">{filters}</div>
    <div class="view"><label>{icon('search')}<input aria-label="Search projects and technologies" placeholder="Search projects" type="search" maxlength="80"></label>
    <div class="modes" role="group" aria-label="Gallery layout"><button aria-label="Grid view" title="Grid view" aria-pressed="true">{icon("grid")}</button><button aria-label="List view" title="List view" aria-pressed="false">{icon("list")}</button></div>
    </div></div></div><p class="sr" role="status" id="match"></p>
    <div class="collection" id="project-list">{''.join(card(p,home) for p in ordered)}</div>
    <div class="more-projects" hidden><div><span id="shown"></span><progress aria-label="Visible projects" max="20" value="8"></progress></div><button class="btn outline" id="more" type="button" aria-controls="project-list">{icon('plus')}<span>See more</span></button></div>
    <div class="reset" hidden><p>No results match your filters.</p><button class="btn outline">Clear filters</button></div></section>'''
# The order here is the order of the sixteen tiles on the cover sheet.
records=[
 ('quizmind','Document AI','From study notes to a quiz','A student can ask about a passage in their course material and check the answer against the original page. Teachers decide which generated questions are ready for a class.',
 ['Extract text and retain page references from each uploaded PDF.','Retrieve relevant passages through semantic embeddings, with keyword search as a fallback.','Use Gemini to draft questions for teacher review before a timed assessment.']),
 ('moodify','Computer vision','Matching music to a moment','A facial expression is a cue for a song suggestion. It can be ambiguous, so the app presents its prediction as a starting point for exploring music.',
 ['Capture a single frame in the browser and locate the face with OpenCV.','Use DeepFace to estimate an expression from the detected face.','Look up songs in a local CSV library and show the recommendations in Flask.']),
 ('manu','Voice automation','A hands-free desktop assistant','Manu brings text and speech into the same assistant. Users can choose a voice command when their hands are busy or type a request in a shared space.',
 ['Accept spoken input through speech recognition or a typed command.','Process the request in Python and run the corresponding desktop action.','Use pyttsx3 to read responses aloud.']),
 ('gesturedrive','Computer vision','Steering without a controller','A webcam and a virtual cockpit make it possible to explore touchless controls without connecting to a real vehicle. The dashboard shows how movements translate into actions.',
 ['Track hand landmarks in the webcam feed.','Translate gestures into steering, acceleration, and braking controls.','Show the current gesture and cockpit state together for immediate feedback.']),
 ('clearmail','Text classification','What makes an email look like spam?','ClearMail pairs a prediction screen with a view of the training data. Users can check a message and then see how the classifier performed on held-out examples.',
 ['Remove empty rows with Pandas and separate training and test data.','Use CountVectorizer to represent each email as a collection of word counts.','Train a Multinomial Naive Bayes model and report its test accuracy.']),
 ('skytrip','Travel planning','Planning around the weather','Trip planning usually means moving between destination pages and forecasts. SkyTrip puts both in the same flow so travelers can consider weather as they plan.',
 ['Browse destinations and available travel services.','Check local weather information for the intended destination.','Use the dedicated trip planning page to organize the journey.']),
 ('property','Property comparison','From browsing to comparison','A listing page answers questions about one property. This project adds a comparison screen and a calculator so visitors can examine several options together.',
 ['Browse listings and open a dedicated property details page.','Compare options side by side using the comparison view.','Explore financing scenarios through the calculator and dashboard.']),
 ('water-quality','Predictive modeling','Working with historical measurements','This project connects exploratory notebook work with a Python application. The repository keeps the source measurements and model files alongside the code.',
 ['Explore the 2000–2021 measurements in a Jupyter notebook.','Study the recorded water parameters and prepare them for model training.','Use the saved model files from the application to produce a prediction.']),
 ('sunshine','Education website','A school website for families','The design uses maroon, white, and gold to give the school a consistent visual identity. Dedicated pages give parents a direct route to important information.',
 ['Introduce the school on its home and about pages.','Keep academic information together on a dedicated page.','Make contact information accessible through the same navigation.']),
 ('nourishwell','Wellness website','Introducing a nutrition practice','NourishWell helps a visitor understand who provides the service, what kinds of support are available, and how to start a conversation.',
 ['Introduce the practice with a clear home page.','Present the nutritionist profile and service descriptions on separate pages.','Provide a contact page for visitors interested in a personalized plan.']),
 ('students','Browser storage','Keeping student records on one device','The dashboard is a small browser-based records prototype. It uses storage local to the browser, so records remain on that device and do not sync across users.',
 ['Enter student details and add a new record.','View records in a table, then edit or remove an entry.','Write changes to local storage so they survive a page reload.']),
 ('fast-credit','Financial services website','From options to a monthly estimate','Someone comparing loans needs to know how a different term affects their monthly payment. I placed the calculator alongside the loan descriptions and linked the eligibility guide from the main navigation.',
 ['Browse personal, home and business loan options.','Use the EMI calculator to estimate monthly payments for different terms.','Review eligibility information or open the contact section for questions.']),
 ('college-club','Community website','Bringing club life online','The site serves both current members looking for events and prospective members who want to see what joining a club would be like.',
 ['Highlight club news and upcoming activities on the homepage.','Show past events, member roles, and a photo gallery.','Give interested students a dedicated membership form.']),
 ('taskmaster','Productivity','A task list with a calendar','TaskMaster combines everyday to-dos with a date-based view. Priority colors, reminders, and a dark theme help people organize their work in different contexts.',
 ['Create a task and assign a priority, date, and time.','Check upcoming deadlines on the calendar and set reminders.','Mark finished tasks as complete or edit them as plans change.']),
 ('ladifyx','Product demo','From landing page to product demo','LadifyX pairs a marketing site with a working demonstration of a project management workflow. Prospective users can explore the product and find a sales contact.',
 ['Introduce the platform and provide sign-up and login screens.','Demonstrate project creation, tasks, and collaboration.','Connect the static front end to a lightweight Node.js and Express demo backend.']),
 ('portfolio','Personal website','My earlier developer portfolio','This older version used a one-page layout with section navigation. It was an opportunity to practice presenting projects, contact details, and a downloadable résumé on different screen sizes.',
 ['Introduce the developer with a photograph and animated role text.','Present technologies alongside a selection of early projects.','Connect the résumé, GitHub profile, and professional contact links.'])
]
assert len(records)==len(projects)==16
for p,rec in zip(projects,records):
    slug,p['focus'],p['subtitle'],p['body'],p['steps']=rec
    p['path']=f'/projects/{slug}.html'
    if 'Python' in p['stack'].split(', '):
        p['category']='Python'
        p['stack']=', '.join(dict.fromkeys(p['stack'].split(', ')+{2:['SpeechRecognition','pyttsx3'],4:['Pandas']}.get(p['index'],[])))
for w in json.loads((src/'wordpress.json').read_text()):
    projects.append(dict(w,index=len(projects),category='WordPress',stack='WordPress, '+w['focus'],path='/projects/'+w['slug']+'.html'))
ordered=sorted(projects,key=lambda p:{'Python':0,'WordPress':1}.get(p['category'],2))
home=f'''<section class="hero">
<div class="image"><img src="/mandeep-angle.webp" width="1122" height="1402" alt="Mandeep Maparu" fetchpriority="high">{landing.scene()}</div>
<canvas id="waves" aria-hidden="true"></canvas>
<div class="wrap intro"><div class="kicker">Python AI/ML Developer</div>
<h1>Mandeep<br><em>Maparu<svg viewBox="0 0 360 25" aria-hidden="true" class="flourish"><path pathLength="1" d="M6 23Q145 -3 352 12Q240 5 110 19"/></svg></em><span>.</span></h1>
<p>I build Python apps that turn notes into quizzes, hand gestures into steering controls and voice commands into desktop actions.</p>
<div class="actions">{button('#projects','View projects','grid','primary')}{button('/contact.html','Get in touch','mail')}</div>
<div class="byline">{socials()}<i></i><span>{icon('pin')}Kolkata, India</span><i></i><a class="tryLink" href="#demos">{icon("play")}Try demos</a></div>
</div></section>'''
playground=landing.lab(projects,icon).replace('<section class="lab"', '<section id="demos" class="lab"')
long_home=(home+landing.rail()+scroll_home.intro(icon,github)+scroll_home.spotlight(projects[0],icon,live_link)+
    playground+gallery(True)+scroll_home.toolkit(expertise.areas,icon)+scroll_home.timeline(icon,cv))
page('/','Home','Mandeep Maparu | Python AI/ML Developer','Explore all 20 projects by Mandeep Maparu, a Python AI/ML developer in Kolkata working with computer vision, data and web apps.',long_home,'homepage')
page('/projects.html','Projects','Projects | Mandeep Maparu','Explore six Python projects, four WordPress builds and ten more web projects by Mandeep Maparu.',
  directory.spotlight(projects,icon,live_link)+gallery()+directory.dialog(ordered,icon,live_link,cover,tags),'directory')
for p in projects:
    i=p['index']
    others=sorted((v for v in projects if v!=p), key=lambda v:(v['category']!=p['category'],-len(set(v["stack"].split(', ')) & set(p['stack'].split(', '))), (v['index']-i)%len(projects)))[:2]
    wp=p.get('date')
    if wp:
        action=button('/projects.html?type=WordPress','WordPress projects','wordpress','primary')
        label='WordPress · '+wp
        section='Design goals'
        steps=p['goals']
        stack=tags([p['category'],p['focus']])+'<small class="illustration">Cover illustration</small>'
    else:
        action=(live_link(p,'btn primary')+outbound(p['url'],'GitHub','git','btn outline')) if p.get('live') else outbound(p['url'],'View on GitHub','git','btn primary')
        label=p['focus']
        section='How it works'
        steps=p['steps']
        stack=tags(p['stack'].split(', '))
    content=f'''<div class="wrap study">
    <div class="breadcrumbs"><a href="/projects.html">{icon('grid')}All projects</a><span>/</span>{esc(p['category'])}<button class="share copy" data-copy="url">{icon("link")}Copy link</button></div>
    <article>
    <div class="focus"><div>{heading(esc(label),esc(p['name']),esc(p['detail']))}
    <div class="actions">{action}{button('/contact.html?project='+quote(p['name']),'Discuss project','chat')}</div>
    </div><div class="projectArt">{cover(p)}{stack}</div></div>
    <div class="split methods"><div><h2>{esc(p['subtitle'])}</h2><p>{esc(p['body'])}</p></div>
    <div><h3>{section}</h3><ol>{''.join('<li>'+esc(s)+'</li>' for s in steps)}</ol></div></div>
    {landing.lab(projects,icon,i)}</article>
    <section class="related"><h2>Related projects</h2><div class="two">{''.join('<a class="relatedlink" href="'+q['path']+'">'+cover(q)+'<div><small>'+esc(q['category'])+'</small><h3>'+esc(q['name'])+'</h3></div></a>' for q in others)}</div></section></div>'''
    page(p['path'],'Projects',p['name']+' | Mandeep Maparu',p['summary'],content,'case',False)
def story(idx,theme,headline,detail):
    work=projects[idx]
    return f'''<article class="note"><a href="{work['path']}">{cover(work)}<div><small>{theme}</small><h3>{headline}</h3><p>{detail}</p><span>{icon('folder')} {work['name']}</span></div></a></article>'''

about=f'''<div class="wrap">
<section class="bio">
<div class="profile">
{heading('About me','I’m <em>Mandeep.</em>','I’m a Python developer and computer applications student based in Kolkata. At Travarsa, I work on AI and automation tools and help maintain WordPress websites.')}
<p>I’m interested in how people interact with software. Can a student check where an AI answer came from? Can someone steer a car in a simulator with just their hands? Those questions became {project_link(0)} and {project_link(3)}.</p>
<div class="actions">{button(cv,'Read my CV','file','primary','target="_blank" rel="noopener"')}{button('/skills.html','Technical skills','code')}</div>
</div>
<div class="aboutPhoto"><img src="/mandeep-angle.webp" alt="Mandeep Maparu" width="1122" height="1402" fetchpriority="high"></div></section>
<div class="facts" role="group" aria-label="Explore my work">
<a href="/projects.html">{icon('folder')}<div><strong>20 projects</strong><span>Full collection</span></div></a>
<a href="/projects.html?type=Python">{icon('code')}<div><strong>6 Python builds</strong><span>AI, vision and automation</span></div></a>
<a href="/projects.html?type=WordPress">{icon('wordpress')}<div><strong>4 WordPress sites</strong><span>Stores, travel and esports</span></div></a>
<a href="{github}" target="_blank" rel="noopener">{icon('git')}<div><strong>16 repositories</strong><span>Source code on GitHub</span></div></a>
</div>
<section class="journey"><div class="kicker">Background</div><h2>Work &amp; <em>education.</em></h2>
<div class="chronology">
<section><h3>{icon('code')}Experience</h3>
<div class="history">
<div><small>Sep 2026 – Present</small><h4>Python AI/ML Developer Intern</h4><strong>Travarsa Private Limited</strong>
<p>I develop Python applications for AI and automation. On the web side, I customize WordPress themes and plugins and work with teammates to improve site performance across devices.</p></div>
<div><small>Industrial training visit</small><h4>Software development and IT</h4><strong>Euphoria GenX</strong>
<p>I saw how development teams organize their work and how IT infrastructure supports day-to-day operations.</p></div>
</div></section>
<section><h3>{icon('cap')}Education &amp; training</h3>
<div class="history">
<div><small>2023 – Present</small><h4>Bachelor of Computer Applications</h4><strong>Institute of Advanced Education and Research</strong><p>Affiliated with MAKAUT, West Bengal</p></div>
<div><small>16 Dec 2026 · SkillsBuild</small><h4>Machine Learning and Deep Learning</h4><p>Completed a two-hour course in machine learning and deep learning.</p></div>
<div><small>2021 – 2023</small><h4>Higher Secondary, Science</h4><strong>Ratulia High School (H.S.)</strong></div>
</div></section></div></section>
<section class="decisions"><div class="kicker">Project notes</div><h2>How I <em>build.</em></h2>
<div class="notes">
{story(0,'Document AI','Make answers easy to check','I keep the page number when I extract a passage from a PDF. Students can go back to the source, and teachers review questions before a quiz goes live.')}
{story(3,'Computer vision','Show what the camera sees','GestureDrive shows the detected gesture alongside the cockpit. A driver can see how a hand movement changes steering, acceleration or braking.')}
{story(2,'Voice automation','Give people a quieter option','Speaking to a computer can feel awkward in a shared room. Manu accepts typed commands too, so the same desktop actions work either way.')}
</div></section></div>'''
page('/about.html','About','About | Mandeep Maparu','My experience at Travarsa Private Limited, education, and work in Python, computer vision, and automation.',about,'about')
skillcontent=expertise.skills(projects,icon,cover)
page('/skills.html','Skills','Technical skills | Mandeep Maparu','Explore Python, AI, computer vision, automation, data, web development and WordPress through Mandeep’s work.',skillcontent,'skills')
contact=rf'''<div class="wrap contactBody">
<section class="reach">{heading('Contact','Let’s <em>talk.</em>','Have a role in mind, a project to build, or a question about my code? Write to me directly or prepare a message here.')}
<div class="address"><a href="mailto:{email}">{email}</a><button class="copy" data-copy="address" title="Copy email address" aria-label="Copy email address">{icon('copy')}</button></div>
<div class="profiles">{outbound(linkedin,'LinkedIn','in')}{outbound(github,'GitHub','git')}{button(cv,'View CV','file','cvlink','target="_blank" rel="noopener"')}</div>
<figure class="city"><img src="/kolkata.webp" alt="Illustration of Howrah Bridge across the Hooghly at night" width="2172" height="724"><figcaption><span>{icon('pin')} Kolkata, India</span><time id="time">IST</time></figcaption></figure></section>
<form id="compose"><h2>Write a message</h2>
<fieldset class="topics"><legend>What’s this about?</legend>
<button type="button" aria-pressed="false" data-topic="Job opportunity" data-hint="What’s the role, team and location?">{icon('folder')}Hiring</button>
<button type="button" aria-pressed="false" data-topic="Project collaboration" data-hint="What are you building, and when do you need it?">{icon('code')}Project</button>
<button type="button" aria-pressed="false" data-topic="Question about your work" data-hint="Which project are you looking at? What would you like to know?">{icon('chat')}Question</button>
</fieldset>
<label>Your name<input name="sender" type="text" autocomplete="name" placeholder="Full name" maxlength="70" required pattern=".*\S.*"></label>
<label>Subject<input id="subject" name="topic" type="text" maxlength="115" placeholder="A short subject" required pattern=".*\S.*"></label>
<label>Message<textarea name="message" maxlength="1000" rows="4" placeholder="Hi Mandeep, …" required></textarea></label>
<div class="actions"><button class="btn primary" type="submit">{icon('mail')}Open email app</button><button type="button" id="copydraft" class="btn outline">{icon('copy')}Copy draft</button></div>
<p class="sendhint">Review and send the draft from your email app.</p>
<div id="draftinfo" role="status" hidden></div></form></div>
<section class="wrap conversation"><div><div class="kicker">Before you write</div><h2>Start a <em>conversation.</em></h2></div><div>
<details><summary>What kind of projects can we discuss?{icon('plus')}</summary><p>I work with Python, Flask, document AI, computer vision and desktop automation. I also build responsive websites and WordPress stores. See my <a class="under" href="/skills.html">skills and examples</a>.</p></details>
<details><summary>What should I include about a role?{icon('plus')}</summary><p>The job title, team, main technologies and location are a good start. You can also share the job description and a suggested time to talk in Indian Standard Time.</p></details>
<details><summary>How do I ask about a specific project?{icon('plus')}</summary><p>Open a project in <a href="/projects.html" class="under">my portfolio</a> and choose “Discuss project” to fill in the subject. Tell me what you tried and what you’d like to understand.</p></details>
</div></section>'''
page('/contact.html','Contact','Contact | Mandeep Maparu','Get in touch with Mandeep Maparu by email, LinkedIn, or GitHub.',contact,'contact',False)
