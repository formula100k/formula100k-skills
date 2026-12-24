"""Plan de block-in (solo Python estándar).

1) borrador(escena, personajes_serie) → escNN_plan.json: set, personajes, trayectorias, poses y planos con sus ajustes.
   Claude lo revisa y lo corrige en palabras simples (paso 5B).
2) resolver(plan) → escNN_resuelto.json: todas las claves que Blender necesita (posiciones por cuadro, cámaras
   con su recorrido, paneles) + la lista de chequeos (180°, nadie dentro de la cámara, extras a ≥2,5 m,
   nadie de espaldas en su réplica, nada importante tapado, sujetos dentro del cuadro, ningún plano quieto).
"""
import math
import re

FPS = 24
RES = (480, 854)
EMPUJE_MIN = 0.12          # la cámara recorre al menos el 12 % de la distancia al sujeto
EXTRA_MIN = 2.5            # extras a 2,5 m o más del lente
CUERPO_R = 0.26            # radio del cuerpo para choques y tapadas
TRAMPA = 0.6               # cuánto se «abre» cada personaje hacia el lado de la cámara (≈31°)

# ---------------------------------------------------------------- utilidades
def v2(a, b): return (b[0] - a[0], b[1] - a[1])
def largo(v): return math.hypot(v[0], v[1])
def norm(v):
    l = largo(v)
    return (v[0] / l, v[1] / l) if l > 1e-9 else (0.0, -1.0)
def rot(v, grados):
    a = math.radians(grados); c, s = math.cos(a), math.sin(a)
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)
def dot(a, b): return a[0] * b[0] + a[1] * b[1]
def suave(u):
    u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def hex_rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def dist3(a, b): return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


# ---------------------------------------------------------------- cuerpo
def medidas(p):
    """Alturas útiles de un personaje (de pie o sentado)."""
    h = p["altura"]
    if p.get("sentado"):
        asiento = p.get("asiento_z", 0.45)
        base_torso = asiento + 0.05
    else:
        base_torso = 0.47 * h
    tope = base_torso + 0.33 * h + 0.20 * h
    z = p.get("z", 0.0)  # personaje subido a algo (dentro de un carrito, sobre una mesa)
    base_torso += z; tope += z
    return {"tope": tope, "ojos": tope - 0.09 * h, "cabeza": tope - 0.10 * h,
            "pecho": base_torso + 0.22 * h, "cintura": base_torso}


# ---------------------------------------------------------------- set: biblioteca y palabras clave
MUEBLES = {
    # tipo: (ancho x, fondo y, alto z, color real mate)
    "mesa": ([1.2, 0.8, 0.75], "#8B6B4A"), "silla": ([0.45, 0.45, 0.9], "#6E5A48"),
    "asiento": ([0.5, 0.5, 0.45], "#5A5A60"), "sofa": ([2.0, 0.9, 0.85], "#7A7F86"),
    "cama": ([1.6, 2.0, 0.55], "#C9C3B8"), "refri": ([0.75, 0.7, 1.8], "#DCDCDC"),
    "estufa": ([0.75, 0.65, 0.9], "#B9B9B9"), "mostrador": ([2.0, 0.6, 0.92], "#A08C74"),
    "estante": ([1.0, 0.35, 1.9], "#7B5B3E"), "puerta": ([0.9, 0.08, 2.05], "#5B4636"),
    "ventana": ([1.2, 0.06, 1.1], "#A9C7DB"), "lampara": ([0.35, 0.35, 1.6], "#E6D9B8"),
    "tele": ([1.2, 0.08, 0.7], "#222226"), "escritorio": ([1.4, 0.7, 0.75], "#8E7458"),
    "caja": ([0.5, 0.5, 0.5], "#A08A6A"), "cilindro": ([0.4, 0.4, 0.9], "#8A8A8A"),
    "roca": ([1.0, 0.9, 0.7], "#857F76"), "arbol": ([1.6, 1.6, 4.0], "#4F6B3A"),
    "edificio": ([6.0, 4.0, 9.0], "#9A948C"), "auto": ([1.8, 4.2, 1.55], "#6F7C88"),
    "butaca": ([0.55, 0.55, 0.95], "#7A2E2E"), "pantalla": ([6.0, 0.1, 3.0], "#EDEDED"),
    "pared": ([6.0, 0.12, 2.7], "#D8D2C6"), "planta": ([0.5, 0.5, 1.1], "#4E7A45"),
    "carrito": ([0.55, 0.9, 1.0], "#A7ADB3"), "banca": ([1.6, 0.55, 0.85], "#7A5A3C"),
}
PALABRAS = [  # (expresión regular, tipo)
    (r"\bmesa|comedor", "mesa"), (r"\bsill(a|as)\b", "silla"), (r"sof[aá]|sill[oó]n", "sofa"),
    (r"\bcama\b", "cama"), (r"refri|nevera|heladera|refrigerador", "refri"), (r"estufa|cocineta|horno", "estufa"),
    (r"mostrador|barra|caja registradora", "mostrador"), (r"estante|librer|repisa", "estante"),
    (r"\bpuerta", "puerta"), (r"ventan", "ventana"), (r"l[aá]mpara", "lampara"), (r"\btele|televis|monitor", "tele"),
    (r"escritorio", "escritorio"), (r"\bcaja", "caja"), (r"roca|piedra|pe[nñ]asco", "roca"),
    (r"[aá]rbol|bosque|parque", "arbol"), (r"carrito", "carrito"), (r"\bbanca|\bbanco\b", "banca"), (r"edificio|calle|ciudad", "edificio"), (r"planta|maceta", "planta"),
]
EXTERIOR = r"calle|parque|playa|afuera|exterior|bosque|carretera|jard[ií]n|azotea|plaza|campo|desierto"
AUTO = r"\bauto\b|\bcarro\b|\bcoche\b|camioneta|\btaxi\b"
CINE = r"\bcine\b|teatro|auditorio"


