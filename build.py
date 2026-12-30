"""Builds public/ from the English texts in this file and the Dutch texts in src/nl.json. Run: python3 build.py"""
import json, html, re, pathlib, sys
R=pathlib.Path(__file__).parent; P=R/'public'; SITE='https://brigvanti.com'; APP='https://app.brigvanti.com'
UPDATED='2026-12-30'
NLF=R/'src/nl.json'; NL=json.loads(NLF.read_text()) if NLF.exists() else {}
L='en'; seen=[]; missing=[]; where=''
def t(s):
    if s not in [x for x,_ in seen]: seen.append((s,where))
    if L=='en': return s
    if s not in NL: missing.append(s); return s
    return NL[s]
def e(s): return html.escape(t(s),quote=False)
def lk(s,/,**u):
    """Text with {name|label} links."""
    return re.sub(r'\{(\w+)\|([^}]+)\}',lambda m:f'<a href="{u[m[1]]}">{m[2]}</a>',e(s))
PATHS={'home':('/','/nl/'),'companies':('/companies/','/nl/bedrijven/'),'method':('/how-it-works/','/nl/zo-werkt-het/'),
 'literacy':('/ai-literacy/','/nl/ai-geletterdheid/'),'privacy':('/privacy/','/nl/privacy/')}
def url(k,l=None): return PATHS[k][0 if (l or L)=='en' else 1]
def here(k,key): return '' if k==key else url(k)
def app(c,page=None): return f"{APP}/?utm_source=website&amp;utm_medium=web&amp;utm_campaign={c}{'&amp;page='+page if page else ''}&amp;lang={L}"
SCAN='Do the free scan'
def btn(c,cls=''): return f'<a class="btn {cls}" href="{app(c)}">{e(SCAN)}</a>'
def img(n,alt,w=640,h=1313,lazy=True):
    return f'<img src="/img/{n}.webp" width="{w}" height="{h}" alt="{html.escape(t(alt))}"{" loading=lazy" if lazy else " fetchpriority=high"}>'
def phone(n,alt,lazy=True): return f'<div class="phone">{img(L+"-"+n,alt,lazy=lazy)}</div>'
ID={'Can we start now?':' id="start"','What does it cost?':' id="cost"'}
def faq(items):
    return '<div class="faq">'+''.join(f'<details{ID.get(q,"")}><summary>{e(q)}</summary><p>{lk(a,**u)}</p></details>' for q,a,u in items)+'</div>'
def faqld(items):
    return {'@type':'FAQPage','mainEntity':[{'@type':'Question','name':t(q),'acceptedAnswer':{'@type':'Answer','text':re.sub(r'\{\w+\|([^}]+)\}',r'\1',t(a))}} for q,a,u in items]}
AREAS=[('D1','Foundations','You understand what AI is, how it works and where it goes wrong.',1),
('D2','Prompting & interaction','You give AI context, improve the answer and read it critically.',1),
('D3','Tools & productivity','You choose the right approved tool and use AI in your daily software.',0),
('D4','Data literacy','You read data, check AI claims against the facts and judge sources.',0),
('D5','Automation & building','You automate routine work and keep a person in control.',0),
('D6','Responsible use','You protect data, spot bias and stay accountable for the result.',1),
('D7','Leading & enabling others','You set a good example, coach colleagues and help shape team rules.',0)]
SK=json.loads((R/'src/skills.json').read_text())
LEVELS=[('Aware','You know where AI sits in your tools. You know it can be wrong.'),
('Explorer','You use AI for real tasks. You check the answer before you use it.'),
('Integrator','You choose the right tool for each task. AI is a steady part of your work.'),
('Creator','You design ways of working that other people can use.')]
def levels(): return '<ol class="levels">'+''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in LEVELS)+'</ol>'
def close():
    return f'''<section class="lime band close"><div class="in"><h2>{e('Learning is investing in yourself.')}</h2><p class="avanti">Sempre avanti.</p><div class="acts">{btn('close','dark')}</div></div></section>'''

