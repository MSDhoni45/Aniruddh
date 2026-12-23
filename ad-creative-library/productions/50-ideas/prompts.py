import json,sys
A=json.load(open('ideas.json'))
from fixes import OV,EDIT,CLOSE_OV
J=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
CLOSE={"Dior":"Macro of the gown's bodice: hundreds of real dew-wet rose petals, a white-gloved hand placing the last petal",
"Uniqlo":"Macro of the folded sunset-coloured knit square on the shelf, tiny knitted trees visible in the cable pattern",
"Puma":"The sprinter walks away along the orange wall at last light, the puma shadow padding beside them",
"Nivea":"The tiny traveller from the first picture walks happily over a smooth white plain under blue sky",
"Twinings":"Close: the old person smiles over the rim of the cup, only a last thread of steam left, clear sunny London roofs behind"}
L={4:("2 columns by 2 rows","9:16"),6:("3 columns by 2 rows","3:4"),8:("4 columns by 2 rows","1:1"),9:("3 columns by 3 rows","9:16")}
CLOSE.update(CLOSE_OV); R=[]; E=[]
for i,a in enumerate(A,1):
    p=[f"{x['pic']}" for x in a['frames']]
    if len(p)==5:
        assert a['brand'] in CLOSE or print('need',a['brand'])
        p.append(CLOSE.get(a['brand'],'A last quiet close-up of the final moment'))
    g,ar=L[len(p)]
    fr=" ".join(f"Frame {k}: {s}." for k,s in enumerate(p,1))
    pr=(f"A film storyboard contact sheet: exactly {len(p)} vertical 9:16 photoreal film stills in a clean grid of {g}, thin black gaps, read left to right then down. No captions, no numbers, no text outside the pictures, no text overlays. "
     f"All frames are from ONE premium live-action commercial for {a['brand']}, same characters, same wardrobe, same grade, consistent light. Look: {a['look']}. "
     f"Find and use the real, accurate {a['brand']} product and logo. IDEA: {a['idea']} {fr} "
     "Real photography, 35mm film, natural believable light, true textures and correct human hands and faces, not CGI, not illustration, not toy-like, award-winning advertising cinematography.")
    R.append({"index":i,"params":{"model":"auto","use_case":"film_story","aspect_ratio":ar,"resolution":"2k","enable_image_search":True,"thinking_level":"high","prompt":pr}})
    if a['brand'] in OV: E.append(R[-1])
    if a['brand'] in EDIT:
        E.append({"index":i,"params":{"model":"auto","use_case":"edit","aspect_ratio":ar,"resolution":"2k","enable_image_search":True,"thinking_level":"high","medias":[{"value":J[str(i)],"role":"image_references"}],
          "prompt":f"This is a film storyboard contact sheet of {len(p)} photoreal stills in {g}. Return the same contact sheet with the same layout, people, light and all other frames unchanged. {EDIT[a['brand']]} Photoreal, no captions, no numbers."}})
json.dump({"f1":E[:12],"f2":E[12:],"all":R},open(sys.argv[1],'w'),ensure_ascii=False); print(len(E))