def borrador(esc, personajes_serie):
    """Primer plan de block-in desde escenas.json. Claude lo revisa y acomoda los muebles según la descripción."""
    texto = (esc.get("lugar", "") + " " + esc.get("set", "")).lower()
    nombres = list(esc.get("personajes", []))
    pos = esc.get("posiciones", {})
    fijos = bool(esc.get("asientos_fijos"))
    es_auto = bool(re.search(AUTO, texto)) and fijos
    es_cine = bool(re.search(CINE, texto)) and fijos
    exterior = bool(re.search(EXTERIOR, texto))

    pj = {}
    for i, n in enumerate(nombres):
        ps = personajes_serie.get(n, {})
        p = {"altura": ps.get("altura_m", 1.7), "color": ps.get("color_blockin", "#E8504A"),
             "pos": pos.get(n, [round(1.2 * i - 0.6 * (len(nombres) - 1), 2), 0.0]),
             "mira": "conversacion", "sentado": fijos, "extra": bool(ps.get("extra", False))}
        if es_auto or es_cine:
            p["mira"] = "frente"
        pj[n] = p
    if es_auto and len(nombres) <= 4 and not pos:
        lugares = [[0.38, 0.0], [-0.38, 0.0], [0.38, 0.95], [-0.38, 0.95]]  # el primero maneja
        for n, l in zip(nombres, lugares):
            pj[n]["pos"] = l
    if es_auto:
        for n in nombres:
            pj[n]["asiento_z"] = 0.42

    xs = [p["pos"][0] for p in pj.values()] or [0]
    ys = [p["pos"][1] for p in pj.values()] or [0]
    cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
    set_ = [{"tipo": "piso", "tam": [max(10.0, max(xs) - min(xs) + 8), max(10.0, max(ys) - min(ys) + 8)],
             "pos": [cx, cy], "color": "#8E8A82" if exterior else "#B8AE9E"}]
    if not exterior and not es_auto:
        fondo = max(ys) + 2.2
        set_.append({"tipo": "pared", "pos": [cx, fondo], "tam": [9.0, 0.12, 2.7], "nota": "pared del fondo"})
        set_.append({"tipo": "pared", "pos": [min(xs) - 2.8, cy], "rot": 90, "tam": [6.0, 0.12, 2.7], "nota": "pared izquierda"})
        set_.append({"tipo": "pared", "pos": [max(xs) + 2.8, cy], "rot": 90, "tam": [6.0, 0.12, 2.7], "nota": "pared derecha"})
    if exterior:
        set_.append({"tipo": "edificio", "pos": [cx - 5, cy + 12], "nota": "fondo lejano"})
        set_.append({"tipo": "edificio", "pos": [cx + 4, cy + 14], "tam": [5, 4, 12], "nota": "fondo lejano"})
    if es_auto:
        set_.append({"tipo": "auto", "pos": [cx, cy + 0.45], "ref": False, "nota": "el auto: frente hacia -y (hacia la cámara)"})
        set_.append({"tipo": "piso", "pos": [cx, cy + 15], "tam": [7, 60], "z": 0.005, "color": "#4A4A4E", "nota": "calle"})
    elif fijos:
        for n, p in pj.items():
            set_.append({"tipo": "butaca" if es_cine else "silla", "pos": list(p["pos"]), "bajo": n,
                         "nota": f"asiento fijo de {n}"})
    # muebles nombrados en la descripción: se colocan junto a la pared del fondo para que Claude los acomode
    vistos, x = set(), min(xs) - 1.2
    for expr, tipo in PALABRAS:
        if tipo in vistos or not re.search(expr, texto):
            continue
        if (es_auto and tipo in ("edificio",)) or (fijos and tipo in ("silla",)):
            continue
        vistos.add(tipo)
        y = (max(ys) + 2.2 - MUEBLES[tipo][0][1] / 2 - 0.08) if not exterior else max(ys) + 3.0
        if tipo == "mesa":
            set_.append({"tipo": "mesa", "pos": [cx, cy + 0.9], "nota": "REVISA: ¿dónde va la mesa?"})
            continue
        if tipo == "edificio" and exterior:
            continue
        set_.append({"tipo": tipo, "pos": [round(x, 2), round(y, 2)], "nota": "REVISA: colócalo según la descripción"})
        x += MUEBLES[tipo][0][0] + 0.4

    hablan = {}
    for l in esc.get("lineas", []):
        hablan.setdefault(l.get("plano"), []).append(l.get("quien"))
    planos = []
    for pl in esc.get("planos", []):
        planos.append({"n": pl["n"], "ini": pl["ini"], "fin": pl["fin"], "encuadre": pl.get("encuadre", "medio"),
                       "lente_mm": pl.get("lente_mm", 35), "movimiento": pl.get("movimiento", "push-in"),
                       "en_cuadro": pl.get("en_cuadro") or nombres, "habla": sorted(set(hablan.get(pl["n"], []))),
                       "accion": pl.get("accion", ""),
                       "ajuste": {"intensidad": pl["intensidad"]} if "intensidad" in pl else {}})
    return {"escena": esc["id"], "lugar": esc.get("lugar", ""), "set_descripcion": esc.get("set", ""),
            "luz": esc.get("luz", ""), "duracion": esc.get("duracion", planos[-1]["fin"] if planos else 10),
            "asientos_fijos": fijos, "lado_camara": -1, "personajes": pj, "set": set_,
            "trayectorias": [], "poses": [], "importantes": [], "planos": planos}


