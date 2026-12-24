"""Builds posts.json and POSTS.md: one film a day from 25 December 2026 on three accounts."""
import json, datetime as dt, re
A = json.load(open('/tmp/claude-0/s/183770174790/scratchpad/assets50.json')) if __import__('os').path.exists('/tmp/claude-0/s/183770174790/scratchpad/assets50.json') else None
OLD = {p['no']: p for p in json.load(open('posts.json'))} if A is None else {}
# no | instagram | linkedin vanity | id | exact page name | cover seconds | category tags | what happens | craft note | question
D = """
1|ikea|ikea|2743|IKEA|0.9|#HomeDesign #Furniture|a whole house arrives in one flat box, and the village builds it together with a very large Allen key|One familiar object, made far too big, explains the idea before anyone moves.|What is the most ambitious thing you have built from a flat box?
2|lego|lego-group|3724|the LEGO Group|4.6|#Parenting #ParentLife|a parent crosses a dark living room full of bricks in a full bomb suit, just to say goodnight|It is shot like a thriller and nobody winks at the camera. That is why it is funny.|Have you ever stepped on one in the dark?
3|sony|sony|1252|Sony|7.9|#Headphones #NoiseCancelling|city noise turns into pigeons sitting all over one tired commuter, until one tap sends them away|You cannot film silence. You can film noise leaving.|What would your city's noise look like?
4|googlemaps|google|1441|Google|8.7|#GoogleMaps #Lisbon|the blue dot rolls out of the phone and walks somebody home through a wet city at night|The smallest thing on the screen became the main character.|Which app icon would you give a life of its own?
5|rolex|rolex|9809|ROLEX|5.9|#Watches #LuxuryWatches|a lighthouse beam sweeps a stormy sea like a second hand, and the rocks around it mark the hours|The watch dial is hidden in the landscape for half the film.|At which second did you see the dial?
6|dior|christian-dior-couture|17577|Christian Dior Couture|6.2|#HauteCouture #FashionFilm|a formal garden, seen from above, is a dress, and the wind lifts the petals off to wear it|Go high enough and a garden becomes a pattern.|Which place would you turn into a dress?
7|hermes|hermes-group|2999687|Hermès|10.9|#LuxuryBrands #Paris|an orange ribbon jumps off its spool as a horse, gallops across Paris and ties itself around a box|One material carries the whole story, from the first frame to the bow.|What would your favourite gift box turn into?
8|louisvuitton|louis-vuitton|5790|Louis Vuitton|4.8|#LuxuryTravel #TravelFilm|the camera falls through one trunk after another, and every lining opens on a new country|It is built as one single move, so there is never a good moment to look away.|Which trunk would you climb into?
9|adidas|adidas|3748|adidas|7.5|#Running #Sportswear|three stripes peel off a zebra crossing and chase a runner through the city until they land on the sleeve|The logo was already on the street. We only let it move.|Where else have you seen three stripes?
10|puma|puma|165597|PUMA Group|9.2|#TrackAndField #Running|a sprinter's shadow becomes a puma, and it is faster|The brand's animal is never shown. Only its shadow is.|Who is your shadow racing?
11|thenorthface|the-north-face|4667|The North Face|11.9|#Mountaineering #Outdoors|a serious mountain expedition reaches its goal: the top shelf of the frozen food aisle|The climbers never admit that they are in a supermarket.|What is your coldest everyday expedition?
12|uniqlo|uniqlo|66256|UNIQLO|13.2|#JapaneseDesign #Fashion|a shop assistant folds up the rain, the snow and a sunset, and puts them neatly on the shelf|A small, careful gesture makes an impossible thing look normal.|Which season would you fold first?
13|porsche|porsche-ag|3823740|Porsche AG|10.9|#ClassicCars #CarDesign|a wave, a dune, a sleeping cat, a whale, a swan and a sunrise all share one curve|The car waits until second ten on purpose. The film is a riddle first.|When did you guess it?
14|ferrari|ferrari|7050|Ferrari|13.8|#Supercars #Italy|a tower in Pisa stands perfectly straight, until something red drives past|A joke about engineering, told by a building.|What has made you turn your head like that?
15|toyotausa|toyota|2109|Toyota Motor Corporation|10.7|#Hilux #PickupTruck|archaeologists of the future dig up an old pickup, turn the key, and it starts|It is told like a documentary, so the last sound becomes the punchline.|What do you own that would still start?
16|volvocars|volvocars|16162330|Volvo Cars|6.2|#CarSafety #SeatBelt|a wedding cake, a snowman, a goldfish and a very good dog all wear their seat belts|One locked shot, repeated. The change of passenger does the work.|Who is the most precious passenger you have driven?
17|amul_india||||7.5|#Butter #Paratha #IndianAds|four tiny children go sledging down a hot paratha on a block of butter|Food filmed as a mountain. Steam becomes weather.|Butter on paratha: how much is too much?
18|fevicolkajod|pidilite-industries|462974|Pidilite Industries Limited|9.0|#GullyCricket #IndianAds|a boy glues the setting sun in place so that the beach cricket match never has to end|The product solves a problem that only a child would think of.|Which evening would you have glued in place?
19|tajhotels|the-indian-hotels-company-limited|258757|The Indian Hotels Company Limited (IHCL)|11.4|#Mumbai #Hospitality|a hotel doorman opens one umbrella, and it keeps growing until the whole wet city is dry|Hospitality is hard to film, so we made it bigger and bigger.|Who has held an umbrella for you?
20|boat.nirvana|boat-lifestyle|13356517|boAt Lifestyle|9.2|#Mumbai #Earbuds #IndianAds|a city skyline becomes an equaliser and the towers jump with the bass|The tower lights follow the film's real soundtrack.|Which song should the skyline play next?
21|swiggyindia|swiggy-instamart|105331067|Instamart|2.8|#Dosa #IndianFood #IndianAds|someone flips a dosa, remembers the chutney, orders it, and the dosa is still in the air when it arrives. (A joke, not a delivery promise)|The whole film lives inside one flip.|What do you always forget to buy?
22|mahindra_auto||||10.6|#Offroad #Wildlife #IndianAds|two wildlife photographers whisper in the grass as a rare animal comes to drink. It has four wheels|We kept every rule of a nature documentary and changed only the animal.|What is the rarest thing you have spotted in the wild?
23|haldirams_nagpur||||17.5|#Bhujia #IndianFamily #IndianAds|a grandfather opens one packet of bhujia as quietly as he can. The entire family wakes up|Every home knows this sound, so the joke needs no words.|Who hears the packet first in your house?
24|jaipurrugs|jaipur-rugs-group|946882|Jaipur Rugs|19.3|#Handmade #Rajasthan #Craft|a weaver ties one blue knot and water returns to the desert. Knot by knot, a garden grows|The rug and the land are made by the same hands at the same moment.|What is the most patient thing you have made by hand?
25|playstation|sony-interactive-entertainment-llc|36065|Sony Interactive Entertainment|11.9|#Gaming #Gamers|two neighbours play each other using the windows of whole apartment blocks as the screen|One dark building is the best screen in the city.|Which game would you play on a building?
26|netflix|netflix|165158|Netflix|8.3|#MovieNight #Streaming|a viewer falls asleep, and a knight, a detective and an astronaut climb out of the TV to tuck them in|The scariest characters get the softest job.|Which character would you want to tuck you in?
27|spotify|spotify|207470|Spotify|13.0|#Music #MusicLovers|a quiet night train, and every carriage door opens on a different song|It is planned as one walk forward, so each door is a cut you can feel.|Which carriage are you in?
28|whatsapp|whatsapp-|289891|WhatsApp|17.5|#LongDistance #Family|two grey birds carry a grandfather's voice note across the sea, and turn blue when it is heard|Two small ticks have become a feeling. We gave them wings.|Whose voice note do you keep?
29|singaporeair|singapore-airlines|1887052|Singapore Airlines|13.2|#Travel #Aviation|one seat, one window, and every time the shade goes up there is a new season outside|The camera stays still. The world does the travelling.|Which window would you stay at?
30|burgerking|burger-king|162835|Burger King|13.8|#Burgers #Fantasy|knights climb a mountain to face a dragon, and ask politely for flame-grilled burgers|It is a fantasy epic with a very small request.|What would you climb a mountain to eat?
31|heinz|the-kraft-heinz-company|164197|Kraft Heinz|13.8|#Ketchup #Western|a stranger in a white suit walks into town with a hot dog, and the whole street holds its breath|A showdown needs something to lose. Here it is a clean suit.|White shirt, ketchup: do you take the risk?
32|oreo|mondelezinternational|1511|Mondelēz International|5.9|#Cookies #Nostalgia|a boy twists one cookie, and everything round in town twists open too|Once you know the rule, you start guessing what opens next.|What would you twist open first?
33|kitkat||||15.7|#TakeABreak #Statues|a snap in the park, and every statue in the city finally sits down|Everyone in the film is made of stone, and they are the ones who are tired.|Which statue near you deserves a break?
34|dyson|dyson|8356|Dyson|6.5|#HairCare #ProductDesign|a woman walks a small tornado on a lead, takes it home, and dries her hair with it|Air is invisible, so we gave it the manners of a dog.|What would you name it?
35|samsung|samsung-electronics|1753|Samsung Electronics|6.5|#Foldable #Smartphone|a man moving house folds the piano, the sofa and the bike, and puts them all in his pocket|The product's gesture became the rule for the whole room.|What would you fold up and take with you?
36|canonusa|canonusa|233506|Canon USA|13.7|#WildlifePhotography #Photography|a photographer sits so still that the seasons change and a bird builds a nest on the hat|One frame, a whole year, and a single shot at the end.|What is the longest you have waited for a photo?
37|niveausa|beiersdorf|162679|Beiersdorf|10.3|#SkinCare #WinterSkin|a traveller crosses a cracked desert as snow arrives, and the desert turns out to be a hand|The scale stays secret for as long as possible.|When did you realise where we were?
38|pampersus|procter-and-gamble|1116|Procter & Gamble|19.0|#NewParents #Parenting|a family runs bedtime like a Moon landing, with grandparents at mission control|Real parents already whisper like this. We only added the headsets.|What was your most careful landing?
39|dhl_global|dhl|1355|DHL|2.4|#Logistics #Delivery|one yellow box passes from hand to hand around the world and never touches the ground|The box is the only thing that stays the same in every shot.|What is the furthest a parcel has travelled to reach you?
40|mastercard|mastercard|3015|Mastercard|6.7|#Seaside #Grandparents|a grandmother and a child find the seaside closed, and one tap wakes it up again|Grey first, then gold. The colour does the talking.|Which closed place would you switch back on?
41|michelin|michelin|4101|Michelin|13.8|#WinterDriving #Tyres|a frozen town square becomes a ballet: everybody slides, and one small car stops for a duck|Good grip only looks interesting when everyone else has none.|Have you ever danced like this in winter?
42|fabercastellglobal|faber-castell-ag|7213644|Faber-Castell Group|6.7|#Drawing #ArtForKids|a girl draws a dog in red pencil, and it follows her home along the walls of the city|The dog only exists where there is something to be drawn on. That one rule wrote the story.|What did you draw that you wish had come alive?
43|barilla|barilla-group|162647|Barilla Group|11.9|#Pasta #ItalianFood|a conductor leads an orchestra playing instruments made of pasta, until dinner is ready|It opens and closes in a kitchen, so the concert is what cooking feels like.|Which pasta gets the solo?
44|mysamsonite|samsonite|165833|Samsonite|7.9|#AirportLife #Travel|the baggage belt becomes a racetrack, and the whole hall is cheering for one suitcase|Everybody has stood there silently hoping. We added the crowd.|Does your bag ever come first?
45|rayban|ray-ban|20499428|Ray-Ban|5.9|#Sunglasses #Style|every time the glasses slide down, so does the sun|One gesture, one consequence. Repeat until night.|What time is it when you take yours off?
46|bateelgourmet|bateel-international-llc_2|848183|Bateel International|13.2|#Dates #GourmetGifts #Dubai|a perfect heist: lasers, a vault, diamonds everywhere, and the thieves leave with the dates|A heist film is a promise. We changed only the treasure.|What would you leave the diamonds for?
47|jumeirah|jumeirah|8237|Jumeirah|15.7|#Dubai #LuxuryHotels|a Dubai landmark lifts its anchor at dusk and sails out for the evening|People have always said the building looks like a sail. So we let it go.|Where should it sail first?
48|havaianas|alpargatas|20484389|Alpargatas S.A.|0.8|#BeachLife #Summer|a person walks through a frozen city in flip-flops, and every footprint turns to warm sand|The product changes the world one step at a time.|Which street needs a beach?
49|djiglobal|dji|2630048|DJI|19.3|#Drone #DronePhotography|a child loses a red balloon, and a small drone flies across the city to bring it back|One red dot in a grey sky gives the eye something to hope for.|What did you lose to the sky as a child?
50|twiningsuk|twinings|16487|Twinings|7.9|#TeaTime #London|steam from one cup slips out of a window, rolls down the roofs and becomes the London fog|A small domestic thing explains a very big one.|Tea first, or fog first?
""".strip().split('\n')
CAP = {int(m[0]): (m[1].strip(), m[2].strip(), m[3].split()[0]) for m in re.findall(r'^\| (\d+) \| ([^|]+)\| ([^|]+)\| ([^|]+)\|', open('captions.md').read(), re.M)}
ORDER = [18,2,21,30,34,31,17,1,45,49, 23,13,3,38,33,10,20,46,26,5, 22,25,50,41,42,29,8,16,27,44, 19,7,36,15,28,35,43,11,24,40, 32,9,12,47,37,48,4,14,6,39]
assert sorted(ORDER) == list(range(1, 51))
IG = ['21:00', '10:00', '20:45', '17:30', '21:15', '11:00', '20:30']
PG = ['10:30', '11:15', '17:15', '10:45', '11:45', '17:30', '10:15']
ME = ['09:15', '17:45', '08:45', '18:15', '09:30', '10:15', '17:15']
UN = 'Unofficial concept film, made with AI by Influnexus. Not commissioned by or affiliated with the brand.'
rows = {int(l.split('|')[0]): l.split('|') for l in D}
def up(s): return s[0].upper() + s[1:]
out = []
for i, n in enumerate(ORDER):
    _, ig, van, oid, pname, cov, tags, what, craft, q = rows[n]
    brand, line, btag = CAP[n]
    day = dt.date(2026, 12, 25) + dt.timedelta(i)
    who = '@' + ig if ig else brand
    page = pname or brand
    line = line.split(' (It')[0]
    ann = dict(id=oid, link='https://www.linkedin.com/company/' + van, entity='urn:li:organization:' + oid, vanityName=van, localizedName=pname, start=0, length=len(pname)) if oid else None
    ltags = f'{btag} #BrandFilm #AIFilmmaking #Advertising #CreativeDirection'
    aside = ' (It is a joke, not a delivery promise.)' if n == 21 else ''
    w = what.replace('. (A joke, not a delivery promise)', '')
    asset = A[[k for k in A if k.startswith('%02d-' % n)][0]] if A else OLD[n]['asset']
    t = lambda pool: f'{day}T{pool[i % 7]}:00+05:30'
    h, m = map(int, IG[i % 7].split(':')); s = h * 60 + m + 30
    out.append(dict(no=n, date=str(day), brand=brand, asset=asset, thumbnailOffset=int(float(cov) * 1000), instagram_handle=ig or None,
        reel_at=t(IG), story_at=f'{day}T{s//60:02d}:{s%60:02d}:00+05:30', page_at=t(PG), personal_at=t(ME), annotation=ann,
        instagram=f'{line}\n\n{q}{aside}\n\nAn imagined film for {who}.\n\n{UN}\n\nHave a brand that deserves one unforgettable image? DM @influnexus.\n\n{btag} {tags} #AIFilm #ConceptAd #Reels',
        story=f'{line} An imagined film for {who}.',
        linkedin_page=f'{page}, we imagined a film for {"you" if page == brand else brand}: {w}.{aside}\n\n{craft}\n\nNo dialogue. No text added on screen.\n\n{UN}\n\nHave a brand that deserves one unforgettable image? Send us a message.\n\n{ltags}',
        linkedin_personal=f'{page}, this one started with a single line: "{line}"\n\n{up(w)}.{aside}\n\n{craft}\n\n{q}\n\n{UN}\n\n{ltags}',
        posted=dict(OLD.get(n, {}).get('posted', {}))))