def home():
    tasks=[('amber','The Friday update','You write the same weekly update every Friday, from scratch.','The headings never change. You still start with an empty page.','Note five short points during the week. Ask AI to put them under your headings and add nothing. Then read it, fix it and send it.','Prompting & interaction'),
    ('sky','The answer that stays too general','You ask AI for help with a customer. The answer could be for anyone.','AI has read a lot of text. It has not read your day.','Describe the type of business, such as its industry and size. Add what you promised and when it is due. Leave out the customer\'s name, contact details and other personal data. A likely answer becomes a useful one.','Foundations'),
    ('coral','The meeting notes','The AI notes say you launch on Friday. Nobody decided that.','AI can turn a maybe into a decision.','Ask the people who were there before you share the notes. Did we really decide this?','Responsible use'),
    ('lime','The list of saved prompts','You saved a lot of prompts. Half of them no longer work.','Tools change every month. A saved prompt does not change with them.','Ask three questions each time. Who reads it? What should they do next? What may AI not make up?','Prompting & interaction')]
    tabs=''.join(f'<button role="tab" id="t{i}" aria-controls="p{i}" data-c="{c}">{e(n)}</button>' for i,(c,n,*_) in enumerate(tasks))
    pan=''.join(f'''<div class="task" role="tabpanel" id="p{i}" aria-labelledby="t{i}"><h3>{e(s)}</h3><dl><div><dt>{e('Why it goes wrong')}</dt><dd>{e(w)}</dd></div><div><dt>{e('A better way')}</dt><dd>{e(b)}</dd></div><div><dt>{e('Where you practise it')}</dt><dd>{e(a)}</dd></div></dl></div>''' for i,(c,n,s,w,b,a) in enumerate(tasks))
    weeks=[('sky','Week 1','Understand how AI works','You learn why AI sounds sure and is still wrong sometimes.'),('lime','Week 2','Give it context','You tell AI who reads it and what it may not make up.'),('amber','Week 3','Win time back','You pick one task you repeat and do it with less effort.'),('coral','Week 4','Use it safely','You check the facts and keep private data out.')]
    steps=[('scan','See where you stand','The scan asks questions in seven areas. You get a level for each skill. The level is advice.','The scan in the Brigvanti app, with four statements to choose from.',''),
    ('do','Practise on your own work','You describe a task you really have. The coach turns it into a short assignment.','A practice assignment in the app, built around a weekly update.',''),
    ('coach','Get feedback from the AI coach','The coach tells you what works and what to try next. It never gives you a score.','Feedback from the AI coach on the weekly update.','coach')]
    prom=[('Your level is advice','It is not an exam, a certificate or a judgement. You may disagree with it.'),
    ('The coach never scores you','You move up through fixed questions, a real task and your own confirmation.'),
    ('Your work stays yours','Nobody at Brigvanti reviews your portfolio. We do not share it with an employer.'),
    ('Private data stays out','The app reminds you at every text field. Leave out names, client data and other personal details.')]
    q=[('What is Brigvanti?','Brigvanti is an AI literacy app for adults and businesses. You scan your AI skills in seven areas and practise them on tasks from your own work. An AI coach gives feedback.',{}),
    ('What does the free plan include?','You can scan all seven areas for free. You can practise in Foundations, Prompting & interaction and Responsible use. You get up to 1 coached assignment a day and 10 a month.',{}),
    ('Which AI tool do I need?','You can use any AI tool. At work, use the tool your employer allows. The skills go with you to every tool.',{}),
    ('How much time does it take?','Fifteen minutes a week is enough to start. You choose one task you already have to do.',{}),
    ('Do I get a certificate?','No. Brigvanti gives no certificate and no qualification. You build a portfolio of your own work, and you can download it.',{}),
    ('Is Brigvanti in the app store?','No. You open Brigvanti in your browser. You can add it to your home screen, and it then opens like an app.',{}),
    ('Where does my data go?','Google Firebase stores your progress. The text you send to the coach goes to Anthropic, which provides the AI model. This processing is not limited to Europe. Read the {p|privacy statement of the app}.',{'p':app('faq','privacy')}),
    ('Who makes Brigvanti?','Brigvanti is made by The Ninth Tee, a company in Amsterdam. Robbie de Haas is the owner.',{})]
    body=f'''<section class="lime hero"><div class="in"><div class="txt"><h1>{e('Get better with AI, a little every week.')}</h1>
<p class="lead">{e('Brigvanti is an app that builds your AI skills on the work you already do. Start with a free scan and see where you stand.')}</p>
<div class="acts">{btn('hero','dark')}<a class="btn line" href="#how">{e('See how it works')}</a></div>
<p class="small">{e('You need a free account. You do not need a payment card.')}</p></div>
{phone('progress','The progress screen of the Brigvanti app, with an advisory level, handed in work and badges.',False)}</div></section>
<section class="band"><div class="in split"><h2>{e('Tools change every month. A skill goes with you.')}</h2><div><p class="lead">{e('You probably have an AI tool at work. You probably never learned how to use it well. That is not your fault.')}</p>
<p class="stat">{e('In the EU, 30% of workers use AI systems. Only 15% had training in AI.')}</p><p class="small">{lk('Source: {s|Joint Research Centre of the European Commission}, November 2025.',s='https://joint-research-centre.ec.europa.eu/jrc-news-and-updates/european-commission-updates-its-digital-competence-framework-digcomp-2025-11-27_en')}</p>
<p>{e('Brigvanti does not sell you a list of prompts. It helps you build the skill behind a good prompt, and the habit of checking the answer.')}</p></div></div></section>
<section class="pick band amber"><div class="in"><div><h2>{e('Which task do you repeat every week?')}</h2><div class="opts" role="tablist" aria-orientation="vertical" hidden>{tabs}</div><p class="small foot">{e('These examples are made up.')}</p></div><div>{pan}<div class="acts">{btn('task','dark')}</div></div></div></section>
<section class="band" id="how"><div class="in"><h2>{e('Scan, practise, move up')}</h2><ol class="steps">{''.join(f'<li><div class="phone {c}">{img(L+"-"+n,alt)}</div><h3>{e(a)}</h3><p>{e(b)}</p></li>' for n,a,b,alt,c in steps)}</ol>
<p class="cap">{e('These are real screens from the app. The person and the texts are an example.')}</p></div></section>
<section class="band climb"><div class="in"><div class="split"><h2>{e('Your first four weeks')}</h2><p class="lead">{e('A good resolution is small enough to keep. Take one step a week, fifteen minutes at a time.')}</p></div>
<ol class="stairs">{''.join(f'<li class="{c}"><b>{e(w)}</b><h3>{e(a)}</h3><p>{e(b)}</p></li>' for c,w,a,b in weeks)}</ol></div></section>
<section class="band" id="areas"><div class="in"><div class="split"><h2>{e('Seven areas show you where to start')}</h2><p class="lead">{lk('Most people want to learn AI and do not know where to begin. Brigvanti splits AI literacy into 7 areas and 29 skills. {m|Read how it works.}',m=url('method'))}</p></div>
<ul class="rows">{''.join(f'<li><h3>{e(n)}</h3><p>{e(d)}</p><span class="tag {"" if f else "plus"}">{e("Free" if f else "Plus")}</span></li>' for _,n,d,f in AREAS)}</ul>
<p class="cap">{e('You can scan all seven areas for free. The labels show where you can practise.')}</p>{levels()}</div></section>
<section class="paper band"><div class="in"><h2>{e('You lead, not the machine')}</h2><div class="defs">{''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a,b in prom)}</div>
<div id="pricing" class="plans"><div class="plan free"><h2>{e('Free')}</h2><p class="price">{e('€0')}</p><p>{e('This is a good place to start.')}</p><ul><li>{e('Scan all 7 areas and see your level per skill.')}</li><li>{e('Practise and move up in Foundations, Prompting & interaction and Responsible use.')}</li><li>{e('Get up to 1 coached assignment a day and 10 a month.')}</li></ul><div class="acts">{btn('free')}</div></div>
<div class="plan lime"><h2>Plus</h2><p class="price">{e('€13.99 a month')}</p><p>{e('You can also pay €89.99 for a year.')}</p><ul><li>{e('Practise and move up in all 7 areas.')}</li><li>{e('See your growth path and your growth over time.')}</li><li>{e('Get up to 10 coached assignments a day and 150 a month.')}</li><li>{e('You can stop the monthly plan at any time. The yearly plan does not renew by itself.')}</li></ul><div class="acts"><a class="btn dark" href="{app('plus','plans')}">{e('See Plus in the app')}</a></div></div></div>
<p class="small after">{e('Prices include VAT. You can withdraw within 14 days of your first payment. You then pay for the days you used.')}</p></div></section>
<section class="band"><div class="in"><h2>{e('Questions and answers')}</h2>{faq(q)}</div></section>{close()}'''
    ld=[{'@type':'SoftwareApplication','name':'Brigvanti','applicationCategory':'EducationalApplication','operatingSystem':'Web','url':APP,'inLanguage':['en','nl'],'description':t(q[0][1]),'publisher':{'@id':SITE+'/#org'},
     'offers':[{'@type':'Offer','name':t('Free'),'price':'0','priceCurrency':'EUR'},{'@type':'Offer','name':t('Plus, per month'),'price':'13.99','priceCurrency':'EUR'},{'@type':'Offer','name':t('Plus, per year'),'price':'89.99','priceCurrency':'EUR'}]},faqld(q)]
    return ('Brigvanti: build AI skills on your own work','Brigvanti is an AI literacy app. Scan your AI skills for free in seven areas, practise on your own work and get feedback from an AI coach.',body,ld)

