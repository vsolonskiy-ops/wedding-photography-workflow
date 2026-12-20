"""Run python3 build.py in this directory after editing the plain Markdown guides."""
from pathlib import Path
import html, json, re
esc=html.escape
root='https://vsolonskiy-ops.github.io/wedding-photography-workflow/'
studio='https://solonski.com/'
blog=studio+'blog/'
journal={
 'how-many-wedding-photos-to-deliver':'From 5,000 frames to one wedding gallery',
 'wedding-culling-or-color-correction':'Should you outsource culling, color correction or both?',
 'wedding-photo-editing-cost':'How much does it cost to outsource wedding editing?',
 'a-clear-editing-brief':'How to prepare an editing brief',
 'wedding-photo-editor-style-match':'How to tell if a wedding editor matches your style',
 'per-photo-retouching-notes':'How to brief a retoucher, one photo at a time',
 'find-lightroom-catalog-mac':'Find a lost Lightroom Classic catalog on Mac',
 'verify-wedding-photo-backup':'Verify a wedding backup before deleting files',
 'free-up-space-lightroom-classic-mac':'Free up space on a Mac with Lightroom Classic'}
guides=[
 ('backup','File safety',[7,8],None),
 ('cameras','Two cameras',[0],'time-offset'),
 ('culling','Selection',[0,1],'culling'),
 ('outsourcing','Delegation',[1,2],'editing-cost'),
 ('cost','Budget',[2],'editing-cost'),
 ('brief','Handoff',[3,5],'brief'),
 ('catalog','Lightroom Classic',[3,6],'brief'),
 ('color','Style review',[4],'skin'),
 ('skin','Local corrections',[4,5],'color'),
 ('delivery','Quality control',[5,7],'brief')]
tools={
 'culling':('Wedding culling calculator','Estimate how many photographs will remain after a selection pass. Try a percentage from your last wedding.', 'culling'),
 'editing-cost':('Wedding editing cost calculator','Use two counts to price a handoff. Enter zero for a stage you plan to do yourself. All rates are editable examples in US dollars.', 'cost'),
 'time-offset':('Camera clock calculator','Enter the date and time shown by each camera for the same instant. Use the full date if the clocks disagree across midnight.', 'cameras')}
template='templates/editing-brief'
titles={}; titles[template]='Wedding editing brief'
for slug,_,_,_ in guides:
 titles['guides/'+slug]=Path('guides/'+slug+'.md').read_text().splitlines()[0][2:]
for slug,(title,_,_) in tools.items():titles['tools/'+slug]=title
urls=[]
def page(name,title,desc,body,kind='WebPage'):
    path=name+'.html'
    url=root+('' if name=='index' else path)
    urls.append(url)
    rel='../' if '/' in name else './'
    data={'@context':'https://schema.org','@type':kind,'url':url,'name':title,'description':desc,'inLanguage':'en','author':{'@type':'Organization','name':'SOLONSKI','url':studio}}
    if kind=='Article':data['headline']=title
    Path(path).write_text(f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | SOLONSKI</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}"><link rel="stylesheet" href="{rel}style.css">
