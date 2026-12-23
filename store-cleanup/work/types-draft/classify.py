import json,re,collections,html
P=json.load(open('products.json'))
BOOK=['Picture Book','Board Book','Colouring Book','Touch, Feel & Flap Book','Biography & True Stories','ABC & Learning','Holiday Book','Activity Book','Bath & Cloth Book','Sticker Book','Journal & Diary','Sound & Music Book']
# title keyword rules: (new type, regex) — first match wins
R=[
# books first (only when it's clearly a book)
('Board Book', r'\bboard ?book\b'),
('Bath & Cloth Book', r'\b(bath|cloth|crinkle|soft|fabric) ?book\b'),
('Touch, Feel & Flap Book', r'\b(touch (and|&) feel|touch-and-feel|lift[- ]the[- ]flap|flap book|peek[- ]a[- ]boo book)\b'),
('Sound & Music Book', r'\b(sound|music|musical|noisy) ?book\b'),
('Sticker Book', r'\bsticker (activity )?book\b|\bsticker by number'),
('Colouring Book', r'\bcolou?ring (and activity )?book\b|\bcolou?ring pad\b|\bwater wow\b|\bcolou?r(ing)? (&|and) activity\b'),
('Activity Book', r'\bactivity (book|pad)\b|\bpuzzle book\b|\bworkbook\b|\bscratch (art|book)'),
('Journal & Diary', r'\bjournal\b|\bdiary\b'),
# toys
('Mom & Maternity', r'\bfrida ?mom\b|\bpostpartum\b|\bpregnan|\bmom-to-be\b|\bmom to be\b|\bsitz\b|\bc-section\b|\bmaternity\b|\bnursing\b|\bbreast\b|\bnipple cream\b|\bbelly butter\b|\bperineal\b|\bfor mom\b|\bmom herbal\b|\bpost-delivery\b|\bmaxi pads\b|\bcatch all pads\b|\bbooby tubes\b'),
('Learning Toy', r'\balphabet\b|\bletters\b|\bnumbers\b|\bflash ?cards\b|\bfine motor\b|\block (and|&) key\b|\blatches\b|\bmagnetibook\b|\beye spy\b|\bcounting\b|\bmatching\b|\bmagnets\b|\bmagnetic (animals|playhouse|play)\b|\bseek and find\b|\blearning resources\b|\bclock\b.*\blearn|\bbuild and spin\b|\bactivity deck\b|\bbusy ideas\b'),
('Stuffed Animal', r'\bplush|\bstuffed|\bsquishmallow|\bjellycat\b|\bpalm pals?\b|\bteddy\b|\bsoft toy\b|\bcuddl|\bmiyoni\b|\bflopsie|\bbeanie (boo|baby)'),
('Puppet', r'\bpuppet'),
('Teether & Rattle', r'\bteeth|\bteether|\brattle\b|\bchew\b|\bteething\b'),
('Doll', r'\bdoll\b|\bdolls\b|\bbarbie\b|\bbaby alive\b|\bdollhouse\b|\bdoll house\b|\bbaby stella\b'),
('Figurine', r'\bsurprise\b|\bcapsule\b|\bblind bag\b|\bmoon bombs\b|\bplayset\b|\bstadium\b|\bschleich\b|\bfigurine|\bfigure\b|\bfigures\b|\banimal set\b|\bplaymobil\b|\baction figure'),
('Building Toy', r'\blego\b|\bduplo\b|\bmagna-?tiles?\b|\bbuilding (set|blocks?|toy)|\bblocks?\b|\bsmart ?max\b|\bconstruction set\b|\bmarble (run|track)|\bk.?nex\b|\btegu\b|\bpicasso ?tiles\b|\bconnetix\b'),
('Puzzle', r'\bpuzzle\b|\bjigsaw\b|\bpuzzles\b'),
('Card Game', r'\bcard game\b|\buno\b|\bspot it\b|\bplaying cards\b|\bgo fish\b|\bold maid\b|\bmonopoly deal\b|\bskip-?bo\b'),
('Board Game', r'\bboard game\b|\bgame\b|\bmonopoly\b|\bconnect 4\b|\bscrabble\b|\bclue\b|\byahtzee\b|\bbattleship\b|\bcandy ?land\b|\bjenga\b|\bbop it\b|\bchess\b|\bcheckers\b|\bdominoes\b|\bcribbage\b|\btic tac toe\b'),
('Vehicle Toy', r'\blocomotive\b|\bpull back\b|\bcar\b|\bcars\b|\btruck\b|\btrain\b|\btractor\b|\bexcavator\b|\bbulldozer\b|\bairplane\b|\bplane\b|\bhelicopter\b|\bboat\b|\bvehicle\b|\bfire engine\b|\bpolice\b|\bbus\b|\bhot wheels\b|\bmonster truck\b|\btaxi\b|\bdigger\b'),
('Costume & Dress-Up', r'\bcostume\b|\bdress[- ]up\b|\bcape\b|\btutu\b|\bwings\b|\btiara\b|\bcrown\b|\bwand\b|\bboutique (dress|gown)'),
('Pretend Play', r'\bplay food\b|\btoy food\b|\bkitchen\b|\btea set\b|\bcash register\b|\bdoctor\b|\bvet kit\b|\btool (set|box|kit)\b|\bshopping (cart|basket)\b|\bcleaning set\b|\bvacuum\b|\bpretend\b|\bwooden food\b|\bice cream\b.*\bset\b|\bpizza\b|\bcake set\b|\bmakeup set\b'),
('Science & STEM Kit', r'\bmonocular\b|\bspy glasses\b|\bbinocular|\bchia pet\b|\bexplorer|\bscience\b|\bstem\b|\bexperiment\b|\bcrystal\b|\bmagnifying\b|\bmicroscope\b|\btelescope\b|\bdig (it|kit)\b|\bexcavation\b|\bvolcano\b|\bslime lab\b|\bcircuit\b|\brobot\b|\bcoding\b|\bbug (jar|catcher|viewer)\b|\bdino egg\b|\bgeode\b'),
('Sensory & Fidget Toy', r'\bnee ?doh\b|\bneedhoh\b|\bfidget\b|\bsquish(y|ies|i)?\b|\bpop[- ]?it\b|\bstress ball\b|\bputty\b|\bslime\b|\bsensory\b|\bspinner\b|\bstretchy\b|\bsquishi\b|\bkinetic sand\b|\bmochi\b|\bsnapper\b'),
('Arts & Crafts', r'\bshrink|\bspiral art\b|\bbrush(es)?\b|\bconstruction paper\b|\bplasticine\b|\bmodell?ing\b|\bink(less)? print\b|\bcrayon|\bmarker|\bpaint\b|\bpaints\b|\bpainting\b|\bwatercolou?r|\bpencil crayon|\bcolou?red pencils?\b|\bplay-?doh\b|\bplay-?dough\b|\bclay\b|\bcraft\b|\bbeads?\b|\bstencil|\bchalk\b|\bsketch|\bdraw(ing)?\b|\bglitter\b|\bfinger paint|\bscissors\b|\bglue\b|\bstamp(s|er)?\b|\bink pad\b|\bfriendship bracelet|\bjewel(le)?ry (making )?kit\b|\bpaint[- ]by[- ]number|\bsun paper\b|\bpin art\b|\bscratch\b|\bsticker\b|\bstickers\b|\btattoos?\b'),
('Musical Toy', r'\bmusical\b|\bxylophone\b|\bdrum\b|\bharmonica\b|\bmaraca|\bshaker\b|\bpiano\b|\bguitar\b|\bukulele\b|\btambourine\b|\brecorder\b|\bkazoo\b|\bglockenspiel\b|\binstrument'),
('Bath Toy', r'\bbath toy|\brubber duck\b|\bbath squirt|\bsquirt(er|ies)?\b|\bbath crayon|\bfoam letters\b|\bbath (stacking|play)'),
('Baby Toy', r'\bnesting\b|\bcutie stacks\b|\brocking\b|\btake-along\b|\bhanging activity\b|\bpush along\b|\bactivity (toy|cube|ring|chick|leaf|panther)|\bstacking\b|\bstacker\b|\bshape sorter\b|\bsorting\b|\bpull[- ]?along\b|\bpull toy\b|\bpush toy\b|\bspinning top\b|\bmobile\b|\bplay ?gym\b|\bplay ?mat\b|\btummy time\b|\bwater mat\b|\bsassy\b|\bbaby einstein\b|\bwinkel\b|\boball\b|\bcrinkle\b|\blamaze\b|\bclip & go\b|\bbusy board\b|\bbead maze\b'),
('Outdoor & Active Play', r'\bnerf\b|\bsuper soaker\b|\bgardening\b|\bbeach\b|\bstreamer\b|\bmarbl|\bbeyblade\b|\bwindmill\b|\bball\b|\bballs\b|\bkite\b|\bbubble|\bskipping rope\b|\bjump rope\b|\bfrisbee\b|\bflying disc\b|\bsand (toy|set|bucket)|\bbeach set\b|\bbucket\b|\bshovel\b|\bwater gun\b|\bsquirt gun\b|\bwatering can\b|\bscooter\b|\bbalance bike\b|\bhula hoop\b|\bsidewalk chalk\b|\bsplash pad\b|\bpool\b|\bsprinkler\b|\bbadminton\b|\bboomerang\b|\byo-?yo\b|\bkendama\b|\bjuggling\b|\bglider\b|\bstilts\b|\bknee pads\b|\bbird feeder\b|\bherb garden\b|\bgrow (kit|your)\b|\bflashlight'),
# clothing
('Rain Jacket', r'\brain ?coat\b|\brain ?jacket\b|\bsplash jacket\b|\bshell jacket\b'),
('Rain Pants & Rain Suit', r'\brain ?pants?\b|\brain ?suits?\b|\bpuddle ?suit\b|\bsplash (pants|suit)\b|\bmuddy buddy\b|\bpuddle dry\b|\brain overall|\brainwear\b|\bpuddle\b'),
('Umbrella', r'\bumbrella\b'),
('Snow & Winter Wear', r'\bsnow ?suit\b|\bsnow ?pants\b|\bwinter (coat|jacket)\b|\bparka\b|\bpuffer\b|\bbunting\b|\bfootmuff\b|\bneck ?warmer\b|\bgaiter\b|\bbalaclava\b|\bearmuffs?\b|\bwinter suit\b'),
('Shoes & Boots', r'\bshoes?\b|\bboots?\b|\bsneakers?\b|\bsandals?\b|\bslippers?\b|\bbooties\b|\bmoccasins?\b|\bcruiser\b|\bshoelaces\b|\bwater shoes\b'),
('Mittens & Gloves', r'\bmitts?\b|\bmittens?\b|\bgloves?\b|\bmimitens\b'),
('Sun Hat', r'\bsun ?hat\b|\bbucket hat\b|\bsun cap\b|\bswim (hat|cap)\b|\bflap hat\b|\bbaseball cap\b|\bcaps?\b|\bvisor\b|\bupf\b.*\bhat\b|\bsun bonnet\b|\bbeach hat\b'),
('Winter Hat', r'\btoque\b|\btuque\b|\bbeanie\b|\bwinter hat\b|\bpom[- ]?pom hat\b|\bbonnet\b|\btrapper\b|\bknit hat\b|\bhat\b|\bhats\b'),
('Swimwear', r'\bwetsuit\b|\bswim|\bbathing suit\b|\brash ?guard\b|\bsunsuit\b|\bswimsuit\b|\bbikini\b|\btrunks\b|\bboardshorts?\b|\bgoggles\b|\bswim diaper\b|\bhappy nappy\b'),
('Sleep Sack & Swaddle', r'\bgrobag\b|\bsleep ?sack\b|\bsleep ?bag\b|\bsleeping bag\b|\bswaddles?\b|\bsleep sac\b|\bwearable blanket\b|\bslumber sack\b'),
('Sleeper & Pyjamas', r'\bsleeper\b|\bsleepers\b|\bpyjama|\bpajama|\bpj\b|\bpjs\b|\bfootie\b|\bfooted\b|\bzipper footie\b|\bnightgown\b|\bsleepwear\b|\bzippyjamz\b|\bmagnetic me\b'),
('Socks & Tights', r'\bsocks?\b|\btights\b|\bleg ?warmers?\b|\bgood luck sock\b|\bknee highs?\b'),
('Bodysuit & Romper', r'\bbodysuit\b|\bonesie\b|\bromper\b|\bplaysuit\b|\bjumpsuit\b|\boveralls?\b|\bcoverall\b|\bbubble\b'),
('Dress & Skirt', r'\bdress\b|\bskirt\b|\bskort\b'),
('Top & T-Shirt', r'\bt-?shirt\b|\btee\b|\btop\b|\bshirt\b|\bblouse\b|\bpolo\b|\btank\b|\blong sleeve\b|\bhenley\b'),
('Sweater & Hoodie', r'\bsweater\b|\bhoodie\b|\bcardigan\b|\bsweatshirt\b|\bpullover\b|\bfleece\b|\bvest\b|\bjacket\b|\bcrewneck\b'),
('Pants, Shorts & Leggings', r'\bpants\b|\bleggings?\b|\bshorts\b|\bjoggers?\b|\bsweatpants\b|\bjeans\b|\bharem\b|\btrousers\b|\bbloomers?\b|\bdiaper cover\b'),
('Underwear', r'\bunderwear\b|\bbriefs\b|\bundies\b|\btraining pants\b|\bboxers?\b'),
# accessories
('Sunglasses', r'\bsunglasses\b|\bshades\b|\broshambo\b|\bbabiators\b'),
('Hair Accessory', r'\bhair ?clips?\b|\bclips\b|\bbarrettes?\b|\bheadbands?\b|\bhair (tie|ties|elastic|elastics|bow|bows|brush|accessor|twister|scrunchie)|\bscrunchies?\b|\bbows?\b|\bcomb\b|\bdetangl|\bhair brush\b|\bpony'),
('Jewellery', r'\bwatch\b|\bnecklace|\bbracelet|\bearrings?\b|\brings?\b|\bjewel(le)?ry\b|\bjewelry box\b|\bcharm\b|\blocket\b|\bpendant\b'),
('Bag & Backpack', r'\bbackpack\b|\bbag\b|\bpurse\b|\bfanny pack\b|\bhip pack\b|\bcrossbody\b|\btote\b|\bduffel\b|\bwallet\b|\bpencil case\b|\bpouch\b|\bherschel\b|\bsatchel\b|\bluggage\b|\bsuitcase\b|\bwet bag\b|\bdiaper bag\b'),
# feeding
('Water Bottle', r'\bwater bottle\b|\bbottle\b.*\b(straw|insulated|stainless)|\binsulated bottle\b|\bdrink bottle\b|\btumbler\b|\bthermos\b|\bflask\b'),
('Lunch & Snack', r'\blunch\b|\bbento\b|\bsnack\b|\bfood (container|jar|storage|bag)\b|\byumbox\b|\bice pack\b|\bsandwich\b'),
('Bib', r'\bbibs?\b|\bsmock\b|\bburp cloth'),
('Pacifier & Clip', r'\bpacifier|\bsoother\b|\bdummy\b|\bpaci\b'),
('Dishes & Cutlery', r'\bmug\b|\bbaking mat\b|\bfeeding mat\b|\bplate\b|\bplates\b|\bbowl\b|\bbowls\b|\bcup\b|\bcups\b|\bsippy\b|\bspoon|\bfork\b|\bcutlery\b|\bsilverware\b|\butensil|\bplacemat\b|\bfeeding set\b|\bdinnerware\b|\bezpz\b|\bstraws?\b|\bmini mat\b|\bhappy mat\b|\bknife\b'),
('Baby Bottle & Feeding', r'\bbaby bottle\b|\bnipples?\b|\bbreast pump\b|\bnursing\b|\bbreast pad\b|\bfeeder\b|\bhaakaa\b|\bformula\b|\bbottle brush\b|\bstraw brush\b|\bhigh chair\b|\bbooster\b'),
# care
('Bath & Body Care', r'\bsheet mask\b|\bbath soak\b|\bwash\b|\bself-care\b|\bessentials kit\b|\bstain remover\b|\bcleaner\b|\bdigestive tea\b|\bcooling spray\b|\bshampoo\b|\bbody wash\b|\bbubble bath\b|\blotion\b|\bsunscreen\b|\bsun ?screen\b|\bspf\b|\bbalm\b|\bcream\b|\bbutter\b|\boil\b|\bsoap\b|\bbath bomb\b|\bbath salt|\bconditioner\b|\bdetangler spray\b|\bmist\b|\brepellent\b|\bdeodorant\b|\btoothpaste\b|\btoothbrush\b|\bwipes\b|\bpowder\b|\bafter sun\b|\bbody spray\b|\bhand sanitizer\b|\bfoaming\b|\bbath (fizz|additive|milk)'),
('Makeup & Nail Polish', r'\bnail polish\b|\bnail\b|\bpolish\b|\blip ?gloss\b|\blipstick\b|\blip balm\b|\beye ?shadow\b|\bmakeup\b|\bmake-up\b|\bblush\b|\bface paint\b|\bpress-on\b|\bpiggy paint\b|\bglitter gel\b'),
('Towel & Washcloth', r'\bwash ?cloths\b|\btowel\b|\bwash ?cloth\b|\bponcho\b|\bbath robe\b|\brobe\b|\bwashcloths\b'),
('Blanket', r'\bblanket\b|\bquilt\b|\bthrow\b|\bmuslin\b|\bsecurity blanket\b|\blovey\b|\bdoudou\b|\bcomforter\b'),
('Diapering & Potty', r'\bdiaper\b|\bchange (mat|pad)\b|\bchanging (mat|pad)\b|\bpotty\b|\btoilet\b|\bwipe(s)? (case|holder)\b|\bcloth nappy\b'),
('Baby Health & Safety', r'\bthermometer\b|\bnasal\b|\baspirator\b|\bnail (clipper|scissors|file)\b|\bclipper\b|\bhumidifier\b|\bsafety\b|\bgate\b|\boutlet\b|\bcorner guard\b|\bdoor guard\b|\bmonitor\b|\bmedicine\b|\bheating pad\b|\bice pack\b|\bfirst aid\b|\bgrooming kit\b|\bhealth\b'),
('Stroller & Car Seat Accessory', r'\bstroller\b|\bcar seat\b|\bcarseat\b|\bcarrier\b|\bbaby wrap\b|\bsling\b|\bbunting bag\b'),
# home / gifts
('Room Decor', r'\bnight ?light\b|\blava lamp\b|\blamp\b|\bprojector\b|\bgrowth chart\b|\btoy chest\b|\bwall (art|decal|sticker)|\bdecor\b|\bbanner\b|\bgarland\b|\bmoney ?box\b|\bpiggy bank\b|\bbank\b|\bframe\b|\bmirror\b|\bglow stars\b|\bsnow globe\b|\bclock\b|\bstorage\b|\bbasket\b|\bbookend|\bhook\b|\bhanger\b|\bcloset divider|\bpillow\b|\bcushion\b|\brug\b|\bmusic box\b|\bkeepsake\b|\bcash box\b'),
('Holiday Ornament', r'\bornament'),
('Greeting Card', r'\bparty mountain\b|\bgreeting card\b|\bbirthday card\b|\bcard\b|\bcards\b|\bnote cards?\b|\bthank you\b|\bgift tag'),
('Party Supplies', r'\bcandles?\b|\bballoons?\b|\bparty\b|\bcake topper\b|\bcake decoration\b|\binvitation|\btreat bags?\b|\bgift bags?\b|\bconfetti\b|\bpinata\b|\bnapkins\b|\bloot bag\b|\bwrapping paper\b|\bgift wrap\b'),
('Candy & Treats', r'\bchews\b|\bcandy\b|\bcandies\b|\bchocolate\b|\blollipop\b|\bgum\b|\bpez\b|\bgummies\b|\bgummy\b|\bjelly belly\b|\btreat\b|\bsweets\b|\bmarshmallow\b|\bfudge\b|\btoffee\b'),
('Stationery', r'\bpens?\b|\bpencils?\b|\beraser|\bnotebook\b|\bsketchbook\b|\bstationery\b|\bsharpener\b|\bhighlighter|\bruler\b|\bnotepad\b|\bbookmark\b|\bgel pen|\bclick pen|\bstapler\b|\bmemo\b|\bsticky notes\b'),
]
RC=[(t,re.compile(rx,re.I)) for t,rx in R]
# map existing types -> new
TM={}
def m(new,*olds):
    for o in olds: TM[o.lower()]=new