def form():
    inp=lambda i,label,extra: f'<div><label for="f-{i}">{e(label)}</label><input id="f-{i}" name="{i}" {extra} required></div>'
    msg={'choose':'Choose an offer, a meeting or both.','busy':'Sending…','ok':'Thank you. We received your details and will contact you.','fail':'The form was not sent. Please try again or email info@theninthtee.eu.','preview':'This is a preview, so nothing was sent. The form works on the live website.'}
    n=f'company-{L}'
    return f'''<form class="form" name="{n}" method="POST" data-netlify="true" netlify-honeypot="bot-field" {' '.join(f'data-{k}="{html.escape(t(v))}"' for k,v in msg.items())}><input type="hidden" name="form-name" value="{n}"><p hidden><label>{e('Leave this empty')} <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
{inp('company','Company name','autocomplete="organization"')}
{inp('name','Contact person','autocomplete="name"')}
{inp('email','Email address','type="email" autocomplete="email"')}
{inp('phone','Phone number','type="tel" autocomplete="tel"')}
{inp('seats','Number of seats (from 20)','type="number" inputmode="numeric" min="20" step="1"')}
<fieldset><legend>{e('Contract length')}</legend><label class="pickone"><input type="radio" name="months" value="6" required>{e('6 months')}</label><label class="pickone"><input type="radio" name="months" value="12" required>{e('12 months')}</label></fieldset>
<fieldset class="wide"><legend>{e('What would you like?')}</legend><label class="pickone"><input type="checkbox" name="offer" value="yes" data-want>{e('Receive an offer')}</label><label class="pickone"><input type="checkbox" name="meeting" value="yes" data-want>{e('Plan an introduction meeting')}</label></fieldset>
<div class="wide"><label class="pickone agree"><input type="checkbox" name="privacy" value="agreed" required><span>{lk('I agree that Brigvanti uses these details for business purposes only, to handle this request. Read the {p|privacy statement}.',p=url('privacy'))}</span></label></div>
<div class="wide"><button class="btn dark" type="submit">{e('Send')}</button></div></form><p class="lead sent" role="status" tabindex="-1"></p>'''

