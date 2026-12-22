"""Keep only N pending ComfyUI jobs whose workflow contains a given node type / save prefix.
Usage: python trim_queue.py <save_prefix_substring> <keep>
Only touches pending jobs matching the prefix; everything else in the queue is left alone."""
import json, sys, urllib.request

URL = "http://127.0.0.1:8188"
prefix, keep = sys.argv[1], int(sys.argv[2])

q = json.load(urllib.request.urlopen(URL + "/queue"))
pending = q.get("queue_pending", [])

def save_prefixes(prompt):
    out = []
    for node in prompt.values():
        if isinstance(node, dict) and str(node.get("class_type", "")).startswith("Save"):
            out.append(str(node.get("inputs", {}).get("filename_prefix", "")))
    return out

matches = [item for item in pending if any(prefix in p for p in save_prefixes(item[2]))]
matches.sort(key=lambda item: item[0])  # lowest number runs first
to_delete = [item[1] for item in matches[keep:]]
print(f"pending total: {len(pending)}, matching '{prefix}': {len(matches)}, deleting: {len(to_delete)}")
if to_delete:
    req = urllib.request.Request(URL + "/queue", data=json.dumps({"delete": to_delete}).encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    urllib.request.urlopen(req).read()
q = json.load(urllib.request.urlopen(URL + "/queue"))
print("pending now:", len(q.get("queue_pending", [])))
