import json,html,collections
from covers import status
e=html.escape; A='https://admin.shopify.com/store/jill-and-the-beanstalk/products/'
rows=json.load(open('rows.json'))
BOOKS=['Picture Book','Board Book','Colouring Book','Activity Book','Biography','Touch Book','Holiday Book','Bath Book','Learning Book','Sticker Book','Journal','Cloth Book','Flap Book','Sound Book']
OLD={'Biography':'Biography & True Stories','Learning Book':'ABC & Learning','Journal':'Journal & Diary','Sound Book':'Sound & Music Book','Touch Book':'Touch, Feel & Flap Book','Flap Book':'Touch, Feel & Flap Book','Bath Book':'Bath & Cloth Book','Cloth Book':'Bath & Cloth Book'}
st=collections.defaultdict(collections.Counter); leaf=collections.defaultdict(collections.Counter); ex=collections.defaultdict(list)
for r in rows:
  if r['new']=='?': continue
  c,s=status(r); st[r['new']][s]+=1
  leaf[r['new']][c.split(' > ')[-1] if c else 'no category']+=1
  if len(ex[r['new']])<3: ex[r['new']].append(r['title'])
need,cov,books=[],[],[]
for t,c in st.items():
  n=sum(c.values())
  (books if t in BOOKS else cov if c['covered']/n>=.7 else need).append((t,n))
for L in (need,cov): L.sort(key=lambda x:-x[1])
books.sort(key=lambda x:BOOKS.index(x[0]))
def tr(t,n,why):
  cats=', '.join(f'{e(k)} ({v})' for k,v in leaf[t].most_common(3))
  return f'<tr><td><b>{e(t)}</b></td><td class=num>{n}</td><td class=small>{why}<br>{cats}</td><td class=small>{"<br>".join(e(x[:70]) for x in ex[t])}</td></tr>'
H='<tr><th>Type</th><th>Products</th><th>Category now</th><th>Examples</th></tr>'
needrows=''.join(tr(t,n,'Category too broad or mixed:') for t,n in need)
bookrows=''.join(tr(t,n,('<b>Rename</b> from "'+e(OLD[t])+'". ' if t in OLD else '')+'All books share the category "Books":') for t,n in books)
covrows=''.join(tr(t,n,'Category already says it:') for t,n in cov)
css=open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/docs/index.html').read()
css=css[css.index('<link rel="preconnect"'):css.index('</style>')+8]
nav='<nav aria-label="Pages"><a href="index.html">Home</a><a href="collections.html">Collections</a><a href="tags.html">Tags</a><a href="types.html">Types</a><a href="type-list.html" class=on aria-current=page>New Type List</a><a href="no-category.html">No Category</a><a href="new-types.html">No Type</a><a href="products.html">Products to Fix</a><a href="keep.html">Keep List</a></nav>'
page=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>New Type List · Jill and the Beanstalk</title>{css}
<header class="top"><div class="in"><a class="brand" href="index.html">Jill <span>&amp;</span> the Beanstalk</a>{nav}</div></header>
<main><h1>New Type List</h1>
<p class="lead">Rules: one plain thing per Type, never an "and". A Type is only used where the product's category isn't specific enough. <b>Draft: nothing changed in the store.</b></p>
<div class="stats"><div class="stat c3"><b>{len(need)+len(books)}</b><span>Types we need ({len(need)} + {len(books)} book Types)</span></div><div class="stat c4"><b>{len(cov)}</b><span>not needed: the category already says it</span></div></div>
<h2>1. Types we need ({len(need)})</h2><div class="tbl" style="max-height:none"><table>{H}{needrows}</table></div>
<h2>2. Book Types ({len(books)})</h2><p class=small>Every book has the category "Books", so the Type tells them apart. 6 of the current book Types have an "&amp;" and are split or renamed here. They've been live since November and only change after your OK.</p><div class="tbl" style="max-height:none"><table>{H}{bookrows}</table></div>
<h2>3. Not needed: the category already says it ({len(cov)})</h2><p class=small>At least 7 in 10 of these products already sit in a category that names them, like "Stuffed Animals" or "Socks".</p><div class="tbl" style="max-height:none"><table>{H}{covrows}</table></div>
</main></html>'''
open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/docs/type-list.html','w').write(page)
print(len(need),len(books),len(cov)); print([t for t,_ in need])
