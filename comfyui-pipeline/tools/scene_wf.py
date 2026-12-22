"""Build a Veilforge all-in-one Bleach-cut scene workflow (UI + API) from a scene dict."""
import json, importlib.util, sys
import os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
# node list dumped from the running ComfyUI (see HANDOFF.md 'Refresh the node list')
OI=json.load(open(os.environ.get('VF_OBJECT_INFO', os.path.join(os.path.expanduser('~'),'Documents','ComfyUI','object_info_all.json'))))
s=importlib.util.spec_from_file_location('r',os.path.join(ROOT,'veilforge_run.py')); R=importlib.util.module_from_spec(s); sys.argv=['x']; s.loader.exec_module(R)
PRIM={'INT','FLOAT','STRING','BOOLEAN','COMBO','COMFY_DYNAMICCOMBO_V3'}
CTRL={('KSampler','seed'),('RandomNoise','noise_seed'),('PrimitiveInt','value')}
def frames(sec): n=max(5,round(sec*24)); return n+(5-n%17)%17

def build(name, ch, sc, turbo=False):
    nodes=[];links=[];L=[0];ids={}
    def node(key,typ,pos,widgets=None,title=None,color=None,mode=0,size=None,grow=None):
        i=OI[typ]['i'] or {}; ins=[]
        for sect in ('required','optional'):
            for nm,spec in (i.get(sect) or {}).items():
                t=spec[0]; t='COMBO' if isinstance(t,list) else t
                if t=='COMFY_AUTOGROW_V3':
                    ins.append({"name":nm,"type":t,"link":None})
                    for g,gt in (grow or []): ins.append({"localized_name":g.split('.')[-1],"name":g,"type":gt,"link":None,"shape":7})
                    continue
                e={"localized_name":nm,"name":nm,"type":t,"link":None}
                if t in PRIM: e["widget"]={"name":nm}
                if sect=='optional': e["shape"]=7
                ins.append(e)
        outs=[{"localized_name":n,"name":n,"type":t,"links":[]} for t,n in zip(OI[typ]['o'],OI[typ]['on'])]
        nid=len(nodes)+1; ids[key]=nid
        n={"id":nid,"type":typ,"pos":pos,"size":size or [320,120],"flags":{},"order":nid,"mode":mode,
           "inputs":ins,"outputs":outs,"properties":{"cnr_id":"comfy-core","Node name for S&R":typ}}
        if widgets is not None: n["widgets_values"]=widgets
        if title: n["title"]=title
        if color: n["color"],n["bgcolor"]=color
        nodes.append(n)
    def N(k): return nodes[ids[k]-1]
    def link(a,ao,b,bname):
        A=N(a);B=N(b); L[0]+=1
        bi=[x["name"] for x in B["inputs"]].index(bname)
        A["outputs"][ao]["links"].append(L[0]); B["inputs"][bi]["link"]=L[0]
        links.append([L[0],A["id"],ao,B["id"],bi,A["outputs"][ao]["type"]])
    def note(pos,size,text,title):
        nid=len(nodes)+1; nodes.append({"id":nid,"type":"MarkdownNote","pos":pos,"size":size,"flags":{},"order":0,"mode":0,
          "inputs":[],"outputs":[],"properties":{},"widgets_values":[text],"title":title,"color":"#432","bgcolor":"#653"})
    G=("#232","#353");B=("#223","#335");Y=("#432","#653");PU=("#323","#535");RD=("#322","#533")
    keys=sc["keys"]; K=len(keys); S=K-1; segs=sc["segs"]; holds=sc["holds"]
    # models
    x=0
    node('m_un','UNETLoader',[x,0],["moss_image_sft_int8_convrot.safetensors","default"],"MOSS model")
    node('m_cl','CLIPLoader',[x,140],["qwen3.5_9b_w4a8_gptq.safetensors","moss_image","default"],"MOSS text model")
    node('m_va','VAELoader',[x,300],["flux2-vae_small.safetensors"],"MOSS VAE")
    node('m_lo','LoraLoader',[x,420],["MossMythD4rkL1nes.safetensors",1,1],"MossMyth style (keep 1.0)")
    node('h_un','UNETLoader',[x,620],["minimax_h3_fl2va_pruned_int8_convrot.safetensors","default"],"H3 model (first+last frame)")
    node('h_lo','LoraLoaderModelOnly',[x,760],["minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors",1],"TURBO - bypassed = full quality (Ctrl+B for drafts)",PU,mode=0 if turbo else 4)
    node('h_cl','CLIPLoader',[x,900],["qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors","minimax","default"],"H3 text model")
    node('h_vv','VAELoader',[x,1060],["minimax_h3_video_vae_int8_convrot.safetensors"],"H3 video VAE")
    node('h_av','VAELoader',[x,1180],["minimax_h3_audio_vae_fp32.safetensors"],"H3 audio VAE")
    link('m_un',0,'m_lo','model'); link('m_cl',0,'m_lo','clip'); link('h_un',0,'h_lo','model')
    # scene settings
    x=420
    node('seed_k','PrimitiveInt',[x,0],[sc.get("key_seed",7101),"fixed"],"Key seed (same framing for every key)",B)
    node('seed_v','PrimitiveInt',[x,110],[8100,"fixed"],"Animation seed",B)
    node('steps','PrimitiveInt',[x,220],[8 if turbo else 20,"fixed"],"Animation steps: 20 full | 8 with TURBO",B)
    node('ref','LoadImage',[x,330],[ch["ref_image"],"image"],"Character ref (socket only, strength 0)",size=[320,300])
    node('char','PrimitiveStringMultiline',[x,670],["masterpiece, best quality, highres, absurdres, newest,\nsingle image, "+ch["tags"]+"\n"+sc["camera"]],"CHARACTER + CAMERA (same for all keys)",G,size=[460,260])
    node('style','PrimitiveStringMultiline',[x,970],["\n".join([ch["h3_style"],ch["h3_character"]])],"ANIMATION STYLE (same for all moves)",G,size=[460,200])
    node('neg','TextEncodeMOSSImageEdit',[x,1210],[ch["negative"],"ai-toolkit",0.0],"Negative",size=[460,200],grow=[("images.image_0","IMAGE")])
    node('lat','EmptyFlux2LatentImage',[x,1450],[1344,768,1],"Key size 1344x768")
    node('sched','BasicScheduler',[x,1590],["simple",20,1])
    node('ksel','KSamplerSelect',[x,1750],["res_multistep"])
    node('noise','RandomNoise',[x,1850],[8100,"fixed"])
    node('tail','PrimitiveStringMultiline',[x,1970],[R.H3_TIME+"\nAudio: "+ch["h3_audio"]],"Animation timing + sound notes",size=[460,140])
    link('m_lo',1,'neg','clip'); link('ref',0,'neg','images.image_0')
    link('h_lo',0,'sched','model'); link('steps',0,'sched','steps'); link('seed_v',0,'noise','noise_seed')
    # keys
    x0=940
    for k,kd in enumerate(keys):
        y=k*620; mine=bool(kd.get("file"))
        node(f'pose{k}','PrimitiveStringMultiline',[x0,y],[kd["pose"]],f"KEY {k} POSE"+(" (new in-between key)" if kd.get("mid") else ""),G,size=[420,180])
        node(f'pj{k}','StringConcatenate',[x0,y+210],["","","\n"],size=[300,100])
        node(f'pos{k}','TextEncodeMOSSImageEdit',[x0,y+340],["","ai-toolkit",0.0],size=[300,140],grow=[("images.image_0","IMAGE")])
        node(f'ks{k}','KSampler',[x0+460,y],[7101,"fixed",25,2.5,"er_sde","simple",1],f"Draw key {k}",size=[300,262])
        node(f'dec{k}','VAEDecode',[x0+460,y+300],None,size=[220,50])
        node(f'pick{k}','LoadImage',[x0+800,y],[kd.get("file") or sc["fallback_file"],"image"],f"MY KEY {k}",Y,size=[320,330])
        node(f'sw{k}','ComfySwitchNode',[x0+800,y+380],[mine],f"KEY {k}: true = use MY KEY | false = draw it",RD,size=[300,100])
        node(f'save{k}','SaveImage',[x0+1160,y],[f"veilforge/scenes/{name}_key{k}"],f"Key {k} used",size=[360,300])
        link('char',0,f'pj{k}','string_a'); link(f'pose{k}',0,f'pj{k}','string_b')
        link('m_lo',1,f'pos{k}','clip'); link(f'pj{k}',0,f'pos{k}','prompt'); link('ref',0,f'pos{k}','images.image_0')
        link('m_lo',0,f'ks{k}','model'); link('seed_k',0,f'ks{k}','seed'); link(f'pos{k}',0,f'ks{k}','positive'); link('neg',0,f'ks{k}','negative'); link('lat',0,f'ks{k}','latent_image')
        link(f'ks{k}',0,f'dec{k}','samples'); link('m_va',0,f'dec{k}','vae')
        link(f'dec{k}',0,f'sw{k}','on_false'); link(f'pick{k}',0,f'sw{k}','on_true')
        link(f'sw{k}',0,f'save{k}','images')
    # moves
    x1=2620
    for j in range(S):
        y=j*620
        node(f'shot{j}','PrimitiveStringMultiline',[x1,y],["SHOT: "+segs[j][1]],f"MOVE {j}: key {j} -> key {j+1}",G,size=[440,180])
        node(f'sj{j}','StringConcatenate',[x1,y+210],["","","\n"],size=[300,100])
        node(f'sj2{j}','StringConcatenate',[x1,y+340],["","","\n"],size=[300,100])
        node(f'h3{j}','MiniMaxH3ImageToVideo',[x1+480,y],["",1344,768,frames(segs[j][0])],f"Move {j} | length 22 fast, 39 slow",size=[360,300])
        node(f'gd{j}','BasicGuider',[x1+480,y+340],None,size=[240,60])
        node(f'sm{j}','SamplerCustomAdvanced',[x1+880,y],None,size=[260,200])
        node(f'vd{j}','VAEDecode',[x1+880,y+240],None,size=[220,50])
        node(f'ad{j}','VAEDecodeAudio',[x1+880,y+320],None,size=[220,50])
        link('style',0,f'sj{j}','string_a'); link(f'shot{j}',0,f'sj{j}','string_b')
        link(f'sj{j}',0,f'sj2{j}','string_a'); link('tail',0,f'sj2{j}','string_b')
        link('h_cl',0,f'h3{j}','clip'); link('h_vv',0,f'h3{j}','vae'); link(f'sw{j}',0,f'h3{j}','first_frame'); link(f'sw{j+1}',0,f'h3{j}','last_frame'); link(f'sj2{j}',0,f'h3{j}','prompt')
        link('h_lo',0,f'gd{j}','model'); link(f'h3{j}',0,f'gd{j}','conditioning')
        link('noise',0,f'sm{j}','noise'); link(f'gd{j}',0,f'sm{j}','guider'); link('ksel',0,f'sm{j}','sampler'); link('sched',0,f'sm{j}','sigmas'); link(f'h3{j}',1,f'sm{j}','latent_image')
        link(f'sm{j}',0,f'vd{j}','samples'); link('h_vv',0,f'vd{j}','vae'); link(f'sm{j}',0,f'ad{j}','samples'); link('h_av',0,f'ad{j}','vae')
    # timing
    x2=3800
    for k in range(K):
        y=k*420
        node(f'hold{k}','PrimitiveInt',[x2,y],[max(1,holds[k]),"fixed"],f"HOLD key {k} (frames, 24 = 1 s)",B,size=[300,80])
        node(f'rep{k}','RepeatImageBatch',[x2+340,y],[1],size=[260,80])
        node(f'sec{k}','ComfyMathExpression',[x2,y+120],["a / 24"],size=[300,110],grow=[("values.a","FLOAT,INT,BOOLEAN")])
        node(f'sil{k}','EmptyAudio',[x2+340,y+120],[1.0,44100,2],size=[260,110])
        link(f'sw{k}',0,f'rep{k}','image'); link(f'hold{k}',0,f'rep{k}','amount')
        link(f'hold{k}',0,f'sec{k}','values.a'); link(f'sec{k}',0,f'sil{k}','duration')
    for j in range(1,S):
        node(f'trim{j}','ImageFromBatch',[x2+660,j*200],[1,4096],f"drop repeated first frame (move {j})",size=[300,100])
        link(f'vd{j}',0,f'trim{j}','image')
    pic=[('rep0',0)]; snd=[('sil0',0)]
    for j in range(S):
        pic.append((f'vd{j}' if j==0 else f'trim{j}',0)); snd.append((f'ad{j}',0))
        pic.append((f'rep{j+1}',0)); snd.append((f'sil{j+1}',0))
    xa=x2+1020; prev=pic[0]; preva=snd[0]
    for n_,(p,a) in enumerate(zip(pic[1:],snd[1:])):
        node(f'ib{n_}','ImageBatch',[xa,n_*130],None,size=[220,60]); link(prev[0],prev[1],f'ib{n_}','image1'); link(p[0],p[1],f'ib{n_}','image2'); prev=(f'ib{n_}',0)
        node(f'ac{n_}','AudioConcat',[xa+260,n_*130],["after"],size=[240,80]); link(preva[0],preva[1],f'ac{n_}','audio1'); link(a[0],a[1],f'ac{n_}','audio2'); preva=(f'ac{n_}',0)
    # ambience bed under everything (so held keys are never dead silent)
    xb=xa+560
    node('amb','LoadAudio',[xb,1200],[sc.get("ambience","veilforge_ambience_wind_night.wav"),None,""],"AMBIENCE (wind/room tone, loops under the whole scene)",Y,size=[320,140])
    node('ambvol','AudioAdjustVolume',[xb,1380],[sc.get("ambience_db",-4)],"Ambience volume (dB, -100 = off)",B,size=[300,80])
    node('ambmix','AudioMerge',[xb,1490],["add"],size=[240,80])
    link('amb',0,'ambvol','audio'); link(preva[0],preva[1],'ambmix','audio1'); link('ambvol',0,'ambmix','audio2')
    preva=('ambmix',0)
    # sound
    v=sc.get("voice_line"); x3=xa+560
    node('bedvol','AudioAdjustVolume',[x3,0],[-8],"Sound effects volume (dB) under the voice",B,size=[300,80])
    node('voice','LoadAudio',[x3,120],[(v or {}).get("file","saeka_shot02_whisper.wav"),None,""],"VOICE LINE (upload any wav)",Y,size=[320,140])
    node('vstart','PrimitiveFloat',[x3,300],[(v or {}).get("start",3.0)],"Voice starts at (seconds)",B,size=[300,80])
    node('vpad','EmptyAudio',[x3,410],[3.0,44100,2],size=[280,110])
    node('vcat','AudioConcat',[x3,560],["after"],size=[240,80])
    node('vvol','AudioAdjustVolume',[x3,670],[2],"Voice volume (dB)",size=[280,80])
    node('mix','AudioMerge',[x3,780],["add"],size=[240,80])
    node('vsw','ComfySwitchNode',[x3,890],[bool(v)],"ADD VOICE?  true / false",RD,size=[280,100])
    link(preva[0],preva[1],'bedvol','audio')
    link('vstart',0,'vpad','duration'); link('vpad',0,'vcat','audio1'); link('voice',0,'vcat','audio2'); link('vcat',0,'vvol','audio')
    link('bedvol',0,'mix','audio1'); link('vvol',0,'mix','audio2')
    link(preva[0],preva[1],'vsw','on_false'); link('mix',0,'vsw','on_true')
    x4=x3+380
    node('cv','CreateVideo',[x4,0],[24,"auto","sRGB","auto","none"],size=[280,180])
    node('out','SaveVideo',[x4,220],[f"veilforge/scenes/{name}","auto","auto"],"FINAL SCENE -> output/veilforge/scenes",RD,size=[640,420])
    link(prev[0],prev[1],'cv','images'); link('vsw',0,'cv','audio'); link('cv',0,'out','video')
    note([0,-560],[880,520],f"""# Veilforge Scene: {name}  (one Run = finished scene)
Keys → animated moves → anime holds → voice → final mp4. All inside ComfyUI.

**Each key has a red switch:** true = use the yellow MY KEY image · false = MOSS draws it from the green POSE box.
All false = fully automatic (like Kling). Keys it used are saved to output/veilforge/scenes.

**Edit (green):** CHARACTER + CAMERA, each KEY POSE, each MOVE line.
**Blue:** seeds, steps, HOLD frames (24 = 1 s), volumes. **Red ADD VOICE?** mixes the voice in at 'Voice starts at'.
**Fast moves look blurry?** Add a key in the middle of that move (that's what the "new in-between key" ones are).

Drafts: purple TURBO → Ctrl+B on + steps 8. Batch count 1, Run. Full quality ≈ 8-10 min per move.""","READ ME")
    ui={"id":f"veilforge-scene-{name}","revision":0,"last_node_id":len(nodes),"last_link_id":L[0],"nodes":nodes,"links":links,
     "groups":[{"id":1,"title":"Models (leave alone)","bounding":[-20,-40,400,1340],"color":"#3f789e","font_size":22,"flags":{}},
      {"id":2,"title":"Scene settings","bounding":[400,-40,520,2200],"color":"#a1309b","font_size":22,"flags":{}},
      {"id":3,"title":"1  Keys (draw or load)","bounding":[920,-40,1680,K*620+20],"color":"#8A8","font_size":22,"flags":{}},
      {"id":4,"title":"2  Animate the moves","bounding":[2600,-40,1180,S*620+20],"color":"#b06634","font_size":22,"flags":{}},
      {"id":5,"title":"3  Timing + join","bounding":[3780,-40,1540,max(K*420,(len(pic)-1)*130)+20],"color":"#3f789e","font_size":22,"flags":{}},
      {"id":6,"title":"4  Sound + final video","bounding":[x3-20,-40,1100,1660],"color":"#A88","font_size":22,"flags":{}}],
     "config":{},"extra":{"ds":{"scale":0.35,"offset":[100,700]}},"version":0.4}
    # ---- API conversion
    src={}  # (node_id, input_name) -> (from_id, slot)
    for lid,a,ao,b,bi,t in links: src[(b,nodes[b-1]["inputs"][bi]["name"])]=(a,ao)
    def resolve(a,ao):
        n=nodes[a-1]
        if n["mode"]==4:  # bypassed: pass through the first matching-type input
            t=n["outputs"][ao]["type"]
            for e in n["inputs"]:
                if e["type"]==t and e["link"] is not None: return resolve(*src[(a,e["name"])])
        return [str(a),ao]
    api={}
    for n in nodes:
        if n["type"]=="MarkdownNote" or n["mode"]==4: continue
        wn=[e["name"] for e in n["inputs"] if "widget" in e]
        vals=list(n.get("widgets_values") or [])
        if n["type"] in ("LoadImage",): vals=vals[:1]
        if n["type"]=="LoadAudio": vals=vals[:1]
        out={}; vi=0
        for nm in wn:
            if vi>=len(vals): break
            out[nm]=vals[vi]; vi+=1
            if (n["type"],nm) in CTRL: vi+=1
        for e in n["inputs"]:
            if e["link"] is not None: out[e["name"]]=resolve(*src[(n["id"],e["name"])])
        api[str(n["id"])]={"class_type":n["type"],"inputs":out,"_meta":{"title":n.get("title",n["type"])}}
    return ui,api
