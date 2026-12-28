---
name: tu-mundo-3d
description: "Construye TU PROPIO mundo 3D con un personaje tuyo (animalito, robot, mascota de tu marca) y saca de ahí videos verticales 1080x1920 ilimitados, sin pagar créditos de video. Pregunta quién es el personaje, dónde vive y qué hora del día es; lo construye una sola vez en Blender y después lo filma con código (three.js) en tu computadora, con sonido incluido. Activar con 'tu mundo 3D', 'quiero mi mundo 3D', 'crea mi personaje 3D', 'hazme una mascota animada', 'anima a mi personaje', 'otro video de mi mundo', 'video 3D sin créditos', o cuando ya existe la carpeta ~/tu-mundo-3d y piden una escena nueva. NO sirve para personas realistas, para copiar personajes de otras marcas ni para editar un video donde alguien habla a cámara."
argument-hint: "[quién es tu personaje, dónde vive, qué hora es]"
---

# Tu mundo 3D

Se construye una vez y se filma muchas veces. Todo corre en la computadora de la persona: no se usa ningún generador de imágenes ni de video. Háblale simple, en español neutro y tuteando; ella no tiene que tocar archivos ni ver código.

## Antes de empezar
Busca la carpeta de trabajo (por defecto `~/tu-mundo-3d`). Si no existe, sigue `INSTALAR.md`. Trabaja siempre ahí, nunca dentro de la carpeta de la skill. Corre `node mundo.mjs revisar`: si algo sale con ✗, arréglalo antes de seguir.

## Paso 1 · Tres preguntas (las tres juntas, en un solo mensaje)
1. **¿Quién es tu personaje?** Animalito, robot, plantita o la mascota de tu marca. Qué colores tiene y qué lleva puesto o en la mano.
2. **¿Dónde vive?** Naturaleza, un cuarto o una calle con tiendas.
3. **¿Qué hora es?** Amanecer, día, atardecer o noche.

Si ya respondió algo al pedirlo, no lo repitas. Si te dice «sorpréndeme», elige tú algo que vaya con su negocio. Si pide un personaje que ya existe (de una película, un juego u otra marca), proponle uno original con el mismo ánimo.

## Paso 2 · Escribe su mundo
Traduce lo que dijo a `mundos/mi-mundo.json`. Parte del ejemplo de `mundos/` que más se parezca. Todas las opciones están en `referencias/OPCIONES.md`. Ahí también hay una tabla de animales y otra de negocios. Lo que ella nombró tiene que verse; si algo no existe entre las opciones, dile cuál es la más cercana antes de construir.

Colores que funcionan: el personaje contrasta con su lugar (claro sobre oscuro o al revés), un solo color de acento fuerte, y el resto suave.

## Paso 3 · Una foto antes de animar
`node mundo.mjs foto primer-clip` construye el mundo y saca 8 fotos repartidas en `fotos/mi-mundo-primer-clip.jpg`. **Ábrela y mírala tú primero.** Revisa: ¿se entiende quién es?, ¿se ve la cara completa?, ¿la ropa tapa la boca?, ¿el personaje se separa del fondo?, ¿algo atraviesa algo? Corrige y recién entonces muéstrasela. Pregunta: «¿Así te la imaginabas, o cambiamos algo?». No sigas sin su OK.

## Paso 4 · Su primer clip
`node mundo.mjs clip` deja `videos/mi-mundo-primer-clip.mp4`: 10 segundos en vertical, con sonido. Con `--rapido` sale una prueba chica.

Antes de entregarlo corre `node mundo.mjs mirar`: deja en `fotos/` una hoja con 3 cuadros por segundo. Ábrela y fíjate sobre todo en el salto y en cada cambio de plano: nada tapa al personaje, no se sale del cuadro y termina quieto. Pásale la ruta completa del archivo.

## Paso 5 · Los siguientes videos
El mundo ya está hecho: un video nuevo es solo un archivo nuevo en `clips/`, sin reconstruir nada.
1. Pregunta qué pasa en la escena, con un principio, un momento y un final.
2. Escribe `clips/<nombre>.json` con acciones y planos (ver `referencias/OPCIONES.md`). Ejemplos: `clips/primer-clip.json` (camina y salta) y `clips/baile.json` (camina, mira, baila y saluda).
3. `node mundo.mjs foto <nombre>` → su OK → `node mundo.mjs clip <nombre>` → `node mundo.mjs mirar <nombre>`.

Termina siempre con `espera` de 0.6 s o más, para que no corte en pleno movimiento.

Para otro personaje u otro lugar, crea `mundos/<otro>.json` y agrega `--mundo <otro>` a cualquier orden.

## Las 3 órdenes que hacen que se vea dirigido
Aplícalas siempre y enséñaselas a ella, para que sepa pedirlas:
- **Tiempo:** antes de algo grande, el personaje se frena y espera. El salto ya trae esa pausa; no la quites. Deja también un momento quieto al final.
- **Luz:** una sola luz manda y cae sobre el personaje. Si se pierde contra el fondo, cambia la hora o su color antes de subir el brillo.
- **Sonido:** el ambiente se calla justo antes del salto. Ese silencio es lo que se siente.

Y para la cámara: cada plano tiene una razón. Cambia de plano cuando cambia la acción, no por cambiar; de 2 a 4 planos en 10 segundos bastan.

## Reglas
- Cero créditos: nada de generadores de imagen, video o música.
- Personajes tipo juguete. Si pide una persona realista o parecida a alguien, explícale que esta skill no hace eso.
- Mira siempre las fotos y el video antes de decir «listo».
- Si una acción o una opción no existe, dilo. No digas que quedó hecho algo que no se ve.
- No toques `web/` ni `construir/` para resolver un clip: casi todo se resuelve en `mundos/` y `clips/`. Si quiere un mueble o un accesorio que no existe, sí puedes agregarlo en `construir/lugares.py` o `construir/personaje.py` con las piezas de `base.py`; haz antes una copia del archivo y saca foto después.

## Lo que no trae
Voz, música ni textos en pantalla: eso lo pone ella en su editor de siempre. Si te pasa su voz grabada, ajusta la duración de las acciones a la voz y une todo con ffmpeg. El personaje no mueve la boca al hablar.
