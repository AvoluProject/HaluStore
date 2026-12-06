#!/usr/bin/env python3
from pathlib import Path
import json, random
R=Path(__file__).resolve().parents[1]
def put(p,s):
 f=R/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(s,encoding="utf-8")
CATS={
"Elektronik":["Nova Phone X","Tab Air 11","Smartwatch Pulse","Mini Projector","Wireless Charger","Pocket Camera","USB-C Hub","Power Bank Flex","Desk Light Pro","Smart Speaker"],
"Fashion":["Everyday Overshirt","Cloud Knit Shirt","Canvas Tote","Urban Sneakers","Relaxed Trousers","Daily Backpack","Soft Cotton Hoodie","Minimal Cap","Classic Wallet","Travel Pouch"],
"Rumah":["Luma Table Lamp","Modular Shelf","Soft Throw Blanket","Ceramic Vase","Nordic Clock","Storage Basket","Cloud Cushion","Wall Mirror","Desk Organizer","Linen Curtain"],
"Kecantikan":["Glow Skin Set","Daily Sunscreen","Hydra Serum","Gentle Cleanser","Soft Touch Brush","Body Mist Bloom","Lip Tint Duo","Calm Moisturizer","Hair Care Kit","Travel Beauty Bag"],
"Olahraga":["Flex Yoga Mat","Run Lite Bottle","Training Band Set","Daily Sports Bag","Grip Gym Towel","Trail Cap","Active Socks","Balance Roller","Swift Jump Rope","Recovery Ball"],
"Gaming":["Arcade Controller","Mechanical Keyboard","RGB Mouse Pad","Stream Mic Mini","Gaming Headset","Desk Arm Stand","Handheld Case","Precision Mouse","Console Dock","Pixel Desk Light"],
"Aksesori":["Loop Keychain","Steel Bottle","Card Holder","Classic Sunglasses","Cable Wrap Set","Minimal Watch Strap","Phone Grip","Travel Tag","Daily Umbrella","Metal Pen"],
"Dapur":["Brew Pour Set","Compact Air Fryer","Glass Storage Trio","Chef Knife Set","Daily Kettle","Ceramic Mug Pair","Kitchen Scale","Lunch Box Go","Wood Cutting Board","Spice Rack"],
"Outdoor":["Trail Daypack","Camp Lantern","Foldable Chair","Travel Hammock","Compact Thermos","Picnic Mat","Rain Shell","Multi Bottle","Weekend Duffel","Portable Stove"],
"Buku":["Creative Journal","Design Notes Vol. 1","Pocket Sketchbook","Reading Light","Desk Book Stand","Color Marker Set","Study Planner","Canvas Pencil Case","Art Print Set","Book Sleeve"],
"Audio":["Studio Buds Lite","Over Ear Wave","Bluetooth Speaker Go","Vinyl Desk Stand","USB Audio Interface","Clip Mic Duo","Soundbar Mini","Podcast Headphone","Bass Cable Pro","Travel Earbuds"],
"Anak":["Build Blocks Set","Mini Art Kit","Storytime Plush","Puzzle Garden","Learning Cards","Colorful Backpack","Wood Toy Train","Soft Play Mat","Junior Bottle","Drawing Board"],
"Otomotif":["Dash Cam Mini","Car Organizer","Tire Gauge Pro","Travel Phone Mount","Seat Cushion Air","LED Cabin Light","Helmet Visor Care","Compact Vacuum","Bike Tool Kit","Roadside Kit"]}
COLORS=["#6c8cff","#d78eb2","#e2a65c","#70b8a1","#8977d8","#d77f70","#77a8c9","#b2a26c","#8b91a8","#6da0a1"]
BRANDS=["HALU Lab","Northline","Forma","Aster","Morrow","Dayform","Kiyo","Orbit","Noma","Fieldnote"]
EXTRA=["Edition","Studio","Everyday","Plus","Lite","Select","One","Air","Pro","Classic"]
products=[]
for ci,(cat,names) in enumerate(CATS.items()):
 for j in range(20):
  i=len(products);title=names[j%10] if j<10 else names[j%10]+" "+EXTRA[(j+ci)%10]
  price=39000+((i*7919+ci*12731)%1850000);accent=COLORS[(i+ci)%len(COLORS)]
  products.append({"id":f"HL{i+1:04d}","slug":f"item-{i+1:03d}","title":title,"category":cat,"brand":BRANDS[(i+ci)%10],"price":price,"compareAt":int(price*(1.12+(i%4)*.05)),"rating":round(4.55+(i%44)/100,2),"reviews":31+(i*29)%2400,"sold":70+(i*73)%8000,"stock":4+(i*17)%90,"badge":["Pilihan","Terlaris","Diskon","Baru"][i%4],"accent":accent,"image":f"./assets/products/item-{i+1:03d}.svg","description":f"{title} dari {BRANDS[(i+ci)%10]}, pilihan fiktif HALU STORE untuk rutinitas sehari-hari.","variants":["Default","Midnight","Sand"] if i%3==0 else ["Standard","Premium"],"shipping":["Gratis ongkir","Reguler","Same day"][i%3],"seller":["Halu Official","Kios Pilihan","Studio Harian","Ruang Gadget"][i%4]})