# ---------------------------------------------------------------- tiempo: posiciones y miradas
def posicion(plan, nombre, t):
    p = plan["personajes"][nombre]
    x, y = p["pos"]
    if plan.get("asientos_fijos"):
        return (x, y)
    for tr in sorted([t_ for t_ in plan.get("trayectorias", []) if t_["quien"] == nombre], key=lambda a: a["ini"]):
        if t <= tr["ini"]:
            break
        u = suave((t - tr["ini"]) / max(tr["fin"] - tr["ini"], 1e-6))
        ax, ay = tr["a"]
        x, y = x + (ax - x) * u, y + (ay - y) * u
    return (x, y)


def moviendose(plan, nombre, t):
    if plan.get("asientos_fijos"):
        return None
    for tr in plan.get("trayectorias", []):
        if tr["quien"] == nombre and tr["ini"] <= t <= tr["fin"]:
            a, b = posicion(plan, nombre, max(tr["ini"], t - 0.1)), posicion(plan, nombre, min(tr["fin"], t + 0.1))
            if largo(v2(a, b)) > 1e-4:
                return norm(v2(a, b))
    return None


def eje_y_lado(plan, t=0.0):
    """Vector n: hacia dónde queda la cámara respecto de la línea de acción (regla de 180°)."""
    lado = plan.get("lado_camara", -1)
    nombres = [n for n, p in plan["personajes"].items() if not p.get("extra")]
    if len(nombres) >= 2:
        a, b = posicion(plan, nombres[0], t), posicion(plan, nombres[1], t)
        eje = norm(v2(a, b))
        n = (-eje[1], eje[0])
        if n[1] * lado < 0 or (abs(n[1]) < 1e-6 and n[0] * lado < 0):
            n = (-n[0], -n[1])
        return eje, n
    return (1.0, 0.0), (0.0, float(lado) if lado else -1.0)


def mirada(plan, nombre, t):
    """Vector hacia donde mira el personaje (con la trampa hacia el lado de la cámara)."""
    p = plan["personajes"][nombre]
    _, n = eje_y_lado(plan, 0.0)
    mv = moviendose(plan, nombre, t)
    if mv:
        return mv
    m = p.get("mira", "conversacion")
    yo = posicion(plan, nombre, t)
    if isinstance(m, (int, float)):
        return (math.cos(math.radians(m)), math.sin(math.radians(m)))
    if m == "frente" or m == "camara":
        return n
    if isinstance(m, list):
        f = norm(v2(yo, m))
    elif m in plan["personajes"]:
        f = norm(v2(yo, posicion(plan, m, t)))
    else:  # conversación: hacia los demás
        otros = [posicion(plan, o, t) for o, q in plan["personajes"].items() if o != nombre and not q.get("extra")]
        if not otros:
            return n
        c = (sum(o[0] for o in otros) / len(otros), sum(o[1] for o in otros) / len(otros))
        f = norm(v2(yo, c))
    return norm((f[0] + TRAMPA * n[0], f[1] + TRAMPA * n[1]))


