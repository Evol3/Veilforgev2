import json, struct, os, sys, collections
D=r'C:\Users\JtMis\Downloads'
names=[f for f in os.listdir(D) if f.endswith('.safetensors') and os.path.getmtime(os.path.join(D,f))>1797770000]
out={}
for f in sorted(names):
    p=os.path.join(D,f)
    with open(p,'rb') as fh:
        n=struct.unpack('<Q',fh.read(8))[0]; h=json.loads(fh.read(n))
    meta=h.pop('__metadata__',{}) or {}
    keys=list(h.keys())
    pre=collections.Counter(k.split('.')[0] for k in keys).most_common(6)
    dt=collections.Counter(v.get('dtype') for v in h.values()).most_common(4)
    sample=keys[:6]+keys[-3:]
    lora=sum(1 for k in keys if 'lora' in k.lower() or 'lokr' in k.lower() or '.alpha' in k)
    m={k:(str(v)[:300]) for k,v in meta.items() if k in ('ss_base_model_version','ss_network_module','ss_network_dim','ss_network_alpha','modelspec.architecture','modelspec.title','modelspec.description','base_model','format','ss_output_name','ss_training_comment','_quantization_metadata','quantization','ss_sd_model_name','modelspec.trigger_phrase','ss_tag_frequency')}
    out[f]={"GB":round(os.path.getsize(p)/1e9,2),"tensors":len(keys),"lora_keys":lora,"prefixes":pre,"dtypes":dt,"sample":sample,"meta":m,"meta_keys":list(meta.keys())[:30]}
json.dump(out,open(r'C:\Users\JtMis\Documents\ComfyUI\inspect_models.json','w'),indent=1)
print('done',len(out))
