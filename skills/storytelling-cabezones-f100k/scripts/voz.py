#!/usr/bin/env python3
"""python3 voz.py <corto>   Hace voces de BORRADOR con las voces del sistema (gratis) para las frases que no tengan audio.
Lo que ya esté en voz/ (tus grabaciones: 00.m4a, 01.m4a…) no se toca."""
import json,os,sys,subprocess,glob,re
os.chdir(sys.argv[1] if len(sys.argv)>1 else '.');L=json.load(open('lineas.json',encoding='utf-8'));os.makedirs('voz',exist_ok=True)
EXT=('.m4a','.mp3','.wav','.aac','.ogg','.mp4','.mov')
tiene=lambda i:[f for f in glob.glob(f'voz/{i:02d}.*') if f.lower().endswith(EXT)]
quien=list(dict.fromkeys(l['quien'] for l in L));hechas=[]
if sys.platform=='darwin':
    disp=subprocess.run(['say','-v','?'],capture_output=True,text=True).stdout
    esp=[(m[1].strip(),m[2]) for m in re.finditer(r'^(.+?)\s+(es_\w\w)\s',disp,re.M)]
    pref=['Paulina','Juan','Mónica','Diego','Jorge','Angelica','Soledad','Carlos']
    voces=[v for p in pref for v,_ in esp if v.startswith(p)] or [v for v,_ in esp]
    if not voces: sys.exit('Tu Mac no tiene voces en español: instálalas en Ajustes › Accesibilidad › Contenido leído, o graba tú las frases en voz/.')
    # si solo hay una voz por género, se diferencia por velocidad
    def di(i,l): v=l.get('voz') or voces[quien.index(l['quien'])%len(voces)];subprocess.run(['say','-v',v,'-r',str(l.get('ritmo',185)),'-o',f'voz/{i:02d}.wav','--data-format=LEI16@44100',l['texto']],check=True)
elif sys.platform=='win32':
    def di(i,l):
        ps="Add-Type -AssemblyName System.Speech;$s=New-Object System.Speech.Synthesis.SpeechSynthesizer;$v=@($s.GetInstalledVoices()|?{$_.VoiceInfo.Culture.Name -like 'es*'});if($v.Count -eq 0){exit 3};$s.SelectVoice($v[[int]$env:CAB_N % $v.Count].VoiceInfo.Name);$s.SetOutputToWaveFile($env:CAB_F);$s.Speak($env:CAB_T);$s.Dispose()"
        r=subprocess.run(['powershell','-NoProfile','-Command',ps],env={**os.environ,'CAB_N':str(quien.index(l['quien'])),'CAB_F':os.path.abspath(f'voz/{i:02d}.wav'),'CAB_T':l['texto']})
        if r.returncode: sys.exit('Windows no tiene una voz en español instalada: agrégala en Configuración › Hora e idioma › Voz, o graba tú las frases en voz/.')
else: sys.exit('Aquí no hay voces de sistema: graba tú las frases en voz/ (00.m4a, 01.m4a…).')
for i,l in enumerate(L):
    if not tiene(i): di(i,l);hechas.append(i)
print(f'{len(L)-len(hechas)} con tu audio · {len(hechas)} de borrador:',hechas)
