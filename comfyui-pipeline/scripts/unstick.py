import urllib.request, json, os
B='http://127.0.0.1:8188'
q=json.load(urllib.request.urlopen(B+'/queue'))
print('running', [x[1] for x in q['queue_running']], 'pending', [x[1] for x in q['queue_pending']])
urllib.request.urlopen(urllib.request.Request(B+'/interrupt',data=b'{}',headers={'Content-Type':'application/json'}))
print('interrupted')
here=os.path.dirname(os.path.abspath(__file__))
body=json.load(open(os.path.join(here,'queue_saeka_keys_v2.json')))
r=urllib.request.urlopen(urllib.request.Request(B+'/prompt',data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})).read().decode()
print('requeued keys v2', r[:120])
