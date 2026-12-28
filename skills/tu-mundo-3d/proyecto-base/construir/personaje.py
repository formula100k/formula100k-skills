# Construye el personaje a partir de mundo.json. Todo cuelga de un cuerpo con forma matemática,
# así el gorro, la bufanda o el delantal calzan solos en cualquier cuerpo. Mira hacia -Y.
from base import *
CADERA = .24
FORMAS = {  # ancho, fondo, alto (mitades), «cuadratura», cuánto se angosta arriba
    "redondo": (.35, .30, .36, 2.5, .10), "bloque": (.36, .26, .31, 7, 0), "alto": (.27, .24, .45, 3.0, .06), "gota": (.36, .31, .40, 2.3, .34)}
def construye(P):
    limpia(); random.seed(3)
    A, B, C, N, K = FORMAS.get(P.get("cuerpo", "redondo"), FORMAS["redondo"]); ZC = CADERA-.07+C
    col = P.get("color", "#e8825a"); c2 = P.get("color2", "#fbeedd"); ac = P.get("acento", "#d8443c")
    piel, claro, rosa = mat("piel", col, .72), mat("claro", c2, .75), mat("mejilla", P.get("mejillas", "#f0907f"), .8)
    tela, tela2 = mat("tela", ac, .92), mat("tela2", P.get("acento2", "#f6e3bd"), .92); osc, bri = mat("ojo", "#17120f", .18), mat("brillo", "#ffffff", .3, .6)
    R = vacio("personaje"); T = vacio("cuerpo", (0, 0, CADERA), R)   # todo lo del cuerpo va relativo a la cadera
    af = lambda z: 1-K*(z+1)/2                                        # z normalizada -1..1
    def frente(x, zn, k=1.0):                                         # y de la superficie delantera
        r = max(0, 1-abs(x/(A*k*af(zn)))**N-abs(zn)**N); return -B*k*af(zn)*r**(1/N)
    Z = lambda zn: ZC-CADERA+zn*C
    def anillo(n, z0, z1, k, m, filas=16, tapa=False, arco=(0, math.tau), kz=0):   # banda que sigue el cuerpo entre dos alturas
        vs, fs, M = [], [], 72; cerr = arco[1]-arco[0] > 6.2; W = M if cerr else M+1
        for j in range(filas+1):
            zn = z0+(z1-z0)*(j/filas if not tapa else math.sin(j/filas*math.pi/2)); r = max(0, 1-min(1, abs(zn))**N)**(1/N); q = k+(kz*math.sin(math.pi*j/filas))
            for i in range(W):
                a = arco[0]+(arco[1]-arco[0])*i/M; c, s = math.cos(a), math.sin(a); e = 1/((abs(c)**N+abs(s)**N)**(1/N))
                vs.append((A*q*af(zn)*r*c*e, B*q*af(zn)*r*s*e, Z(zn)+(k-1)*C*zn*.9))
        fs = [(j*W+i, j*W+(i+1)%W, (j+1)*W+(i+1)%W, (j+1)*W+i) for j in range(filas) for i in range(M)]
        o = malla(n, vs, fs, m, padre=T); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = .022; s.offset = -1; return o
    def parche(n, cx, cz, rx, rz, m, sep=.004, cuad=2.2):              # mancha pegada al frente (panza, mejilla, bolsillo)
        vs, fs, F, M = [(cx, frente(cx, cz)-sep, Z(cz))], [], 10, 40
        for j in range(1, F+2):                                          # el último aro se mete en el cuerpo: borde limpio
            for i in range(M):
                a = i*math.tau/M; c, s = math.cos(a), math.sin(a); e = (abs(c)**cuad+abs(s)**cuad)**(-1/cuad)*min(j, F)/F; x, zn = cx+rx*c*e, cz+rz/C*s*e
                vs.append((x, frente(x, zn)-(sep if j <= F else -.02), Z(zn)))
        fs = [(0, 1+i, 1+(i+1)%M) for i in range(M)]+[(1+(j-1)*M+i, 1+j*M+i, 1+j*M+(i+1)%M, 1+(j-1)*M+(i+1)%M) for j in range(1, F+1) for i in range(M)]
        o = malla(n, vs, fs, m, padre=T); arregla(o); return o
    # cuerpo
    vs, fs, F, M = [], [], 48, 72
    for j in range(F+1):
        zn = -math.cos(math.pi*j/F); zn = math.copysign(abs(zn)**(1 if N < 4 else .55), zn); r = max(0, 1-abs(zn)**N)**(1/N)
        for i in range(M):
            a = i*math.tau/M; c, s = math.cos(a), math.sin(a); e = (abs(c)**N+abs(s)**N)**(-1/N); vs.append((A*af(zn)*r*c*e, B*af(zn)*r*s*e, Z(zn)))
    malla("piel", vs, [(j*M+i, j*M+(i+1)%M, (j+1)*M+(i+1)%M, (j+1)*M+i) for j in range(F) for i in range(M)], piel, padre=T)
    if P.get("panza", True): parche("panza", 0, -.52, A*.62, C*.40, claro)
    # cara
    ze, xe = P.get("ojos_altura", .22), A*P.get("ojos_separacion", .42); O = vacio("ojos", (0, 0, Z(ze)), T)
    for s in (-1, 1):
        y = frente(s*xe, ze); bola("ojo", .043, (s*xe, y+.004, 0), osc, O, (.85, .42, 1.25)); bola("bri", .012, (s*xe-.012, y-.016, .022), bri, O, (1, .5, 1), 3)
        parche("mej", s*A*.63, ze-.27, .046, .028, rosa)
    nz = P.get("nariz", "punto"); zb = ze-.20
    if P.get("hocico"): parche("hocico", 0, zb-.05, A*.30, C*.15, claro, .012)
    if nz == "zorro":                                                 # hocico en punta y cachetes claros
        y = frente(0, zb); o = cil("ho", .095, .15, (0, y-.05, Z(zb-.02)), claro, T, .026, (math.pi/2, 0, 0), bis=.012); o.scale = (1.15, .72, 1); bola("nariz", .030, (0, y-.128, Z(zb-.02)+.012), osc, T, (1.15, .8, .85))
        for s in (-1, 1): parche("cach", s*A*.40, zb-.10, A*.30, C*.17, claro, .003)
    elif nz == "pico":
        y = frente(0, zb); o = cil("pico", .055, .11, (0, y-.045, Z(zb)), mat("pico", P.get("pico", "#f0a030"), .5), T, .008, (math.pi/2, 0, 0), bis=.004); o.scale = (1.25, .8, 1)
    else:
        if nz == "punto": bola("nariz", .024, (0, frente(0, zb+.05)-.014, Z(zb+.05)), mat("nariz", P.get("color_nariz", "#5a2a22"), .35), T, (1.25, .7, .85))
        pts = [(x*.042, frente(x*.042, zb-.08)-(.018 if P.get("hocico") else .005), Z(zb-.08)+.016*(x*x-1)) for x in [k/6-1 for k in range(13)]]; tubo("boca", pts, .0055, osc, T, lados=8)
    # orejas / cabeza
    def techo(x, k=1.0): u = max(0, 1-abs(x/(A*af(.8)*k))**N); return u**(1/N)
    def arriba(x): return Vector((x, 0, Z(min(.97, techo(x)))))
    inte = mat("oreja_int", mezcla(P.get("mejillas", "#f0907f"), c2, .35), .8); orj = P.get("orejas", "ninguna"); piel2 = mat("piel2", P.get("color_orejas", col), .72)
    for s, l in ((-1, "L"), (1, "R")):
        if orj == "gato":
            p = arriba(s*A*.56*(1-K*.75)); e = vacio("resorte_corto_oreja"+l, p-Vector((0, 0, .045)), T); o = cil("or", .098, .20, (0, 0, .09), piel2, e, .012, (0, s*.24, 0), bis=.012); o.scale = (1, .55, 1); o = cil("oi", .062, .13, (s*.005, -.030, .082), inte, e, .008, (0, s*.24, 0), bis=.006); o.scale = (1, .55, 1)
        if orj == "zorro":
            p = arriba(s*A*.52*(1-K*.75)); e = vacio("resorte_corto_oreja"+l, p-Vector((0, 0, .05)), T); of = mat("oreja_punta", P.get("color_puntas", "#3a2620"), .75)
            for m2, r, h2, z, r2, y in ((piel2, .115, .20, .09, .045, 0), (of, .0465, .10, .235, .008, 0), (claro, .070, .15, .085, .012, -.034)): o = cil("or", r, h2, (s*math.sin(.20)*z, y, z), m2, e, r2, (0, s*.20, 0), bis=.004); o.scale = (1, .55, 1)
        if orj == "oso":
            p = arriba(s*A*.62); bola("or", .095, p+Vector((s*.01, 0, .025)), piel2, T, (1, .6, 1)); bola("oi", .058, p+Vector((s*.01, -.036, .03)), inte, T, (1, .6, 1))
        if orj == "conejo":
            p = arriba(s*A*.36); e = vacio("resorte_oreja"+l, p-Vector((0, 0, .05)), T); pts = [(s*(.05*(k/9)**1.5), .02*k/9, .40*k/9) for k in range(10)]
            o = tubo("or", pts, .062, piel2, e, .050, 20); o.scale = (1, .62, 1); o = tubo("oi", [(a, b*.6-.027, .07+c*.78) for a, b, c in pts], .034, inte, e, .026, 16); o.scale = (1, .62, 1)
        if orj == "perro":
            p = arriba(s*A*.80); e = vacio("pendulo_oreja"+l, p+Vector((0, 0, -.03)), T); o = tubo("or", [(s*(.02+.06*math.sin(k/9*2.2)), 0, .02-.25*k/9) for k in range(10)], .048, piel2, e, .072, 20); o.scale = (.62, 1, 1)
        if orj == "antenas":
            p = arriba(s*A*.34); e = vacio("resorte_oreja"+l, p-Vector((0, 0, .02)), T); tubo("an", [(s*.10*(k/8)**1.6, 0, .24*k/8) for k in range(9)], .011, osc, e); bola("ab", .036, (s*.10, 0, .26), tela, e)
    if orj == "hoja":
        e = vacio("resorte_hoja", (0, 0, Z(.97)), T); ho = mat("hoja", P.get("color_orejas", "#5fae57"), .65); tubo("ta", [(0, 0, k*.03) for k in range(5)], .014, ho, e)
        for s in (-1, 1): bola("hj", .11, (s*.095, 0, .16), ho, e, (1, .42, .22), rot=(0, -s*.5, 0))
    # cola
    cola = P.get("cola", "ninguna"); yb = -frente(0, -.6)
    if cola == "pompon": bola("cola", .085, (0, yb+.03, Z(-.6)), claro, T)
    if cola == "larga":
        e = vacio("resorte_cola", (0, yb-.03, Z(-.62)), T); tubo("co", [(.05*math.sin(k/11*5), .30*math.sin(k/11*1.7), .42*(k/11)**1.6) for k in range(12)], .040, piel, e, .030, 16)
    if cola == "esponjosa":
        e = vacio("resorte_cola", (0, yb-.05, Z(-.62)), T); tubo("co", [(0, .06+.24*math.sin(k/7*1.6), .30*(k/7)**1.3) for k in range(8)], .055, piel, e, .11, 20); bola("cp", .118, (0, .30, .36), claro, e, (1, 1, 1.25))
    # sombrero
    som = P.get("sombrero", "ninguno")
    if som == "gorro":
        anillo("go", .50, .999, 1.07, tela, 18, True); anillo("gob", .44, .60, 1.12, tela2, 8, kz=.03); e = vacio("resorte_corto_pompon", (0, 0, Z(1)+.03), T)
        for k in range(26):
            v = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))).normalized(); bola("pm", .034, v*.036+Vector((0, 0, .045)), tela2, e, sub=2)
    if som == "paja":
        pa = mat("paja", "#e3bd70", .95); g = vacio("sombrero", (0, 0, Z(.80)), T); cil("ala", A*1.45, .028, (0, 0, 0), pa, g, A*1.38, v=48, bis=.01); cil("copa", A*.80, .19, (0, 0, .10), pa, g, A*.62, v=40, bis=.05); cil("cinta", A*.815, .05, (0, 0, .045), tela, g, A*.78, v=40)
    if som == "gorra":
        anillo("go", .48, .999, 1.06, tela, 18, True); y = frente(0, .5); o = bola("vis", 1, (0, y+.01, Z(.50)), tela, T, (A*.66, .19, .022), rot=(.14, 0, 0)); bola("bo", .022, (0, 0, Z(1)+.035), tela2, T)
    if som == "corona":
        oro = mat("oro", "#f0b93a", .28, metal=.75); g = vacio("corona", (0, 0, Z(.90)), T); W = 40; r = A*.52; vs = []
        for h in (0, 1):
            for i in range(W): a = i*math.tau/W; vs.append((r*(1+.08*h)*math.cos(a), r*.9*(1+.08*h)*math.sin(a), .01+h*(.08+.075*abs((i % 8)/4-1))))
        o = malla("co", vs, [(i, (i+1)%W, W+(i+1)%W, W+i) for i in range(W)], oro, padre=g, suave=False); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = .02
        for i in range(5): a = i*math.tau/5; bola("ge", .018, (r*1.05*math.cos(a), r*.95*math.sin(a), .185), tela, g, sub=3)
    if som in ("flor", "mono"):
        x = A*.52; p = Vector((x, frente(x, .66)-.02, Z(.70)))
        if som == "flor":
            for i in range(6): a = i*math.tau/6; bola("pe", .038, p+Vector((.045*math.cos(a), 0, .045*math.sin(a))), tela, T, (1, .45, 1), 3)
            bola("ce", .028, p+Vector((0, -.012, 0)), mat("polen", "#f3c244", .7), T, (1, .7, 1), 3)
        else:
            for s in (-1, 1): bola("mo", .062, p+Vector((s*.058, 0, 0)), tela, T, (1, .5, .72), 3, (0, s*.35, 0))
            bola("mn", .026, p+Vector((0, -.012, 0)), tela2, T, sub=3)
    # ropa
    ro = P.get("ropa", "ninguna"); xb = P.get("cuello", -.26)
    if ro == "bufanda":
        anillo("bu", xb-.20, xb+.04, .985, tela, 14, kz=.085); o = anillo("bu2", xb-.06, xb+.15, .985, tela, 12, kz=.075); o.rotation_euler = (0, .05, 0); bola("nudo", .055, (-A*.42, frente(-A*.42, xb-.05, 1.05)-.012, Z(xb-.05)), tela, T, (1, .7, 1.05), 3); x = -A*.42; e = vacio("pendulo_bufanda", (x, frente(x, xb-.05, 1.06)-.014, Z(xb-.09)), T); caja("b1", (.105, .035, .21), (0, 0, -.10), tela, .014, e); caja("b2", (.108, .037, .035), (0, 0, -.165), tela2, .008, e)
    if ro == "delantal":
        parche("de", 0, -.53, A*.68, C*.35, tela, .014, 5); parche("bol", 0, -.62, A*.32, C*.13, tela2, .024, 6); anillo("ci", -.36, -.28, 1.03, tela2, 5)
    if ro == "overol":
        anillo("ov", -.985, -.36, 1.035, tela, 16); parche("pe", 0, -.36, A*.52, C*.20, tela, .014, 6); parche("bol", 0, -.38, A*.26, C*.09, tela2, .026, 6)
        for s in (-1, 1): x = s*A*.42; bola("bt", .019, (x, frente(x, -.22)-.018, Z(-.22)), tela2, T, sub=3)
    if ro == "capa":
        anillo("cu", xb-.05, xb+.06, 1.08, tela, 8, kz=.05); anillo("ca", -.97, xb, 1.16, tela, 18, arco=(.12, math.pi-.12)); bola("br", .032, (0, frente(0, xb, 1.1)-.02, Z(xb)), mat("oro", "#f0b93a", .28, metal=.75), T, sub=3)
    # brazos: cuelgan del hombro y apuntan hacia abajo
    zh = Z(-.16); lb = .185
    for s, l in ((-1, "L"), (1, "R")):
        x = A*af(-.16)*(1-.16**N)**(1/N); b = vacio("brazo"+l, (s*(x-.012), 0, zh), T)
        if N > 5: caja("br", (.10, .11, lb+.05), (0, 0, -lb/2), piel, .02, b)
        else: tubo("br", [(0, 0, -lb*k/6) for k in range(7)], .052, piel, b, .060, 20)
    # objeto en la mano izquierda (la que queda cerca de la cámara al caminar hacia la derecha)
    ob = P.get("en_la_mano", "ninguno"); cue = ob in ("farol", "bolso", "canasta"); m = vacio({True: "pendulo_mano"}.get(cue, "resorte_mano" if ob in ("globo", "flor") else "mano"), (0, 0, 0), R)
    if ob == "farol":
        hi, lu = mat("hierro", "#2a2624", .45), mat("farol_luz", "#ffb24d", .4, 6); tubo("fa", [(.045*math.cos(a), 0, -.045+.045*math.sin(a)) for a in [k*math.pi/8 for k in range(9)]], .007, hi, m, lados=8)
        cil("f1", .072, .03, (0, 0, -.065), hi, m, .035); cil("f2", .075, .024, (0, 0, -.235), hi, m, bis=.006); cil("fl", .045, .135, (0, 0, -.152), lu, m, .038, bis=.01)
        for k in range(4): a = k*math.pi/2+.78; cil("fv", .006, .16, (.062*math.cos(a), .062*math.sin(a), -.15), hi, m, v=8)
        vacio("foco_mano", (0, 0, -.15), m)
    if ob == "bolso": tubo("as", [(.075*math.cos(a), 0, -.10+.10*math.sin(a)) for a in [k*math.pi/10 for k in range(11)]], .010, tela2, m, lados=8); caja("bo", (.21, .085, .155), (0, 0, -.18), tela, .025, m); caja("bs", (.212, .03, .07), (0, -.035, -.14), tela2, .012, m)
    if ob == "vela":
        ce, lu = mat("cera", c2 if not P.get("color_vela") else P["color_vela"], .6), mat("farol_luz", "#ffb24d", .4, 6); cil("pl", .075, .016, (0, -.05, -.02), tela, m, .082, bis=.005); cil("ve", .040, .13, (0, -.05, .05), ce, m, bis=.008); bola("fl", .021, (0, -.05, .150), lu, m, (1, 1, 1.9), 3); vacio("foco_mano", (0, -.05, .16), m)
    if ob == "canasta":
        mi = mat("mimbre", "#c08a4e", .95); tubo("as", [(.10*math.cos(a), 0, -.13+.13*math.sin(a)) for a in [k*math.pi/12 for k in range(13)]], .011, mi, m, lados=8); cil("ca", .085, .11, (0, 0, -.185), mi, m, .115, bis=.008); tubo("cb", [(.116*math.cos(a), .116*math.sin(a), -.13) for a in [k*math.tau/24 for k in range(25)]], .012, mi, m, lados=8)
        for k in range(5): a = k*math.tau/5; bola("cc", .043, (.058*math.cos(a), .058*math.sin(a), -.118), tela if k % 2 else tela2, m, sub=3)
    if ob == "taza":
        cil("ta", .052, .10, (0, -.055, .01), tela, m, .062, bis=.008); cil("ca", .052, .006, (0, -.055, .056), mat("cafe", "#5b3320", .3), m); tubo("oj", [(.055+.035*math.sin(a), -.055, .01+.035*math.cos(a)) for a in [k*math.pi/8 for k in range(9)]], .010, tela, m, lados=8)
    if ob == "libro": caja("li", (.16, .045, .21), (0, -.055, .02), tela, .008, m); caja("lp", (.15, .036, .20), (.008, -.055, .02), tela2, .002, m); caja("lt", (.10, .05, .05), (0, -.055, .06), tela2, .004, m); caja("ll", (.02, .049, .212), (-.062, -.055, .02), osc, .003, m)
    if ob == "globo": tubo("hi", [(.02*math.sin(k/9*3), 0, .62*k/9) for k in range(10)], .004, claro, m, lados=6); bola("gl", .17, (0, 0, .80), mat("globo", ac, .25), m, (1, 1, 1.18)); cil("gn", .022, .03, (0, 0, .60), mat("globo", ac, .25), m, .008)
    if ob == "flor":
        tubo("ta", [(0, -.03, -.05+.27*k/6) for k in range(7)], .009, mat("tallo", "#4f8f49", .7), m, lados=8)
        for i in range(7): a = i*math.tau/7; bola("pe", .036, (.046*math.cos(a), -.045, .235+.046*math.sin(a)), tela, m, (1, .45, 1), 3)
        bola("ce", .030, (0, -.056, .235), mat("polen", "#f3c244", .7), m, (1, .7, 1), 3)
    # patas
    n = 4 if P.get("patas", 2) == 4 else 2; bota = mat("bota", P["zapatos"], .6) if P.get("zapatos") else piel
    for i, (x, y) in enumerate([(-A*.42, 0), (A*.42, 0)] if n == 2 else [(-A*.60, -.07), (-A*.24, .07), (A*.24, -.07), (A*.60, .07)]):
        e = vacio(f"pata{i}", (x, y, CADERA), R); r = .070 if n == 2 else .055
        if N > 5: caja("pt", (r*1.9, r*1.9, CADERA), (0, 0, -CADERA/2), piel, .016, e)
        else: cil("pt", r*.92, CADERA-.05, (0, 0, -CADERA/2+.03), piel, e, r, bis=.004)
        bola("pi", r*1.22, (0, -.022, -CADERA+r*.62), bota, e, (1, 1.32, .62)) if N <= 5 or P.get("zapatos") else None
    vacio("medida_alto", (0, 0, Z(1)+CADERA), R); vacio("medida_ancho", (0, 0, A), R); exporta("personaje.glb"); print("LISTO personaje")