def companies():
    st=[('You set up your company','You enter your departments and add the work email addresses of your staff.'),('You send the link','Your own HR team sends the invitation. People trust a message from a colleague.'),('Your people practise','They scan their skills and practise on their own tasks, with the AI coach.'),('You follow the progress','The dashboard shows use and average levels. It never shows a person.')]
    see=['How many seats are in use','How many people were active each month','How many assignments were handed in','The average level of the company and per area','The average level per department, from 10 people']
    nev=['The level of one person','Who used the app, or how much','Answers, assignments or feedback from the coach','A portfolio','Any figure for a group that is too small']
    facts=[('Company size','The company plan starts at 20 seats.'),('Contract','You choose 6 or 12 months and pay upfront.'),('Sign in','Staff sign in with their Microsoft or Google work account, through your company’s own tenant. They can also use a link that arrives at their work email address.'),('Areas','Everyone gets all 7 areas, with the AI coach.'),('Language','The company dashboard is available in English and Dutch.'),('When a seat ends','The coach stops. The employee can download their work for 30 days. After that we delete it.')]
    q=[('Can we start now?','We are preparing our first companies. Fill in the form below, and we will talk through your situation.',{}),
    ('What does it cost?','The price depends on the number of seats. Fill in the form below with your team size, and we will send you a proposal.',{}),
    ('Does Brigvanti make us compliant with the AI Act?','No product can promise that. Brigvanti is one measure that supports AI literacy. The report shows what your staff did. It is not legal advice.',{}),
    ('Can we use the levels in performance reviews?','No. Levels are advice for the learner. They must not be used for decisions about people, and you never see them per person.',{}),
    ('Can staff bring in their personal Brigvanti account?','No. The personal app and the company plan are separate products. We do not share a personal portfolio with an employer.',{})]
    body=f'''<section class="coral herob"><div class="in"><div class="cols"><h1>{e('AI skills your whole team uses at work')}</h1><div><p class="lead">{e('Your people learn on their own tasks. You see what the company learns, and never what one person does.')}</p><div class="acts"><a class="btn dark" href="#contact">{e('Tell us about your team')}</a></div><p class="small" style="margin-top:18px">{e('We are preparing our first companies.')}</p></div></div>
<div class="shot">{img(L+'-company-overview','The company dashboard of Brigvanti with seats in use, active people, assignments and the average level per area.',1600,1075,False)}</div></div></section>
<section class="band"><div class="in split"><h2>{e('Your people already use AI')}</h2><div><p class="lead">{e('Someone pastes client data into a free chatbot. Someone else trusts a wrong number. It happens when nobody showed them how.')}</p><p>{e('A single workshop rarely changes that. People learn by doing, on work they already have. Brigvanti gives each person a starting point, short assignments and feedback.')}</p><p>{e('Your company stays accountable for how it uses AI. Your people need the skills to carry that.')}</p></div></div></section>
<section class="sky band"><div class="in"><h2>{e('How it works for a company')}</h2><ol class="num">{''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in st)}</ol></div></section>
<section class="paper band"><div class="in"><div class="split"><h2>{e('You see the company, never the person')}</h2><p class="lead">{e('People only practise honestly when nobody watches them. That is why the dashboard holds totals and averages only.')}</p></div>
<div class="see"><div class="amber"><h3>{e('What you see')}</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in see)}</ul></div><div class="never"><h3>{e('What you never see')}</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in nev)}</ul></div></div></div></section>
<section class="band" id="article-4"><div class="in"><div class="split"><div><h2>{e('What Article 4 of the AI Act asks')}</h2></div><div><p class="lead">{e('Companies that use AI systems must take measures to support the AI literacy of their staff. The law does not ask you to guarantee a level for each person.')}</p><p>{e('Brigvanti gives you such a measure. The Article 4 report shows how many people had access, how many started and how many assignments they handed in. It holds no personal data and it certifies nobody.')}</p><p>{lk('{r|Read our plain explanation of AI literacy and Article 4.}',r=url('literacy'))}</p></div></div>
<div class="shot" style="margin-top:clamp(36px,5vw,64px)">{img(L+'-company-report','The Article 4 report in the company dashboard, with the period, seats, assignments and areas covered.',1600,1075)}</div><p class="cap">{e('These are real screens from the company dashboard. The company and the figures are an example.')}</p></div></section>
<section class="band" style="padding-top:0"><div class="in"><h2>{e('The practical details')}</h2><dl class="facts">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in facts)}</dl></div></section>
<section class="band" style="padding-top:0"><div class="in"><h2>{e('Questions from companies')}</h2>{faq(q)}</div></section>
<section class="coral band close" id="contact"><div class="in"><h2>{e('Tell us about your team')}</h2><p class="lead" style="margin-top:22px">{e('Fill in the form, and we will contact you about an offer, an introduction meeting or both.')}</p>{form()}</div></section>'''
    ld=[{'@type':'Service','name':t('Brigvanti for companies'),'serviceType':t('AI literacy training'),'provider':{'@id':SITE+'/#org'},'areaServed':'NL','description':t('An AI literacy app for companies from 20 seats. Staff practise on their own tasks. The company sees totals and averages only.')},faqld(q)]
    return ('AI literacy for companies | Brigvanti','Build AI literacy across your company. Staff practise on their own tasks, you see totals and averages, and a report supports Article 4 of the AI Act.',body,ld)

