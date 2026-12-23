import json,sys
w=json.load(open(sys.argv[1])); OI=json.load(open(sys.argv[2]))
N={n['id']:n for n in w['nodes']}; errs=0
for l in w['links']:
    i,a,ao,b,bi,t=l
    A,B=N[a],N[b]
    if A['outputs'][ao]['type']!=B['inputs'][bi]['type'] and B['inputs'][bi]['type'] not in('*',): print('TYPE',l,A['type'],B['type'],B['inputs'][bi]); errs+=1
    if B['inputs'][bi]['link']!=i or i not in A['outputs'][ao]['links']: print('LINKREF',l); errs+=1
for n in w['nodes']:
    if n['type'] in('MarkdownNote','PrimitiveStringMultiline'): continue
    spec=OI[n['type']]['i']
    for k,v in spec.get('required',{}).items():
        typ=v[0]
        if isinstance(typ,list) or typ in('INT','FLOAT','STRING','BOOLEAN','COMBO'): continue
        inp=[x for x in n['inputs'] if x['name']==k]
        if not inp or inp[0]['link'] is None: print('UNLINKED',n['id'],n['type'],n.get('title'),k); errs+=1
    if n['mode']==0 and all(not o['links'] for o in n.get('outputs',[])) and n['type'] not in('SaveVideo',):
        print('DEAD-END',n['id'],n['type'],n.get('title'))
    # widget count check
    wn=[k for s in('required','optional') for k,v in spec.get(s,{}).items() if isinstance(v[0],list) or v[0] in('INT','FLOAT','STRING','BOOLEAN','COMBO')]
    wv=n.get('widgets_values')
    if wv is not None and isinstance(wv,list) and len(wv)<len(wn) : print('WIDGETS',n['id'],n['type'],wn,wv)
print('errors',errs)
