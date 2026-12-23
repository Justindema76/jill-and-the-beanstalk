import json,re,collections
cat={}
for l in open('/private/tmp/claude-501/s/886438429819/scratchpad/wt/store-cleanup/work/products-collections-export.jsonl'):
  r=json.loads(l)
  if 'id' in r and r.get('category'): cat[r['id'].rsplit('/',1)[1]]=r['category']['fullName']
SYN={'Stuffed Animal':'stuffed|plush','Figurine':'figure|dinosaur','Building Toy':'construction|block|building','Jewellery':'necklace|bracelet|earring|ring|jewel|anklet','Sun Hat':'sun hat','Board Game':'board game','Outdoor Toy':'playground|outdoor|bubble|beach|sand|kite|sport|ball|ride-on|flying','Puzzle':'puzzle','Greeting Card':'greeting','Learning Toy':'educational|flash card','Art Supplies':'marker|paint|crayon|pencil|chalk|art|brush|easel|clay','Dishes':'plate|bowl|cup|dish|tableware','Socks':'sock','Hair Accessory':'hair|headband|ponytail|barrette|bow','Fidget Toy':'fidget|sensory|slime|putty|stress','Sleeper':'sleepwear|sleeper','Teether':'teeth','Bag':'bag|pack|case|purse|tote|wallet|pouch','Vehicle Toy':'vehicle|truck|car|train|plane|boat|helicopter','Card Game':'card game','Doll':'doll','Puppet':'puppet','Rain Gear':'rain','Mittens':'mitten|glove','Baby Toy':'baby activity|sorting|stacking|teething|crib|push|pull|rattle','Backpack':'backpack','Sensory Toy':'sensory|slime|putty','Science Kit':'science','Sleep Sack':'sleeping bag|sleep sack','Water Bottle':'water bottle','Winter Hat':'beanie|winter|toque|knit hat','Shoes':'shoe|sneaker|sandal|slipper','Pretend Play':'pretend|play kitchen|play food|tool set|cash register|doctor','Costume':'costume|tiara|wand|cape|wing','Baby Care':'nasal|thermometer|baby health|grooming|nail clipper|diaper','Room Decor':'lamp|light|decor|bank|growth chart|wall|mirror','Clothing':'shirt|pant|dress|skirt|short|legging|sweater|hood|outfit|overall|romper|bodysuit|clothing|training pant|jacket|coat','Bib':'bib','Musical Toy':'music|instrument','Rattle':'rattle','Maternity':'maternity|nursing|breast|pregnan','Lunch Box':'lunch','Bath Toy':'bath','Swimwear':'swim|rash guard','Lotion':'lotion|moistur','Snack Container':'snack|food storage|container|thermos','Makeup':'makeup|lip gloss|eye shadow|cosmetic|blush','Cutlery':'flatware|cutlery|utensil|spoon|fork','Sunglasses':'sunglass','Party Supplies':'party|candle|balloon|banner|decoration','Candy':'candy|chocolate','Pacifier':'pacifier','Hair Care':'shampoo|conditioner|hair','Holiday Ornament':'ornament','Nail Polish':'nail','Sun Care':'sunscreen|sun care|after sun','Swaddle':'swaddl','Towel':'towel','Feeding':'feeding|nursing','Tooth Care':'tooth|dental|floss','Boots':'boot','Blanket':'blanket','Diaper Cream':'diaper rash','Stationery':'pen|pencil|notepad|notebook|eraser|stationery|paper|tape','Baby Bottle':'baby bottle','Bubble Bath':'bubble bath|bath salt|bath bomb','Wipes':'wipe','Body Wash':'body wash|soap','Bug Spray':'insect','Face Mask':'mask','Tights':'tights','Pyjamas':'sleepwear|pajama|pyjama','Baby Safety':'safety|lock|gate','Cleaner':'detergent|clean','Neck Warmer':'neck','Lip Balm':'lip balm','Winter Accessory':'earmuff|scarf','Natural Remedy':'remed|tea|health','Body Care':'skin|body','Craft Kit':'craft|kit|sticker|bead|needle|sewing|knit|jewelry making|play dough|model'}
BOOK={'Picture Book','Board Book','Colouring Book','Touch, Feel & Flap Book','Biography & True Stories','ABC & Learning','Holiday Book','Activity Book','Bath & Cloth Book','Sticker Book','Journal & Diary','Sound & Music Book'}
def status(r):
  c=cat.get(str(r['id']))
  if r['new'] in BOOK: return c,'type'          # Books category is too broad
  if r['new']=='?': return c,'decide'
  if not c: return c,'nocat'
  leaf=c.split(' > ')[-1]
  if re.search(SYN.get(r['new'],'^$'),leaf,re.I): return c,'covered'
  return c,'type'
if __name__=='__main__':
  rows=json.load(open('rows.json'))
  st=collections.defaultdict(collections.Counter)
  for r in rows: st[r['new']][status(r)[1]]+=1
  tot=collections.Counter()
  for t,c in sorted(st.items(),key=lambda x:-sum(x[1].values())):
    n=sum(c.values()); cov=c['covered']/n
    tot['covered' if cov>=.7 else 'type']+=1
    print(f"{'COVER' if cov>=.7 else 'TYPE '} {t:28} {n:4} cov {c['covered']:3} nocat {c['nocat']:3} other {c['type']:3}")
  print(tot)
