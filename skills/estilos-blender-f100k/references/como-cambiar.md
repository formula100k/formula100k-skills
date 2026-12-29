# Cómo cambiar una escena

Una escena tiene `NOMBRE, DURACION` (segundos), `FICHA` y `armar(c)`. `armar` construye todo una vez y devuelve `cuadro(t, d)`, que coloca cada cosa en el segundo `t`. No hay fotogramas clave.
Medidas en metros. El personaje mide cerca de 1,6 y mira hacia **−Y**: la cámara va en Y negativo para verle la cara. Izquierda y derecha se piden con `-1` y `1`.

## Ficha (`ficha.json`)
```json
{"personaje": {"estilo_pelo": "coleta", "prenda": "camisa", "pelo": "#3a2320", "pelo_s": "#1f1418", "ropa": "#2f8f6a", "ropa_s": "#1a5a48"}}
```
- `estilo_pelo`: largo, bob, coleta, picos, corto · `prenda`: uniforme, chaqueta, chaqueta_h, camisa, combate.
- Cada color tiene su sombra (`_s`): cámbialos en pareja, la sombra más oscura y un poco más fría. `piel`, `pelo`, `ropa`, `abajo` (falda o pantalón), `detalle`, `iris`, `linea`.
- Los estilos 3D usan claves propias: mira `FICHA` en `escena.py`.

## Personaje (dentro de `cuadro`)
- `p.gesto(abre=1, feliz=False, ceja=0, furia=0, rubor=0, boca='sonrisa', boca_abre=.5, mira=(0, 0))`: `abre` son los ojos. Bocas: serena, sonrisa, triste, o, abierta, grito, dientes.
- `p.cabeza(x, y, z)` y `p.tronco(x, y, z)` en grados · `p.pierna(lado, (x, y, z), rodilla)`.
- `p.alcanzar(lado, (x, y, z), codo=(1, .4, -1), giro=0)`: lleva la **muñeca** a ese punto. `codo` dice hacia dónde apunta el codo (x positivo es hacia afuera, para los dos brazos). `p.mano(lado, 'relajada'|'puño'|'abierta'|'señala'|'garra')`.
- `p.viento(t, fuerza)` mueve pelo y tela · `p.raiz.location` y `p.raiz.rotation_euler` mueven todo el cuerpo.

### Poner algo en sus manos
- El punto de `alcanzar` se mide desde el centro del torso, que está en `p.raiz.location + (0, 0, .98)`. Si quieres la mano en el punto `Q` de la escena, pide `Q - p.raiz.location - (0, 0, .98)` (con el tronco derecho).
- La X del punto no se refleja: la mano derecha y la izquierda llevan su propio signo. Los hombros están en X ±0,15 y Z 0,305.
- El brazo mide 0,47. Un punto más lejano se recorta sin avisar.
- La mano sobresale unos 8 cm de la muñeca: para sostener algo, deja la muñeca a esa distancia.

## Objetos (en `armar`)
`caja(tamaño, lugar, material, padre, bisel)` · `bola(radio, lugar, material, padre, escala)` · `cilindro` · `poligono(puntos, material)` · `tubo(puntos, grosores, material)` · `torno([(radio, altura)…], material)` para tazas, frascos y platos · `vacio(nombre, lugar)` para agrupar y mover junto.
Materiales: `tinta(luz, sombra)` para anime, `plano(color)` sin sombra, `real(color, rugosidad)` para los 3D. En anime, envuelve cada objeto con `contorno(objeto, grosor, color)`.

Formas que cambian (vapor, llama, líquido): créalas con `objeto(nombre, vertices, caras, material)` y muévelas en `cuadro` con `cambiar(objeto, vertices_nuevos)`.

## Mostrar y ocultar entre momentos
Agrupa lo de cada momento en un `vacio` y préndelo o apágalo en `cuadro`:
```python
ver = lambda grupo, si: [setattr(o, 'hide_render', not si) for o in grupo.children_recursive]
ver(caja_regalo, t > 8)
```

## Tiempo y cámara
- **Duración:** pon `"duracion": 14` en `ficha.json`. Llega a `cuadro` como `d`. Reparte los momentos en segundos y ajusta los `if t < …` de la muestra.
- `suave(a, b, t)` va de 0 a 1 entre los segundos a y b. `lerp(x, y, k)` mezcla dos valores.
- Un cambio de plano es un `if t < 2:` con otra `mirar(cam, desde, hacia)` y otro `cam.data.lens` (24 abierto, 50 medio, 90 cara).
- El personaje se mueve a 12 cuadros por segundo a propósito: usa `T`, que ya viene redondeado. La cámara usa `t`.

## Errores comunes
- Cara oscura: baja `corte_piel` en la ficha o acerca la luz con `poner_luz(x, y, z)` hacia la cámara.
- Objeto negro o invisible: sus caras miran al revés; pásalo por `normales_afuera(objeto)`.
- Mano fuera de cuadro o brazo estirado: el punto de `alcanzar` está a más de 0,47 del hombro.