# ---------------------------------------------------------------- cámara
def fovs(lente):
    v = 2 * math.atan(18.0 / lente)                       # sensor 36 mm en el eje largo (vertical en 9:16)
    h = 2 * math.atan(math.tan(v / 2) * RES[0] / RES[1])
    return v, h


def _encuadre(plan, pl, t, n):
    """Cámara base de un plano en el tiempo t: (pos_cam 3D, mira 3D, distancia)."""
    pj = plan["personajes"]
    suj = [s for s in pl["en_cuadro"] if s in pj] or list(pj)
    aj = pl.get("ajuste", {})
    lente = aj.get("lente_mm", pl.get("lente_mm", 35))
    vf, hf = fovs(lente)
    ps = {s: posicion(plan, s, t) for s in suj}
    md = {s: medidas(pj[s]) for s in suj}
    c = (sum(p[0] for p in ps.values()) / len(ps), sum(p[1] for p in ps.values()) / len(ps))
    tope = max(m["tope"] for m in md.values())
    ojos = max(m["ojos"] for m in md.values())
    enc = pl.get("encuadre", "medio")

    # dirección desde el sujeto hacia la cámara
    d_dir = n
    if len(suj) == 1:
        otros = [posicion(plan, o, t) for o, q in pj.items() if o not in suj and not q.get("extra")]
        if otros:
            oc = (sum(o[0] for o in otros) / len(otros), sum(o[1] for o in otros) / len(otros))
            u = norm(v2(c, oc))
            d_dir = norm((n[0] + 0.6 * u[0], n[1] + 0.6 * u[1]))
    d_dir = rot(d_dir, aj.get("giro", 0) + pl.get("_giro_auto", 0))

    if enc == "plano-contraplano" and len(pj) >= 2:
        a = suj[0]
        b = suj[1] if len(suj) > 1 else min((o for o in pj if o != a), key=lambda o: largo(v2(ps[a], posicion(plan, o, t))))
        pa, pb = ps[a], posicion(plan, b, t)
        v = norm(v2(pa, pb))
        s = (-v[1], v[0])
        if dot(s, n) < 0:
            s = (-s[0], -s[1])
        cam = (pb[0] + v[0] * 0.45 + s[0] * 0.42, pb[1] + v[1] * 0.45 + s[1] * 0.42)
        cam = rot_alrededor(cam, pa, aj.get("giro", 0))
        mb = medidas(pj[b])
        z = mb["ojos"] + 0.04 + aj.get("altura", 0)
        mira = (pa[0], pa[1], md[a]["ojos"] - 0.12 + aj.get("mira_altura", 0))
        k = aj.get("distancia", 1.0)
        cam = (pa[0] + (cam[0] - pa[0]) * k, pa[1] + (cam[1] - pa[1]) * k)
        cam = (cam[0] + (-norm(v2(cam, pa))[1]) * aj.get("lateral", 0), cam[1] + norm(v2(cam, pa))[0] * aj.get("lateral", 0))
        return (cam[0], cam[1], z), mira, dist3((cam[0], cam[1], z), mira), b

    if enc == "cenital":
        ancho = max([largo(v2(ps[x], ps[y])) for x in ps for y in ps] + [1.2]) + 1.0
        d = (ancho / 2) / math.tan(hf / 2) * aj.get("distancia", 1.0)
        mira = (c[0], c[1], 0.6 + aj.get("mira_altura", 0))
        cam = (c[0] + n[0] * 0.3 * d, c[1] + n[1] * 0.3 * d, tope + d * 1.2 + aj.get("altura", 0))  # casi cenital; las cabezas entran
        return cam, mira, d, None

    piso_suj = min(m["cabeza"] for m in md.values()) - 0.2   # el sujeto más bajo también entra
    if enc == "general":
        vext, zc, zcam = tope * 1.3 + 0.2, tope * 0.5, (1.35 if not any(pj[s].get("sentado") for s in suj) else 1.1)
    elif enc == "primer plano":
        h = max(pj[s]["altura"] for s in suj)
        vext = max(0.32 * h, tope + 0.1 - piso_suj)
        zc, zcam = tope + 0.1 - vext / 2, ojos
    elif enc == "inserto":
        foco = pl.get("foco")
        vext = 0.35
        if foco:
            c = (foco[0], foco[1]); zc = foco[2] if len(foco) > 2 else 0.8
        else:
            zc = max(m["pecho"] for m in md.values()) - 0.15
        zcam = zc + 0.35
    else:  # medio: de la cintura para arriba, con aire sobre la cabeza
        h = max(pj[s]["altura"] for s in suj)
        vext = max(0.62 * h + 0.2, tope + 0.15 - piso_suj)
        zc, zcam = tope + 0.15 - vext / 2, ojos
    perp = (-d_dir[1], d_dir[0])
    if len(ps) > 1:
        proy = [dot((p[0] - c[0], p[1] - c[1]), perp) for p in ps.values()]
        hext = max(proy) - min(proy) + (0.75 if enc != "primer plano" else 0.5)
    else:
        hext = 0.75 if enc in ("general", "medio") else 0.45
    d = max((vext / 2) / math.tan(vf / 2), (hext / 2) / math.tan(hf / 2)) * aj.get("distancia", 1.0)
    d = max(d, 0.6)
    cam = (c[0] + d_dir[0] * d + perp[0] * aj.get("lateral", 0), c[1] + d_dir[1] * d + perp[1] * aj.get("lateral", 0),
           zcam + aj.get("altura", 0))
    mira = (c[0], c[1], zc + aj.get("mira_altura", 0))
    return cam, mira, dist3(cam, mira), None


