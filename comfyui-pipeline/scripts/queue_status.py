import json, urllib.request
q=json.load(urllib.request.urlopen('http://127.0.0.1:8188/queue'))
r=[(x[1][:8], x[3].get('client_id') if len(x)>3 and isinstance(x[3],dict) else '') for x in q['queue_running']]
p=[(x[1][:8], x[3].get('client_id') if len(x)>3 and isinstance(x[3],dict) else '') for x in q['queue_pending']]
open(r'C:\Users\JtMis\Documents\ComfyUI\queue_now.txt','w').write(json.dumps({"running":r,"pending":p}))
print('running',r,'pending',p)
