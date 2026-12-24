# Formato de `epNN/blockin/escNN_plan.json`

Lo crea `blockin.py plan` desde `escenas.json` y lo completa/corrige Claude. Distancias en metros.
Ejes: **x** = izquierda (−) / derecha (+) vista desde el lado de la cámara; **y** = hacia el fondo (+);
**z** = hacia arriba. La cámara vive del lado de **y negativa** (`"lado_camara": -1`).

```json
{
  "escena": "esc01",
  "duracion": 45,
  "asientos_fijos": false,
  "lado_camara": -1,
  "personajes": {
    "ANA":  {"altura": 1.65, "color": "#E8504A", "pos": [0, 0], "mira": "conversacion", "sentado": false},
    "LUIS": {"altura": 1.80, "color": "#3A7BD5", "pos": [1.2, 0.4], "mira": "ANA"},
    "MESERO": {"altura": 1.7, "color": "#8E8579", "pos": [3, 4], "mira": "frente", "extra": true}
  },
  "set": [
    {"tipo": "piso", "pos": [0, 0], "tam": [10, 10], "color": "#B8AE9E"},
    {"tipo": "pared", "pos": [0, 2.6], "tam": [9, 0.12, 2.7]},
    {"tipo": "mesa", "nombre": "mesa", "pos": [0.6, 0.3], "rot": 0},
    {"tipo": "refri", "pos": [-2.0, 2.1], "rot": 0, "color": "#DCDCDC"},
    {"tipo": "caja", "nombre": "pastel", "pos": [0.6, 0.3], "z": 0.75, "tam": [0.25, 0.25, 0.12], "color": "#F2D7B6"}
  ],
  "trayectorias": [{"quien": "LUIS", "a": [0.5, 0.0], "ini": 16.0, "fin": 19.0}],
  "poses": [{"quien": "ANA", "pose": "señala", "ini": 31.0, "fin": 36.0}],
  "importantes": ["pastel"],
  "planos": [
    {"n": 1, "ini": 0, "fin": 15, "encuadre": "general", "lente_mm": 28, "movimiento": "push-in",
     "en_cuadro": ["ANA", "LUIS"], "habla": ["ANA"], "accion": "…", "ajuste": {}}
  ]
}
```

## Personajes
| campo | qué es |
|---|---|
| `altura` | metros (de `altura_m`) |
| `color` | su `color_blockin` (chillón); extras en gris mate |
| `pos` | [x, y] donde está al empezar la escena |
| `mira` | `"conversacion"` (a los demás, abierto ~30° hacia la cámara) · el nombre de otro personaje · `"frente"` / `"camara"` (hacia el lado de la cámara) · un ángulo en grados (0 = +x, 90 = fondo) · [x, y] |
| `sentado` | true/false (`asiento_z` = altura del asiento, 0,45 por defecto) |
| `z` | si está subido a algo (dentro de un carrito ≈ 0,85; sobre una mesa = 0,75) |
| `extra` | true = gente de fondo; el script la mantiene a ≥ 2,5 m del lente |

## Piezas del set (`tipo`)
Todas aceptan `pos` [x, y], `rot` (grados), `tam` [ancho, fondo, alto], `color`, `z` (base), `nombre`,
`ref: true` (tiene hoja de referencia → puede ir en color chillón) y `bajo: "NOMBRE"` (asiento de ese personaje;
gira solo para que el respaldo quede detrás).

`piso` · `pared` · `puerta` · `ventana` (base a 1 m) · `mesa` · `escritorio` · `silla` · `asiento` · `butaca` ·
`sofa` · `banca` · `cama` · `refri` · `estufa` · `mostrador` · `estante` · `lampara` · `tele` (base a 0,9 m) ·
`pantalla` (de cine) · `caja` · `cilindro` · `roca` (facetada) · `arbol` (copa facetada) · `planta` ·
`edificio` · `carrito` (de súper) · `auto` (frente hacia −y, volante del lado +x, 4 asientos, ventanas abiertas).

Para cualquier otra cosa: `caja` o `cilindro` con su forma y medidas reales (silueta literal).

## Poses clave (`poses`, 1–3 por escena)
`saluda` · `señala` · `celular` (manos frente al pecho) · `adelante` (ambos brazos al frente: empujar,
cargar) · `maneja` · `brazos_arriba` · `brazos_cruzados`. Entra 10 cuadros antes de `ini` y sale 10 después
de `fin`.

## Planos
| campo | valores |
|---|---|
| `encuadre` | `general` (cuerpo entero) · `medio` (cintura arriba) · `primer plano` (cara y hombros) · `inserto` (detalle; usa `"foco": [x, y, z]` si es un objeto) · `plano-contraplano` (sobre el hombro: el primero de `en_cuadro` de frente, el segundo de espaldas en primer término) · `cenital` |
| `intensidad` | cuánto se mueve la cámara (la trae la ficha visual; pasa sola a `ajuste`) |
| `movimiento` | `push-in` · `pull-out` · `dolly lateral` · `paneo` · `cámara en mano` · `grúa` · `órbita` |
| `en_cuadro` | quiénes tienen que verse |
| `habla` | quiénes hablan en ese plano (sale de `lineas`); el script exige que se les vea la cara |

### `ajuste` (correcciones en palabras simples)
| campo | efecto |
|---|---|
| `distancia` | multiplica la distancia (0,8 = más cerca; 1,3 = más lejos) |
| `altura` | sube (+) o baja (−) la cámara, en metros |
| `mira_altura` | sube o baja el punto al que mira la cámara |
| `giro` | gira la cámara alrededor del sujeto, en grados (fija el ángulo; el script deja de probar otros) |
| `lateral` | corre la cámara a la derecha (+) o izquierda (−), en metros |
| `lente_mm` | cambia el lente (más mm = más cerrado) |
| `movimiento` | cambia el movimiento del plano |
| `intensidad` | cuánto se mueve (1 = normal); nunca baja del mínimo del 12 % |

## Lo que revisa el script en cada plano (inicio, mitad y final)
Línea de 180° · cámara dentro de un personaje, de un mueble o de una pared · extras a < 2,5 m · alguien
tapa a quien está en cuadro · un mueble tapa la cara o el cuerpo · alguien metido dentro de un mueble ·
quien habla está de perfil o de espaldas (> 85°) · cabeza (o pies en el general) fuera de cuadro · el
objeto importante tapado. En el previs: plano congelado, salto raro y duración distinta de la escena.
