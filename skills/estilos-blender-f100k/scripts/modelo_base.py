# Tu objeto en 3D. Cambia las formas de armar() para que sea TU producto; se guarda solo como modelo.glb.
# Medidas en metros, apoyado en z = 0 y mirando hacia -Y. Piezas: references/como-cambiar.md, «Objetos».
import math
from base import *

def armar():
    barro, crema, cafe = real('#d1495b', .35), real('#fff1d6', .5), real('#3a1f14', .3)
    torno([(.0, .0), (.036, .0), (.040, .006), (.041, .088), (.040, .092), (.036, .090), (.036, .012), (.0, .010)], barro)   # cuerpo: (radio, altura)
    cilindro(.0365, .0365, .002, (0, 0, .080), cafe)
    tubo([(.038 + .026 * math.sin(a), 0, .046 + .026 * math.cos(a)) for a in [math.pi * i / 10 for i in range(11)]], [.0055] * 11, barro)   # asa
