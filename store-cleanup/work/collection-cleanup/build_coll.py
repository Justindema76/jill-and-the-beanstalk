import json,html,collections
e=html.escape; A='https://admin.shopify.com/store/jill-and-the-beanstalk/products/'
d=json.load(open('coll/sensory_plan.json')); o=d['items']; N=d['N']
fix=[x for x in o if x['new']]
byg=collections.defaultdict(lambda:collections.defaultdict(list))
for x in o: byg[x['grp']][N.get(x['new'] or x['cat'],x['cat'])].append(x)
ORDER=['Sensory & squishy','STEM & science','Baby & toddler','Bath','Pretend play','Other']
WHERE={'Sensory & squishy':'Stays here. This is what "Sensory Toys" should be.','STEM & science':'Not in Sensory any more, unless hand-picked. Found under Science Kits, Educational, Building, Magnets, Memory or games.','Baby & toddler':'Now under Baby STEM Toys, Teethers, Rattles, Musical, Building or Books.','Bath':'Now under Bath & Play Toys.','Pretend play':'Out of Sensory. Still under Pretend Play.','Other':'Out of Sensory. Still in their other toy collections.'}
def plist(L): return ', '.join(f'<a href="{A}{x["id"]}" target=_blank rel=noopener>{e(x["title"])}</a>' for x in L)
groups=''
for g in ORDER:
  if g not in byg: continue
  n=sum(len(v) for v in byg[g].values())
  rows=''.join(f'<tr><td><b>{e(c)}</b> <span class=small>({len(L)})</span></td><td class=small>{plist(L)}</td></tr>' for c,L in sorted(byg[g].items(),key=lambda kv:-len(kv[1])))
  groups+=f'<h3>{e(g)} ({n})</h3><p class=small>{WHERE[g]}</p><div class="tbl" style="max-height:none"><table><tr><th>Category</th><th>Products</th></tr>{rows}</table></div>'
fixrows=''.join(f'<tr><td><a href="{A}{x["id"]}" target=_blank rel=noopener>{e(x["title"])}</a></td><td>{e(N.get(x["cat"],x["cat"]))}</td><td><b>{e(N[x["new"]])}</b></td><td class=small>{e(x["why"])}</td></tr>' for x in sorted(fix,key=lambda x:N[x['new']]))
css=open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/docs/index.html').read()
css=css[css.index('<link rel="preconnect"'):css.index('</style>')+8]
nav='<nav aria-label="Pages"><a href="index.html">Home</a><a href="collections.html">Collections</a><a href="collection-cleanup.html" class=on aria-current=page>Collection Cleanup</a><a href="tags.html">Tags</a><a href="types.html">Types</a><a href="type-list.html">New Type List</a><a href="no-category.html">No Category</a><a href="new-types.html">No Type</a><a href="products.html">Products to Fix</a><a href="keep.html">Keep List</a></nav>'
cnt=collections.Counter(x['grp'] for x in o)
page=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Collection Cleanup · Jill and the Beanstalk</title>{css}<style>h3{{margin:22px 0 4px}}</style>
<header class="top"><div class="in"><a class="brand" href="index.html">Jill <span>&amp;</span> the Beanstalk</a>{nav}</div></header>
<main><h1>Collection Cleanup</h1>
<p class="lead">One collection at a time. Categories do the sorting, broken down to Shopify's more specific categories where they exist. <b>Sensory &amp; STEM: done Dec 24.</b></p>
<h2>1. Sensory Toys &amp; Learning &#10003; Done Dec 24</h2>
<p><b>What was wrong:</b> it pulled in 9 different categories plus the tags "sensory toy", "hard rattle" and "STEM Toy". So squishies, science kits, baby toys, bath toys and pretend play all landed in one place. It had {len(o)} products on the site.</p>
<div class="stats"><div class="stat c3"><b>{cnt["Sensory & squishy"]}</b><span>sensory &amp; squishy</span></div><div class="stat c4"><b>{cnt["STEM & science"]}</b><span>STEM &amp; science</span></div><div class="stat c1"><b>{cnt["Baby & toddler"]}</b><span>baby &amp; toddler</span></div><div class="stat c2"><b>{cnt["Bath"]+cnt["Pretend play"]+cnt["Other"]}</b><span>bath, pretend play, other</span></div></div>
<div class="note"><b>What changed:</b><br>
&bull; <b>Sensory Toys</b> now takes only the Sensory Toys and Slime &amp; Putty categories. The three tag rules are gone. Two hand-picked products stay.<br>
&bull; <b>Baby STEM Toys</b> now also takes Baby Activity Toys, Push &amp; Pull Toys and Play Mats.<br>
&bull; <b>Science Kits &amp; Activities</b> now also takes Bug Collecting Kits, Visual Toys and Kaleidoscopes.<br>
&bull; <b>Educational Toys</b> now also takes Math Toys. <b>Building &amp; Constructing</b> now also takes Marble Track Sets.<br>
&bull; <b>Memory &amp; Flash Cards</b> now also takes any product with "Memory Match" or "Matching Game" in its name.<br>
&bull; <b>Toys &amp; Games</b> now also includes Baby STEM, Educational, Memory &amp; Flash Cards, Bath &amp; Play, and Magnets.</div>
<h2>2. Categories fixed ({len(fix)}) &#10003;</h2>
<p class=small>Each one moved to a more specific Shopify category that already exists.</p>
<div class="tbl" style="max-height:none"><table><tr><th>Product</th><th>Category before</th><th>Category now</th><th>Why</th></tr>{fixrows}</table></div>
<h2>3. Everything that was in the collection, by where it belongs</h2>{groups}
</main></html>'''
open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/docs/collection-cleanup.html','w').write(page)
print('ok',len(fix))