def method():
    how=[('You choose a statement','You pick the highest statement that is true for you.'),('You show it','You answer questions at that level. You need to get them right to place the level.'),('You practise','You hand in an assignment built on your own task. The coach gives feedback.'),('You move up','You answer a new question and use a real task. Then you confirm the level yourself.')]
    src=[('DigComp 3.0','This is the digital competence framework of the European Commission. It treats AI as a part of every area of digital competence.'),('UNESCO AI competency frameworks','We use these as a reference for general AI skills and a human centred view on AI.'),('Article 4 of the EU AI Act','This article asks organisations to support AI literacy. It shaped the area Responsible use.')]
    body=f'''<section class="sky band"><div class="in"><h1>{e('One map for AI skills')}</h1><p class="lead" style="margin-top:28px;max-width:36em">{e('Brigvanti splits AI literacy into 7 areas, 29 skills and 4 levels. You always know what you can do now and what comes next.')}</p></div></section>
<section class="band"><div class="in"><h2>{e('The 7 areas and 29 skills')}</h2><ul class="rows">{''.join(f'<li><h3>{e(n)}</h3><ul>{"".join(f"<li>{html.escape(SK[L][k])}</li>" for k in SK["en"] if k.startswith(d))}</ul><span class="tag {"" if f else "plus"}">{e("Free" if f else "Plus")}</span></li>' for d,n,_,f in AREAS)}</ul><p class="cap">{e('You can scan all seven areas for free. The labels show where you can practise.')}</p></div></section>
<section class="amber band"><div class="in"><h2>{e('The four levels')}</h2>{levels()}</div></section>
<section class="band"><div class="in"><div class="split"><h2>{e('How you get a level')}</h2><p class="lead">{e('Fixed questions and your own work decide your level. The AI coach has no say in it.')}</p></div><ol class="num">{''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in how)}</ol><p class="cap">{e('A level is advice. It is not an assessment, a certificate or a qualification.')}</p></div></section>
<section class="paper band"><div class="in"><div class="split"><h2>{e('You learn by doing')}</h2><div><p class="lead">{e('You learn most from real work. That is why every assignment starts with a task you already have.')}</p><p>{e('The coach does not do the task for you. It explains one idea, gives you an assignment and reacts to what you made. You stay responsible for what you send.')}</p></div></div></div></section>
<section class="band"><div class="in"><div class="split"><h2>{e('What the map is built on')}</h2><p class="lead">{e('We built the map on three public sources. These organisations did not review or approve Brigvanti.')}</p></div><dl class="facts">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in src)}</dl></div></section>{close()}'''
    return ('How Brigvanti works: 7 areas, 29 AI skills, 4 levels','See the AI skills framework behind Brigvanti: 7 areas, 29 skills and 4 levels, based on DigComp 3.0, UNESCO and Article 4 of the AI Act.',body,
     [{'@type':'DefinedTermSet','name':t('The 7 areas and 29 skills'),'publisher':{'@id':SITE+'/#org'},'hasDefinedTerm':[{'@type':'DefinedTerm','name':t(n),'description':t(d)} for _,n,d,_ in AREAS]}])

