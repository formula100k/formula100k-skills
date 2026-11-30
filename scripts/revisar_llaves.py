#!/usr/bin/env python3
"""Candado de llaves F100K: frena cualquier archivo, carpeta o zip con secretos.
Uso: revisar_llaves.py RUTA [RUTA...]   sale 0 = limpio · 1 = tiene secretos · 2 = no se pudo revisar
NUNCA imprime el valor de una llave."""
import io, os, re, sys, zipfile, tarfile

ARCHIVO_MALO = re.compile(
    r'(^|/)(\.env(?!\.(?:[^/]+\.)?(?:example|sample|template|ejemplo)$)(\.[^/]+)?|[^/]+\.env|id_rsa|id_ed25519|[^/]+\.(pem|p12|pfx|keystore)'
    r'|credentials\.json|client_secret[^/]*\.json|token\.json|cookies\.(txt|json|sqlite)|\.npmrc|\.netrc|rclone\.conf|service[-_]account[^/]*\.json)$', re.I)
PATRONES = [(n, re.compile(p.encode())) for n, p in [
    ('ElevenLabs', r'(?<![A-Za-z0-9])sk_[0-9a-f]{40,}'),
    ('Hedra', r'sk_hedra_[A-Za-z0-9_-]{20,}'),
    ('Anthropic', r'sk-ant-[A-Za-z0-9_-]{30,}'),
    ('OpenAI', r'(?<![A-Za-z0-9])sk-(?:proj-|svcacct-)?[A-Za-z0-9_]{32,}'),
    ('OpenRouter', r'sk-or-v1-[0-9a-f]{40,}'),
    ('Stripe', r'(?<![A-Za-z0-9])(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{20,}|whsec_[A-Za-z0-9]{24,}'),
    ('Google', r'(?<![A-Za-z0-9])AIza[0-9A-Za-z_-]{35}'),
    ('Google OAuth', r'GOCSPX-[A-Za-z0-9_-]{20,}|ya29\.[A-Za-z0-9_-]{30,}'),
    ('Apify', r'apify_api_[A-Za-z0-9]{30,}'),
    ('GitHub', r'(?<![A-Za-z0-9])gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{50,}'),
    ('AWS', r'(?<![A-Z0-9])AKIA[0-9A-Z]{16}(?![A-Z0-9])'),
    ('Telegram', r'(?<![0-9A-Za-z])[0-9]{8,10}:AA[A-Za-z0-9_-]{33}(?![A-Za-z0-9_-])'),
    ('Supabase', r'sb_secret_[A-Za-z0-9_-]{20,}|sbp_[0-9a-f]{40}'),
    ('Resend', r'(?<![A-Za-z0-9])re_[A-Za-z0-9]{8}_[A-Za-z0-9]{20,}'),
    ('Slack', r'xox[baprs]-[A-Za-z0-9-]{20,}'),
    ('Groq', r'gsk_[A-Za-z0-9]{40,}'),
    ('Replicate', r'(?<![A-Za-z0-9])r8_[A-Za-z0-9]{35,}'),
    ('HuggingFace', r'(?<![A-Za-z0-9])hf_[A-Za-z0-9]{30,}'),
    ('Llave privada', r'-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----\s+[A-Za-z0-9+/=]{40,}'),
    ('JWT service_role', r'eyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{40,}\.[A-Za-z0-9_-]{20,}'),
    ('Asignada', r'''(?:API[_-]?KEY|API[_-]?TOKEN|ACCESS[_-]?TOKEN|SECRET(?:[_-]?KEY)?|PASSWORD|AUTH[_-]?TOKEN)["']?\s*[:=]\s*["']?(?=[A-Za-z0-9_+/-]*[0-9])(?=[A-Za-z0-9_+/-]*[A-Za-z])[A-Za-z0-9_+/-]{32,}["']?(?:\s|$|[,;}])'''),
]]
EJEMPLO = re.compile(rb'x{6,}|X{6,}|\.\.\.|TU[_-]|YOUR|EXAMPLE|EJEMPLO|PEGA|AQUI|placeholder|0{12,}|1234567890', re.I)
BINARIO = re.compile(r'\.(png|jpe?g|webp|gif|mp4|mov|mp3|wav|m4a|woff2?|ttf|otf|blend|glb|fbx|heic|avif|icns|ico|psd|ai)$', re.I)
SALTAR = {'node_modules', '.git', '.next', '__pycache__', '.venv', 'venv'}
TOPE = 30_000_000