json.dump(out, open('posts.json', 'w'), indent=1, ensure_ascii=False)
with open('POSTS.md', 'w') as f:
    f.write('# Posting plan for the 50 films (approved by the creator, 24 December 2026)\n\nOne film a day, 25 December 2026 to 12 February 2027, on Influnexus Instagram (reel and story), the Influnexus LinkedIn page and the creator\'s LinkedIn. Times are IST. Texts, tags and Buffer asset ids are in `posts.json`; Buffer is the record of what is booked.\n\n| Date | No | Brand | Reel | Story | LinkedIn page | Own LinkedIn | Instagram tag | LinkedIn tag |\n|---|---|---|---|---|---|---|---|---|\n')
    for p in out: f.write(f"| {p['date']} | {p['no']} | {p['brand']} | {p['reel_at'][11:16]} | {p['story_at'][11:16]} | {p['page_at'][11:16]} | {p['personal_at'][11:16]} | {'@'+p['instagram_handle'] if p['instagram_handle'] else 'none confirmed'} | {p['annotation']['localizedName'] if p['annotation'] else 'none confirmed'} |\n")
print(len(out), out[-1]['date'], max(len(p['instagram']) for p in out))
for p in out[:3]: print('\n=====', p['instagram'], '\n--', p['linkedin_page'], '\n--', p['linkedin_personal'])
