#!/usr/bin/env python3
"""uv run --with faster-whisper python3 revisar.py <corto> [FINAL.mp4]   Sale con código 1 si algo no pasa."""
import json,os,sys,subprocess,re,difflib,unicodedata
os.chdir(sys.argv[1] if len(sys.argv)>1 else '.');M=sys.argv[2] if len(sys.argv)>2 else 'FINAL.mp4';mal=[]
nm=lambda s:re.sub(r'[^a-z0-9 ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).split()
def di(ok,t): print('✅' if ok else '❌',t);ok or mal.append(t)
D=json.load(open('datos.json'));dur=D['frames']/24
p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height:format=duration','-of','json',M]));v=next(s for s in p['streams'] if s['codec_type']=='video')
di((v['width'],v['height'])==(1080,1920),f"tamaño {v['width']}x{v['height']}");di(any(s['codec_type']=='audio' for s in p['streams']),'tiene sonido');di(abs(float(p['format']['duration'])-dur)<.3,f"dura {float(p['format']['duration']):.1f} s")
e=subprocess.run(['ffmpeg','-hide_banner','-i',M,'-vf','scale=270:-1,freezedetect=n=0.0005:d=1.5','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace').stderr
lu=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1]);di(-16.5<=lu<=-12.5,f'volumen {lu} LUFS (ideal −14)');di(pk<=-.9,f'pico {pk} dB')
q=re.findall(r'freeze_start: ([\d.]+)',e);di(not q,'nada congelado' if not q else f'imagen congelada en {q}')
T=sorted(set([0,dur]+[t for t in D['planos']+D['poses'] if 0<=t<=dur]));h=[(round(a,1),round(b-a,1)) for a,b in zip(T,T[1:]) if b-a>3];di(not h,'algo cambia al menos cada 3 s' if not h else f'tramos largos sin cambio de plano ni de pose (segundo, duración): {h}')
import numpy as np
from faster_whisper import WhisperModel
def pcm(f): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-']),np.float32)   # decodifica ffmpeg, no PyAV
G=nm(' '.join(l['texto'] for l in json.load(open('lineas.json',encoding='utf-8'))));O=nm(' '.join(s.text for s in WhisperModel('small',compute_type='int8',cpu_threads=max(2,(os.cpu_count() or 4)//2)).transcribe(pcm(M),language='es')[0]))
r=sum(k.size for k in difflib.SequenceMatcher(None,G,O,autojunk=False).get_matching_blocks())/len(G);di(r>=.85,f'se entiende el {r*100:.0f} % del guion con la música puesta')
print('APROBADO' if not mal else 'NO APROBADO');sys.exit(bool(mal))
