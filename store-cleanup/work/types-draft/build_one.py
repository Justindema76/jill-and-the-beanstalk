import json,html,collections,sys
sys.path.insert(0,'.')
from covers import cat,status
e=html.escape; A='https://admin.shopify.com/store/jill-and-the-beanstalk/products/'
d=json.load(open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/store-cleanup/work/staff-site-data.json'))['products']
rows={str(r['id']):r for r in json.load(open('rows.json'))}
live={x['id']:x for x in json.load(open('live_nocat.json'))}
items=[]
for p in d:
  if (p.get('productType') or '').strip(): continue
  pid=p['id'].rsplit('/',1)[1]; r=rows.get(pid)
  c=cat.get(pid)
  if not r: items.append(dict(id=pid,title=p['title'],vendor=p['vendor'],cat=c,new='',st='hidden',sure=False)); continue
  c,st=status(r)
  if st=='nocat' and pid not in live: st='type'
  items.append(dict(id=pid,title=r['title'],vendor=r['vendor'],cat=c,new=r['new'] if r['new']!='?' else '',st=st,sure=r['sure']))
# order: needs a Type (unsure first), no category, covered, hidden
O={'decide':0,'type':1,'nocat':2,'covered':3,'hidden':4}
items.sort(key=lambda x:(O[x['st']],x['sure'],x['new'],x['title']))
cnt=collections.Counter(x['st'] for x in items)
need=cnt['decide']+cnt['type']
LBL={'decide':('No match: you pick','p-warn'),'type':('Needs this Type','p-need'),'nocat':('Needs a category first','p-cat'),'covered':('Category already covers it','p-ok'),'hidden':('Not on the online store','p-cat')}
tc=collections.Counter(x['new'] for x in items if x['new'])
chips=''.join(f'<button class=chip data-type="{e(t)}">{e(t)} <b>{n}</b></button>' for t,n in sorted(tc.items(),key=lambda x:-x[1]))
def row(x):
  l,cls=LBL[x['st']]
  unsure='' if x['sure'] or not x['new'] else ' <span class=small>(not sure)</span>'
  catl=e(x['cat'].split(' > ')[-1]) if x['cat'] else '<span class=small>none</span>'
  return f'<tr data-t="{e(x["new"])}" data-s="{x["st"]}"><td><a href="{A}{x["id"]}" target=_blank rel=noopener>{e(x["title"])}</a><div class=small>{e(x["vendor"] or "")}</div></td><td>{catl}</td><td><b>{e(x["new"]) or "—"}</b>{unsure}</td><td><span class="pill {cls}">{l}</span></td></tr>'

NEED=[x for x in live.values()]
DR={d['id']:d for d in json.load(open('catdraft.json'))}
def crow(x):
  if re.search(r'need?h?oh',x['title'],re.I): what,cls='Leave it: Needoh stays uncategorized','p-ok'
  elif not x['online']: what,cls='Not on the online store','p-cat'
  else: what,cls=('Check this one','p-warn') if not DR[x['id']]['sure'] else ('Looks right','p-ok')
  d=DR.get(x['id'])
  sug=(f'<b>{e(d["cat"].split(" > ")[-1])}</b>'+('' if d['sure'] else ' <span class=small>(not sure)</span>')+f'<div class=small>{e(d["cat"])}</div>') if d else '—'
  return f'<tr><td><a href="{A}{x["id"]}" target=_blank rel=noopener>{e(x["title"])}</a></td><td>{sug}</td><td><span class="pill {cls}">{what}</span></td></tr>'
import re
NEED.sort(key=lambda x:(bool(re.search(r'need?h?oh',x['title'],re.I)),not x['online'],DR.get(x['id'],{}).get('sure',True),x['title'].lower()))
ncat=sum(1 for x in NEED if x['online'] and not re.search(r'need?h?oh',x['title'],re.I))
catsec=f'''<h2 id=cats>1. Products that need a category ({ncat})</h2>
<p class=small>Live from the store today: active products whose category is blank or "Uncategorized". Each one has a suggested category, taken from categories already used in the store. Nothing is changed until you say go. Needoh stays uncategorized on purpose.</p>
<div class="tbl"><table><tr><th>Product</th><th>Suggested category</th><th>What to do</th></tr>{"".join(crow(x) for x in NEED)}</table></div>
<h2 id=types-sec>2. Products with no Type ({len(items):,})</h2>'''
css=open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/docs/index.html').read()
css=css[css.index('<link rel="preconnect"'):css.index('</style>')+8]
nav='<nav aria-label="Pages"><a href="index.html">Home</a><a href="collections.html">Collections</a><a href="tags.html">Tags</a><a href="types.html">Types</a><a href="no-category.html">No Category</a><a href="new-types.html" class=on aria-current=page>No Type</a><a href="products.html">Products to Fix</a><a href="keep.html">Keep List</a></nav>'
page=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Products with no Type · Jill and the Beanstalk</title>{css}
<style>
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 16px}}
.chip{{font:inherit;font-size:13px;border:2px solid var(--line);background:#fff;border-radius:999px;padding:3px 10px;cursor:pointer;color:var(--ink)}}
.chip.on{{background:var(--sun);border-color:var(--sun)}} .chip b{{color:var(--green)}}
.p-need{{background:#fff0b3}} .p-ok{{background:#dff3e6}} .p-cat{{background:#eceff3}} .p-warn{{background:#ffd9d2}}
.show{{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}}
</style>
<header class="top"><div class="in"><a class="brand" href="index.html">Jill <span>&amp;</span> the Beanstalk</a>{nav}</div></header>
<main>
<h1>Products with no Type</h1>
<p class="lead">{len(items):,} active products have no Type. Each one shows its category and the Type I suggest. A Type is only needed where the category doesn't already say what the product is. <b>Nothing has been changed yet.</b></p>
<div class="stats">
<div class="stat c3"><b>{need:,}</b><span>need a Type</span></div>
<div class="stat c4"><b>{cnt['covered']:,}</b><span>category already covers it</span></div>
<div class="stat c2"><b>{cnt['nocat']:,}</b><span>no Type and no category</span></div>
<div class="stat c1"><b>{cnt['hidden']:,}</b><span>not on the online store</span></div></div>
<div class=show><button class="chip on" data-s="">Everything</button><button class=chip data-s="need">Need a Type</button><button class=chip data-s="covered">Category covers it</button><button class=chip data-s="nocat">Need a category</button></div>
<h2 style="margin-bottom:0">Suggested Types <span class=small>(click one to see its products)</span></h2>
<div class=chips id=types><button class="chip on" data-type="">All</button>{chips}</div>
<div class="tools"><input id=q type=search placeholder="Search products" aria-label="Search products"><span class=count id=n></span></div>
<div class="tbl"><table><tr><th>Product</th><th>Category now</th><th>Suggested Type</th><th>What to do</th></tr>{"".join(row(x) for x in items)}</table></div>
</main>
<footer>Active products from today's store list. Categories from the last full export.</footer>
<script>
let T='',S='';const q=document.getElementById('q'),n=document.getElementById('n'),R=[...document.querySelectorAll('tr[data-s]')];
function go(){{const x=q.value.toLowerCase();let k=0;for(const r of R){{const s=r.dataset.s,okS=!S||(S==='need'?(s==='type'||s==='decide'):s===S);const v=okS&&(!T||r.dataset.t===T)&&(!x||r.textContent.toLowerCase().includes(x));r.hidden=!v;if(v)k++}}n.textContent=k.toLocaleString()+' shown'}}
document.querySelectorAll('#types .chip').forEach(b=>b.onclick=()=>{{T=b.dataset.type;document.querySelectorAll('#types .chip').forEach(c=>c.classList.toggle('on',c===b));go()}});
document.querySelectorAll('.show .chip').forEach(b=>b.onclick=()=>{{S=b.dataset.s;document.querySelectorAll('.show .chip').forEach(c=>c.classList.toggle('on',c===b));go()}});
q.oninput=go;go();
</script></html>'''
open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/docs/new-types.html','w').write(page)
print(len(items),dict(cnt),len(page)//1024,'KB')

nav2=nav.replace('<a href="new-types.html" class=on aria-current=page>No Type</a>','<a href="new-types.html">No Type</a>').replace('<a href="no-category.html">','<a href="no-category.html" class=on aria-current=page>')
body=catsec.replace('<h2 id=cats>1. Products that need a category','<h1>Products with no category').replace(')</h2>',')</h1>',1).rsplit('<h2 id=types-sec>',1)[0]
cp=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>No Category · Jill and the Beanstalk</title>{css}<style>.p-ok{{background:#dff3e6}} .p-cat{{background:#eceff3}} .p-warn{{background:#ffd9d2}}</style>
<header class="top"><div class="in"><a class="brand" href="index.html">Jill <span>&amp;</span> the Beanstalk</a>{nav2}</div></header><main>{body}</main></html>'''
open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/docs/no-category.html','w').write(cp)
print('cat page ok')