def literacy():
    sd='https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-4'
    qa=[('What is AI literacy?','AI literacy is the skill to understand AI, use it well and judge what it gives you. You know what AI can do, where it fails and who stays responsible. You do not need to write code.',{}),
    ('What does the EU AI Act say about AI literacy?','Article 4 asks organisations that offer or use AI systems to take measures. These measures support the AI literacy of staff and others who work with AI for them. You can read {a|Article 4 on the website of the European Commission}.',{'a':sd}),
    ('Since when does Article 4 apply?','Article 4 has applied since 2 February 2025. The EU changed the text in 2026, and the new wording has applied since 27 July 2026.',{}),
    ('Does every employee need a certain level?','No. The new text says that organisations do not have to guarantee a specific level for any person. They do have to take measures.',{}),
    ('Which AI skills does an employee need?','Everyone needs three basics: how AI works, how to ask and check, and how to use it responsibly. Other skills depend on the job, such as data, automation or leading a team.',{}),
    ('How do I build AI literacy?','Pick one task you repeat every week and do it with AI. Check the answer, improve it and note what you learned. A little practice every week usually helps more than one long course day.',{}),
    ('How does Brigvanti help?','Brigvanti shows your level in seven areas with a free scan. You then practise on your own work, with feedback from an AI coach. Your level is advice and never a qualification.',{})]
    body=f'''<section class="sky band"><div class="in"><h1 class="fit">{e('What is AI literacy?')}</h1><p class="lead" style="margin-top:28px;max-width:38em">{e(qa[0][1])}</p></div></section>
<section class="band"><div class="in doc">{''.join(f'<h2>{e(q)}</h2><p>{lk(a,**u)}</p>' for q,a,u in qa[1:])}
<h2>{e('Sources')}</h2><p><a href="{sd}">{e('Article 4 of the AI Act, European Commission')}</a></p><p><a href="https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng">{e('Regulation (EU) 2026/1744, which changed Article 4')}</a></p><p><a href="https://joint-research-centre.ec.europa.eu/digcomp/digcomp-framework_en">{e('DigComp 3.0, European Commission')}</a></p>
<p class="cap">{e('Last updated on 30 December 2026. This page explains the law in plain words. It is not legal advice.')}</p><div class="acts">{btn('literacy')}<a class="btn line" href="{url('companies')}">{e('For companies')}</a></div></div></section>'''
    return ('What is AI literacy? A plain explanation | Brigvanti','AI literacy means you understand AI, use it well and judge the result. Read what it is, what Article 4 of the AI Act asks and how to start.',body,
     [{'@type':'Article','headline':t('What is AI literacy?'),'datePublished':UPDATED,'dateModified':UPDATED,'author':{'@id':SITE+'/#org'},'publisher':{'@id':SITE+'/#org'},'image':f'{SITE}/img/share-{L}.png'},faqld(qa)])