def rot_alrededor(p, centro, grados):
    if not grados:
        return p
    r = rot(v2(centro, p), grados)
    return (centro[0] + r[0], centro[1] + r[1])


def recorrido(pl, cam0, mira0, cam1, mira1):
    """Aplica el movimiento del plano. Devuelve cam_ini, cam_fin, mira_ini, mira_fin, amplitud de mano."""
    mov = pl.get("ajuste", {}).get("movimiento", pl.get("movimiento", "push-in")).lower()
    k = pl.get("ajuste", {}).get("intensidad", 1.0)
    def esc(m, c, f):
        return tuple(m[i] + (c[i] - m[i]) * f for i in range(3))
    d = dist3(cam0, mira0)
    f3 = tuple(c - m for c, m in zip(cam0, mira0))
    hor = norm((f3[0], f3[1]))
    r = (hor[1], -hor[0])  # derecha de la cámara (mirando hacia el sujeto)
    r = (-r[0], -r[1])
    amp = 0.0
    def lat(p, s):
        return (p[0] + r[0] * s, p[1] + r[1] * s, p[2])
    if "pull" in mov:
        ci, cf, mi, mf = esc(mira0, cam0, 1 - 0.11 * k), esc(mira1, cam1, 1 + 0.13 * k), mira0, mira1
    elif "lateral" in mov or "dolly" in mov:
        ci, cf = lat(cam0, -0.16 * d * k), lat(cam1, 0.16 * d * k)
        mi, mf = lat(mira0, -0.05 * d * k), lat(mira1, 0.05 * d * k)
    elif "pane" in mov:
        ci, cf = lat(cam0, -0.07 * d * k), lat(cam1, 0.07 * d * k)
        mi, mf = lat(mira0, -0.11 * d * k), lat(mira1, 0.11 * d * k)
    elif "mano" in mov:
        ci, cf, mi, mf = esc(mira0, cam0, 1 + 0.07 * k), esc(mira1, cam1, 1 - 0.07 * k), mira0, mira1
        amp = min(max(0.012 * d, 0.008), 0.03)
    elif "gr" in mov:  # grúa
        ci, cf = esc(mira0, cam0, 1.04), esc(mira1, cam1, 0.96)
        ci, cf = (ci[0], ci[1], ci[2] - 0.4 * k), (cf[0], cf[1], cf[2] + 0.45 * k)
        mi, mf = mira0, mira1
    elif "rbita" in mov or "orbit" in mov:
        a = rot_alrededor(cam0[:2], mira0[:2], -14 * k); b = rot_alrededor(cam1[:2], mira1[:2], 14 * k)
        ci, cf, mi, mf = (a[0], a[1], cam0[2]), (b[0], b[1], cam1[2]), mira0, mira1
    else:  # push-in (y cualquier otro)
        ci, cf, mi, mf = esc(mira0, cam0, 1 + 0.12 * k), esc(mira1, cam1, 1 - 0.12 * k), mira0, mira1
    # ningún plano quieto
    dd = dist3(ci, mi)
    u = norm3(tuple(m - c for m, c in zip(mf, cf)))
    for _ in range(200):  # empuja el final hacia el sujeto hasta recorrer el mínimo
        if dist3(ci, cf) >= EMPUJE_MIN * dd + 0.005:
            break
        cf = tuple(c + x * 0.01 * dd for c, x in zip(cf, u))
    return ci, cf, mi, mf, amp


