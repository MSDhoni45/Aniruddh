# swap.py key new_asset_id : record an upscaled film in the posting plan (key = f18, coke, ...). Moves the cover time by the cut opening.
import sys,json,os
k,a=sys.argv[1:3];h=os.path.dirname(os.path.abspath(__file__));t=int(json.load(open(h+'/trim.json')).get(k,0)*1000)
f=h+('/../50-ideas/posts.json' if k[1:].isdigit() else '/../2026-12-new-year/posts.json');P=json.load(open(f))
for p in P:
    if ('f%02d'%p['no'] if 'no' in p else p['key'])==k:
        assert not p.get('upscaled'),'already swapped'
        p.update(asset_720=p['asset'],asset=a,thumbnailOffset=max(0,p['thumbnailOffset']-t),upscaled=True);print(k,p['brand'],p['date'],a,p['thumbnailOffset'])
json.dump(P,open(f,'w'),ensure_ascii=False,indent=1)
