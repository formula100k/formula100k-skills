"""Lo que comparten los scripts: carpeta de trabajo, lectura de tanda.py y transcripción."""
import importlib.util,json,os,re,shutil,subprocess,sys
for s in(sys.stdout,sys.stderr):
    try: s.reconfigure(encoding='utf-8')
    except Exception: pass
AQUI=os.path.dirname(os.path.abspath(__file__))
def necesita():
    f=[x for x in('ffmpeg','ffprobe') if not shutil.which(x)]
    if f: sys.exit('Falta '+' y '.join(f)+'. En Mac: brew install ffmpeg · En Windows: winget install Gyan.FFmpeg. Después abre otra terminal.')
def trabajo():
    if len(sys.argv)<2: sys.exit('Falta la carpeta de trabajo.')
    os.chdir(os.path.expanduser(sys.argv[1]))
def tanda():
    if not os.path.exists('tanda.py'): sys.exit('No encuentro tanda.py en '+os.getcwd()+'. Copia plantilla_tanda.py y llénala.')
    s=importlib.util.spec_from_file_location('tanda',os.path.abspath('tanda.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m.T
_m=None
def escuchar(archivo):
    """[(palabra, inicio, fin)] con faster-whisper, en tu computadora. La primera vez descarga el modelo (unos 500 MB)."""
    global _m
    if _m is None:
        os.environ.setdefault('CT2_VERBOSE','-1')
        from faster_whisper import WhisperModel
        _m=WhisperModel('small',device='cpu',compute_type='int8')
    import numpy as np
    r=subprocess.run(['ffmpeg','-v','error','-i',archivo,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True)
    if r.returncode or not r.stdout: return []
    seg,_=_m.transcribe(np.frombuffer(r.stdout,dtype=np.float32),language='es',word_timestamps=True,condition_on_previous_text=False,vad_filter=True)
    return [(w.word.strip(),round(w.start,3),round(w.end,3)) for s in seg for w in(s.words or []) if w.word.strip()]
