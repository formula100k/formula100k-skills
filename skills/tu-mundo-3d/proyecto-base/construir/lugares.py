# Los 3 lugares base. El personaje siempre camina sobre y = 0, de izquierda (-x) a derecha (+x).
# Entre SALTO0 y SALTO1 hay algo que saltar: arroyo, charco o pila de cojines.
from base import *
SALTO0, SALTO1 = 1.35, 2.55
def _pared(L, k, d): return L.get(k, d)

# ───────────────────────── NATURALEZA
def naturaleza(L):
    limpia(); random.seed(7); nieve = L.get("suelo") == "nieve"; arena = L.get("suelo") == "arena"
    pasto = hexa(L.get("color_suelo", "#eef2f7" if nieve else "#e2c48d" if arena else "#6f9a45")); send = hexa(L.get("color_sendero", "#d9e0ea" if nieve else "#efd9ae" if arena else "#b08a62"))
    tierra = hexa("#6b523f")
    def cauce(x, y): c = (SALTO0+SALTO1)/2+.28*math.sin(y*.9+.4)*sm(.8, 3, abs(y)); a = (SALTO1-SALTO0)/2; return 1-sm(a*.72, a*1.12, abs(x-c))
    def h(x, y):
        cam = 1-sm(.55, 1.7, abs(y)); z = .16*fbm(x, y, 5, .45)*(1-cam)+.010*fbm(x, y, 3, 3.5)+.10*sm(1.2, 3.5, -y); z -= 1.0*sm(2.3, 4.6, y+.5*fbm(x, 0, 3, .5))
        k = cauce(x, y); return z-k*.85+.30*fbm(x*1.3, y*1.3, 5, 2.1)*4*k*(1-k)
    def c(x, y, z):
        cam = 1-sm(.35, 1.15, abs(y)+.25*fbm(x, y, 4, 1.8)); g = .5+.5*fbm(x, y, 5, 1.6); a = mezcla(tono(pasto, .82), tono(pasto, 1.12), g); a = mezcla(a, send, cam)
        if z < -.05: a = mezcla(a, tono(tierra, .75+.5*g), sm(.05, .25, -z))
        return tono(mezcla(a, tono(tierra, .6+.7*g), sm(0, .09, cauce(x, y))), .88+.24*fbm(x, y, 3, 9)+.06)
    S = mat("suelo", "#808080", .95, vc=True); rejilla("suelo", -11, 13, -8, 6.5, 420, 260, h, c, S)
    hl = lambda x, y: -.9+2.4*sm(17, 34, y+2.5*fbm(x, 1, 3, .12))+1.1*fbm(x, y, 5, .13)*sm(20, 32, y)+5*sm(34, 62, y)
    rejilla("lejos_orilla", -60, 60, 15, 64, 200, 90, hl, lambda x, y, z: mezcla(tono(pasto, .72), tono(pasto, 1.0), .5+.5*fbm(x, y, 4, .3)), S)
    fondo = L.get("fondo", "nevados")
    def monte(n, y, ancho, alto, sem, base, lnieve, pico, roca, detalle):
        def hh(x, yy):
            u = (yy-y)/26; r = noise.ridged_multi_fractal(Vector((x*.030+sem, yy*.030, sem)), 1.0, 2.1, 7, 1.0, 2.0) if detalle else 1.1+.5*fbm(x, yy, 4, .03, sem)
            return base+alto*(.45+sum(a*math.exp(-((x-q)/w)**2) for q, w, a in pico))*(.30+.42*r)*max(0, 1-abs(u))**.85
        rejilla(n, -ancho, ancho, y-26, y+26, 300, 90, hh, lambda x, yy, z: tono(mezcla(roca, "#f1f4ff", sm(lnieve-3, lnieve+5, z+5*fbm(x, yy, 5, .12))), .85+.25*fbm(x, yy, 4, .5)), mat(n, "#808080", .95, vc=True))
    if fondo == "nevados": monte("lejos_cerros", 78, 105, 8, 3.1, 0, 60, [(-34, 22, .7), (34, 24, .6)], tono(pasto, .7), False); monte("lejos_nevados", 128, 150, 40, 8.4, 0, 21, [(-12, 17, 1.05), (22, 20, .7), (-58, 26, .5)], "#5d6378", True)
    elif fondo == "colinas": monte("lejos_cerros", 70, 105, 9, 3.1, 0, 90, [(-24, 18, .9), (30, 20, .8)], tono(pasto, .85), False); monte("lejos_nevados", 112, 140, 17, 5.2, 0, 90, [(-6, 26, .8), (48, 30, .6)], mezcla(pasto, "#7f9bb8", .45), False)
    # casita con luz
    if L.get("casa", True):
        C = vacio("casa"); ad, te = mat("muro", L.get("color_casa", "#f0dcc0"), .95), mat("teja", L.get("color_techo", "#c0563a"), .85); ma, lu, pi = mat("madera", "#6b452c", .8), mat("ventana_luz", "#ffc66e", .5, 5), mat("piedra", "#8b8782", .9)
        caja("c1", (4.2, 2.8, 2.1), (0, 0, 1.05), ad, .08, C); caja("c2", (4.35, 2.95, .4), (0, 0, .2), pi, .08, C); malla("c3", [(-2.1,-1.4,2.1),(-2.1,1.4,2.1),(-2.1,0,3.2),(2.1,-1.4,2.1),(2.1,1.4,2.1),(2.1,0,3.2)], [(0,2,1),(3,4,5)], ad, suave=False, padre=C)
        for s in (-1, 1):
            for i in range(7): t = (i+.5)/7; caja("c4", (4.9, .34, .12), (0, s*(1.75-1.75*t), 1.98+1.28*t), te, .04, C, (s*-.63, 0, 0))
        caja("c5", (4.95, .28, .2), (0, 0, 3.33), te, .06, C); caja("c6", (.8, .1, 1.45), (.95, -1.42, .75), ma, .03, C); caja("c7", (.85, .06, .75), (-1.15, -1.42, 1.2), lu, 0, C); caja("c8", (.5, .5, 1.2), (1.3, .5, 3.3), pi, .05, C)
        for z in (.8, 1.2, 1.6): caja("c9", (.95, .12, .07), (-1.15, -1.45, z), ma, .01, C)
        caja("ca", (.07, .12, .8), (-1.15, -1.45, 1.2), ma, .01, C); C.location = (-2.2, 25, hl(-2.2, 25)-.15); C.rotation_euler[2] = .24; C.scale = (1.25,)*3; vacio("chimenea", (1.3, .5, 4), C)
    # piezas que el motor siembra
    pi = mat("piedra", L.get("color_piedras", "#a39c94"), .9)
    for i in range(5):
        o = bola(f"piedra_{i}", 1, (0, 0, 0), pi)
        for v in o.data.vertices: d = v.co.normalized(); q = 1+.33*fbm(d.x+i*7, d.y, 2, .9, d.z)+.06*fbm(d.x+i*3, d.y, 4, 3.2, d.z); v.co = Vector((d.x*q, d.y*q*.85, d.z*q*.62))
    vs, fs, cs = [], [], []; b0, b1 = (tono(pasto, .55), tono(pasto, 1.35)) if not (nieve or arena) else (hexa("#7c6a3e"), hexa("#d9bd78"))
    for k in range(60):
        a = random.random()*6.283; r = random.random()**.6*.09; l = random.uniform(.16, .40); b = random.uniform(.12, .55)*l; w = .0085; dx, dy = math.cos(a), math.sin(a); n0 = len(vs)
        for s in range(5): t = s/4; ww = w*(1-t*.92); cx, cy = dx*(r+b*t*t), dy*(r+b*t*t); z = l*(t-.18*t*t); vs += [(cx-dy*ww, cy+dx*ww, z), (cx+dy*ww, cy-dx*ww, z)]; q = mezcla(b0, b1, t*.85+.15*random.random()); cs += [q, q]
        fs += [(n0+2*s, n0+2*s+1, n0+2*s+3, n0+2*s+2) for s in range(4)]
    malla("mata", vs, fs, mat("mata", "#808080", .9, vc=True), cs)
    if L.get("flores", not nieve):
        for i, q in enumerate(L.get("color_flores", ["#f6c945", "#f2f0ff", "#ee6f8e"])[:3]):
            f = vacio(f"flor_{i}"); tubo("t", [(0, 0, .05*k) for k in range(5)], .007, mat("tallo", "#4f8a45", .8), f, lados=6)
            for k in range(6): a = k*math.tau/6; bola("p", .030, (.036*math.cos(a), .036*math.sin(a), .215), mat("petalo"+str(i), q, .7), f, (1, 1, .4), 2)
            bola("c", .022, (0, 0, .225), mat("polen", "#e79a2e", .7), f, sub=2)
    ar = L.get("arboles", "redondos"); T = vacio("arbol"); ho, tr = mat("hojas", L.get("color_hojas", "#4d7f3c"), .95), mat("tronco", "#6e4a31", .9)
    if ar == "redondos":
        cil("t", .16, 2.2, (0, 0, 1.1), tr, T, .07)
        for i in range(9):
            o = bola("h", random.uniform(.45, .75), (random.uniform(-.6, .6), random.uniform(-.55, .55), 1.9+i*.17), ho, T)
            for v in o.data.vertices: v.co *= 1+.22*noise.noise(v.co*3+Vector((i, 0, 0)))+.20*noise.noise(v.co*9)
    elif ar == "pinos":
        cil("t", .13, .9, (0, 0, .4), tr, T, .09)
        for i in range(5):
            o = cil("h", 1.0-.17*i, 1.0, (0, 0, 1.05+.55*i), ho, T, .05, v=40)
            for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1+.10*math.sin(a*9+i*2); v.co.x *= q; v.co.y *= q
            if nieve: cil("n", .74-.13*i, .62, (0, 0, 1.27+.55*i), mat("nieve", "#f4f7fd", .9), T, .04, v=40)
    elif ar == "palmeras":
        tubo("t", [(.7*(k/12)**2, 0, 3.6*k/12) for k in range(13)], .13, tr, T, .08)
        for i in range(9):
            a = i*math.tau/9; vs, fs = [], []
            for k in range(9): t = k/8; r = 1.7*t; z = 3.6+.45*math.sin(t*2.2)-1.0*t*t; w = .24*math.sin(math.pi*min(1, t*.9+.08)); vs += [(.7+r*math.cos(a)-w*math.sin(a), r*math.sin(a)+w*math.cos(a), z-.10), (.7+r*math.cos(a), r*math.sin(a), z), (.7+r*math.cos(a)+w*math.sin(a), r*math.sin(a)-w*math.cos(a), z-.10)]
            for k in range(8): fs += [(3*k, 3*k+1, 3*k+4, 3*k+3), (3*k+1, 3*k+2, 3*k+5, 3*k+4)]
            o = malla("h", vs, fs, ho, padre=T); o.modifiers.new("s", "SOLIDIFY").thickness = .02
    exporta("lugar.glb")