def privacy():
    s=[('What this website collects','This website sets no cookies. It uses no analytics and no tracking. The only form is the contact form for companies.'),
    ('Hosting','Netlify hosts this website. Netlify keeps technical logs with your IP address to deliver and secure the site. These servers can be outside Europe.'),
    ('When you fill in the company form','We ask for your company name, contact person, email address, phone number, number of seats, contract length and what you would like from us. We use these details for business purposes only, to handle your request. Netlify receives and stores the form for us. We delete the details when we no longer need them.'),
    ('When you email us','We use your email address and your message to answer you. We delete the message when we no longer need it.'),
    ('Your rights','You can ask us to see, correct or delete your personal data. You can also object to its use. You can file a complaint with the Dutch data protection authority, the Autoriteit Persoonsgegevens.')]
    body=f'''<section class="band"><div class="in doc"><h1>{e('Privacy on this website')}</h1><p class="lead">{lk('This page covers brigvanti.com only. The app has its own {p|privacy statement}.',p=app('privacy','privacy'))}</p>{''.join(f'<h2>{e(a)}</h2><p>{e(b)}</p>' for a,b in s)}
<h2>{e('Who we are')}</h2><p>The Ninth Tee, {e('Amsterdam, the Netherlands')}. {e('Chamber of Commerce')} 98566903. {e('VAT number')} NL005340091B38. {e('Owner')}: R. de Haas. <a href="mailto:legal@theninthtee.eu">legal@theninthtee.eu</a></p><p class="cap">{e('Last updated on 30 December 2026.')}</p></div></section>'''
    return ('Privacy on this website | Brigvanti','This website sets no cookies and uses no tracking. Read what happens with your data on brigvanti.com.',body,[])

def notfound():
    return ('Page not found | Brigvanti','This page does not exist.',f'<section class="lime band"><div class="in"><h1>{e("This page does not exist")}</h1><div class="acts"><a class="btn dark" href="{url("home")}">{e("Go to the home page")}</a></div></div></section>',[])

