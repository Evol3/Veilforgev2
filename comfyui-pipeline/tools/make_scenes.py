"""Example: builds the Saeka pillar (6 keys) and ult (7 keys) scene workflows. Copy and edit the scene dicts for new scenes.
Writes Veilforge_Scene_<name>.json (open in ComfyUI) and queue_<name>.json (queue with workflows/queue_scene.py)."""
import json,sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import scene_wf as W
OUT=os.path.join(os.path.expanduser('~'),'Documents','ComfyUI','workflows')
ch=W.R.load('characters','saeka')
P=W.R.load('scenes','saeka_open_pillar'); U=W.R.load('scenes','saeka_ult_x')
pk=P["keys"]; uk=U["keys"]
pillar={"camera":P["camera"],"fallback_file":"cut_open_pillar_k0.png",
 "keys":[{"pose":pk[0],"file":"cut_open_pillar_k0.png"},
         {"pose":pk[1],"file":"cut_open_pillar_k1.png"},
         {"pose":"mid-turn toward the viewer, shoulders twisting round, the smirk curling into a snarl, hair and cape swinging round with her, first teal sparks igniting on her claw gauntlets, tail lashing,","mid":True},
         {"pose":pk[2],"file":"cut_open_pillar_k2.png"},
         {"pose":"leaping down off her stance, body diving low toward the viewer, both claws ablaze with teal fire reaching forward, cape flaring up behind her, hair streaming, wild snarling grin,","mid":True},
         {"pose":pk[3],"file":"cut_open_pillar_k3.png"}],
 "segs":[P["segs"][0],
   [0.9,"She whips her head and shoulders round toward the viewer, the smirk twisting into a snarl, sparks catching on her claws."],
   [0.9,"She finishes the turn and snaps feral: eyes flare, teal fire bursts from both claws, hair and cape thrown up."],
   [0.9,"She launches down from her stance, diving low toward the viewer, claws reaching forward, cape flaring."],
   [0.9,"She lands hard in the feral crouch, claws biting into the stone, fire flaring, a soft bounce, wild grin."]],
 "holds":[8,12,1,3,1,12],
 "voice_line":{"file":"saeka_shot02_whisper.wav","start":2.2}}
ult={"camera":U["camera"],"fallback_file":"cut_ult_x_k0.png",
 "keys":[{"pose":uk[0],"file":"cut_ult_x_k0.png"},
         {"pose":"springing up off the stone toward the viewer, legs extending, both arms swinging upward, teal fire trailing from her claws in arcs, cape and hair flaring, snarling,","mid":True},
         {"pose":uk[1],"file":"cut_ult_x_k1.png"},
         {"pose":"at the peak of the leap, body twisted, both arms whipping down, the two gigantic teal aura claws sweeping through the air in curved streaks, cape spread wide, fierce snarl,","mid":True},
         {"pose":uk[2],"file":"cut_ult_x_k2.png"},
         {"pose":uk[3],"file":"cut_ult_x_k3.png"},
         {"pose":uk[4],"file":"cut_ult_x_k4.png"}],
 "segs":[[0.9,"She explodes up out of the crouch, arms swinging upward, fire trailing."],
         [0.9,"She rises into the leap, arms crossing high above her head as the giant aura claws grow."],
         [0.9,"From the top of the leap she whips both arms down, the aura claws sweeping through the air."],
         [0.9,"The aura claws cross in one violent X slash; six claw marks rip across the frame."],
         U["segs"][2], U["segs"][3]],
 "holds":[2,1,1,1,4,4,12]}
for name,sc in (("saeka_open_pillar_6k",pillar),("saeka_ult_x_7k",ult)):
    ui,api=W.build(name,ch,sc)
    json.dump(ui,open(os.path.join(OUT,f'Veilforge_Scene_{name}.json'),'w'),indent=1)
    json.dump({"prompt":api,"client_id":"veilforge_scene","extra_data":{"extra_pnginfo":{"workflow":ui}}},open(os.path.join(OUT,f'queue_{name}.json'),'w'))
    print(name,len(api),'api nodes')
