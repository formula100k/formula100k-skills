#!/usr/bin/env python3
"""Arma los prompts y el lote de Happy Wan 480p de un episodio.

Uso:
  python3 armar_prompts.py mi-serie/ep01            → todas las escenas
  python3 armar_prompts.py mi-serie/ep01 esc02 esc03 → solo esas (para relanzar las malas)

Lee:  mi-serie/ep01/escenas.json · mi-serie/REFS_OFICIALES.txt · mi-serie/ep01/medias.json (ids de los previs)
Deja: mi-serie/ep01/prompts/escNN.txt (para leer y corregir) · mi-serie/ep01/lote.json (para lanzar)
Solo usa Python estándar. Sale con código 1 si falta algo.
"""
import json, os, re, sys

LIMITE_IMAGENES = 50  # límite del modelo (18-dic-2026)
AVISO_IMAGENES = 8    # con más referencias el modelo se confunde: avisa


ENC = {"general": "wide shot", "medio": "medium shot", "primer plano": "close-up", "inserto": "insert close-up",
       "plano-contraplano": "over-the-shoulder shot / reverse shot", "cenital": "top-down overhead shot"}
MOV = {"push-in": "slow push-in", "pull-out": "slow pull-out", "dolly lateral": "lateral dolly", "paneo": "pan",
       "cámara en mano": "handheld camera", "grúa": "crane move", "órbita": "orbit around the subject"}
COLORES = {"red": (220, 40, 40), "orange": (240, 140, 30), "yellow": (240, 220, 40), "green": (40, 180, 70),
           "cyan": (40, 200, 220), "blue": (40, 90, 220), "purple": (140, 60, 200), "pink": (240, 100, 180),
           "white": (240, 240, 240), "black": (20, 20, 20)}


