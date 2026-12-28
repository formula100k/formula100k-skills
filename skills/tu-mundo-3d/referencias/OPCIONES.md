# Opciones

## mundos/<nombre>.json
Colores siempre así: `#e07a5f`. Lo que no pongas usa un valor que ya se ve bien.

### personaje
| Campo | Opciones |
|---|---|
| `cuerpo` | `redondo` · `bloque` (cuadrado, tipo juego) · `alto` · `gota` (angosto arriba) |
| `color`, `color2`, `acento`, `acento2` | cuerpo · panza y hocico · ropa, moño y objeto (el farol y la canasta tienen su propio color) · franja de la bufanda, bolsillo y pompón |
| `orejas` | `gato` · `zorro` (con puntas oscuras) · `conejo` · `oso` · `perro` · `antenas` · `hoja` · `ninguna` (color: `color_orejas`) |
| `nariz` | `punto` · `pico` (ave) · `zorro` (hocico en punta y cachetes claros) · `ninguna` · `hocico`: true agrega la mancha clara |
| `cola` | `pompon` · `larga` · `esponjosa` · `ninguna` |
| `sombrero` | `gorro` · `paja` · `gorra` · `corona` · `flor` · `mono` (moño) · `ninguno` |
| `ropa` | `bufanda` · `delantal` · `overol` · `capa` · `ninguna` |
| `en_la_mano` | `farol` (ilumina de verdad) · `bolso` · `taza` · `libro` · `globo` · `flor` · `vela` (ilumina) · `canasta` · `ninguno` |
| `patas` | `2` o `4` · `zapatos`: un color |
| `panza` | `true` o `false` |
| `mejillas`, `color_nariz` | colores · `ojos_altura` (0.22) y `ojos_separacion` (0.42) mueven los ojos |

Las orejas, el pompón, la bufanda, la cola y lo que lleva en la mano se mueven solos cuando camina o cae.
Combinan bien: conejo o antenas sin sombrero; con `gorro` o `gorra`, orejas de gato o ninguna. Con `hocico` o `nariz: "zorro"`, mejor `redondo` o `alto`.

**Animales:** zorro = orejas `zorro` + nariz `zorro` + cola `esponjosa` · gato = `gato` + `hocico` + cola `larga` · conejo = `conejo` + cola `pompon` · perro = `perro` + `hocico` + cola `larga` · oso = `oso` + `hocico` · pollito o pingüino = nariz `pico`, sin orejas · abeja o robot = `antenas` · planta = `hoja`.

**Negocios:** velas = `vela` o `farol` · panadería = `delantal` + `canasta`, letrero PAN · café = `delantal` + `taza` · libros o cursos = `libro` · moda = `bolso` + `mono` · flores = `flor` · fiestas = `globo` · comida = cuarto `cocina` · trabajo digital = cuarto `estudio`. Si su producto no está, elige el objeto más cercano y díselo.

### lugar
- `tipo: "naturaleza"`: `fondo` (`nevados` · `colinas` · `ninguno`), `suelo` (`pasto` · `nieve` · `arena`), `arboles` (`redondos` · `pinos` · `palmeras` · `ninguno`), `casa` y `flores` (true/false), `color_suelo`, `color_sendero`, `color_hojas`, `color_casa`, `color_techo`, `color_agua`, `color_flores` (lista de 3). Se salta un arroyo.
- `tipo: "cuarto"`: `tipo_cuarto` (`dormitorio` · `cocina` · `estudio`), `acento`, `acento2`, `color_pared`, `color_piso`, `color_muebles`. Se salta una pila de cojines.
- `tipo: "calle"`: `letreros` (lista de hasta 6 palabras cortas; la tercera y la cuarta son las que más se ven), `colores_fachadas` (lista de 5), `acento` (toldos), `color_vereda`. Se salta un charco.

### hora
`amanecer` · `dia` · `atardecer` · `noche`

## clips/<nombre>.json
El personaje camina sobre una línea: `x` va de **-5** (izquierda) a **5** (derecha). Entre **1.35** y **2.55** está lo que hay que saltar: camina hasta 0.95, salta y cae solo del otro lado, en 2.97.

`empieza`: dónde arranca (normal: -2.5). `hora`: opcional, cambia la hora solo en este clip.

### acciones (van una detrás de otra; `dura` en segundos)
| `hace` | Qué pasa | Mínimo |
|---|---|---|
| `camina` | Va hasta `hasta`. Cómodo: 1 unidad por segundo | 1 |
| `asoma` | Se inclina a mirar | 1 |
| `salta` | Se agacha, espera en silencio y salta. Cerca del obstáculo lo cruza; en otro lado salta en su sitio (`alto`: 0.4 a 1.2) | 1.9 |
| `saluda` | Mira a la cámara y mueve la mano | 1.4 |
| `celebra` | Saltitos con los brazos arriba | 1.6 |
| `mira` | Mira a un lado y al otro | 1.4 |
| `baila` | Se balancea | 1.5 |
| `espera` | Respira y parpadea | 0.3 |

### planos (`desde` en segundos)
| `plano` | Para qué | `distancia` | `altura` |
|---|---|---|---|
| `general` | se ve el lugar | 7.6 | 1.1 |
| `sigue` | camina con él | 6.3 | 0.8 |
| `fijo` | saltos | 7.0 | 0.7 |
| `medio` | cuerpo entero: `saluda`, `baila`, `celebra` | 4.7 | 0.75 |
| `bajo` | desde el piso, se ve grande | 4.4 | 0.2 |
| `cerca` | la cara; corta las manos | 2.75 | 0.74 |

Menos `distancia` = más grande en pantalla. También puedes cambiar `mira` (altura a la que apunta), `lado` y `acerca` (cuánto entra). Para abrir un video en celular, `sigue` funciona mejor que `general`.

### luz y sonido (opcionales)
`"luz": {"brillo": 1.1, "color": 1.2, "farol": 1}` (`farol` baja o sube solo la luz que lleva en la mano) · `"viento": 1` · `"sonido": {"pasos": 1, "ambiente": 0.6}`