<link rel="icon" href="{rel}mark.svg" type="image/svg+xml">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="{'article' if kind=='Article' else 'website'}"><meta property="og:url" content="{url}">
<script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script>
</head><body><a class="skip" href="#main">Skip to content</a>
<header><a class="name" href="{rel}">SOLONSKI</a><nav aria-label="Library"><a href="{rel}#guides">Guides</a><a href="{rel}#tools">Tools</a><a href="{rel}#journal">Journal</a><a href="{studio}">Studio ↗</a></nav></header>
<main id="main">{body}</main>
<footer><a href="{rel}">Wedding photography field guide</a><a href="{studio}packages/">Editing services</a><a href="{studio}free-test/">Request a free test</a><a href="https://github.com/vsolonskiy-ops/wedding-photography-workflow">GitHub ↗</a></footer></body></html>
''')
def rows(section,heading,items):
    items=''.join(f'<li><a href="{url}"><span>{i:02}</span><strong>{esc(label)}</strong><small>{desc} ↗</small></a></li>' for i,(url,label,desc) in enumerate(items,1))
    return f'<section id="{section}"><h2>{heading}</h2><ol class="rows">{items}</ol></section>'
hero='''<div class="hero"><div><p class="eyebrow">SOLONSKI Studio / Field guide</p>
<h1>From memory card to wedding gallery</h1>
<p class="intro">Ten practical guides for wedding photographers. Check your backups, choose the frames that tell the story and hand off an edit without losing your style.</p>
<a class="action" href="#guides">Explore the guides ↓</a></div>
<figure class="sheet"><b>5,000 frames in.<br>1,000 delivered.</b><div class="tiles" aria-hidden="true">'''+('<i></i>'*100)+'''</div>
<figcaption>Each tile represents 50 frames. In this example the 20 light tiles make up the final gallery. <a href="tools/culling.html">Try your numbers</a></figcaption></figure></div>'''
catalog=[('guides/'+s+'.html',titles['guides/'+s],tag) for s,tag,_,_ in guides]
interactive=[('tools/'+s+'.html',t[0],'Calculator') for s,t in tools.items()]+[(template+'.html',titles[template],'Template')]
articles=[(blog+s+'/',t,'Journal') for s,t in journal.items()]
page('index','Wedding photography workflow','Explore ten guides, three calculators and an editing brief for wedding photographers, from backup and culling to final delivery.',hero+rows('guides','Follow the wedding workflow',catalog)+rows('tools','Tools and templates',interactive)+rows('journal','More from the Journal',articles),'CollectionPage')
def render(text):
    blocks=[]
    for b in text.strip().split('\n\n'):
        b=esc(b)
        if b.startswith('# '):blocks.append('<h1>'+b[2:]+'</h1>')
        elif b.startswith('## '):blocks.append('<h2>'+b[3:]+'</h2>')
        elif b.startswith('&gt; '):blocks.append('<aside><p>'+b[5:]+'</p></aside>')
        elif re.match(r'^(- |1\. )',b):
            tag='ul' if b.startswith('-') else 'ol'
            blocks.append('<'+tag+'>'+''.join('<li>'+re.sub(r'^(- |\d+\. )','',ln)+'</li>' for ln in b.splitlines())+'</'+tag+'>')
        else:blocks.append('<p>'+b+'</p>')
    return '\n'.join(blocks)
def refs(links):
    return '<div class="refs"><strong>Continue reading</strong>'+''.join(f'<a href="{u}">{esc(t)} →</a>' for u,t in links)+'</div>'
descriptions={
'backup':'Check physical drives, catalog data and original files. Test a wedding restore in a separate location before clearing your working SSD.',
'cameras':'Calculate the clock offset between two wedding cameras, check the sign of the correction and use a second moment to spot drift.',
'culling':'See why 4,000 and 10,000 frames can both yield a 1,000-photo gallery. Review bursts and second angles against a wedding you delivered.',
'outsourcing':'Choose whether to delegate wedding culling, color correction or both. Try a small sequence and measure your time after review.',
'cost':'Price culling and color separately with a 3,000-file example. Compare the cost of one wedding with a ten-wedding package.',
'brief':'Tell a wedding editor what to select, what to preserve and how to use reference images. Includes a downloadable editing brief.',
'catalog':'Export a Lightroom Classic catalog with Smart Previews for a wedding editor. Check selections, references and the return workflow.',
'color':'Compare a sample edit across preparations, outdoor portraits and reception light. Check greens, shadow depth and skin tones.',
'skin':'Spot local green reflections in wedding portraits, compare faces in similar light and write a precise correction note.',
'delivery':'Check wedding coverage, export counts and private gallery access. Work out whether black-and-white versions add to your final count.'}
def diagram(slug):
    sets={
    'culling':('What share reaches the gallery?', [('4,000 files',25),('5,000 files',20),('10,000 files',10)],'Each example delivers 1,000 photographs. The green bars show the percentage kept.'),
    'cost':('Where the $330 goes', [('Culling',120),('Color',210)],'3,000 files reviewed and 700 images color corrected. The bars show each share of the total.'),
    'outsourcing':('A four-hour task', [('Prepare',35),('Review',45),('Time saved',160)],'Illustrative time budget in minutes, including the work you still do.')}
    if slug not in sets:return ''
    title,items,note=sets[slug]
    scale={'culling':100,'cost':330,'outsourcing':240}[slug]
    bars=''
    for label,value in items:
        display={'culling':f'{value}%','cost':f'${value}','outsourcing':f'{value} min'}[slug]
        bars+=f'<div class="bar"><span>{label}</span><div aria-hidden="true"><i style="width:{value/scale*100:.2f}%"></i></div><b>{display}</b></div>'
    return f'<figure class="chart"><strong>{title}</strong>{bars}<figcaption>{note}</figcaption></figure>'
for i,(s,tag,related,action) in enumerate(guides,1):
    key='guides/'+s
    raw=Path(key+'.md').read_text()
    links=[(articles[n][0],articles[n][1]) for n in related]
    if s=='catalog':links.append(('https://helpx.adobe.com/lightroom-classic/desktop/viewing-photos/lightroom-smart-previews.html','Adobe · Build and check Smart Previews'))
    if s in ['backup','catalog']:links.append(('https://helpx.adobe.com/lightroom-classic/desktop/technical-support/workflow-issues/catalog-issues/catalog-faq-lightroom.html','Adobe · Catalog files and edit data'))
    if s=='cost':links.append((studio+'packages/','Check current packages and terms'))
    if s=='color':links.append((studio+'free-test/','Request a sample edit'))
    if action:
        target=template if action=='brief' else ('tools/' if action in tools and s not in ('color','skin') else 'guides/')+action
        links.insert(0,('../'+target+'.html',titles[target]))
    md=raw.split('\n## Further reading')[0].strip()
    Path(key+'.md').write_text(md+'\n\n## Further reading\n\n'+''.join(f'- [{t}]({root+u[3:] if u.startswith("../") else u})\n' for u,t in links))
    body=render(md)
    last=body.rfind('<h2>')
    body=body[:last]+diagram(s)+body[last:] if s!='outsourcing' else body+diagram(s)
    page(key,titles[key],descriptions[s],f'<article><div class="eyebrow">SOLONSKI Studio / {i:02} · {tag}</div>'+body+refs(links)+'</article>','Article')
page(template,titles[template],'A free, editable brief for culling, color correction, retouching and private handoff.', '<article>'+render(Path(template+'.md').read_text())+'<a class="action" href="editing-brief.md" download="wedding-brief.txt">Download the text template</a>'+refs([('../guides/brief.html','How to fill in your brief')])+'</article>')
def number(name,label,value,cap=1000000,decimal=False):
    step='0.01' if decimal else '1'
    error=label+' — enter '+('a value with up to two decimal places' if decimal else 'a whole number')+f' from 0 to {cap:,}.'
    return f'<label>{label}<input required type="number" name="{name}" min="0" max="{cap}" step="{step}" value="{value}" data-error="{error}"></label>'
def clock(name,label):
    return f'<label>{label}<input required name="{name}" type="datetime-local" step="1" data-error="Enter the date and time for {label.lower()}."></label>'
forms={
'culling':(number('frames','Source frames',5000)+number('percent','Percentage left out',80,100,True),'Multiply the frame count by the percentage kept and round to the nearest whole frame. Half a frame rounds up. A target is useful for planning. Always review the actual selection.'),
'editing-cost':(number('frames','Files to cull',3000)+number('price','USD per file reviewed','0.04',10000,True)+number('edits','Photos to color correct',700)+number('rate','USD per photo edited','0.30',10000,True)+number('extra','Additional fees in USD',0,1000000,True),'The example adds $120 for culling to $210 for color. Replace the rates with your quote. Check minimum charges, taxes and package terms separately. This estimate does not place an order.'),
'time-offset':(clock('reference','Reference camera')+clock('second','Camera B'),'The result is the reference reading minus camera B’s reading. Compare another shared event later in the day to check for drift. No time zone adjustment is applied. The calculator never changes your files.')}
for s,(title,desc,guide) in tools.items():
    fields,explain=forms[s]
    page('tools/'+s,title,desc,f'''<div class="tool"><p class="eyebrow">SOLONSKI Studio / Tools</p><h1>{title}</h1><p class="intro">{desc}</p>
<form id="{s}">{fields}<button type="reset">Reset fields</button><output aria-live="polite"></output></form>
<noscript>Enable JavaScript for live calculations.</noscript><p>{explain}</p>'''+refs([('../guides/'+guide+'.html',titles['guides/'+guide])])+'</div><script src="calculators.js"></script>')
Path('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc></url>\n' for u in urls)+'</urlset>\n')
Path('README.md').write_text('# Wedding photography workflow · SOLONSKI\n\n[Open the field guide]('+root+') for ten practical guides, three calculators and a downloadable editing brief. Published by [SOLONSKI Studio](https://solonski.com/). Studio observations and worked examples are identified in the articles.\n\n'+''.join('## '+h+'\n\n'+''.join(f'- [{t}]({u if u.startswith("https") else root+u})\n' for u,t,_ in rows_)+'\n' for h,rows_ in [('Tools and template',interactive),('Workflow',catalog),('Journal',articles)])+'## Maintenance\n\nEdit the Markdown files in guides or templates, then run `python3 build.py` from the repository root. The build regenerates the HTML, reading links, README and sitemap. Keep private files, galleries and credentials out of this repository.\n')
