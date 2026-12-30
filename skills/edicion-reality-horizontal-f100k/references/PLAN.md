# Cómo se escribe `plan.json`

Pantalla de 1920×1080; `x` va de izquierda a derecha y `y` de arriba a abajo. Los tiempos van en segundos del corte. `w` es el número de la palabra en `palabras.json`: el texto aparece cuando la voz la dice.

```json
{
 "dur": 18.4,
 "colores": {"papel": "#E9E4DA", "tinta": "#121014", "acento": "#EE8E6C"},
 "cara": [960, 350],
 "escenas": [ … ]
}
```
`dur` y `cara` los llena `preparar`. `cara` es la punta de la nariz: el valor automático es aproximado, así que ábrelo en `_g/f/00030.jpg` y corrígelo siempre. Cada escena lleva `t` (cuándo empieza) y termina donde empieza la siguiente. Conviene que `t` sea el inicio de la palabra menos 0,05.

## Textos (sirven en cualquier escena)
| Campo | Qué hace | Ejemplo |
|---|---|---|
| `pie` | Renglón al pie. `~` = sin papel y más grande, `!` = papel de acento | `"pie": [["Por la", 20], ["~energía", 22]]` |
| `pie` con varios renglones | Cada uno borra al anterior. Aceptan `x` y `y` | `"pie": [{"p": [["fui a", 3], ["~la feria", 5]]}, {"p": [["y vendí", 7]]}]` |
| `p` | Papelitos sueltos. `s` tamaño (74), `rot` giro, `pinta: 1` sin papel, `c: "acento"` | `"p": [{"t": "hola", "w": 0, "x": 400, "y": 300, "rot": 2}]` |
| `detras` | Palabra gigante detrás de la cabeza (solo en `camara`). `s` 270 a 350, `x`, `y` | `"detras": [{"t": "artesanas", "w": 12, "s": 330, "y": 330}]` |
| `cursor` | Una flechita de computadora que llega a un punto: buena para el llamado final | `"cursor": {"en": 17.2, "de": [1700, 700], "a": [1230, 985]}` |
| `ovalos` | Círculo a mano alrededor de una palabra | `"ovalos": [{"x": 1440, "y": 450, "rx": 430, "ry": 120, "en": 13.2, "c": "papel"}]` |

El pie sale en y=968 con tamaño 58; se cambia con `y` y `s` en la escena. Un renglón de más de 5 papelitos se sale: pártelo en dos.

## Escenas
**camara** · `{"t": 0, "tipo": "camara", "zoom": [1.0, 1.06]}` · `golpe: true` acerca rápido y frena. Varía el acercamiento entre 1.0 y 1.3 de una a otra.

**tele** · `{"t": 0.9, "tipo": "tele", "f": "fotos/monedas.jpg", "txt": "cien piezas", "w": 4, "st": 215, "ty": 540, "luz": 0.5}` · `luz` baja la foto para que se lea el texto; `cx`, `cy` (0 a 1) y `z` encuadran.

**mesa** · El cuadro anterior se congela y cae como foto. Va después de una `camara`; `z` = el acercamiento con el que terminó.
```json
{"t": 5.7, "tipo": "mesa", "z": 1.3,
 "fotos": [
  {"f": "fotos/taller.jpg", "w": 620, "h": 826, "x": 700, "y": 500, "rot": 14},
  {"f": "fotos/horno.jpg", "w": 640, "h": 853, "x": 1900, "y": 1690, "rot": 7},
  {"f": "fotos/feria.jpg", "w": 900, "h": 1200, "x": 2640, "y": 1010, "rot": -4, "b": 34},
  {"f": "camara", "w": 1200, "h": 675, "x": 1500, "y": 1000, "rot": 3, "b": 34, "polaroid": true}],
 "cam": [
  {"v": [1500, 1000, 1.6, -3]},
  {"en": 5.7, "dur": 0.6, "v": [1500, 1010, 0.92, 0]},
  {"en": 6.7, "dur": 0.6, "suave": true, "v": [2600, 880, 1.12, 2]}],
 "flechas": [{"en": 7.4, "pts": [[2100, 480], [2200, 420], [2330, 430], [2450, 530]], "g": 15}]}
```
La mesa mide 3600×2100. La última foto de la lista queda arriba. `cam` es el recorrido: `v` = [x, y, acercamiento, giro]. La primera vista sale del cuadro congelado, así que va centrada en la foto `camara`. Rellena los bordes con fotos: no debe quedar media mesa vacía.

**tarjeta** · Fondo negro con recortes o fotos enmarcadas. PNG recortado: `h`. Foto enmarcada: `w` y `h`, y tiene que ser JPG (un PNG se trata como recorte). `dx`/`dy` = desde dónde llega.
`{"t": 9.6, "tipo": "tarjeta", "o": [{"f": "fotos/r_taza.png", "h": 640, "x": 1350, "y": 560, "rot": -4, "dy": 260}], "p": [ … ]}`

**foto** · Pantalla completa; el marco elige un detalle y el resto pierde el color. `c` = las 4 esquinas en la pantalla, en orden: arriba izquierda, arriba derecha, abajo derecha, abajo izquierda. Saca primero la hoja sin marco en el primer instante de la escena, mide ahí (cada cuadro de la hoja está a un tercio: multiplica por 3) y después ponlo, con un poco de aire alrededor.
`{"t": 17.7, "tipo": "foto", "f": "fotos/estante.jpg", "cy": 0.6, "marco": {"en": 18.2, "c": [[1078, 360], [1525, 520], [1420, 1015], [950, 860]]}}`

**nombre** · Letras talladas con el video adentro. `filas`: 1 a 3 renglones en MAYÚSCULAS, de 3 a 7 letras cada uno; `_` = el lugar de la cara. La cara va siempre al centro de la pantalla, así que reparte las letras parejo a los dos lados del `_` (la I ocupa la mitad): `NIC_HO`, no `NI_CHO`. `rostro` más alto = cara más entera (430 a 700). Acepta de la A a la Z, Ñ y tildes; no números.
`{"t": 22.4, "tipo": "nombre", "filas": ["BAR_RO", "VI_VO"], "rostro": 600}`

**explota** · `{"t": 25.4, "tipo": "explota", "palabra": "barro", "s": 520}` · `s`: 520 con 5 letras, 400 con 6, 330 con 7; más larga no entra. Dura entre 0,5 y 0,8 s. Queda mejor justo después de una `camara` donde esa palabra ya se leyó.
