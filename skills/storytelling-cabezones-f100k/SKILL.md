---
name: storytelling-cabezones-f100k
description: "Convierte una historia, una duda de tu clienta o una idea en un corto animado vertical (30 a 120 s) de dos CABEZONES dibujados a tinta que conversan en un sofá mientras el mundo cambia detrás: escribe el guion con método de storytelling, dibuja personajes propios, sincroniza bocas, planos y sonidos con la voz y entrega el MP4 con subtítulos y música. Todo por código, sin créditos ni generadores de video. Usar cuando digan 'cabezones', 'corto de cabezones', 'dos personajes en un sofá', 'storytelling animado sin créditos', 'anima esta conversación', 'mi historia en dibujitos', 'un video como el de los 51.000 años'. NO usar para editar a una persona grabada, para 3D ni para anime."
argument-hint: "[historia, idea o ruta de un guion]"
---

# Storytelling con cabezones

Entregas un MP4 vertical 1080×1920 terminado. `SKILL` = la carpeta de este archivo; `CORTO` = la carpeta del video, siempre fuera de la skill.

## 0. Preparar (una sola vez)
Hace falta Google Chrome, Node 18+, ffmpeg y [uv](https://docs.astral.sh/uv/). Comprueba con `node -v; ffmpeg -version; uv --version`. Si falta algo, di qué es y pide permiso antes de instalarlo. Luego: `cd SKILL && npm install`.
La primera vez se descarga un modelo de transcripción (unos 500 MB). Después trabaja sin internet.

## 1. Guion
Lee `references/storytelling.md`.
- **Si trae guion propio, no lo reescribas:** corrige erratas y propone lo demás aparte.
- **Si parte de un video viral de referencia, mira primero qué lo hizo viral:** lee la transcripción completa y los comentarios más votados, y nombra en una línea el momento o la discusión que movió a la gente. Eso va dentro del guion, contado a su manera, y con su propia escena. El título no basta. Copia la idea, nunca el texto ni el dibujo. Cada dato se comprueba en su fuente original.
- Si trae una idea, haz solo las preguntas que falten de los «5 datos» y escribe el guion.
- Todo sale de SU rubro. La panadería de la plantilla es un ejemplo inventado: no puede quedar nada de ella.

Muéstrale el guion y la tabla de mundos en un solo mensaje. **Espera su OK antes de animar.**

## 2. Voces
`node SKILL/scripts/nuevo.mjs CORTO` y escribe el guion en `CORTO/lineas.json`: `quien`, `texto` y, si hace falta, `aire` (segundos de silencio antes) o `vel` (1.1 = más rápido).

El audio va en `CORTO/voz/`, un archivo por frase y en orden: `00.m4a`, `01.m4a`…
- **Mejor:** que lo graben con el celular, cerca y en un cuarto con telas.
- También sirve el audio que descargue de su herramienta de voces. Clonar una voz, solo con permiso de su dueño.
- **Borrador:** `python3 SKILL/scripts/voz.py CORTO` completa lo que falte con las voces del sistema. Di claramente que son provisionales.

Luego `uv run --with faster-whisper python3 SKILL/scripts/tiempos.py CORTO`. Si marca ⚠️, compara lo que oyó con el guion: si solo escribió distinto, sigue; si se comió palabras, repite esa voz.
**Si cambia un audio o un texto, vuelve a correrlo:** los planos se mueven solos porque van amarrados a palabras.

## 3. Animar
Lee `references/motor.md` y reescribe `CORTO/escenas.js` en este orden: elenco → cosas propias de la historia → poses → planos → sonidos.
- Un cambio de plano o de pose cada 1 a 3 s. El cuerpo queda quieto entre poses: la gracia es la animación limitada, no el rebote.
- Lo que se nombra se dibuja y entra en esa palabra.
- Alterna general, primer plano y objeto. Nunca tres generales seguidos.
- El objeto sembrado sale en casi todos los mundos y hace algo en el cierre.
- **Nada con cara de maqueta.** Cada mundo lleva gente con cara y ropa propias, objetos con 2 o 3 detalles que se reconozcan y algo que se mueva atrás. Un óvalo, un muñeco sin rasgos o un fondo vacío es un borrador: termínalo antes de mostrarlo.
- **Un solo tema de música.** En curiosidades y humor usa los climas `ritmo…` y `silencio` en los remates; no pegues ambientes distintos cada pocos segundos (`references/motor.md`, Sonido).
- **El primer plano no es el sofá:** abre con la escena fuerte del caso, enorme y en movimiento (`references/storytelling.md`, Gancho).
- **Estilo plumón sobre papel:** fondo en un solo tono, personajes a color, letra a mano. Viene hecho en el motor; elige los colores de cada mundo (`references/motor.md`, Estilo).
- No dibujes personajes, logos ni marcas ajenas.

## 4. Mirar y corregir
`node SKILL/scripts/render.mjs CORTO hoja hoja.jpg cada:1.5` y **abre la imagen**. Busca: algo cortado por el borde, caras u objetos tapados, el subtítulo encima de algo, objetos que no se reconocen, manos sueltas, escenas vacías o a medio dibujar, un mundo que no corresponde a la frase.
Acerca lo dudoso con `hoja z.jpg 12.4,12.6,12.8`. Repite hasta que no quede ninguna falla.

## 5. Terminar
```
node SKILL/scripts/render.mjs CORTO video
uv run --with numpy python3 SKILL/scripts/mezcla.py CORTO FINAL.mp4
uv run --with faster-whisper python3 SKILL/scripts/revisar.py CORTO FINAL.mp4
```
`render.mjs video` va siempre antes de la mezcla: le pasa los sonidos. Con `NO APROBADO`, corrige y repite; no entregues.
La revisión mide tamaño, volumen, imagen congelada, ritmo y si se entiende la voz. **No juzga la historia ni el dibujo:** eso lo miras tú en la hoja y lo decide la persona.

## 6. Entregar
Da la ruta completa del MP4, la duración, si las voces son provisionales y qué revisaste. No publiques nada.
Para retocar, cambia solo esa parte de `escenas.js` y repite los pasos 4 y 5.

## Si algo falla
| Mensaje | Qué hacer |
|---|---|
| `la frase 2 no dice «x»` | Usa la palabra tal como está en `lineas.json`, con tilde |
| `Falta el audio de la frase N` | Pon `voz/0N.*` o corre `voz.py` |
| `Necesitas Google Chrome` | Instala Chrome |
| `la letra a mano no tiene «x»` | Escribe ese signo con palabras |
| `… is not defined` en un corto viejo | Ese corto usa el motor anterior: sigue con su propia carpeta `motor/`, no la reemplaces |
| Bocas o planos a destiempo | `tiempos.py CORTO --modelo large-v3-turbo` (descarga más grande) |
