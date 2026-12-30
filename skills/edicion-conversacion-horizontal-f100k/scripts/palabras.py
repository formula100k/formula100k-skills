"""Transcribe palabra por palabra. uso: uv run --python 3.12 --with faster-whisper python3 palabras.py base_corte.mov [palabras.json] [--idioma es]"""
import sys,json,subprocess
import numpy as np
from faster_whisper import WhisperModel
idi=sys.argv[sys.argv.index('--idioma')+1] if '--idioma' in sys.argv else 'es'
pos=[a for a in sys.argv[1:] if a!='--idioma' and a!=idi]; sal=pos[1] if len(pos)>1 else 'palabras.json'
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',pos[0],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
seg,_=WhisperModel('large-v3',device='auto',compute_type='int8').transcribe(a,language=idi,word_timestamps=True,condition_on_previous_text=False)
W=[[w.word.strip(),round(w.start,2),round(w.end,2)] for s in seg for w in s.words if w.word.strip()]
json.dump(W,open(sal,'w',encoding='utf8'),ensure_ascii=False); print(' '.join(f'{i}:{w}@{a}' for i,(w,a,b) in enumerate(W)))