m('Stuffed Animal','Stuffed Animal','Palm Pal','Stuffed Toys','Plush Toy','Alligator','Dinosaur')
m('Figurine','Figurine','Paw Patrol')
m('Sun Hat','Sun Hat'); m('Greeting Card','Greeting Card','Greeting & Note Cards','Cards')
m('Sleeper & Pyjamas','Sleeper'); m('Sleep Sack & Swaddle','Sleep Sack','Swaddle','Sleep Bag')
m('Puzzle','Puzzle','Jigsaw Puzzles','Puzle','Magnetic Puzzle','Wooden Puzzle','Wooden & Pegged Puzzles')
m('Board Game','Game','Board Game','Memory Game','Magnetic Board Game','Bop It')
m('Card Game','Card Games','Playing Cards')
m('Water Bottle','Water Bottle','Insulated Bottle'); m('Arts & Crafts','Stickers','Crayons','Paint','Arts & Crafts','Craft Kit','Art Supplies','Play-Doh','Play-Dough','Clay','Clay & Modeling Dough','Beads','Scissors','Tattoo','Markers','Pencil Crayons','Finger Paint','Ink Pad','Stencils & Die Cuts','Paint-By-Numbers Kit','Pin Art','Colouring','Chalk Board','Sun Paper','Magnetic Sketcher','Jewellery Kit')
m('Teether & Rattle','Teether','Rattle','Teething Ring','Pacifiers & Teethers')
m('Bag & Backpack','Backpack','Fanny Packs','Purse','Pencil Case','Pen & Pencil Cases','Wet Bag')
m('Puppet','Puppet','Hand Puppet'); m('Building Toy','LEGO','Wooden Blocks','Building Toy','Marble Track Sets','Magnetic Toys','Magnet Toys','Magnets','Magnetic Play Set','Magnetic Play Scenes','Magnetic Letters And Numbers')
m('Doll','Dolls','Barbie','Baby Doll Accessories'); m('Socks & Tights','Socks','Wool Socks')
m('Bath Toy','Bath Toy','Rubber Duck','Bath Crayons'); m('Sunglasses','Sunglasses')
m('Holiday Ornament','Christmas Ornaments'); m('Outdoor & Active Play','Balls','Bubbles','Kite','Soft Ball','Football','Soccer Ball','Skipping Rope','Water Gun','Outdoor Fun','Bubble Kit','Bubble Blower','Giant Bubbles','Splash Pad','Pool','Knee Pads','Bird Feeder','Watering Cans','Herb Garden','Flashlights','Ice Cream Beach Set')
m('Jewellery','Necklace','Rings','Bracelet','Earrings','Jewelry','Kids Jewelry','Jewelery Box','Teething Necklace')
m('Dishes & Cutlery','Sippy Cup','Plate','Silverware','Feeding Set','Cups','Cutlery','Spoon','Utensil','Divided Plate','Training Cup','Bowls And Plates','Baby Spoon','Silicone Cup','Dishes','Baby Bowls','Child-Safe Knife','Straws','Drinking Straws & Stirrers','Scoop')
m('Mittens & Gloves','Mittens','Gloves'); m('Hair Accessory','Hair Clips','Headbands','Hair Elastics','Hair Brush','Hair Detangler','Hair Ties','Hair Twisters','Comb')
m('Shoes & Boots','Baby Shoes','Slippers','Shoelaces','Mimitens Booties'); m('Bib','Bibs','Silicone Bib')
m('Rain Jacket','Raincoat'); m('Rain Pants & Rain Suit','Rain Pants','Rain Suit','Rainsuit'); m('Umbrella','Umbrella')
m('Lunch & Snack','Lunch Bag','Lunch Containers','Food Container','Lunch Box','Snack Container','Thermal Lunch Container','Yumbox','Bento Box','Food Bag','Food Storage')
m('Science & STEM Kit','Science Kit','Science Toy','Crystal Kit','Magnifying Glass','Dino Egg','Bug Jar','Slime Lab','Educational Toys')
m('Pacifier & Clip','Pacifier','Pacifier Clip'); m('Makeup & Nail Polish','Nail Polish','Eye Shadow','Nail Art Kits & Accessories','Face Paint','Nail Pens','Makeup','Lipstick','Lip Balm','Press-On Nails')
m('Pants, Shorts & Leggings','Leggings','Sweatpants','Dress Pants'); m('Top & T-Shirt','T-Shirt','Shirt','Polo Shirt'); m('Sweater & Hoodie','Vest','Jacket')
m('Bath & Body Care','Shampoo & Body Wash','Shampoo','Sunscreen','Baby Lotion','Hair Conditioner','Bubble Bath','Insect Repellent','Lotion','Perineal Balm','Baby Oil','Belly Butter','Bath Bomb','Baby Sunscreen','Bath Additives','After Sun','Bath Salts','Body Spray','Toothbrush','Toothpaste','Diaper Cream','Diaper Balm','Nipple Cream','Bug Repellent','Baby Balm','Face Mist','Liquid Hand Soap','Tick Repellent','Baby Wash','Hair Spray','Booty Spatula','Mom To Be')
m('Towel & Washcloth','Hooded Towel','Towel','Wash Cloth'); m('Blanket','Baby Blanket','Quilt')
m('Swimwear','Swim Goggles','Swim Diaper','Swim Mask','Swim Wear'); m('Costume & Dress-Up','Tiara','Wands','Costume Wings','Magic Wand')
m('Candy & Treats','Candy','Sugar Free Treat','Pez'); m('Party Supplies','Candles','Balloon','Cake Decoration','Party Invitations','Treat Bags','Gift Bags')
m('Baby Health & Safety','Thermometer','Nasal Aspirator','Baby Nail Scissors','Nail Clipper','Baby Health','Humidifier','Safety Door Guards','Baby Health & Grooming Kits')
m('Diapering & Potty','Potty Seat','Potty Training','Change Mat','Changing Matt','Pads')
m('Baby Bottle & Feeding','Baby Bottles','Breast Pump','Nipples','Baby Food Feeder','Nursing Pads & Shields','Breast Pad','Straw Brush','Booby Tubes')
m('Vehicle Toy','Toy Cars','Cars, Trucks & Vans','Train','Car','Toy Vehicle','Play Vehicles','Police Car','Taxi','Toy Train Accessories')
m('Pretend Play','Tea Set','Cleaning Set','Toy Food','Wooden Food','Doctor Kit','Toy Cash Register','Vacuum')
m('Sensory & Fidget Toy','Kinetic Sand','Sensory Toy','Slime','Putty','Fidget Toy','Crinkle Paper')
m('Baby Toy','Baby Activity Toys','Baby Toy','Sorting & Stacking Toys','Toddler Activity Toys','Pull Toy','Water Mat','Playmat','Activity Set')
m('Musical Toy','Musical Instrument','Musical Toy','Harmonica','Maracca','Musical Set')
m('Room Decor','Night Light','Glow Stars','Room Decor','Snow Globe','Cash Box','Closet Dividers','Mirror','Face Mirrors')
m('Stationery','Pen','Notebook'); m('Underwear','Underwear'); m('Stroller & Car Seat Accessory','Stroller Cover','Stroller Hook')
m('Snow & Winter Wear','Neck Warmer'); m('Winter Hat','Baby Hat')
for b in BOOK: TM[b.lower()]=b
VAGUE={'hats','activity','baby & toddler','toy','accessories','baby gift sets','arts & entertainment','joke','pincher/ grabber','flash cards','activity cards','magnetic sketcher','wands'}
def strip(h): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',html.unescape(h or ''))).strip()
ISBOOK=re.compile(r'\b(hardcover|paperback|board book|isbn|pages?\b|author|illustrat|picture book|chapter book|novel|story ?book|\bbook\b)',re.I)
def bookguess(t,d):
    s=t+' '+d[:400]
    for typ,rx in RC[:8]:
        if rx.search(t): return typ,True
    if re.search(r'christmas|halloween|easter|hanukkah|valentine|santa|thanksgiving|holiday',t,re.I): return 'Holiday Book',True
    if re.search(r'little people,? big dreams|who (was|is)\b|biography|\btrue story',t,re.I): return 'Biography & True Stories',True
    if re.search(r'\babc\b|alphabet|counting|\b123\b|first words|numbers|shapes|colou?rs\b|learn',t,re.I): return 'ABC & Learning',False
    if re.search(r'chapter book|novel|\bseries\b|book \d|\#\d',s,re.I): return 'Picture Book',False
    return 'Picture Book',False