def secretos_propios():
    """Los valores reales de los .env de esta Mac (incluye voz clonada y assets): pillan lo que no tiene forma de llave."""
    vals, base = {}, os.path.expanduser('~/.claude/skills')
    rutas = [os.path.join(base, d, '.env') for d in (os.listdir(base) if os.path.isdir(base) else [])]
    rutas += [os.path.expanduser(p) for p in ('~/.env', '~/.f100k/.env', '~/.hyperframes/.env')]
    cfg = os.path.expanduser('~/.config/formula100k')
    if os.path.isdir(cfg): rutas += [os.path.join(cfg, f) for f in os.listdir(cfg) if f.endswith('.env')]
    for r in rutas:
        try: lineas = open(r, errors='ignore').read().splitlines()
        except OSError: continue
        for l in lineas:
            m = re.match(r'\s*(?:export\s+)?([A-Z0-9_]+)\s*=\s*["\']?([^"\'\n#]+)', l)
            if not m: continue
            k, v = m[1], m[2].strip()
            if re.search(r'KEY|TOKEN|SECRET|PASS|VOICE_ID|ASSET_ID', k) and len(v) >= 16 and not v.startswith(('/', '~', 'http')):
                vals[v.encode()] = k
    return vals

def revisar_bytes(nombre, data, out, propios, hondo=0):
    limpio = nombre.replace('\\', '/')
    if ARCHIVO_MALO.search(limpio.split('!')[-1]): out.append((nombre, 0, 'archivo de secretos'))
    if hondo < 4 and data[:4] == b'PK\x03\x04':
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as z: revisar_zip(nombre, z, out, propios, hondo + 1)
        except zipfile.BadZipFile: out.append((nombre, 0, 'zip que no se pudo abrir'))
        return
    if hondo < 4 and re.search(r'\.(tar|tgz|tar\.gz)$', limpio, re.I):
        with tarfile.open(fileobj=io.BytesIO(data)) as t:
            for m in t:
                if m.isfile() and m.size <= TOPE: revisar_bytes(f'{nombre}!{m.name}', t.extractfile(m).read(), out, propios, hondo + 1)
        return
    if BINARIO.search(limpio): return
    for v, k in propios.items():
        i = data.find(v)
        if i >= 0: out.append((nombre, data.count(b'\n', 0, i) + 1, f'valor real de {k}'))
    for tipo, rx in PATRONES:
        for m in rx.finditer(data):
            if EJEMPLO.search(m[0]): continue
            out.append((nombre, data.count(b'\n', 0, m.start()) + 1, f'parece llave: {tipo}'))
            break

def revisar_zip(nombre, z, out, propios, hondo):
    for i in z.infolist():
        if i.is_dir(): continue
        n = f'{nombre}!{i.filename}'
        if ARCHIVO_MALO.search(i.filename): out.append((n, 0, 'archivo de secretos'))
        if i.flag_bits & 1: out.append((n, 0, 'con contraseña, no se pudo revisar')); continue
        if i.file_size > TOPE:
            if not BINARIO.search(i.filename): out.append((n, 0, 'muy grande, no se pudo revisar'))
            continue
        if 'node_modules' in i.filename.split('/'): continue
        revisar_bytes(n, z.read(i), out, propios, hondo)

def revisar_ruta(ruta, propios, out):
    if os.path.isdir(ruta):
        for raiz, ds, fs in os.walk(ruta):
            ds[:] = [d for d in ds if d not in SALTAR]
            for f in fs: revisar_archivo(os.path.join(raiz, f), propios, out)
    else: revisar_archivo(ruta, propios, out)

def revisar_archivo(p, propios, out):
    try:
        if BINARIO.search(p): return
        if zipfile.is_zipfile(p):
            with zipfile.ZipFile(p) as z: revisar_zip(p, z, out, propios, 1)
        elif os.path.getsize(p) > TOPE:
            if ARCHIVO_MALO.search(p): out.append((p, 0, 'archivo de secretos'))
        else: revisar_bytes(p, open(p, 'rb').read(), out, propios)
    except OSError as e:
        if os.path.islink(p): return
        out.append((p, 0, f'no se pudo leer ({e.__class__.__name__})'))

def main():
    if len(sys.argv) < 2: print(__doc__); return 2
    propios, out = secretos_propios(), []
    for r in sys.argv[1:]:
        r = os.path.expanduser(r)
        if not os.path.exists(r): print(f'No existe: {r}'); return 2
        revisar_ruta(r, propios, out)
    vistos = list(dict.fromkeys(out))
    if vistos:
        print(f'🔴 CANDADO: {len(vistos)} hallazgo(s). No se sube ni se comparte hasta limpiarlo.')
        for n, l, t in vistos[:80]: print(f'  - {n}{":"+str(l) if l else ""} → {t}')
        return 1
    print('🟢 Candado: limpio, sin llaves.'); return 0

if __name__ == '__main__': sys.exit(main())
