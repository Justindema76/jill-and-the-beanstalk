import json,html,collections
rows=json.load(open('rows.json'))
typos=[t for t in json.load(open('typos.json')) if t[0] in {'needhoh','uicorn','crocdile','hershcel','wold','fluffly','gret','peacable','glittter'}]
e=html.escape; A='https://admin.shopify.com/store/jill-and-the-beanstalk/products/'
BOOK=['Picture Book','Board Book','Colouring Book','Touch, Feel & Flap Book','Biography & True Stories','ABC & Learning','Holiday Book','Activity Book','Bath & Cloth Book','Sticker Book','Journal & Diary','Sound & Music Book']
c=collections.Counter(r['new'] for r in rows)
ex=collections.defaultdict(list)
for r in rows:
    if r['sure'] and len(ex[r['new']])<3: ex[r['new']].append(r['title'])
FLAG={'Room Decor':'The Room Decor collection is set up with old Types (Lava Lamp, Night Light…). It has to switch to "Room Decor" first.',
 'Activity Book':'Used by the Coloring & Activity Books collection.','Colouring Book':'Used by the Coloring & Activity Books collection.','Sticker Book':'Used by the Coloring & Activity Books collection.'}
nonbook=[t for t,_ in c.most_common() if t not in BOOK and t!='?']
unsure=sorted([r for r in rows if not r['sure']],key=lambda r:(r['new']!='?',r['new'],r['title']))
sure=sorted([r for r in rows if r['sure']],key=lambda r:(r['new'],r['title']))
thin=sorted([r for r in rows if r['dlen']<60],key=lambda r:r['dlen'])
jill=sorted([r for r in rows if r['vendor']=='Jill and the Beanstalk'],key=lambda r:r['title'])
def link(r): return f'<a href="{A}{r["id"]}" target="_blank" rel="noopener">{e(r["title"])}</a>'
def card(t):
    note=FLAG.get(t,'Book Type, kept exactly as is.' if t in BOOK else '')
    return f'<button class="tcard" data-type="{e(t)}"><b>{e(t)}</b><em>{c.get(t,0)}</em><span class=small>{"<br>".join(e(x[:60]) for x in ex.get(t,[]))}</span>{"<i>"+e(note)+"</i>" if note else ""}</button>'
