"""Writes posts.json and POSTS.md: every caption, tag, cover time and date for the New Year films."""
import json
IG="Have a brand that deserves one unforgettable image? DM @influnexus."
D="Unofficial concept film, made with AI by Influnexus. Not commissioned by or affiliated with the brand."
def li(name,id,van): return dict(id=str(id),link=f"https://www.linkedin.com/company/{van}",entity=f"urn:li:organization:{id}",vanityName=van,localizedName=name,start=0,length=len(name))
F=[
dict(key="asian",date="2026-12-25",brand="Asian Paints",asset="6b2c4f99a8521f015f9a7189",cover=7500,title="Two painters repaint the sky",ig="asianpaints",li=li("Asian Paints",7185,"asian-paints"),
 igt="The sky looked a little dull. So two painters brought a ladder. 🎨\n\n@asianpaints, what if the sky is just the biggest wall in India?\n\nWait for the drop that falls into her courtyard.",
 tags="#AsianPaints #AIFilm #ConceptAd #IndianAds #Christmas #NewYear2027 #Reels",
 page="this is what we think happens on a grey morning in India: two painters lean a ladder against the sky and repaint it.\n\nOne roller stroke turns cloud into sunrise. One drop falls and colours an old courtyard, and the person sitting in it.\n\nNo dialogue. No text on screen. The product does the talking.",
 me="one question for you: what is the biggest wall in India?\n\nThe sky. The whole film comes from that answer. Two painters, one very long ladder, and chai at the end.\n\nWhat colour would you paint it?"),
dict(key="levis",date="2026-12-26",brand="Levi's",asset="6b2c4f9ea058d7495b45cf39",cover=9800,title="An ocean made of denim",ig="levis",li=li("Levi Strauss & Co.",3137,"levi-strauss-&-co-"),
 igt="Best waves of the year. Not one drop of water. 🌊👖\n\n@levis, look closely at what this surfer is riding.\n\nThe last shot explains everything.",
 tags="#Levis #Denim #AIFilm #ConceptAd #Surf #FashionFilm #Reels",
 page="we went surfing on a pair of your jeans.\n\nThe swell is indigo twill. The foam is frayed thread. The sun at the end of the barrel is a copper rivet. Then the camera pulls back to a chair by a window.\n\nOne material, seen from very close, is a whole world.",
 me="look at a pair of jeans thrown over a chair.\n\nFrom far away, laundry. From two centimetres away, an ocean. The film only works because it hides the scale until the last shot.\n\nAt which second did you work it out?"),
dict(key="tanishq",date="2026-12-27",brand="Tanishq",asset="6b2c4fa12b17905d139d35f0",cover=4500,title="The firework that became a necklace",ig="tanishqjewellery",li=None,
 igt="Fireworks last three seconds. This one decided to stay. ✨\n\n@tanishqjewellery, a midnight in Udaipur mood, and a firework that turns into gold.\n\nThe necklace is our own imagined design, not a product you can buy.",
 tags="#Tanishq #GoldJewellery #AIFilm #ConceptAd #IndianJewellery #NewYear2027 #Reels",
 page="Tanishq, what if a firework did not have to end?\n\nIt opens over a dark lake palace, stops in mid-air, and comes down slowly as gold until it is a necklace. The woman wearing it is about sixty, because celebration has no age limit.\n\nThe necklace is our own imagined design, not a real product.",
 me="Tanishq, a thought on New Year: the most beautiful thing in the sky disappears in three seconds.\n\nSo we made a film where one firework stays, turns to gold and finds the right person. The heroine is about sixty, with real lines on her face and complete confidence.\n\nThe necklace is an imagined design, not a real product. Who would you cast?"),
dict(key="rolls",date="2026-12-28",brand="Rolls-Royce Motor Cars",asset="6b2c4fa56d3bd61a1126686e",cover=12800,title="The quietest fireworks in London",ig="rollsroycecars",li=li("Rolls-Royce Motor Cars",39550,"rolls-royce-motor-cars"),
 igt="Outside: the loudest night of the year. Inside: this. 🤫✨\n\n@rollsroycecars, we moved the fireworks into the ceiling.\n\nSound on, then listen to it disappear.",
 tags="#RollsRoyce #Phantom #LuxuryCars #AIFilm #ConceptAd #NewYear2027 #Reels",
 page="we put the New Year fireworks where nobody could hear them.\n\nLondon is roaring. The window closes. Silence. Then one star in the ceiling climbs, opens and becomes the quietest firework display in the city.\n\nThe most important sound in this film is the one that stops.",
 me="how do you show silence in a video?\n\nOur answer: start with the loudest night of the year, then close the window.\n\nWe studied more than 300 brand films before making this one. Some of the best treat silence as a sound of its own.\n\nWatch it once with sound on. Does the cut land for you?"),
dict(key="burberry",date="2026-12-29",brand="Burberry",asset="6b2c4fa92b17905d139d35fb",cover=1500,title="London's coldest resident gets a scarf",ig="burberry",li=li("Burberry",8524,"burberry"),
 igt="London's coldest resident finally got a scarf. 🧣🕛\n\n@burberry, somebody had to keep the old clock warm for midnight.\n\nNo, it did not really happen. It is all AI. But imagine.",
 tags="#Burberry #London #BigBen #AIFilm #ConceptAd #FakeOOH #Reels",
 page="your most famous neighbour has stood in the cold for a very long time. We gave it a scarf.\n\nShot like a phone video from the bridge, so for a second you believe it. Then midnight strikes, the scarf breathes and the snow comes down.\n\nIt did not happen. Every frame is AI. The best outdoor ideas make you wish it had.",
 me="this never happened, and that is exactly why I like it.\n\nGiant objects on landmarks work because they are filmed badly on purpose: handheld, grey sky, a bus in the way. Perfect light would have killed the joke.\n\nWhich landmark should get dressed next?"),
dict(key="coke",date="2026-12-30",brand="Coca-Cola",asset="6b2c4facec14156b701941e5",cover=6500,title="The fireworks are inside the glass",ig="cocacola",li=li("The Coca-Cola Company",1694,"the-coca-cola-company"),
 igt="Look at this city again. Now look at the towers. 🎆🧊\n\n@cocacola, the best fireworks this New Year are already in your glass.\n\nDid you see it coming?",
 tags="#CocaCola #NewYear2027 #Fireworks #AIFilm #ConceptAd #FoodFilm #Reels",
 page="there is a New Year's Eve happening in every glass you pour.\n\nA dark skyline. One spark, then a sky full of gold. The camera pushes in: the sparks are bubbles, the towers are ice.\n\nSame shapes, same light, two completely different worlds.",
 me="bubbles rise, burst and glow. So do fireworks.\n\nThat was the entire brief we gave ourselves. The rest was making a city skyline that could secretly be ice cubes.\n\nWatch the two tall towers. When did you get it?"),
dict(key="titan",date="2026-12-31",brand="Titan",asset="6b2c4faea2e584b19b549248",cover=5000,title="Someone has to move midnight",ig="titanwatchesindia",li=li("Titan Watches India",10663350,"titan-watches"),
 igt="Midnight does not just happen. Somebody has to pull it. ⌚✨\n\n@titanwatchesindia, meet the night shift inside your watch.\n\nHappy New Year from the smallest team in the city. 🎆",
 tags="#Titan #TitanWatches #NewYearsEve #NewYear2027 #AIFilm #ConceptAd #Reels",
 page="we found out who works the night shift inside your watch.\n\nRopes, head torches, a gold minute hand the size of a bridge. They have one job on 31 December, and at twelve sharp the fireworks go off under the glass.\n\nHappy New Year to everyone who works while the rest of us count down.",
 me="tonight everyone will look at a watch at the same moment.\n\nSo we imagined the people inside it, hauling the hands to twelve so the rest of us can celebrate.\n\nThis one is for everybody working tonight. Who should we thank?"),
dict(key="nike",date="2027-01-01",brand="Nike",asset="6b2c4fb1a2e584b19b54924f",cover=10500,title="The confetti came back to cheer",ig="nike",li=li("Nike",2029,"nike"),
 igt="The party is over. Your crowd is not. 🏃🏾‍♀️🎊\n\n@nike, for everyone whose first run of 2027 happens when nobody is watching.\n\nTag the person who is actually going today.",
 tags="#Nike #Running #NewYear2027 #FirstRun #AIFilm #ConceptAd #Reels",
 page="1 January, an empty avenue, last night's confetti on the road. One runner.\n\nThen the paper stands up and starts cheering.\n\nThe first run of the year usually has no audience. We thought it deserved a stadium.",
 me="nobody claps for the first run of the year.\n\nIt is cold, it is early and the street is full of last night's paper. So we asked: what if the paper clapped?\n\nHappy New Year. What are you starting today, even if nobody is watching?"),
dict(key="enfield",date="2027-01-02",brand="Royal Enfield",asset="6b2c4fb4ec14156b701941f2",cover=7500,title="The headlamp that brought the sunrise",ig="royalenfield",li=li("Royal Enfield",571383,"royal-enfield"),
 igt="The first sunrise of the year needed a ride up the mountain. 🏔️🌅\n\n@royalenfield, what if the morning comes out of the headlamp?\n\nWhere is your first ride of 2027?",
 tags="#RoyalEnfield #Himalayan #Ladakh #FirstRide #AIFilm #ConceptAd #Reels",
 page="we think somebody has to deliver the first sunrise of the year.\n\nA headlamp clicks on in the dark. Wherever the beam touches the mountains, morning stays. At the top, the rider switches it off, and the real sun is already there.\n\nOne beam, one road, one idea.",
 me="for a rider the year does not start at midnight. It starts at first light, somewhere high up.\n\nSo in this film the bike carries the sunrise up the mountain. The part I like most is a tiny click at the end.\n\nWhere is your first ride of 2027?"),
dict(key="indigo",date="2027-01-03",brand="IndiGo",asset="6b2c4fb72b17905d139d3615",cover=1500,title="The biggest paper plane in the world",ig="indigo.6e",li=li("IndiGo (InterGlobe Aviation Ltd)",91609,"indigo-airlines"),
 igt="Every big flight started as a small paper plane. ✈️📄\n\n@indigo.6e, this one is for the kids on the rooftops.\n\nWatch until the last shot to see who threw it.",
 tags="#IndiGo #Aviation #PaperPlane #AIFilm #ConceptAd #IndianAds #Reels",
 page="there is a paper plane on your runway, and it is full size.\n\nIt rolls, it lifts, it flies into the sunrise and comes out as the real thing. Far below, a child on a rooftop lowers an arm and keeps watching.\n\nMost people who love flying started with one folded page.",
 me="most people who fly today once folded a paper plane and hoped it would never land.\n\nThis film gives one of them a real runway. The last shot is the reason the first shot exists.\n\nWhat did you want to be when you threw yours?"),
dict(key="starbucks",date="2027-01-04",brand="Starbucks",asset="6b2c4fb9a8521f015f9a71b7",cover=12500,title="The city that waits for coffee",ig="starbucks",li=li("Starbucks",2271,"starbucks"),
 igt="First Monday of the year. Nobody in this city is awake yet. ☕😴\n\n@starbucks, please hurry.\n\nTag the colleague who does not exist before coffee.",
 tags="#Starbucks #Coffee #MondayMood #BackToWork #AIFilm #ConceptAd #Reels",
 page="the first working Monday of the year, as it really feels.\n\nA whole miniature city on an office desk, fast asleep at the bus stop. Then the coffee arrives, and the lights come on block by block.\n\nThe product is the sunrise.",
 me="first Monday of the year. Be honest, how many of you are really awake?\n\nWe built a tiny city on a desk that only switches on when the coffee is poured. It felt like the most accurate film we could make for today.\n\nWhat gets your city going?"),
]
out=[]
for f in F:
    h=" ".join(f["tags"].split()[:1]+["#BrandFilm","#AIFilmmaking","#Advertising","#CreativeDirection"])
    name=f["li"]["localizedName"] if f["li"] else None
    pre=(name+", ") if name else ""
    cta="Have a brand that deserves one unforgettable image? Send us a message."
    out.append(dict(key=f["key"],date=f["date"],brand=f["brand"],title=f["title"],asset=f["asset"],thumbnailOffset=f["cover"],instagram_handle=f["ig"],annotation=f["li"],
      instagram=f"{f['igt']}\n\n{D}\n\n{IG}\n\n{f['tags']}",
      linkedin_page=f"{pre}{f['page']}\n\n{D}\n\n{cta}\n\n{h}",
      linkedin_personal=f"{pre}{f['me']}\n\n{D}\n\n{h}"))
json.dump(out,open("posts.json","w"),ensure_ascii=False,indent=1)
with open("POSTS.md","w") as g:
    g.write("# Captions, tags and dates\n\nGenerated by `build.py`; the same text is in `posts.json`.\n")
    for o in out:
        g.write(f"\n## {o['date']}: {o['brand']}, \"{o['title']}\"\n\nBuffer video `{o['asset']}`, cover at {o['thumbnailOffset']/1000:g} s.\n")
        for k,t in (("instagram","Instagram reel"),("linkedin_page","Influnexus LinkedIn page"),("linkedin_personal","Personal LinkedIn")): g.write(f"\n**{t}**\n\n```\n{o[k]}\n```\n")