def color(hexa):
    try:
        r, g, b = (int(hexa.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return hexa
    return min(COLORES, key=lambda c: sum((x - y) ** 2 for x, y in zip(COLORES[c], (r, g, b))))


def ts(t):
    t = max(0, round(t, 1))                      # con décimas: los cortes caen justo donde caen en el previs
    m, s = int(t // 60), t % 60
    return f"{m:02d}:{s:02.0f}" if abs(s - round(s)) < 0.05 else f"{m:02d}:{s:04.1f}"


def palabras(t):
    return len(re.findall(r"[\wáéíóúñü]+", t, re.I))


def leer_refs(ruta):
    refs = {}
    for l in open(ruta, encoding="utf-8"):
        if l.strip().startswith("#") or "|" not in l:
            continue
        c = [x.strip() for x in l.split("|")]
        if len(c) >= 3 and c[2]:
            refs[(c[0].upper(), c[1])] = c[2]
    return refs


def ubicar(e, faltan):
    """[(línea, plano donde empieza, [planos donde sigue sonando])]. Manda el tiempo; «plano» solo si la línea no tiene ini."""
    planos = sorted(e["planos"], key=lambda p: p["ini"])
    res = []
    for l in e["lineas"]:
        if "ini" in l:
            ini = l["ini"]
            p0 = next((p for p in planos if p["ini"] <= ini < p["fin"]), None)
        else:
            p0 = next((p for p in planos if p["n"] == l.get("plano")), None)
            ini = p0["ini"] if p0 else 0
        if p0 is None:
            faltan.append(f"{e['id']}: la línea de {l['quien']} «{l['texto'][:40]}» no cae en ningún plano; revisa ini y plano en escenas.json")
            continue
        fin = l.get("fin", p0["fin"])
        res.append((l, p0, [p for p in planos if p["ini"] > ini and p["ini"] < fin - 0.2]))
    return res


def en(d, k):
    """Usa la versión en inglés del campo si existe (set_en, luz_en, accion_en, tono_en)."""
    return d.get(k + "_en") or d.get(k, "")


def armar(d, e, refs, medias, faltan, ficha=None):
    v = (ficha or {}).get("prompt")
    anime = (ficha or {}).get("tipo") == "anime"
    pers = e["personajes"]
    estados = e.get("estados", {})
    imgs, mapa = [], []
    for nom in pers:   # primero las caras, después las hojas: la cara manda
        k = (nom, "cara")
        if k in refs:
            imgs.append(refs[k]); mapa.append(f"image {len(imgs)} = {nom} face close-up")
        else:
            faltan.append(f"{e['id']}: falta la cara de {nom} en REFS_OFICIALES.txt")
    for nom in pers:
        pieza = f"hoja@{estados[nom]}" if nom in estados else "hoja"
        k = (nom, pieza)
        if k in refs:
            imgs.append(refs[k]); mapa.append(f"image {len(imgs)} = {nom} character sheet" + (f" ({estados[nom]})" if nom in estados else ""))
        else:
            faltan.append(f"{e['id']}: falta «{nom} | {pieza}» en REFS_OFICIALES.txt")
    lugar = ("LUGAR", e.get("lugar", "").upper())
    if lugar in refs:
        imgs.append(refs[lugar]); mapa.append(f"image {len(imgs)} = the {e['lugar'].lower()} set")
    else:
        faltan.append(f"{e['id']}: falta la foto del lugar «LUGAR | {e.get('lugar','').upper()}»")
    if ("ESTILO", "ancla") in refs:
        imgs.append(refs[("ESTILO", "ancla")]); mapa.append(f"image {len(imgs)} = style anchor frame (copy its texture, color and light; not its pose)")
    if len(imgs) > LIMITE_IMAGENES:
        faltan.append(f"{e['id']}: {len(imgs)} imágenes de referencia; el límite del modelo es {LIMITE_IMAGENES}.")
    elif len(imgs) > AVISO_IMAGENES:
        print(f"△ {e['id']}: {len(imgs)} imágenes de referencia; con más de {AVISO_IMAGENES} el modelo se puede confundir. Si sale raro, quita la cara de los secundarios.")

    previs = medias.get(e["id"], {}).get("previs")
    if not previs:
        faltan.append(f"{e['id']}: falta el id del previs en medias.json (sube epNN/blockin/{e['id']}_previs.mp4)")
    voces = [(nom, refs[(nom, "voz")]) for nom in pers if (nom, "voz") in refs and any(l["quien"] == nom for l in e["lineas"])]

    P = d["personajes"]
    bloques = []
    estilo = f"{d['look']}. {v['look']}" if v else d["look"]
    toma = ("Vertical 9:16 hand-drawn 2D anime. Flat drawn animation only: no 3D render, no CGI, no photorealism, no film grain, no lens blur"
            if anime else "Vertical 9:16 cinematic shot")
    bloques.append(f"{estilo}. {toma}. Every frame keeps this exact look. "
                   "NO subtitles, NO burned-in text, NO logos, NO music.")
    bloques.append("CHARACTERS: " + " ".join(
        f"{n}: {P[n].get('descripcion', '')} {P[n]['altura_m']} m tall, real-world scale, same size relative to the set in every shot."
        for n in pers))
    bloques.append("REFERENCE IMAGES: " + ", ".join(mapa) + ". Every character must look EXACTLY like their face and sheet "
                   "in every frame: same face, same body, same outfit, same side for bags and jewelry. Do not redesign or beautify them.")
    bloques.append(f"SET & SPATIAL CONTINUITY (strictly consistent for the whole clip): {en(e, 'set')} LIGHT: {en(e, 'luz')}")
    if v:
        bloques.append(f"{'DRAWING STYLE' if anime else 'CINEMATOGRAPHY'} (same in every shot): {'PERSPECTIVE' if anime else 'OPTICS'}: {v['optica']}. LIGHTING STYLE: {v['luz']}. "
                       f"COMPOSITION: {v['composicion']}; always three layers of depth: something near the lens, the character, "
                       f"something alive in the background. COLOR PALETTE: {v['paleta']}. TEXTURES: {v['texturas']}.")
        bloques.append(f"CAMERA FEEL: {v['camara']}. EDITING RHYTHM: {v['ritmo']}. Exactly {len(e['planos'])} shots joined by hard cuts at the "
                       "timestamps below, matching the cuts of video 1.")
    colores = ", ".join(f"the {color(P[n].get('color_blockin', ''))} block figure is {n}" for n in pers)
    bloques.append("BLOCK-IN VIDEO REFERENCE (video 1): a grey-box 3D previs that fixes the CAMERA ANGLES, CAMERA MOVES, CUT TIMING "
                   f"and the POSITIONS of every character ({colores}). Follow its staging, framing and cuts exactly, but render "
                   "everything in the final look: never show grey boxes or colored blocks.")
    if e.get("asientos_fijos"):
        bloques.append("SEATING LOCK for the whole clip: " + ", ".join(
            f"{n} always at the same seat and side" for n in pers) + ". Nobody changes seats or swaps sides between shots.")
    bloques.append("ACTING RULE: characters talk WHILE they act (hands busy, moving through the set); they never stop to stand still and talk. " +
                   ("Theatrical anime acting: poses snap into place and hold while cloth, hair and steam keep moving; everyday actions are played with "
                    "deadly seriousness; the listener reacts. Tension only: nobody hits anybody, no blood." if anime else
                    "Natural expressive acting: eyebrows, small head moves, hand gestures; the listener reacts."))
    if voces:
        bloques.append("VOICES: " + ", ".join(f"AUDIO {i+1} = {n}" for i, (n, _) in enumerate(voces)) +
                       ". Each character speaks only with their own audio reference voice.")
    bloques.append("DIALOGUE PACING: natural, relaxed Latin American Spanish, about " +
                   f"{(ficha or {}).get('palabras_por_segundo', 2.5)}" + " words per second, every syllable clearly articulated, "
                   "a short beat between lines, each line starts at its timestamp. The LAST lines are spoken at exactly the same relaxed pace "
                   "as the first ones: NEVER speed up, compress or slur the end. NO high-pitched beeps, bells or horns.")
    if e.get("parte", "1 de 1") != "1 de 1":
        n, m = e["parte"].split(" de ")
        bloques.append(f"PART {n} OF {m}: this clip continues the same scene: same set, same positions, props in the state they were left.")

    donde = ubicar(e, faltan)
    if any(sigue for _, _, sigue in donde):
        bloques.append("DIALOGUE OVER CUTS: some lines continue across hard cuts. The picture cuts, the voice does NOT: same speaker, "
                       "same sentence, no pause, no restart and no repeated words at the cut. A line is spoken once, only by its speaker.")
    lineas = []
    for p in sorted(e["planos"], key=lambda p: p["ini"]):
        lineas.append(f"[{ts(p['ini'])}-{ts(p['fin'])}] Shot {p['n']}: {ENC.get(p['encuadre'], p['encuadre'])}, {p['lente_mm']} mm lens, {MOV.get(p['movimiento'], p['movimiento'])}. {en(p, 'accion')}")
        for l, _, sigue in donde:
            if any(q is p for q in sigue):
                ve = "on screen, lips in sync" if l["quien"] in p.get("en_cuadro", pers) else "OFF SCREEN, voice only; nobody visible moves their lips to it"
                lineas.append(f"    [{ts(p['ini'])}-{ts(min(l['fin'], p['fin']))}] {l['quien']} keeps speaking the same line without a break ({ve}).")
        for l, p0, _ in donde:
            if p0 is p:
                v = P[l["quien"]]["voz"]
                tono = en(l, "tono")
                lineas.append(f"    [{ts(l.get('ini', p['ini']))}-{ts(l.get('fin', p['fin']) + 0.5)}] {l['quien']} ({tono + ', ' if tono else ''}{v}): \"{l['texto']}\"")
    fin = max([l.get("fin", 0) for l in e["lineas"]] + [0]) + 0.5
    lineas.append(f"[{ts(fin)}-{ts(e['duracion'])}] Silent reaction beat, characters hold their positions, no dialogue.")
    sin_en = [k for k in ("set", "luz") if not e.get(k + "_en")] + [f"accion del plano {p['n']}" for p in e["planos"] if not p.get("accion_en")]
    if sin_en:
        print(f"△ {e['id']}: falta la versión en inglés de: {', '.join(sin_en)} (el modelo entiende mejor el inglés)")
    prompt = "\n\n".join(bloques) + "\n\n" + "\n".join(lineas)

    m = [{"role": "image_references", "value": i} for i in imgs]
    if previs:
        m.append({"role": "video_references", "value": previs})
    m += [{"role": "audio_references", "value": i} for _, i in voces]
    params = {"model": "happy_wan", "aspect_ratio": "9:16", "resolution": "480p", "generate_audio": True,
              "duration": e["duracion"], "count": 1, "medias": m, "prompt": prompt}
    return prompt, params


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ep = sys.argv[1].rstrip("/")
    serie = os.path.dirname(ep)
    d = json.load(open(f"{ep}/escenas.json", encoding="utf-8"))
    refs = leer_refs(f"{serie}/REFS_OFICIALES.txt")
    medias = json.load(open(f"{ep}/medias.json", encoding="utf-8")) if os.path.exists(f"{ep}/medias.json") else {}
    solo = set(sys.argv[2:])
    fv = f"{serie}/ficha_visual.json"
    ficha = json.load(open(fv, encoding="utf-8")) if os.path.exists(fv) else None
    if not ficha:
        print("△ sin ficha visual: el prompt lleva solo el look de la biblia (para el acabado de cine, haz el paso 2 de la guía)")
    os.makedirs(f"{ep}/prompts", exist_ok=True)
    faltan, lote = [], []
    for k, e in enumerate(d["escenas"]):
        if solo and e["id"] not in solo:
            continue
        pal = sum(palabras(l["texto"]) for l in e["lineas"])
        if pal > 110 or e["duracion"] > 45:
            faltan.append(f"{e['id']}: {pal} palabras en {e['duracion']} s; pásala antes por guion-de-episodio (--partir)")
        prompt, params = armar(d, e, refs, medias, faltan, ficha)
        open(f"{ep}/prompts/{e['id']}.txt", "w", encoding="utf-8").write(prompt)
        lote.append({"index": k + 1, "escena": e["id"], "params": params})
        print(f"{e['id']}: {e['duracion']} s · {pal} palabras · {sum(1 for x in params['medias'] if x['role']=='image_references')} imágenes"
              f" · previs {'✓' if any(x['role']=='video_references' for x in params['medias']) else '✗'}"
              f" · voces {sum(1 for x in params['medias'] if x['role']=='audio_references')}")
    json.dump({"requests": lote}, open(f"{ep}/lote.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for f in faltan:
        print("✗", f)
    print(f"{len(lote)} prompts en {ep}/prompts/ · lote en {ep}/lote.json · {'LISTO ✓' if not faltan else 'FALTAN COSAS: no lances todavía'}")
    sys.exit(1 if faltan else 0)


if __name__ == "__main__":
    main()
