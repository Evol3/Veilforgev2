import urllib.request, json
# stop only the running ult_x_7k job (leave everything else in the queue)
q=json.load(urllib.request.urlopen('http://127.0.0.1:8188/queue'))
run=[x[1] for x in q.get('queue_running',[])]
print('running:',run)
for pid in run:
    if pid.startswith('928c675d'):
        urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8188/interrupt',data=json.dumps({"prompt_id":pid}).encode(),headers={'Content-Type':'application/json'}))
        print('interrupted ult',pid)
pend=[x[1] for x in q.get('queue_pending',[]) if x[1].startswith('928c675d')]
if pend:
    urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8188/queue',data=json.dumps({"delete":pend}).encode(),headers={'Content-Type':'application/json'})); print('removed pending ult',pend)