# ---------------------------------------------------------------- chequeos
def _seg_dist(p, a, b):
    ab = v2(a, b); l2 = dot(ab, ab)
    u = 0 if l2 < 1e-9 else max(0, min(1, dot(v2(a, p), ab) / l2))
    q = (a[0] + ab[0] * u, a[1] + ab[1] * u)
    return largo(v2(q, p)), u


def en_cuadro(cam, mira, punto, lente, margen=0.92):
    vf, hf = fovs(lente)
    f = norm3(tuple(m - c for m, c in zip(mira, cam)))
    p = tuple(x - c for x, c in zip(punto, cam))
    prof = sum(a * b for a, b in zip(p, f))
    if prof <= 0.05:
        return False
    der = norm3((f[1], -f[0], 0.0))
    arr = cross(der, f)
    x = sum(a * b for a, b in zip(p, der)) / prof
    y = sum(a * b for a, b in zip(p, arr)) / prof
    return abs(x) <= math.tan(hf / 2) * margen and abs(y) <= math.tan(vf / 2) * margen


def lado_pantalla(cam, mira, punto):
    f = norm((mira[0] - cam[0], mira[1] - cam[1]))
    der = (f[1], -f[0])
    x = dot((punto[0] - cam[0], punto[1] - cam[1]), der)
    return "derecha" if x > 0.08 else ("izquierda" if x < -0.08 else "centro")


def norm3(v):
    l = math.sqrt(sum(x * x for x in v)) or 1
    return tuple(x / l for x in v)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def problemas(plan, pl, cams, n, hombro):
    """Lista de problemas del plano con su recorrido (cámara al inicio, a la mitad y al final)."""
    pj = plan["personajes"]
    suj = [s for s in pl["en_cuadro"] if s in pj] or list(pj)
    lente = pl.get("ajuste", {}).get("lente_mm", pl.get("lente_mm", 35))
    malos = []
    for (t, cam, mira) in cams:
        # 180°: la cámara se queda de su lado de la línea
        if pl.get("encuadre") != "cenital":
            centro = (sum(posicion(plan, s, t)[0] for s in suj) / len(suj), sum(posicion(plan, s, t)[1] for s in suj) / len(suj))
            if dot(norm(v2(centro, cam[:2])), n) < 0.05:
                malos.append("cruza la línea de 180°")
        for o, q in pj.items():
            po = posicion(plan, o, t); mo = medidas(q)
            dh = largo(v2(po, cam[:2]))
            if q.get("extra"):
                if dh < EXTRA_MIN:
                    malos.append(f"el extra {o} está a {dh:.1f} m del lente (mínimo {EXTRA_MIN})")
            lim = 0.3 if o == hombro else CUERPO_R + 0.2
            if dh < lim and cam[2] < mo["tope"] + 0.1:
                malos.append(f"la cámara queda dentro de {o}")
            if o not in suj and o != hombro:
                for s in suj:
                    ps = posicion(plan, s, t); ms = medidas(pj[s])
                    dd, u = _seg_dist(po, cam[:2], ps)
                    if 0.02 < u < 0.98 and dd < CUERPO_R + 0.08:
                        z = cam[2] + (ms["cabeza"] - cam[2]) * u
                        if z < mo["tope"]:
                            malos.append(f"{o} tapa a {s}")
        for s in suj:
            if s == hombro:
                continue
            ps = posicion(plan, s, t); ms = medidas(pj[s])
            if pl.get("encuadre") in ("general", "medio", "plano-contraplano", "primer plano", "cenital"):
                if not en_cuadro(cam, mira, (ps[0], ps[1], ms["cabeza"]), lente):
                    malos.append(f"la cabeza de {s} se sale del cuadro")
            if pl.get("encuadre") == "general" and not en_cuadro(cam, mira, (ps[0], ps[1], 0.05), lente, 0.98):
                malos.append(f"los pies de {s} se salen del cuadro (plano general)")
        cajas = cajas_set(plan)
        for c in cajas:
            if dentro(c, cam):
                malos.append(f"la cámara queda dentro de {c['nombre']}")
        for s in suj:
            if s == hombro:
                continue
            ps = posicion(plan, s, t); ms = medidas(pj[s])
            for c in cajas:
                if dentro(c, (ps[0], ps[1], ms["cintura"] + 0.03)) or dentro(c, (ps[0], ps[1], ms["pecho"])):
                    malos.append(f"{s} está metido dentro de {c['nombre']} (súbelo con \"z\" o muévelo)")
            for parte, z in (("la cara", ms["ojos"]), ("el cuerpo", ms["pecho"])):
                if pl.get("encuadre") == "primer plano" and parte == "el cuerpo":
                    continue
                tapa = tapado_por_set(cajas, cam, (ps[0], ps[1], z))
                if tapa:
                    malos.append(f"{tapa} tapa {parte} de {s}")
        for s in pl.get("habla", []):
            if s not in pj or s == hombro:
                continue
            ps = posicion(plan, s, t)
            ang = math.degrees(math.acos(max(-1, min(1, dot(mirada(plan, s, t), norm(v2(ps, cam[:2])))))))
            if ang > 85:
                malos.append(f"{s} habla de perfil o de espaldas a la cámara ({ang:.0f}°)")
        for imp in plan.get("importantes", []):
            ob = next((o for o in plan["set"] if o.get("nombre") == imp or o.get("tipo") == imp), None)
            if not ob:
                continue
            pp = ob["pos"]
            for o, q in pj.items():
                dd, u = _seg_dist(posicion(plan, o, t), cam[:2], pp)
                if 0.05 < u < 0.95 and dd < CUERPO_R:
                    malos.append(f"{o} tapa {imp}")
    return sorted(set(malos))