def shell(key,data):
    title,desc,body,ld=data; body=re.sub(r'<h([12])( class="fit")?>(.*?)</h\1>',lambda m:f'<h{m[1]}{m[2] or ""}>'+re.sub(r'(AI-\w+\??)',r'<span class="nb">\1</span>',m[3])+f'</h{m[1]}>',body); other='nl' if L=='en' else 'en'; k=key if key in PATHS else 'home'
    canon=SITE+url(k); noidx=key=='404'
    org={'@type':'Organization','@id':SITE+'/#org','name':'Brigvanti','legalName':'The Ninth Tee','url':SITE+'/','logo':SITE+'/img/logo-512.png','email':'info@theninthtee.eu','vatID':'NL005340091B38','founder':{'@type':'Person','name':'Robbie de Haas'},
     'address':{'@type':'PostalAddress','addressLocality':'Amsterdam','addressCountry':'NL'},'sameAs':['https://www.instagram.com/brigvanti/']}
    page={'@type':'WebPage','@id':canon,'url':canon,'name':t(title),'description':t(desc),'inLanguage':L,'dateModified':UPDATED,'isPartOf':{'@type':'WebSite','@id':SITE+'/#site','name':'Brigvanti','url':SITE+'/'}}
    graph=[org,page]+ld
    if key!='home': graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Brigvanti','item':SITE+url('home')},{'@type':'ListItem','position':2,'name':t(title).split(' | ')[0],'item':canon}]})
    cur=lambda x:' aria-current="page"' if key==x else ''
    seo='<meta name="robots" content="noindex">' if noidx else f'''<link rel="canonical" href="{canon}"><link rel="alternate" hreflang="en" href="{SITE+url(k,'en')}"><link rel="alternate" hreflang="nl" href="{SITE+url(k,'nl')}"><link rel="alternate" hreflang="x-default" href="{SITE+url(k,'en')}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta property="og:type" content="website"><meta property="og:site_name" content="Brigvanti"><meta property="og:title" content="{html.escape(t(title))}"><meta property="og:description" content="{html.escape(t(desc))}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/img/share-{L}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{'en_GB' if L=='en' else 'nl_NL'}"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')}</script>'''
    return f'''<!doctype html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(t(title))}</title><meta name="description" content="{html.escape(t(desc))}">
{seo}
<meta name="theme-color" content="#0B0B14"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" href="/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/bricolage-grotesque-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/styles.css"></head><body>
<a class="skip" href="#main">{e('Skip to the content')}</a>
<header class="top"><div class="in"><a class="brand" href="{url('home')}"><img src="/img/logo.png" width="38" height="38" alt="">Brigvanti</a>
<nav class="tabs" aria-label="{t('Choose your page')}"><a href="{url('home')}"{cur('home')}>{e('For you')}</a><a href="{url('companies')}"{cur('companies')}>{e('For companies')}</a><details class="menu"><summary aria-label="{t('More for companies')}"></summary><div class="drop"><a href="{here('companies',key)}#cost">{e('What does it cost?')}</a><a href="{here('companies',key)}#start">{e('Can we start now?')}</a></div></details></nav>
<nav class="links" aria-label="{t('Menu')}"><a class="opt" href="{url('method')}"{cur('method')}>{e('How it works')}</a><a class="opt" href="{url('literacy')}"{cur('literacy')}>{e('AI literacy')}</a><details class="menu opt"><summary>{e('Prices')}</summary><div class="drop"><a href="{here('home',key)}#pricing">{e('For you')}</a><a href="{here('companies',key)}#cost">{e('For companies')}</a></div></details><a href="{url(k,other)}" hreflang="{other}" lang="{other}"><span class="lg">{'Nederlands' if other=='nl' else 'English'}</span><span class="sm">{other.upper()}</span></a></nav>
{f'<a class="btn" href="#contact">{e("Contact us")}</a>' if key=='companies' else f'<a class="btn" href="{app("header")}">{e("Free scan")}</a>'}</div></header>
<main id="main">{body}</main>
<footer><div class="in"><div><a class="brand" href="{url('home')}"><img src="/img/logo.png" width="38" height="38" alt="">Brigvanti</a><p style="margin-top:18px">{e('Brigvanti is made by The Ninth Tee.')}<br>{e('Amsterdam, the Netherlands')}<br>{e('Chamber of Commerce')} 98566903<br>{e('VAT number')} NL005340091B38</p><p>{e('Brigvanti is for adults and businesses.')}</p></div>
<ul><li><a href="{url('home')}">{e('For you')}</a></li><li><a href="{url('companies')}">{e('For companies')}</a></li><li><a href="{url('method')}">{e('How it works')}</a></li><li><a href="{url('literacy')}">{e('AI literacy')}</a></li><li><a href="{url('home')}#pricing">{e('Prices')}</a></li></ul>
<ul><li><a href="{APP}/?lang={L}">{e('Open the app')}</a></li><li><a href="https://www.instagram.com/brigvanti/">Instagram</a></li><li><a href="mailto:support@theninthtee.eu">support@theninthtee.eu</a></li><li><a href="{app('footer','terms')}">{e('Terms and conditions')}</a></li><li><a href="{url('privacy')}">{e('Privacy on this website')}</a></li></ul></div></footer>
<script src="/site.js" defer></script></body></html>'''

PAGES={'home':home,'companies':companies,'method':method,'literacy':literacy,'privacy':privacy}
for L in ('en','nl'):
    for k,f in PAGES.items():
        where=k; out=P/url(k).strip('/')/'index.html'; out.parent.mkdir(parents=True,exist_ok=True); out.write_text(shell(k,f()))
    where='404'; (P/('404.html' if L=='en' else 'nl/404.html')).write_text(shell('404',notfound()))
for f in('styles.css','site.js'): (P/f).write_text((R/'src'/f).read_text())
(P/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+''.join(f'<url><loc>{SITE+p}</loc><lastmod>{UPDATED}</lastmod><xhtml:link rel="alternate" hreflang="en" href="{SITE+a}"/><xhtml:link rel="alternate" hreflang="nl" href="{SITE+b}"/><xhtml:link rel="alternate" hreflang="x-default" href="{SITE+a}"/></url>\n' for a,b in PATHS.values() for p in(a,b))+'</urlset>\n')
(R/'src/strings.json').write_text(json.dumps([{'en':s,'page':w} for s,w in seen],ensure_ascii=False,indent=1))
print(len(seen),'texts,',len(set(missing)),'without Dutch')
if missing and '--strict' in sys.argv: sys.exit('\n'.join(dict.fromkeys(missing)))
