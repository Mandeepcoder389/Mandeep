"""Long-form homepage sections. Skill URLs follow the IDs in expertise.py."""
def intro(icon,github):
    return f'''<section id="overview" class="wrap overview" aria-labelledby="background-title">
    <div class="blurb"><div class="kicker">About me</div>
    <h2 id="background-title">From Kolkata, <em>building with Python.</em></h2>
    <p>I’m a computer applications student and a Python AI/ML intern at Travarsa. I like working on the moment when someone interacts with a model, whether they’re asking about a textbook or steering with a hand gesture.</p>
    <div class="actions"><a class="btn outline" href="/about.html">{icon("file")}More about me</a><a class="under" href="#experience">Work &amp; education</a></div></div>
    <div class="counts">
    <a href="#projects"><strong>20{icon('plus')}</strong><span>Projects</span></a>
    <a href="{github}?tab=repositories" target="_blank" rel="noopener"><strong>16{icon('plus')}</strong><span>GitHub repositories</span></a>
    <a href="/projects.html?type=Python"><strong>6{icon('plus')}</strong><span>Python applications</span></a>
    <a href="/projects.html?type=WordPress"><strong>4{icon('plus')}</strong><span>WordPress sites</span></a>
    </div></section>'''

def spotlight(p,icon,live_link):
    steps=[
        ('Keep a link to the source','As QuizMind extracts the text of a PDF, it keeps each page number with the passage. A student can check an explanation against the original material.'),
        ('Find the relevant passage','QuizMind uses embeddings to match a question with passages that have a similar meaning. It can also search for matching keywords.'),
        ('Give teachers the final say','Gemini drafts questions from the selected material. A teacher reviews them before publishing the timed quiz.')]
    rows=''.join(f'<details name="study-step" {"open" if n==1 else ""}><summary><small>0{n}</small>{title}{icon("plus")}</summary><p>{copy}</p></details>' for n,(title,copy) in enumerate(steps,1))
    return f'''<section class="spotlight" id="featured"><div class="wrap featureGrid">
    <div class="studyArt"><img loading="lazy" width="1448" height="1086" src="/quizmind-study.webp" alt="A glass question mark and check mark floating above an open textbook"></div>
    <div class="studyCopy"><div class="kicker">Featured project</div><h2>Quiz<em>Mind.</em></h2>
    <p>When an AI tutor gives an answer, how can a student check it? I built QuizMind to bring every explanation back to a page in their own study notes.</p>
    <div class="steps">{rows}</div>
    <div class="actions">{live_link(p,'btn primary')}<a class="btn outline" href="{p['path']}">{icon('folder')}Details</a>
    <a class="codeLink" href="{p['url']}" target="_blank" rel="noopener">{icon('git')}Source code</a></div></div>
    </div></section>'''

def toolkit(areas,icon):
    examples=[
        'Generate a quiz from a PDF or classify an incoming email as spam.',
        'Read hand movements from video or suggest music from a single frame.',
        'Let a user type or speak a command and hear the result aloud.',
        'Explore water quality records and prepare data for a prediction model.',
        'Keep a task list in the browser and organize deadlines on a calendar.',
        'Design responsive storefronts for books and indoor plants.']
    rows=''
    for (slug,sym,tab,title,desc,stack,projects),copy in zip(areas,examples):
        labels=' · '.join(stack[:3]) if slug!='wordpress' else 'Themes · Plugins · Responsive design'
        rows+=f'''<a href="/skills.html#area-{slug}"><span class="toolIcon">{icon(sym)}</span>
        <div><h3>{tab}</h3><p>{copy}</p><span class="stackText">{labels}</span></div>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19 19 5M6 5h13v13"/></svg></a>'''
    return f'''<section class="wrap toolkit" id="skills"><div class="skillHeading"><div><div class="kicker">Technical skills</div>
    <h2>What I <em>build.</em></h2></div><a class="btn outline" href="/skills.html">{icon('code')}Explore all skills</a></div>
    <div class="toolGrid">{rows}</div></section>'''

def timeline(icon,cv):
    events=[('code','Sep 2026 – Present','Python AI/ML Developer Intern','Travarsa Private Limited','I develop AI and automation tools in Python. I also customize WordPress themes and plugins and help improve site performance across devices.'),
        ('cap','2023 – Present','Bachelor of Computer Applications','Institute of Advanced Education and Research','My degree program is affiliated with MAKAUT in West Bengal.'),
        ('brain','16 Dec 2026','Machine Learning and Deep Learning','IBM SkillsBuild','I completed a two-hour course on machine learning and deep learning.')]
    lines=''.join(f'<div><span>{icon(sym)}</span><div><small>{date}</small><h3>{title}</h3><strong>{org}</strong><p>{copy}</p></div></div>' for sym,date,title,org,copy in events)
    return f'''<section id="experience" class="wrap background career"><div class="blurb">
    <div class="kicker">Experience &amp; training</div><h2>Work and <em>education.</em></h2>
    <p>Alongside my BCA studies, I work on Python applications and WordPress websites at Travarsa. My CV covers my technical training, projects and academic background.</p>
    <div class="actions"><a class="btn outline" href="{cv}" target="_blank" rel="noopener">{icon("file")}Read my CV</a><a class="under" href="/about.html">Full background</a></div></div>
    <div class="now">{lines}</div></section>'''