# ---------------------------------------------------------------- piezas del set que pueden tapar
SOLIDO = {  # tramo de altura que de verdad tapa (fracción del alto); None = no tapa (vidrio, piso, patas)
    "piso": None, "ventana": None, "auto": None, "silla": None, "lampara": None, "planta": None, "arbol": None,
    "mesa": (0.93, 1.0), "escritorio": (0.93, 1.0), "carrito": (0.4, 0.85),
}


def cajas_set(plan):
    out = []
    for ob in plan.get("set", []):
        t = ob.get("tipo")
        if t not in MUEBLES and t != "pared":
            continue
        tramo = SOLIDO.get(t, (0.0, 1.0))
        if tramo is None:
            continue
        w, d, h = (list(ob.get("tam") or MUEBLES.get(t, ([0.5, 0.5, 0.5], ""))[0]) + [0.0])[:3]
        z0 = ob.get("z", ob["pos"][2] if len(ob["pos"]) > 2 else 0.0)
        zb = {"ventana": 1.0, "tele": 0.9, "pantalla": 0.8}.get(t, 0.0)
        out.append({"nombre": ob.get("nombre", t), "c": (ob["pos"][0], ob["pos"][1]), "rot": ob.get("rot", 0),
                    "w": w, "d": d, "z0": z0 + zb + h * tramo[0], "z1": z0 + zb + h * tramo[1]})
    return out


def dentro(caja, p):
    q = rot((p[0] - caja["c"][0], p[1] - caja["c"][1]), -caja["rot"])
    return abs(q[0]) <= caja["w"] / 2 and abs(q[1]) <= caja["d"] / 2 and caja["z0"] <= p[2] <= caja["z1"]


def tapado_por_set(cajas, cam, punto, ignorar=()):
    for c in cajas:
        if c["nombre"] in ignorar:
            continue
        for i in range(1, 30):
            u = i / 30 * 0.94
            q = tuple(a + (b - a) * u for a, b in zip(cam, punto))
            if dentro(c, q):
                return c["nombre"]
    return None


