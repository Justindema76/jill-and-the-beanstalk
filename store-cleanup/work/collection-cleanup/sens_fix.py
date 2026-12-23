import json,re,collections
o=json.load(open('coll/sensory.json'))
for x in o:
  if x['cat']=='?': x['cat']='tg-5-5' if 'Bath' in x['title'] or 'Moon Bombs' in x['title'] else 'tg-5-29'
N={'ae-2-8':'Musical Instruments','bi-23':'Science & Laboratory','bt-5-1':'Alphabet Toys','bt-5-1-1':'Alphabet Blocks','bt-5-1-4':'Alphabet Electric Toys','bt-5-11':'Push & Pull Toys','bt-5-12':'Sorting & Stacking Toys','bt-5-2':'Baby Activity Toys','bt-5-2-1':'Activity Centers','bt-5-2-2':'Baby Musical Toys','bt-5-2-3':'Rattles','bt-5-2-4':'Teething Toys','bt-5-9-2':'Play Mats','el-7-12-2-1':'Flash Memory Cards (electronics!)','me-1':'Books','tg-2-8':'Dexterity Games','tg-4':'Puzzles','tg-4-9':'Mechanical Puzzles','tg-5':'Toys','tg-5-1':'Activity Toys','tg-5-1-2':'Bouncy Balls','tg-5-10':'Executive Toys','tg-5-10-2':'Magnet Toys','tg-5-13-9':'Musical Boxes','tg-5-15-8':'Toy Trains','tg-5-16-1':'Play Money & Banking','tg-5-16-2':'Pretend Electronics','tg-5-16-3':'Pretend Housekeeping','tg-5-16-5':'Pretend Professions','tg-5-16-6':'Pretend Shopping & Grocery','tg-5-2-6-6':'Slime & Putty Toys','tg-5-27':'Visual Toys','tg-5-27-1':'Kaleidoscopes','tg-5-29':'Sensory Toys','tg-5-5':'Bath Toys','tg-5-5-1':'Bath Book Toys','tg-5-7-13':'Marble Track Sets','tg-5-7-8':'Construction Set Toys','tg-5-8-11':'Stuffed Animals','tg-5-8-12-1':'Action Figure Playsets','tg-5-8-7':'Paper & Magnetic Dolls','tg-5-9':'Educational Toys','tg-5-9-4':'Educational Flash Cards','tg-5-9-5':'Reading Toys','tg-5-9-6':'Science & Exploration Sets','tg-5-9-7':'Toy Abacuses','tg-5-9-3':'Bug Collecting Kits','tg-5-9-9':'Math Toys','tg-2-7':'Card Games','bt-1':'Baby Bathing','tg-5-27-4':'Light Projection Toys','tg-5-1-5':'Coiled Spring Toys'}
# group: which shelf each category belongs on
G={'Sensory & squishy':{'tg-5-29','tg-5-2-6-6','tg-5-10'},
   'STEM & science':{'tg-5-9-6','bi-23','tg-5-9','tg-5-9-4','tg-5-9-5','tg-5-9-7','tg-5-9-3','tg-5-9-9','tg-5-10-2','tg-5-7-13','tg-5-7-8','tg-4-9','tg-4','tg-5-27','tg-5-27-1','tg-2-8','tg-2-7','el-7-12-2-1','bt-5-1','bt-5-1-1','bt-5-1-4','tg-5-8-7'},
   'Baby & toddler':{'bt-5-2','bt-5-2-1','bt-5-2-2','bt-5-2-3','bt-5-2-4','bt-5-11','bt-5-12','bt-5-9-2','tg-5-1-2','tg-5-13-9','ae-2-8','me-1','tg-5-5-1'},
   'Bath':{'tg-5-5','bt-1'},
   'Pretend play':{'tg-5-16-1','tg-5-16-2','tg-5-16-3','tg-5-16-5','tg-5-16-6','tg-5-8-12-1'},
   'Other':{'tg-5','tg-5-1','tg-5-15-8','tg-5-8-11'}}
FIX=[ # (title regex, new cat, why)
 (r'Memory Match|Matching Game','tg-2-7','sits under Electronics > Flash Memory Cards by mistake'),
 (r'Stretchy String|Catstronaut|Smooshie','tg-5-29','it is a squishy/stretchy sensory toy'),
 (r'Bug Jars','tg-5-9-3','Shopify has Bug Collecting Kits'),
 (r'MathLink|Number Magnets|Counting','tg-5-9-9','Shopify has Math Toys'),
 (r'Mighty Magnets|Magnetic Toy Folklore','tg-5-10-2','Shopify has Magnet Toys'),
 (r'Pin Print|Pin Art','tg-5-27','pin art is a visual toy'),
 (r'Cloth Book','me-1','it is a book'),
 (r'Crinkle Teether|Skwish|Grasp|Bead Grasper|Bendy Ball','bt-5-2-4','teething/grasping toy'),
 (r'Rattle','bt-5-2-3','it is a rattle'),
 (r'Xylophone|Pound and Tap|Piano Horn','bt-5-2-2','musical baby toy'),
 (r'Mr\. Potato Head|Big Feelings Pineapple','tg-5-9','learning toy, not an action figure playset'),
 (r'Moon Bombs|Sensory Bath Balls','tg-5-5','bath toy'),
 (r'Lite-Brite','tg-5-27-4','Shopify has Light Projection Toys'),
]
for x in o:
  x['new']=None
  for rx,c,why in FIX:
    if re.search(rx,x['title'],re.I) and x['cat']!=c: x['new']=c; x['why']=why; break
def grp(c):
  return next(k for k,v in G.items() if c in v) if any(c in v for v in G.values()) else 'Other'
for x in o: x['grp']=grp(x['new'] or x['cat'])
json.dump(dict(items=o,N=N),open('coll/sensory_plan.json','w'))
print(collections.Counter(x['grp'] for x in o)); print(sum(1 for x in o if x['new']))
for x in o:
  if x['new']: print(' ',x['title'][:60],':',N.get(x['cat'],x['cat']),'->',N[x['new']])
