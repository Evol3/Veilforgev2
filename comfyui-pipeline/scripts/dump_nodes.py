import json, urllib.request, os
URL = "http://127.0.0.1:8188"
want = ["TextEncodeMOSSImageEdit", "EmptyFlux2LatentImage", "MiniMaxH3ImageToVideo", "MiniMaxH3ReferenceToVideo",
        "MiniMaxH3AddGuide", "LoraLoader", "KSampler", "ImageScaleToTotalPixels", "CLIPLoader"]
info = json.load(urllib.request.urlopen(URL + "/object_info"))
out = {k: info.get(k) for k in want}
out["_h3_nodes"] = sorted(k for k in info if "MiniMax" in k or "H3" in k)
p = os.path.join(os.environ["USERPROFILE"], "Documents", "ComfyUI", "node_info.json")
json.dump(out, open(p, "w"), indent=1)
print("wrote", p)
