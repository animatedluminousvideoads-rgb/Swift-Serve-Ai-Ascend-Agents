import re,sys,glob,json,os
rows=[]
for f in sorted(glob.glob(os.path.join(sys.argv[1],'*.md'))):
    t=open(f).read()
    g=lambda k:(re.search(r'^- '+k+r': (.*)$',t,re.M) or [None,None])[1]
    plat=re.findall(r'^- (TikTok|Instagram|X|YouTube|Facebook|Snapchat)[^:]*: (.*)$',t,re.M)
    caps=[]
    for p,s in plat:
        m=re.search(r'max payout \$([\d,.]+)',s); mn=re.search(r'min payout \$([\d,.]+)',s)
        caps.append((p, mn.group(1) if mn else None, m.group(1) if m else None, s.split(';')[0]))
    left=g(r'Budget left \(estimate\)')
    rows.append(dict(id=os.path.basename(f)[:-3],name=g('Campaign'),brand=g('Brand'),status=g('Status'),model=g('Payout model'),rate=g('Rate'),platforms=g('Platforms'),budget=g('Budget'),left=left.split('.')[0]+'.'+left.split('.')[1][:2] if left else None,launched=g('Launched'),deadline=g('Ends') or g('Deadline'),updated=(re.search(r'^Updated: (.*)$',t,re.M) or [0,None])[1],caps=caps))
json.dump(rows,open(sys.argv[2],'w'),indent=1)
for r in rows:
    print(f"{r['status'][:16]:16} | {r['name'][:45]:45} | {r['rate'][:28]:28} | left {r['left']} of {r['budget']} | {r['platforms']} | caps {[(c[0],c[1],c[2]) for c in r['caps']]}")