# ───────────────────────── CUARTO
def cuarto(L):
    limpia(); random.seed(5); tipo = L.get("tipo_cuarto", "dormitorio"); ac, ac2 = L.get("acento", "#e07a5f"), L.get("acento2", "#81b29a")
    par, par2, pi = mat("pared", L.get("color_pared", "#e9cfae"), .95), mat("zocalo", "#fbf4e8", .7), L.get("color_piso", "#b57b4c"); ma, mo = mat("madera", L.get("color_muebles", "#c08a5a"), .6), mat("madera2", tono(L.get("color_muebles", "#c08a5a"), .62), .7)
    t1, t2, bl, os_ = mat("tela1", ac, .95), mat("tela2", ac2, .95), mat("blanco", "#fbf3e6", .85), mat("oscuro", "#2c2a2e", .5); Y = 2.6; X0, X1 = -6.5, 7.5; H = 4.6
    # piso de tablas
    for i in range(int((X1-X0)/1.4)+1):
        for j in range(31): o = caja("tabla", (1.39, .243, .06), (X0+.7+i*1.4-(j % 2)*.7, -4.95+j*.25, -.03), mat(f"piso{(i*7+j*5) % 5}", tono(pi, .86+.07*((i*7+j*5) % 5)), .55), .008)
    # pared del fondo con hueco de ventana
    vx, vz, vw, vh = L.get("ventana_x", .5), 2.25, 1.9, 1.7; g = .16
    caja("lejos_p1", (vx-vw/2-X0, g, H), ((X0+vx-vw/2)/2, Y+g/2, H/2), par, 0); caja("p2", (X1-vx-vw/2, g, H), ((X1+vx+vw/2)/2, Y+g/2, H/2), par, 0)
    caja("p3", (vw, g, vz-vh/2), (vx, Y+g/2, (vz-vh/2)/2), par, 0); caja("p4", (vw, g, H-vz-vh/2), (vx, Y+g/2, (H+vz+vh/2)/2), par, 0); caja("techo", (X1-X0, Y+3.6, .1), ((X0+X1)/2, (Y-3.6)/2+.2, H+.05), par2, 0); caja("pz", (g, 6.4, H), (X0, 0, H/2), par, 0); caja("pd", (g, 6.4, H), (X1, 0, H/2), par, 0)
    caja("zoc", (X1-X0, .04, .16), ((X0+X1)/2, Y-.02, .08), par2, .01)
    for a, b, x, z in ((vw+.2, .1, 0, vh/2), (vw+.3, .12, 0, -vh/2), (.1, vh, -vw/2, 0), (.1, vh, vw/2, 0), (.05, vh, 0, 0), (vw, .05, 0, .1)): caja("marco", (a, .2, b), (vx+x, Y+.02, vz+z), par2, .012)
    for s in (-1, 1):  # cortinas con ondas
        vs, fs, W = [], [], 40
        for j in range(2):
            for i in range(W+1): u = i/W; vs.append((vx+s*(vw/2+.33-.52*u), Y-.13+.045*math.sin(u*28), [vz+vh/2+.28, vz-vh/2-.35][j]))
        o = malla("cortina", vs, [(i, i+1, W+2+i, W+1+i) for i in range(W)], t1); o.modifiers.new("s", "SOLIDIFY").thickness = .015
    o = cil("riel", .022, vw+1.1, (vx, Y-.13, vz+vh/2+.29), mo, rot=(0, math.pi/2, 0))
    # tapete y lo que hay que saltar
    al = mat("tapete", ac2, 1); o = cil("tapete", 1.25, .03, (-1.1, -.05, .012), al, v=64); o.scale = (1.25, .8, 1); o = cil("tapete2", 1.08, .032, (-1.1, -.05, .014), bl, v=64); o.scale = (1.25, .8, 1); o = cil("tapete3", .98, .034, (-1.1, -.05, .016), al, v=64); o.scale = (1.25, .8, 1)
    m = (SALTO0+SALTO1)/2
    for i, (q, s, r) in enumerate([(t1, .74, .1), (bl, .66, -.2), (t2, .60, .25)][:3]):
        o = caja("cojin", (s, s*.9, .17), (m+.02*(i-1), 0, .085+.135*i), q, .08, rot=(0, 0, r))
    def plantita(x, y, z, e=1.0, k=9):
        P = vacio("planta", (x, y, z)); P.scale = (e,)*3; cil("mac", .13, .24, (0, 0, .12), mat("maceta", "#cf7a55", .8), P, .17, bis=.012); cil("tie", .15, .01, (0, 0, .225), mo, P)
        for i in range(k):
            a = i*2.4; l = .34+.22*((i*37) % 10)/10; vs, fs = [], []
            for q in range(8): t = q/7; r = l*.75*t**1.3; zz = .22+l*(1.35*t-.55*t*t); w = .075*math.sin(math.pi*min(1, t*.93+.05)); vs += [(r*math.cos(a)-w*math.sin(a), r*math.sin(a)+w*math.cos(a), zz+.02), (r*math.cos(a), r*math.sin(a), zz), (r*math.cos(a)+w*math.sin(a), r*math.sin(a)-w*math.cos(a), zz+.02)]
            for q in range(7): fs += [(3*q, 3*q+1, 3*q+4, 3*q+3), (3*q+1, 3*q+2, 3*q+5, 3*q+4)]
            o = malla("hoja", vs, fs, mat("hojas", "#4f8a55", .6), padre=P); o.modifiers.new("s", "SOLIDIFY").thickness = .006
    def libros(x, y, z, n, alto=.34):
        for i in range(n): w = random.uniform(.05, .09); hh = alto*random.uniform(.75, 1); caja("libro", (w, .22, hh), (x+w/2, y, z+hh/2), random.choice([t1, t2, bl, mo, mat("libro3", "#3f5d7d", .8), mat("libro4", "#e9b44c", .8)]), .006); x += w+.004
    def lampara(x, y, z, k=0):
        cil("lb", .11, .03, (x, y, z+.015), os_, bis=.008); cil("lp", .012, .34, (x, y, z+.19), os_, v=10); o = cil("lt", .19, .24, (x, y, z+.44), mat("pantalla_luz", "#ffd9a0", .8, 1.1), r2=.12, v=36); vacio(f"foco_{k}", (x, y-.28, z+.42))
    def cuadro(x, z, w, h, k):
        caja("cm", (w, .05, h), (x, Y-.03, z), ma, .01); caja("cf", (w-.09, .052, h-.09), (x, Y-.033, z), bl, 0)
        if k == 0: o = cil("cs", h*.2, .056, (x, Y-.034, z+.05), t1, rot=(math.pi/2, 0, 0), v=40); caja("cb", (w-.12, .058, h*.24), (x, Y-.034, z-h*.28), t2, 0)
        else:
            for i in range(3): caja("cb", ((w-.2)/3-.02, .056, h*(.25+.17*i)), (x+(i-1)*(w-.2)/3, Y-.034, z-h*.36+h*(.25+.17*i)/2), [t1, t2, mo][i], 0)
    def mesa(x, w, z=.86, y=2.05, d=.85):
        caja("me", (w, d, .07), (x, y, z), ma, .015)
        for a in (-1, 1):
            for b in (-1, 1): caja("mp", (.08, .08, z), (x+a*(w/2-.08), y+b*(d/2-.08), z/2), mo, .012)
    # repisa con libros, siempre a la izquierda
    for z in (.10, .72, 1.34, 1.96, 2.58): caja("rep", (1.5, .36, .05), (-3.6, 2.38, z), ma, .008)
    for x in (-4.35, -2.85): caja("repl", (.05, .38, 2.54), (x, 2.38, 1.33), ma, .008)
    libros(-4.28, 2.36, .125, 9); libros(-4.28, 2.36, .745, 6); libros(-3.5, 2.36, 1.365, 7); libros(-4.28, 2.36, 1.985, 5); plantita(-3.15, 2.36, .745, .75); plantita(-4.0, 2.36, 1.365, .7); bola("esfera", .14, (-3.15, 2.34, 2.12), t1); caja("cubo", (.2, .2, .2), (-3.5, 2.34, 2.08), t2, .02, rot=(0, 0, .5))
    if tipo == "dormitorio":
        caja("ca1", (2.7, 1.35, .26), (3.75, 1.75, .32), ma, .04); caja("ca2", (2.6, 1.28, .26), (3.75, 1.74, .55), bl, .10); caja("ca3", (1.75, 1.42, .16), (3.35, 1.72, .66), t1, .07); caja("ca4", (.20, 1.44, .175), (4.18, 1.72, .665), bl, .06); caja("ca5", (.12, 1.45, 1.15), (5.12, 1.75, .6), ma, .05); caja("alm", (.52, .82, .2), (4.72, 1.72, .77), bl, .09, rot=(0, -.25, 0))
        for x in (2.5, 5.0): caja("cp", (.1, 1.2, .2), (x, 1.75, .1), mo, .01)
        mesa(-1.35, 1.35, .72, 2.15, .62); lampara(-1.75, 2.15, .755); libros(-1.25, 2.2, .755, 4, .28); cuadro(-1.35, 2.35, .95, 1.15, 0); cuadro(2.85, 2.55, .75, .9, 1); cuadro(4.2, 2.35, 1.1, .8, 0)
    elif tipo == "cocina":
        for x in (2.3, 3.2, 4.1, 5.0): caja("mu", (.88, .74, .88), (x, 2.2, .46), t2, .02); caja("mt", (.3, .03, .03), (x, 1.81, .72), mo, .01)
        caja("enc", (3.7, .82, .07), (3.65, 2.18, .93), bl, .02); mesa(-1.35, 1.35, .86, 2.1, .7)
        for x in (2.6, 3.6, 4.6): caja("al", (.95, .4, .85), (x+.1, 2.36, 2.75), t2, .02); caja("at", (.03, .03, .22), (x+.42, 2.14, 2.52), mo, .008)
        for i, (x, r) in enumerate([(2.2, .13), (2.52, .10), (2.8, .12)]): cil("fr", r, .26-.05*i, (x, 2.2, 1.095-.025*i), [t1, bl, mo][i], bis=.02); bola("ft", .03, (x, 2.2, 1.25-.05*i), mo)
        cil("ol", .20, .20, (3.65, 2.12, 1.07), t1, bis=.02); cil("ot", .205, .03, (3.65, 2.12, 1.185), t1, bis=.01); bola("ob", .03, (3.65, 2.12, 1.22), os_); lampara(4.9, 2.2, .965)
        for i in range(5): bola("pan", .10, (-1.65+.15*i, 2.05+.05*(i % 2), .96), mat("pan", "#d99a55", .85), esc=(1, .8, .65))
        plantita(-1.0, 2.2, .895, .7); cuadro(-1.35, 2.35, .95, 1.15, 0)
    else:  # estudio
        mesa(3.65, 2.7, .92, 2.05, .85); caja("mon", (1.15, .05, .70), (3.6, 2.2, 1.50), os_, .02); caja("mop", (1.07, .052, .62), (3.6, 2.197, 1.50), mat("pantalla_luz2", L.get("color_pantalla", "#8ec9ff"), .4, 1.6), 0); caja("mo2", (.08, .06, .25), (3.6, 2.25, 1.07), os_, .01); caja("mo3", (.4, .24, .02), (3.6, 2.2, .965), os_, .005)
        caja("tec", (.75, .24, .03), (3.5, 1.85, .97), bl, .01); lampara(4.65, 2.1, .955); libros(2.4, 2.15, .955, 4, .3); vacio("foco_1", (3.6, 1.7, 1.5)); caja("asi", (.62, .6, .12), (3.55, 1.25, .56), t1, .05); caja("esp", (.6, .1, .7), (3.55, .98, 1.0), t1, .05); cil("pie", .035, .5, (3.55, 1.25, .28), os_); cil("bas", .28, .04, (3.55, 1.25, .03), os_, bis=.01)
        mesa(-1.35, 1.2, .72, 2.15, .6); plantita(-1.6, 2.15, .755, .8); cuadro(-1.35, 2.45, .95, 1.15, 0); cuadro(2.65, 2.75, .75, .75, 1); cuadro(4.6, 2.8, .7, .9, 0)
    plantita(-2.25, 2.2, 0, 1.9, 12); plantita(6.0, 1.9, 0, 2.2, 13)
    # guirnalda de foquitos
    lu = mat("foquito_luz", "#ffd48a", .5, 1.7); pts = []
    for i in range(6):
        for k in range(10): u = k/10; pts.append((-6+i*2.2+2.2*u, Y-.08, 3.95-.32*4*u*(1-u)))
    tubo("cable", pts, .008, os_, lados=6)
    for p in pts[2::3]: bola("fo", .042, (p[0], p[1], p[2]-.05), lu, sub=3)
    vacio("ventana", (vx, Y, vz)); exporta("lugar.glb")

