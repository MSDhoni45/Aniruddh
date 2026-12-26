# setfilm.py KEY ASSET THUMB_MS : put an audit-corrected film into the posting plan (keeps the older asset id)
import sys,json,os
h=os.path.dirname(os.path.abspath(__file__))+'/../';a=sys.argv[1:]
for k,i,t in zip(a[::3],a[1::3],a[2::3]):
    f=h+('50-ideas' if k[1:].isdigit() else '2026-12-new-year')+'/posts.json';P=json.load(open(f));L=P if isinstance(P,list) else P['posts']
    p=[x for x in L if ('f%02d'%x['no'] if 'no' in x else x['key'])==k][0]
    p.setdefault('asset_before_audit',p['asset']);p.update(asset=i,thumbnailOffset=int(t),audit_fixed=True)
    json.dump(P,open(f,'w'),ensure_ascii=False,indent=1);print(k,p['brand'],p['date'],i,t)
