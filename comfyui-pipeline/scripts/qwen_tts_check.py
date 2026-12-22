import os, sys, json, importlib, traceback, subprocess
out=[]
def p(*a): out.append(' '.join(str(x) for x in a))
try:
    import folder_paths; base=os.path.dirname(folder_paths.__file__); md=folder_paths.models_dir
except Exception as e:
    base=os.getcwd(); md=os.path.join(base,'models'); p('folder_paths import failed',e)
p('comfy base', base); p('models dir', md)
cn=os.path.join(base,'custom_nodes'); node=os.path.join(cn,'ComfyUI-Qwen-TTS')
p('node folder exists', os.path.isdir(node), os.listdir(node)[:30] if os.path.isdir(node) else '')
for d in [os.path.join(md,'qwen-tts'), os.path.join(md,'qwen-tts','Qwen')]:
    p(d, os.listdir(d) if os.path.isdir(d) else 'MISSING')
for mod in ['torch','torchaudio','transformers','accelerate','librosa','soundfile','sox','einops','tiktoken','sentencepiece','onnxruntime','qwen_tts']:
    try: m=importlib.import_module(mod); p(mod, getattr(m,'__version__','ok'))
    except Exception as e: p(mod,'MISSING/ERR',repr(e)[:200])
try:
    import torch; p('cuda', torch.cuda.is_available(), torch.version.cuda, torch.cuda.get_device_name(0) if torch.cuda.is_available() else '')
except Exception as e: p('torch err',e)
if os.path.isdir(node):
    sys.path.insert(0,cn)
    try:
        m=importlib.import_module('ComfyUI-Qwen-TTS'.replace('-','_')) if False else None
        import importlib.util
        spec=importlib.util.spec_from_file_location('qwentts_pkg',os.path.join(node,'__init__.py'),submodule_search_locations=[node])
        mm=importlib.util.module_from_spec(spec); sys.modules['qwentts_pkg']=mm; spec.loader.exec_module(mm)
        p('NODE IMPORT OK', list(getattr(mm,'NODE_CLASS_MAPPINGS',{}).keys()))
    except Exception:
        p('NODE IMPORT FAILED'); p(traceback.format_exc()[-2500:])
open(os.path.join(os.path.expanduser('~'),'Documents','ComfyUI','qwen_tts_check.txt'),'w',encoding='utf-8').write('\n'.join(out))
print('\n'.join(out))