# ───────────────────────── CALLE
def calle(L):
    limpia(); random.seed(L.get("semilla", 4)); cols = L.get("colores_fachadas", ["#e8a87c", "#7fb7a6", "#f3d08b", "#d9737a", "#8fa9cf"]); ts = L.get("letreros", ["PAN", "CAFÉ", "FLORES", "LIBROS", "TÉ"]); ac = L.get("acento", "#c8473d")
    bl, mo, os_, pi = mat("blanco", "#fbf3e6", .8), mat("madera", "#7a4e33", .7), mat("oscuro", "#2b2b30", .5), mat("borde", "#c9c2b8", .9); Y = 2.35
    # vereda de losetas, cordón y calzada
    for i in range(28):
        for j in range(10): caja("los", (.60, .60, .08), (-7.6+i*.61+(j % 2)*.3, -2.77+j*.61, -.04), mat(f"loseta{(i*5+j*3) % 4}", tono(L.get("color_vereda", "#cbbba8"), .84+.07*((i*5+j*3) % 4)), .85), .014)
    caja("cor", (17.5, .22, .14), (.6, -3.20, -.07), pi, .03); caja("lejos_calz", (60, 14, .1), (0, -10.3, -.19), mat("asfalto", "#4a4a52", .7), 0)
    caja("lejos_fondo", (60, .3, .1), (0, 8, -.1), pi, 0)
    def tienda(x, w, h, col, t, k):
        F, F2 = mat("fach"+str(k), col, .9), mat("fachb"+str(k), tono(col, .72), .9); lu = mat("vitrina_luz", "#ffd9a0", .6, 1.5); caja("m", (w-.02, 2.4, h), (x, Y+1.2, h/2), F, .03); caja("z", (w, 2.44, .32), (x, Y+1.2, .16), F2, .02); caja("co", (w+.10, .5, .16), (x, Y+.12, h+.02), F2, .03); caja("co2", (w+.02, .2, .10), (x, Y-.02, 2.72), F2, .02)
        pu = x+(w/2-.62)*(1 if k % 2 else -1); vi = x-(.52)*(1 if k % 2 else -1); vw = w-1.65
        caja("pu", (.86, .1, 1.95), (pu, Y-.02, .98), mo, .02); caja("pv", (.56, .11, .95), (pu, Y-.03, 1.32), lu, 0); bola("pe", .035, (pu+.33, Y-.1, .92), mat("bronce", "#d9a441", .3, metal=.7), sub=3)
        caja("vm", (vw+.16, .12, 1.36), (vi, Y-.02, 1.25), bl, .02); caja("vv", (vw, .13, 1.2), (vi, Y-.03, 1.25), lu, 0); caja("vr", (.045, .15, 1.2), (vi, Y-.03, 1.25), bl, 0); caja("ve", (vw+.2, .28, .07), (vi, Y-.12, .57), bl, .015)
        caja("vs", (vw, .2, .035), (vi, Y-.10, 1.20), mo, .006)
        for i in range(2*int(vw/.2)):  # cosas en la vitrina
            q = random.choice([mat("fach"+str((k+1) % 5), cols[(k+1) % len(cols)], .9), mat("fachb"+str(k), "#ffffff", .9), mo, bl]); nn = int(vw/.2); zz = .62 if i < nn else 1.22; a = vi-vw/2+.13+(i % nn)*(vw-.26)/max(1, nn-1); (bola("c", .085, (a, Y-.13, zz+.075), q, sub=3) if i % 3 == 0 else cil("c", .07, .17+.10*(i % 2), (a, Y-.13, zz+.085+.05*(i % 2)), q, r2=.085, bis=.01) if i % 3 == 1 else caja("c", (.15, .1, .15), (a, Y-.13, zz+.075), q, .015))
        n = 9; an = (w-.35)/n  # toldo a rayas
        for i in range(n):
            q = mat("toldo"+str(k), tono(col, .62) if k % 2 else ac, .9) if i % 2 == 0 else bl; a = x-(w-.35)/2+an*(i+.5); caja("to", (an+.002, .92, .03), (a, Y-.36, 2.42), q, 0, rot=(.72, 0, 0)); W = 14; malla("tf", [(a+an/2*math.cos(math.pi+math.pi*j/W), Y-.712, 2.112+an*.62*math.sin(math.pi+math.pi*j/W)) for j in range(W+1)], [tuple(range(W+1))], q, suave=False).modifiers.new("s", "SOLIDIFY").thickness = .025
        caja("le", (min(w-.7, 2.0), .08, .42), (x, Y-.06, 3.02), mat("letrero", "#3a2c28", .7), .03); texto("lt", t, .30, (x, Y-.115, 3.02), mat("letra_luz", "#ffe6b8", .6, 1.3), ancho=min(w-1.0, 1.7))
        for r in range(2):
            z = 3.95+r*1.35
            if z+.6 > h: break
            for s in (-1, 1):
                a = x+s*w*.23; enc = random.random() < .6; caja("wm", (.74, .1, .98), (a, Y-.01, z), bl, .015); caja("wv", (.62, .11, .86), (a, Y-.02, z), mat("casa_luz", "#ffcf87", .5, 1.9) if enc else mat("vidrio", "#5a7288", .15), 0); caja("wr", (.035, .13, .86), (a, Y-.02, z), bl, 0); caja("wr2", (.62, .13, .035), (a, Y-.02, z+.08), bl, 0)
                caja("wj", (.8, .2, .14), (a, Y-.13, z-.56), mo, .015)
                for i in range(7): bola("wh", .075, (a-.33+.11*i, Y-.15+.03*(i % 2), z-.45), mat("hojas", "#548a4d", .9), sub=2); (bola("wf", .035, (a-.33+.11*i, Y-.21, z-.41), mat("flor"+str(i % 2), ["#f08fa0", "#fbf0d8"][i % 2], .8), sub=2) if i % 2 else None)
    x = -7.3
    for k in range(6): w = [2.9, 2.6, 3.0, 2.7, 2.9, 2.8][k]; tienda(x+w/2, w, [5.7, 4.75, 6.3, 5.0, 6.1, 5.2][k], cols[k % len(cols)], ts[k % len(ts)], k); x += w+.02
    # poste con luz, banca, macetas y foquitos
    for i, px in enumerate((-2.55, 3.75)):
        cil("po", .13, .22, (px, 1.25, .11), os_, r2=.09, bis=.01); cil("p2", .042, 2.95, (px, 1.25, 1.6), os_, v=16); cil("p3", .16, .30, (px, 1.25, 3.2), mat("farola_luz", "#ffd08a", .5, 5), r2=.21, v=6); cil("p4", .28, .16, (px, 1.25, 3.43), os_, r2=.03, v=6); cil("p5", .17, .04, (px, 1.25, 3.04), os_, v=6); vacio(f"foco_{i}", (px, .95, 3.1))
    for i in range(4): caja("ba", (1.35, .085, .04), (.05, 1.55+.105*i, .46), mo, .01)
    for i in range(3): caja("bb", (1.35, .035, .09), (.05, 1.95+.02*i, .60+.12*i), mo, .01)
    for a in (-.52, .62): caja("bp", (.05, .42, .45), (a, 1.72, .22), os_, .01); caja("bq", (.05, .05, .5), (a, 1.97, .65), os_, .01)
    def maceta(x, y, e, k):
        cil("mc", .19*e, .36*e, (x, y, .18*e), mat("maceta"+str(k % 2), ["#c8704c", "#e9dfd0"][k % 2], .85), r2=.25*e, bis=.012)
        for i in range(13):
            a = i*2.4; r = .20*e*math.sqrt(i/13); bola("mh", .13*e, (x+r*math.cos(a), y+r*math.sin(a), .47*e+.10*e*math.cos(i)), mat("hojas", "#548a4d", .9), sub=2)
            if i % 3 == 0: bola("mf", .05*e, (x+r*1.5*math.cos(a), y+r*1.5*math.sin(a)-.04, .58*e+.06*math.cos(i)), mat("flor"+str(k % 2), ["#f08fa0", "#fbf0d8"][k % 2], .8), sub=2)
    for i, (a, b, e) in enumerate([(-4.3, 1.8, 1.0), (-3.75, 1.7, .72), (1.55, 1.75, 1.05), (2.15, 1.65, .75), (5.6, 1.75, 1.1), (-6.3, 1.7, .9)]): maceta(a, b, e, i)
    lu = mat("foquito_luz", "#ffd48a", .5, 5); pts = []
    for i in range(5):
        for k in range(12): u = k/12; pts.append((-7+i*3.1+3.1*u, 1.25-.9*math.sin(i*1.9), 3.75-.50*4*u*(1-u)))
    for i in range(5): s = pts[i*12:(i+1)*12]; tubo("cab", s+[(s[-1][0]+.26, s[-1][1], 3.75)], .008, os_, lados=6)
    for p in pts[1::3]: bola("fo", .045, (p[0], p[1], p[2]-.06), lu, sub=3)
    exporta("lugar.glb")
