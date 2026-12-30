---
name: estilos-blender-f100k
description: "Hace videos verticales animados en Blender, gratis y sin créditos, en 24 estilos: 8 de anime, personaje de bloques, sketch de plastilina, fábula pintada, fantasía oscura, ilustración plana y 10 acabados sobre un personaje 3D o tu producto (archivo lunar, cómic, plano técnico, mapa satelital, cuaderno de campo, plastilina a saltos, afiche retro, blanco y negro, pixel, estudio 3D). Instala todo con una orden y abre un selector local para elegir el estilo mirando muestras. Usar cuando digan «hazme un video en Blender con el estilo X sobre Y», «ábreme el selector de estilos», «instala los estilos de Blender», «anima mi producto en estilo cómic», «anime en Blender», «10 estilos de animación», o copien un comando de la pestaña 3D con Blender. NO usar para anime con Higgsfield (estetica-anime-f100k), muñequitos en mundo 3D (munequitos-3d-sin-creditos) ni ensayos de cámara (block-in-blender)."
argument-hint: "[estilo] sobre [tema]"
---

# Estilos de Blender

Conviertes un tema en un video vertical de 1080×1920, dibujado en la compu de la persona. No gasta créditos y ella nunca abre Blender.
Háblale en español neutro, tuteando y sin tecnicismos. Todo se maneja con `node scripts/estilos.mjs` desde la carpeta de esta skill (funciona igual en Mac y en Windows).

## 1. Prepara la compu (una sola orden)
`node scripts/estilos.mjs comprobar`. Si no dice `TODO_LISTO`, cuéntale en dos líneas qué falta y que es gratis, y pide su OK. Después corre `node scripts/estilos.mjs instalar`, en segundo plano porque Blender pesa cerca de 400 MB. Instala solo lo que falte (Blender, el programa de video y las piezas de los acabados) en `~/.f100k/estilos-blender`, sin contraseñas y sin tocar el Blender que ya use. Si se corta, corre la misma orden.
- **No hay `node`:** Mac `bash scripts/instalar.sh`; Windows `powershell -ExecutionPolicy Bypass -File scripts\instalar.ps1`. Hacen todo lo anterior. Desde ahí usa el programa que muestra la línea `NODE …` en lugar de `node`.

## 2. Tema y estilo
- **No eligió estilo, o pide ver opciones:** corre `node scripts/estilos.mjs elegir`. Se abre una página en su navegador con los 24 estilos en movimiento; la orden espera hasta 9 minutos (dale ese tiempo límite). Vuelve con `ELECCION {…}`: estilo, tema, duración y, si aplica, colores o su modelo 3D. Úsalo tal cual y no se lo preguntes otra vez. Si dice `SIN_ELECCION`, ofrécele abrirlo de nuevo.
- **Sin navegador a mano:** corre `lista` y recomienda uno con una razón.
- Si solo falta el tema, pregúntale solo eso.
- **Eligió uno de los 10 acabados (grupo «Un personaje, 10 acabados»):** lee `references/acabados.md` y sigue la sección 3B.
- Escribe la historia en 2 a 4 momentos, cada uno con una acción que se vea: qué hace el personaje, dónde está y qué cambia. Muéstrasela en 4 líneas y sigue; se corrige en la hoja de prueba.
- Un video de 5 s es un gancho o una escena de apoyo. Para uno más largo, suma momentos (12 a 20 s rinden bien) o haz varias escenas.

## 3A. Arma su escena (anime y mundos)
`node scripts/estilos.mjs nuevo <nombre> --estilo "<estilo>"` crea `mis-animaciones-3d/<nombre>/` con `escena.py` (la escena completa y editable) y `ficha.json` (vacía).
1. **Lee `escena.py` entera** y después `references/como-cambiar.md`.
2. **Ficha:** colores, pelo y ropa se cambian en `ficha.json` con las claves de `FICHA`. Lo que no pongas queda como viene.
3. **Historia:** edita `escena.py`. Cambia lugar, objetos, acciones, cámara y duración para que cuenten SU tema. Entregar la escena de muestra con otros colores no cuenta: tiene que verse lo que ella vende o dice.
4. **Conserva el estilo:** no toques luz, contorno, paleta base ni acabado salvo que ella lo pida. Eso es lo que eligió.

## 3B. Arma su acabado
`node scripts/estilos.mjs nuevo <nombre> --estilo "<estilo>"` (con `--modelo "<archivo>"` si tiene su producto o personaje en 3D). Completa `ficha.json` con lo que eligió: duración, colores y los textos de SU tema. Si el video es sobre un producto y no tiene archivo 3D, constrúyelo con `modelar <nombre>`. Los pasos 4 y 5 son iguales.

## Siempre
Nunca hagas personajes, trajes, símbolos ni nombres de series, películas o marcas que ya existen. Si pide «como tal serie», toma la energía (ritmo, luz, encuadre) y crea un personaje propio.

## 4. Hoja de prueba, siempre
`node scripts/estilos.mjs hoja <nombre>` deja 8 cuadros en `hoja.jpg` y dice a qué segundo corresponde cada uno. Para revisar un gesto o un traspaso puntual: `hoja <nombre> --tiempos 3,11.2`. La primera hoja en una compu nueva puede tardar varios minutos porque Blender prepara la tarjeta de video: avísale y no la cortes. Mírala tú primero:
- ¿Se entiende el tema sin leer nada? ¿Cada momento muestra una acción distinta?
- ¿Cara y manos completas y dentro del cuadro? ¿Algo atraviesa otra cosa, flota o queda cortado?
- ¿La cara se distingue del fondo? ¿Queda aire arriba para el título (el 15 % superior) y nada importante en el 20 % de abajo?
Revisa con `--tiempos` los momentos en que las manos toman, abren o sueltan algo. Corrige y repite hasta que pase. Después muéstrasela y espera su OK.

## 5. Video final
`node scripts/estilos.mjs render <nombre> --minutos 8`. Si dice `RENDER_SIGUE`, corre la misma orden: continúa donde quedó. Antes de empezar, dile el tiempo que calculó la hoja para su compu. El anime y los acabados dibujados son lo más rápido; plastilina, fábula, fantasía, Archivo lunar y Estudio 3D tardan varias veces más.
Entrega `video.mp4` (sin sonido ni letras) y ofrécele el siguiente paso: título, subtítulos, voz y música con su skill de edición.

## Otras órdenes
- `elegir` · `lista`: ver los estilos. `modelar <nombre>`: construir su producto en 3D.
- `muestra "<estilo>"`: dibuja el estilo tal cual viene, para probar su compu.
- `abrir <nombre>`: guarda `escena.blend` por si quiere mirarla en Blender. Es una foto del primer cuadro: el movimiento vive en `escena.py` o en la ficha.

## Si algo falla
`LA ESCENA TIENE UN ERROR` trae la línea de `escena.py`: arréglala y repite la hoja. `FALTAN LAS PIEZAS` se resuelve con `instalar`. Si la compu tiene poca memoria, cierra otros programas y usa un estilo de anime.
