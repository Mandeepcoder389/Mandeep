from html import escape
from urllib.parse import quote

# Each project reference uses its source catalog index, independent of display order.
areas=[
('python','code','Python & AI','Python and machine learning',
 'I use Python to turn documents and datasets into working applications. Flask connects a model to the browser so people can use it without opening a notebook.',
 ['Python','Flask','Gemini','RAG','scikit-learn'],
 [(0,'Retrieve passages from study PDFs and use Gemini to create quizzes with page references.'),
  (4,'Count words in email text and train a Naive Bayes classifier to recognize spam.'),
  (7,'Explore historical measurements and train a water quality prediction model.')]),
('vision','eye','Computer vision','Computer vision',
 'I use OpenCV to capture frames and interpret movement or expression. The kind of interaction determines whether I need a single image or a continuous feed.',
 ['OpenCV','DeepFace','NumPy','Python'],
 [(3,'Track hand landmarks in live webcam frames and map gestures to steering and braking.'),
  (1,'Estimate an expression from one frame and use the result to suggest songs from a local library.')]),
('automation','chat','Voice automation','Voice and desktop automation',
 'I connect speech recognition, command handling and spoken responses. Keeping text input available makes the assistant practical in a shared room.',
 ['Python','SpeechRecognition','pyttsx3','MySQL'],
 [(2,'Accept a voice or keyboard command, run a desktop action and read the response aloud.')]),
('data','data','Data analysis','Working with data',
 'I explore data in notebooks, clean the inputs and check how a model performs on examples it has never seen. I use SQL when the data belongs in a relational database.',
 ['Pandas','NumPy','Jupyter Notebook','MySQL'],
 [(7,'Explore water parameters recorded from 2000 to 2021 before training a predictor.'),
  (4,'Prepare the email dataset with Pandas and compare its class distribution with model accuracy.'),
  (2,'Combine Python command handling with MySQL in a desktop assistant.')]),
('web','globe','Web development','Web applications and interfaces',
 'I build responsive interfaces with HTML, CSS and JavaScript. I choose browser storage for simple personal tools and connect the interface to a service when the application needs a back end.',
 ['HTML','CSS','JavaScript','Bootstrap','Node.js','Express'],
 [(10,'Create, edit and remove student records, then keep those changes in browser storage.'),
  (13,'Organize tasks by priority and show deadlines in a calendar.'),
  (14,'Connect a landing page and project management demo to a lightweight Express server.')]),
('wordpress','wordpress','WordPress','WordPress sites and stores',
 'At Travarsa I customize WordPress themes and plugins and help maintain responsive sites. My own WordPress projects cover two storefronts, a travel agency and an esports website.',
 ['WordPress'],
 [(16,'An online bookstore designed around browsing books by cover, title and author.'),
  (17,'A responsive plant store where product photographs lead the catalog.'),
  (18,'A travel agency website that pairs destination imagery with planning information.'),
  (19,'A futuristic esports website focused on legible text alongside vivid gaming artwork.')])
]

def skills(projects,icon,cover):
    buttons,panels=[],[]
    for num,(slug,symbol,tab,title,desc,tools,examples) in enumerate(areas):
        buttons.append(f'<a href="#area-{slug}" id="skill-{slug}">{icon(symbol)}<span>{tab}</span></a>')
        chips=''.join(f'<a href="/projects.html?q={quote(t)}" title="Browse projects using {t}">{t}</a>' for t in tools)
        rows=[]
        for idx,note in examples:
            p=projects[idx]
            rows.append(f'''<a class="example" href="{p["path"]}">{cover(p)}<div><h4>{escape(p["name"])}</h4><p>{escape(note)}</p></div>{icon("folder")}</a>''')
        panels.append(f'''<section class="feature" id="area-{slug}"><h2>{title}</h2><p>{desc}</p><div class="toolLinks">{chips}</div>
        <h3>Project examples</h3>{''.join(rows)}</section>''')
    return f'''<div class="expertHero"><div class="wrap"><div class="expertCopy">
    <div class="kicker">Technical skills</div><h1>Skills in <em>practice.</em></h1>
    <p>Python is my main language. I use it for machine learning, computer vision and automation, alongside JavaScript and WordPress for the web.</p>
    <div class="skillStats"><a href="/projects.html?type=Python"><strong>6</strong> Python projects</a><a href="/projects.html?type=WordPress"><strong>4</strong> WordPress sites</a><a href="/projects.html"><strong>20</strong> Total projects</a></div>
    </div><img src="/python.webp" width="1774" height="887" fetchpriority="high" alt=""></div></div>
    <div class="wrap explorer"><div class="choose"><div class="kicker">Explore by skill</div>
    <div class="skillsNav">{''.join(buttons)}</div></div>
    <div class="skillPages">{''.join(panels)}</div></div>
    <section class="wrap learning"><div><div class="kicker">Further learning</div><h2>Tools &amp; <em>training.</em></h2></div>
    <div class="trainList"><div><h3>Machine Learning and Deep Learning</h3><p>SkillsBuild course completed on 16 December 2026 · 2 hours</p></div>
    <div><h3>Development workflow</h3><p>I use VS Code to develop and debug, Git to track changes and GitHub to share source code and setup instructions.</p></div>
    <div><h3>Additional tools</h3><p>My toolkit also includes C and SQL, LangChain for language model applications, and Matplotlib, Excel and Power BI for exploring and presenting data.</p></div></div></section>'''