put("data/products.json",json.dumps(products,ensure_ascii=False,separators=(",",":")))
put("data/categories.json",json.dumps([{"name":k,"count":20} for k in CATS],ensure_ascii=False,indent=2))
for i,p in enumerate(products):
 rng=random.Random(i*7919+17);a=p["accent"];b=COLORS[(i+3)%len(COLORS)];shapes=[]
 for n in range(500):
  x,y=rng.randrange(-40,940),rng.randrange(-40,940);w,h=rng.randrange(12,190),rng.randrange(12,190);color=rng.choice((a,b,"#fff","#19243d"));op=rng.choice((".05",".08",".11",".15",".19"))
  pts=" ".join(f"{x+rng.randrange(-w,w+1)},{y+rng.randrange(-h,h+1)}" for _ in range(8))
  shapes.append(f'<path d="M{pts.replace(" ", " L")} Z" fill="{color}" opacity="{op}"/>')
 hero=f'<g filter="url(#s)"><rect x="245" y="210" width="410" height="470" rx="78" fill="#fff" opacity=".94" transform="rotate(-7 450 445)"/><rect x="285" y="255" width="330" height="380" rx="55" fill="{a}" transform="rotate(5 450 445)"/><rect x="330" y="310" width="240" height="270" rx="36" fill="#17233f"/><circle cx="450" cy="430" r="76" fill="{b}"/><circle cx="450" cy="430" r="40" fill="#fff" opacity=".85"/><path d="M365 535 Q450 475 535 535" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round"/><rect x="382" y="582" width="136" height="14" rx="7" fill="#fff"/></g>'
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 900" role="img" aria-labelledby="t d">
<title id="t">{p["title"]}</title><desc id="d">Artwork vektor produk {p["title"]}, HALU STORE</desc>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><filter id="s" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="24" stdDeviation="24" flood-color="#18233d" flood-opacity=".25"/></filter></defs>
<rect width="900" height="900" rx="80" fill="url(#bg)"/>
{chr(10).join(shapes)}
{hero}
<rect x="55" y="55" width="790" height="790" rx="55" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="3"/>
<text x="86" y="790" fill="#fff" font-family="Arial" font-size="26" font-weight="700" letter-spacing="4">HALU SELECT</text><text x="86" y="830" fill="#fff" font-family="Arial" font-size="18">{p["id"]} · {p["category"]}</text></svg>'''
 put(f'assets/products/{p["slug"]}.svg',svg)
put("BUILD_REPORT.md", "# HALU STORE build report\n\n"+json.dumps({"products":len(products),"vector_artworks":len(products),"vector_shapes_per_artwork":500},ensure_ascii=False,indent=2)+"\n")
print(f"Generated {len(products)} products and vector artworks.")