def prow(r): return f'<tr data-t="{e(r["new"])}"><td>{link(r)}<div class=small>{e(r["vendor"])}</div></td><td>{e(r["cur"]) or "<span class=small>none</span>"}</td><td><span class="pill p-type">{e(r["new"]) if r["new"]!="?" else "needs a decision"}</span></td><td class=small>{e(r["why"])}</td></tr>'
opts=''.join(f'<option>{e(t)}</option>' for t in sorted(c) if t!='?')
css=open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/docs/index.html').read()
css=css[css.index('<link rel="preconnect"'):css.index('</style>')+8]
TH='<tr><th>Product</th><th>Type now</th><th>New Type</th><th>Why</th></tr>'
def tools(i): return f'<div class="tools"><select class=f aria-label="Filter by Type"><option value="">All Types</option>{opts}</select><input class=q type=search placeholder="Search products" aria-label="Search products"><span class=count></span></div>'
page=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>New Product Types · Jill and the Beanstalk</title>{css}
<style>
.tgrid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}}
.tcard{{text-align:left;font:inherit;color:var(--ink);background:var(--card);border:2px solid var(--line);border-radius:16px;padding:12px 14px;cursor:pointer;display:flex;flex-direction:column;gap:4px}}
.tcard:hover,.tcard:focus-visible{{border-color:var(--green);outline:none}}
.tcard b{{font:700 18px/1.2 "Baloo 2",Nunito,sans-serif}} .tcard em{{font-style:normal;font:800 24px/1 "Baloo 2",Nunito,sans-serif;color:var(--green)}}
.tcard i{{font-style:normal;font-size:12px;background:#fff0b3;border-radius:8px;padding:4px 8px;margin-top:4px}}
details.box summary{{cursor:pointer;font-weight:800}} details.box ul{{margin:8px 0 0;padding-left:20px;columns:2}} @media(max-width:700px){{details.box ul{{columns:1}}}}
nav.tabbar{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}} nav.tabbar a{{font-weight:800;text-decoration:none;color:var(--ink);background:#fff;border:2px solid var(--line);border-radius:999px;padding:6px 14px}} nav.tabbar a.on{{background:var(--sun);border-color:var(--sun)}} nav.tabbar a .n{{font-size:12px;background:#fff;border-radius:999px;padding:0 7px;margin-left:4px}}
</style>
<header class="top"><div class="in"><a class="brand" href="index.html">Jill <span>&amp;</span> the Beanstalk</a><nav aria-label="Pages"><a href="index.html">Home</a><a href="collections.html">Collections</a><a href="tags.html">Tags</a><a href="types.html">Types</a><a href="new-types.html" class=on aria-current=page>New Types</a><a href="products.html">Products to Fix</a><a href="keep.html">Keep List</a></nav></div></header>
<main>
<nav class="tabbar" aria-label="Tabs">
<a href="#types" data-tab=types>New Type list <span class=n>{len(nonbook)+len(BOOK)}</span></a>
<a href="#unsure" data-tab=unsure>Check these <span class=n>{len(unsure)}</span></a>
<a href="#all" data-tab=all>All products <span class=n>{len(rows):,}</span></a>
<a href="#later" data-tab=later>Fix later</a></nav>
<section id=types data-panel><h1>New Product Types (draft)</h1>
<p class="lead">A short list of Types, named the way parents search. Every product on the public store is matched to one. <b>Nothing has been changed in the store yet.</b> Click a Type to see its products.</p>
<div class="stats"><div class="stat c1"><b>{len(nonbook)+len(BOOK)}</b><span>Types (was 346)</span></div><div class="stat c4"><b>{len(sure):,}</b><span>products matched</span></div><div class="stat c3"><b>{len(unsure)}</b><span>to check</span></div><div class="stat c2"><b>{c.get("?",0)}</b><span>no match</span></div></div>
<h2>Everyday Types ({len(nonbook)})</h2><div class=tgrid>{"".join(card(t) for t in nonbook)}</div>
<h2>Book Types ({len(BOOK)}), kept as they are</h2><div class=tgrid>{"".join(card(t) for t in BOOK)}</div></section>
<section id=unsure data-panel hidden><h1>Check these</h1><p class=lead>Products I'm not sure about. The {c.get("?",0)} with no match are at the top.</p>{tools(1)}<div class=tbl><table>{TH}{"".join(prow(r) for r in unsure)}</table></div></section>
<section id=all data-panel hidden><h1>All products</h1><p class=lead>Every product with its current Type and its new Type.</p>{tools(2)}<div class=tbl><table>{TH}{"".join(prow(r) for r in sorted(rows,key=lambda r:(r['new'],r['title'])))}</table></div></section>
<section id=later data-panel hidden><h1>Fix later</h1><p class=lead>Lists only. Nothing here gets changed without your OK.</p>
<details class="box" open><summary>Thin or missing descriptions ({len(thin)})</summary><ul>{"".join(f"<li>{link(r)} <span class=small>({r['dlen']} characters)</span></li>" for r in thin)}</ul></details>
<details class="box"><summary>Vendor set to "Jill and the Beanstalk" ({len(jill)})</summary><ul>{"".join(f"<li>{link(r)}</li>" for r in jill)}</ul></details>
<details class="box"><summary>Spelling mistakes in titles ({len(typos)})</summary><ul>{"".join(f'<li><a href="{A}{t[2]}" target=_blank rel=noopener>{e(t[1])}</a> <span class=small>("{e(t[0])}")</span></li>' for t in typos)}</ul></details></section>
</main>
<footer>Draft from the {len(rows):,} products on the public store, Dec 22, 2026.</footer>
<script>
const tabs=[...document.querySelectorAll('nav.tabbar a[data-tab]')],panels=[...document.querySelectorAll('[data-panel]')];
function show(id){{if(!panels.some(p=>p.id===id))id='types';panels.forEach(p=>p.hidden=p.id!==id);tabs.forEach(a=>{{const on=a.dataset.tab===id;a.classList.toggle('on',on);on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')}});scrollTo(0,0)}}
addEventListener('hashchange',()=>show(location.hash.slice(1)));show(location.hash.slice(1));
document.querySelectorAll('section[data-panel]').forEach(s=>{{const f=s.querySelector('.f'),q=s.querySelector('.q'),n=s.querySelector('.count');if(!f)return;const R=[...s.querySelectorAll('tr[data-t]')];
 s.go=()=>{{const t=f.value,x=q.value.toLowerCase();let k=0;for(const r of R){{const v=(!t||r.dataset.t===t)&&(!x||r.textContent.toLowerCase().includes(x));r.hidden=!v;if(v)k++}}n.textContent=k+' shown'}};f.onchange=s.go;q.oninput=s.go;s.go()}});
document.querySelectorAll('.tcard').forEach(b=>b.onclick=()=>{{const s=document.getElementById('all');s.querySelector('.f').value=b.dataset.type;s.querySelector('.q').value='';s.go();location.hash='all'}});
</script></html>'''
open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/docs/new-types.html','w').write(page); print('ok',len(page)//1024)
