# Los 10 acabados

Un sujeto 3D en movimiento y diez formas de dibujarlo. Aquí no hay `escena.py`: todo se cambia en `ficha.json`.

```json
{
  "acabado": "comic", "duracion": 5,
  "colores": {"traje": "#fff1d6", "detalle": "#ff6a3d", "visor": "#19c3c9"},
  "textos": {"cartel": "MI PRIMER|LANZAMIENTO"}
}
```

## Quién sale
- **El astronauta** (sin `modelo`): camina con el movimiento real de una persona. `colores` cambia el traje, los guantes y botas (`detalle`) y el visor. Quita los colores que no quieras tocar.
- **Su producto o personaje:** `"modelo": "/ruta/archivo.glb"`. Sirve .glb, .gltf, .obj, .fbx o .stl. Un objeto quieto gira despacio y, si es bajo, va sobre un pedestal. Un personaje que ya trae su animación la repite.
- **No tiene archivo 3D:** pídele una foto de su producto y constrúyelo tú. `modelar <nombre>` deja `modelo.py` con un ejemplo; cambia las formas para que se parezca a la foto (proporciones, color, tapa, asa, etiqueta) y corre `modelar <nombre>` otra vez. No inventes logos ni textos.
- No uses modelos de personajes o marcas que ya existen ni archivos sin permiso de uso.

| Clave | Qué hace |
|---|---|
| `giro` | grados que gira el objeto en todo el video (20 de fábrica: su frente y sus letras se leen todo el video; 0 lo deja quieto; más de 40 muestra los lados, pero las letras se van hacia el borde) |
| `angulo` | desde dónde se mira: 0 de frente, 28 de fábrica, 75 casi de lado (bueno para animales) |
| `tamano` | 1 de fábrica; 1.2 lo agranda |
| `avanza` | metros por segundo que corre el suelo si tu personaje camina en su sitio (1.1 es un paso normal) |
| `escenario` | `"luna"` pone la nave, la Tierra y las rocas; `"simple"` deja el suelo libre |
| `alta` | `true` dibuja Archivo lunar, Plastilina y Estudio en 1080 reales. Se ve más fino y tarda más del doble |

## Textos (`textos`)
El `|` separa renglones. Un texto vacío (`""`) no aparece. **Los que vienen de fábrica hablan de la Luna: cámbialos siempre por los del tema.** Solo datos que ella confirme: nada de medidas, fechas ni lugares inventados.

| Estilo | Claves |
|---|---|
| Cómic | `cartel` (hasta 2 renglones cortos) |
| Plano técnico | `titulo`, `subtitulo`, `señal1` (derecha), `señal2` (izquierda), `medida`, `ficha` (`"Pieza:VELA|Peso:200 g"`, hasta 3) |
| Mapa satelital | `mapa` (2 renglones) |
| Cuaderno de campo | `fig`, `notas` (2 renglones) |

Los demás no llevan texto. El astronauta con «Archivo lunar» siempre está en la Luna.

## Los 10 juntos
`"acabado": "todos"`: un estilo distinto cada segundo, sin cortar el movimiento. Lleva los textos de todos: complétalos o déjalos vacíos.

## Qué mirar en la hoja
- ¿Su nombre o etiqueta se lee en todos los cuadros? El frente del modelo tiene que mirar hacia -Y en Blender; si salió de lado, corrígelo en el modelo.
- ¿El producto se reconoce sin leer nada? Si no, cambia `angulo` o mejora `modelo.py`.
- ¿Algún texto tapa al sujeto o no cabe? Acórtalo.
- ¿El color del producto se pierde con el fondo? Prueba otro acabado antes que otro color.

## De dónde sale
Traje espacial, módulo lunar, huella y cráter: NASA 3D Resources, libres de derechos (sin bandera ni logos). Caminata: CMU Graphics Lab Motion Capture Database, de uso libre. Letras: Bangers, JetBrains Mono, Patrick Hand y Pinyon Script, con licencia abierta (OFL), incluida junto a cada una.
