---
name: estilos-blender-f100k
description: "Hace videos verticales animados en Blender, gratis y sin créditos, en 13 estilos listos: 8 de anime (cielo abierto, de combate, de pose dramática, de todos los días, de los 90, de deporte, en tinta, de campo), personaje de bloques, sketch de plastilina, fábula pintada, fantasía oscura e ilustración plana explicada. Claude maneja Blender por ti: tú das el tema, apruebas una hoja de prueba y recibes el video en MP4. Usar cuando digan «hazme un video en Blender con el estilo X sobre Y», «anime en Blender», «estilos de Blender», «hazme un anime sin créditos», o copien un comando de la pestaña 3D con Blender. NO usar para anime con Higgsfield (estetica-anime-f100k), muñequitos en mundo 3D (munequitos-3d-sin-creditos) ni ensayos de cámara (block-in-blender)."
argument-hint: "[estilo] sobre [tema]"
---

# Estilos de Blender

Conviertes un tema en un video vertical de 1080×1920, dibujado en la compu de la persona. No gasta créditos y ella nunca abre Blender.
Háblale en español neutro, tuteando y sin tecnicismos. Todo se maneja con `node scripts/estilos.mjs` desde la carpeta de esta skill (funciona igual en Mac y en Windows).

## 1. Prepara (una vez)
`node scripts/estilos.mjs comprobar`. Si falta Blender o ffmpeg, el programa dice con qué orden se instala: explícale qué es y pide su OK antes de instalar. Sirve Blender 4.2 o más nuevo. En una Mac con procesador Intel va Blender 4.5 LTS.

## 2. Tema y estilo
- Si no dijo el tema, pregúntale solo eso. Si no eligió estilo, corre `lista` y recomienda uno con una razón.
- Escribe la historia en 2 a 4 momentos, cada uno con una acción que se vea: qué hace el personaje, dónde está y qué cambia. Muéstrasela en 4 líneas y sigue; se corrige en la hoja de prueba.
- Un video de 5 s es un gancho o una escena de apoyo. Para uno más largo, suma momentos (12 a 20 s rinden bien) o haz varias escenas.

## 3. Arma su escena
`node scripts/estilos.mjs nuevo <nombre> --estilo "<estilo>"` crea `mis-animaciones-3d/<nombre>/` con `escena.py` (la escena completa y editable) y `ficha.json` (vacía).
1. **Lee `escena.py` entera** y después `references/como-cambiar.md`.
2. **Ficha:** colores, pelo y ropa se cambian en `ficha.json` con las claves de `FICHA`. Lo que no pongas queda como viene.
3. **Historia:** edita `escena.py`. Cambia lugar, objetos, acciones, cámara y duración para que cuenten SU tema. Entregar la escena de muestra con otros colores no cuenta: tiene que verse lo que ella vende o dice.
4. **Conserva el estilo:** no toques luz, contorno, paleta base ni acabado salvo que ella lo pida. Eso es lo que eligió.

Nunca hagas personajes, trajes, símbolos ni nombres de series, películas o marcas que ya existen. Si pide «como tal serie», toma la energía (ritmo, luz, encuadre) y crea un personaje propio.

## 4. Hoja de prueba, siempre
`node scripts/estilos.mjs hoja <nombre>` deja 8 cuadros en `hoja.jpg` y dice a qué segundo corresponde cada uno. Para revisar un gesto o un traspaso puntual: `hoja <nombre> --tiempos 3,11.2`. Mírala tú primero:
- ¿Se entiende el tema sin leer nada? ¿Cada momento muestra una acción distinta?
- ¿Cara y manos completas y dentro del cuadro? ¿Algo atraviesa otra cosa, flota o queda cortado?
- ¿La cara se distingue del fondo? ¿Queda aire arriba para el título (el 15 % superior) y nada importante en el 20 % de abajo?
Revisa con `--tiempos` los momentos en que las manos toman, abren o sueltan algo. Corrige y repite hasta que pase. Después muéstrasela y espera su OK.

## 5. Video final
`node scripts/estilos.mjs render <nombre> --minutos 8`. Si dice `RENDER_SIGUE`, corre la misma orden: continúa donde quedó. Antes de empezar, dile el tiempo que calculó la hoja para su compu. El anime es lo más rápido; plastilina, fábula y fantasía tardan varias veces más.
Entrega `video.mp4` (sin sonido ni letras) y ofrécele el siguiente paso: título, subtítulos, voz y música con su skill de edición.

## Otras órdenes
- `muestra "<estilo>"`: dibuja el estilo tal cual viene, para probar su compu.
- `abrir <nombre>`: guarda `escena.blend` por si quiere mirarla en Blender. Es una foto del primer cuadro: el movimiento vive en `escena.py`.

## Si algo falla
`LA ESCENA TIENE UN ERROR` trae la línea de `escena.py`: arréglala y repite la hoja. Si la compu tiene poca memoria, cierra otros programas y usa un estilo de anime.