# ---------------------------------------------------------------- resolver
def resolver(plan, res=RES, motor="workbench", cuadros_por_plano=4):
    global RES
    RES = tuple(res)
    fr = lambda s: int(round(s * FPS)) + 1
    total = int(round(plan["duracion"] * FPS))
    pj = plan["personajes"]
    avisos = []
    if plan.get("asientos_fijos") and plan.get("trayectorias"):
        avisos.append("asientos fijos: ignoré las trayectorias (nadie cambia de lugar)")
    if len(plan.get("poses", [])) > 3:
        avisos.append(f"hay {len(plan['poses'])} poses clave; el método pide de 1 a 3 (la actuación va en el prompt)")

    # personajes: claves cada 4 cuadros (posición y hacia dónde miran), sin ciclo de caminata
    per = []
    for nombre, p in pj.items():
        claves, prev = [], None
        for f in list(range(1, total + 1, 4)) + [total]:
            t = (f - 1) / FPS
            x, y = posicion(plan, nombre, t)
            m = mirada(plan, nombre, t)
            yaw = math.degrees(math.atan2(m[1], m[0]))
            if prev is not None:  # sin giros bruscos: máx 160°/s y sin vueltas de 360°
                while yaw - prev > 180: yaw -= 360
                while yaw - prev < -180: yaw += 360
                lim = 160 * 4 / FPS
                yaw = prev + max(-lim, min(lim, yaw - prev))
            prev = yaw
            claves.append({"f": f, "x": round(x, 4), "y": round(y, 4), "yaw": round(yaw, 2)})
        per.append({"nombre": nombre, "altura": p["altura"], "color": hex_rgb(p["color"]), "sentado": bool(p.get("sentado")),
                    "asiento_z": p.get("asiento_z", 0.45), "z": p.get("z", 0.0), "extra": bool(p.get("extra")), "claves": claves,
                    "poses": [{"pose": q["pose"], "f_ini": fr(q["ini"]), "f_fin": fr(q["fin"])}
                              for q in plan.get("poses", []) if q["quien"] == nombre]})

    camaras, paneles, informe = [], [], []
    _, n = eje_y_lado(plan, 0.0)
    for pl in plan["planos"]:
        f0, f1 = fr(pl["ini"]), min(fr(pl["fin"]) - 1, total)
        t0, t1 = pl["ini"], max(pl["ini"], pl["fin"] - 1 / FPS)
        lente = pl.get("ajuste", {}).get("lente_mm", pl.get("lente_mm", 35))
        mejor = None
        giros = [0] if "giro" in pl.get("ajuste", {}) else [0, 15, -15, 30, -30, 45, -45, 60, -60]
        for g in giros:
            pl["_giro_auto"] = g
            c0, m0, _, hombro = _encuadre(plan, pl, t0, n)
            c1, m1, _, _ = _encuadre(plan, pl, t1, n)
            ci, cf, mi, mf, amp = recorrido(pl, c0, m0, c1, m1)
            mid = tuple((a + b) / 2 for a, b in zip(ci, cf)); mmid = tuple((a + b) / 2 for a, b in zip(mi, mf))
            pr = problemas(plan, pl, [(t0, ci, mi), ((t0 + t1) / 2, mid, mmid), (t1, cf, mf)], n, hombro)
            if mejor is None or len(pr) < len(mejor[0]):
                mejor = (pr, g, ci, cf, mi, mf, amp, hombro)
            if not pr:
                break
        pr, g, ci, cf, mi, mf, amp, hombro = mejor
        pl.pop("_giro_auto", None)
        nombre = f"P{pl['n']}"
        claves = []
        if amp:
            for i, f in enumerate(range(f0, f1 + 1, 2)):
                u = suave((f - f0) / max(f1 - f0, 1)); tt = f / FPS
                ruido = (amp * (math.sin(tt * 1.7 + 1.3) + 0.5 * math.sin(tt * 3.1)),
                         amp * 0.6 * math.sin(tt * 2.3 + 0.4),
                         amp * (math.sin(tt * 2.1 + 2.0) + 0.4 * math.sin(tt * 3.7 + 1.0)))
                claves.append({"f": f, "loc": [ci[j] + (cf[j] - ci[j]) * u + ruido[j] for j in range(3)],
                               "mira": [mi[j] + (mf[j] - mi[j]) * u for j in range(3)]})
        else:
            claves = [{"f": f0, "loc": list(ci), "mira": list(mi)}, {"f": f1, "loc": list(cf), "mira": list(mf)}]
        d0 = dist3(ci, mi)
        lados = {s: lado_pantalla(ci, mi, posicion(plan, s, t0)) for s in pj if s in pl["en_cuadro"]}
        camaras.append({"nombre": nombre, "f_ini": f0, "f_fin": f1, "lente": lente, "claves": claves, "interp": "linear" if amp else "bezier"})
        recorrido_m = dist3(ci, cf)
        info = {"plano": pl["n"], "encuadre": pl.get("encuadre"), "lente_mm": lente,
                "fov_vertical": round(math.degrees(fovs(lente)[0]), 1), "movimiento": pl.get("ajuste", {}).get("movimiento", pl.get("movimiento")),
                "cam_ini_m": [round(x, 2) for x in ci], "cam_fin_m": [round(x, 2) for x in cf],
                "altura_cam_m": round(ci[2], 2), "distancia_m": round(d0, 2), "recorrido_m": round(recorrido_m, 2),
                "recorrido_pct": round(100 * recorrido_m / d0, 1), "giro_auto": g, "en_pantalla": lados,
                "problemas": pr}
        informe.append(info)
        for k in range(cuadros_por_plano):
            f = f0 + int((f1 - f0) * (k + 0.5) / cuadros_por_plano)
            paneles.append({"f": f, "camara": nombre,
                            "texto": f"{plan['escena']} P{pl['n']} {pl.get('encuadre')} {lente}mm {info['movimiento']} · {(f - 1) / FPS:.1f}s"})
    return {"escena": plan["escena"], "fps": FPS, "frames": total, "res": list(RES), "motor": motor,
            "set": plan["set"], "personajes": per, "camaras": camaras, "paneles": paneles,
            "informe": informe, "avisos": avisos}
