import json, sys, urllib.request, os
here=os.path.dirname(os.path.abspath(__file__)); out=[]
for f in sys.argv[1:]:
    body=json.load(open(os.path.join(here,f),encoding='utf-8'))
    req=urllib.request.Request('http://127.0.0.1:8188/prompt',data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
    try: out.append(f+' OK '+urllib.request.urlopen(req,timeout=60).read().decode()[:200])
    except urllib.error.HTTPError as e: out.append(f+' ERROR '+e.read().decode()[:3000])
open(os.path.join(here,'queue_result.txt'),'w').write('\n'.join(out)); print('\n'.join(out))