rows=[]
for p in P:
    t=p['title']; d=strip(p['body_html']); cur=p['product_type'] or ''
    tags=p['tags'] if isinstance(p['tags'],list) else [x.strip() for x in (p['tags'] or '').split(',')]
    tagsl=' '.join(tags).lower()
    tm=TM.get(cur.lower()) if cur.lower() not in VAGUE else None
    kw=next((typ for typ,rx in RC if rx.search(t)),None)
    new=None;sure=False;why=''
    if cur in BOOK:
        new,sure,why=cur,True,'book Type kept as is'
    elif re.search(r'\bbook\b',t,re.I) and not re.search(r'\bbook ?(end|mark|shelf|case|ends)\b|bookend|bookmark|notebook|sketchbook|cookbook',t,re.I):
        new,sure=bookguess(t,d); why='book: from title'
    elif tm and kw and tm==kw: new,sure,why=tm,True,'Type and title agree'
    elif tm and not kw: new,sure,why=tm,True,'from current Type'
    elif tm=='Board Game' and kw=='Card Game': new,sure,why=kw,True,'title says card game'
    elif tm and kw: new,sure,why=tm,False,f'current Type says {tm}, title suggests {kw}'
    elif kw: new,sure,why=kw,True,'from title'
    else:
        kd=next((typ for typ,rx in RC[8:] if rx.search(d[:300]) or rx.search(tagsl)),None)
        if kd: new,sure,why=kd,False,'guessed from description/tags'
        elif ISBOOK.search(d[:600]) and re.search(r'\bpages?\b|hardcover|paperback|isbn',d,re.I): new,sure=bookguess(t,d); sure=False; why='looks like a book (description)'
        else: new,sure,why='?',False,'no match'
    # sanity: book type proposed but tags/desc don't look like a book → unsure
    rows.append(dict(id=p['id'],handle=p['handle'],title=t,vendor=p['vendor'],cur=cur,new=new,sure=sure,why=why,dlen=len(d)))
MERGE={'Towel & Washcloth':'Blanket & Towel','Blanket':'Blanket & Towel','Pacifier & Clip':'Teether, Rattle & Pacifier','Teether & Rattle':'Teether, Rattle & Pacifier',
 'Dress & Skirt':'Clothing','Underwear':'Clothing','Sweater & Hoodie':'Clothing','Bodysuit & Romper':'Clothing','Pants, Shorts & Leggings':'Clothing','Top & T-Shirt':'Clothing',
 'Rain Jacket':'Rain Gear','Rain Pants & Rain Suit':'Rain Gear','Umbrella':'Rain Gear','Snow & Winter Wear':'Mittens & Winter Accessories','Mittens & Gloves':'Mittens & Winter Accessories',
 'Diapering & Potty':'Baby Care & Safety','Baby Health & Safety':'Baby Care & Safety','Stroller & Car Seat Accessory':'Baby Care & Safety',
 'Greeting Card':'Cards & Party','Party Supplies':'Cards & Party','Baby Bottle & Feeding':'Bottles & Feeding'}
for r in rows: r['new']=MERGE.get(r['new'],r['new'])
json.dump(rows,open('rows.json','w'),ensure_ascii=False)
c=collections.Counter(r['new'] for r in rows)
print(len(c),'types'); print(sum(r['sure'] for r in rows),'sure', sum(not r['sure'] for r in rows),'unsure')
for t,n in c.most_common(): print(n,t)
