---
name: hojas-de-personaje
description: Segunda skill de «Mi primera serie». Hace en Higgsfield la HOJA DE PERSONAJE de cada integrante del reparto (4 vistas, sin letras, con la escala dicha), la foto de cada lugar y la prueba de look (un cuadro con el acabado de cine puesto, antes de gastar en video); las revisa en voz alta, parte la cara, las sube y guarda los ids oficiales en mi-serie/REFS_OFICIALES.txt, que es lo único que usa happy-wan-480p. Activar con «haz la hoja de [personaje]», «haz las hojas de mi reparto», «haz la foto de mi lugar», «haz mi prueba de look», «quiero ver cómo se va a ver», «guarda los ids oficiales», «mi personaje cambia de cara». Necesita la biblia aprobada (biblia-de-mi-serie). NO genera video.
---

# Hojas de personaje

Un personaje no se mantiene igual porque el prompt esté mejor escrito: se mantiene porque **el modelo ve su cara y su ropa en cada toma**. Para eso sirve la hoja. Va antes de cualquier video, aunque sea «solo una prueba».

## Reglas de siempre
- Español neutro, de tú, sin palabras técnicas. Una pregunta por mensaje.
- Haz SOLO el paso que te pidieron. Muestra el resultado (ábrelo para que lo vea), pide el OK y detente.
- Lee `mi-serie/biblia.md` y `mi-serie/ficha_visual.json` antes de empezar. Si la biblia no está aprobada o falta la ficha (estética, cámara y ritmo), dile que primero use la skill biblia-de-mi-serie.
- **Gastar créditos:** antes de cada imagen, calcula el costo con la herramienta de Higgsfield que lo estima (o con la opción de costo de la propia generación) y dile el número. Lanza una sola imagen por vez (nunca 2 o 4 variantes «para elegir»). Si sale mal, se corrige el prompt y se lanza 1 otra vez.
- Llaves y contraseñas nunca en el chat.
- Antes de reemplazar un archivo, avisa. Al cerrar cada paso, una línea en `mi-serie/avance.md`.
- Si la conexión con Higgsfield no responde, dile que revise el paso 0 de la guía (conectar Higgsfield) y detente.

## Cómo se trabaja con Higgsfield desde aquí
1. Antes de la primera imagen, mira el saldo y, si hay varios modelos de imagen, elige uno que acepte fotos de referencia y salida 2k en 16:9 (consulta la lista de modelos de Higgsfield; si dudas, usa el que ofrezca por defecto para edición con referencias).
2. Las fotos de la persona (selfie, cuerpo entero) se suben así: pedir subida → subir el archivo con `curl -X PUT` a la dirección que te dan → confirmar. Te queda un `media_id`.
3. Generas, esperas el resultado y lo **descargas** a la carpeta del personaje.

## Paso 3A · Hoja del protagonista
Carpeta: `mi-serie/personajes/NOMBRE/`.
- **Si es real** (su propia cara o alguien con permiso): pídele 1 selfie de frente con luz pareja y 1 foto de cuerpo entero con la ropa del personaje, de frente y con luz de día. Usa la **plantilla A** de `references/prompt-hoja.md`.
- **Si es animado o inventado**: usa la **plantilla B** con la ficha de la biblia y el look. Si tiene fotos que le gustan (de ropa, de un estilo), pídeselas como referencia; nunca copies la cara de una persona real ni de un personaje que ya existe.
- Llena la plantilla con los datos de la biblia: **altura en metros y cuántas cabezas mide** (una persona adulta ≈ 7,5 cabezas), complexión, y la ropa **prenda por prenda con su lado** («bolso siempre en el hombro izquierdo»).
- **Si la serie es anime** (`"tipo": "anime"` en la ficha): antes de la hoja haz **un cuadro de estilo**, una sola imagen del personaje en primer plano, con el `look`, la `luz` y la `paleta` de la ficha y un fondo de pocas formas, **sin fotos adjuntas** (los rasgos se describen con palabras). Con su OK, ese cuadro es la única referencia de la hoja, y en el prompt pides «the exact same character and the same rendering as the reference frame». Si la hoja sale directo de una foto con fondo blanco, se vuelve un webtoon genérico. Son dos imágenes: di el costo de las dos.
- Guarda la imagen como `hoja.png` y el prompt usado como `hoja_prompt.txt`.

**Revisión en voz alta** antes de mostrarla (si un punto falla, dilo, di el costo y regenera con el arreglo):
1. ¿La misma cara en las vistas?
2. ¿El mismo cuerpo y proporciones creíbles para su altura?
3. ¿La misma ropa en las 4 vistas, con los objetos del mismo lado?
4. ¿Cuerpo entero dentro del cuadro, nada cortado?
5. **¿Hay letras, números o rótulos en la imagen?** Si hay, NO sirve: el modelo de video los copia y aparecen escritos en las tomas.
6. ¿Se ve del look de la serie (o como foto, si es real)?
7. ¿El signo que lo distingue se ve?

Ábresela y espera su OK.

## Paso 3B · El resto del reparto
Lo mismo que el 3A, un personaje a la vez. **Todo el que hable, se mueva o reaccione en cuadro lleva su hoja**, aunque sea secundario: el modelo inventa y deforma las caras que no tienen hoja. Gente de fondo puede ir sin hoja si se ve lejos o desenfocada.

**Estados:** si un personaje cambia de cuerpo o de ropa en la serie (se pone un disfraz, se rompe un brazo, se moja), se hace **una hoja por estado**, editando la hoja original, y se guarda en `personajes/NOMBRE/estados/ESTADO/hoja.png`. En cada toma se usa solo la hoja del estado de esa toma, nunca dos hojas del mismo personaje.

## Paso 3C · Lugares y prueba de look
- **Una foto por lugar** de la biblia: el set completo, vacío de personajes, en el look de la serie, en 9:16, con la luz que dice la biblia y con `look`, `luz`, `paleta`, `texturas` y `optica` de la ficha visual (plantilla de lugar en `references/prompt-hoja.md`). Guárdala en `mi-serie/lugares/LUGAR.png`.
- **Piensa el lugar en 3 capas**: algo que pueda quedar cerca del lente (una planta, un marco, una lámpara), el espacio donde actúan y algo vivo al fondo (una ventana con movimiento, vapor, gente lejos). Un personaje sobre un fondo vacío se ve barato.
- **Prueba de look** (en todas las series): **una sola imagen** del protagonista dentro del lugar principal, con su hoja y la foto del lugar como referencias, y en el prompt el `look` de la biblia más `look`, `optica`, `composicion`, `luz`, `paleta` y `texturas` de la ficha. Di el costo antes. Guárdala en `mi-serie/estilo/ancla.png`. Luego ponle el acabado, que no gasta créditos (si la ficha dice `"tipo": "anime"`, sáltalo: el dibujo va limpio, y revisa que no parezca 3D):
  ```bash
  python3 ../montaje-de-mi-serie/scripts/acabado.py mi-serie/estilo/ancla.png --serie mi-serie --comparar
  ```
  (la ruta es la carpeta de la skill **montaje-de-mi-serie**, que está junto a esta; necesita ffmpeg y Pillow). Abre `mi-serie/estilo/ancla_comparar.jpg`: de izquierda a derecha, sin acabado, suave, normal y fuerte. Que elija mirándola **en el celular**, y guarda su elección con la skill biblia-de-mi-serie: `python3 ../biblia-de-mi-serie/scripts/ficha.py crear mi-serie --acabado normal`.
  - Si no le gusta el **grano, el halo o el borroso**: cambia el nivel, es gratis.
  - Si no le gusta la **luz, el color o el encuadre**: se corrige la ficha y se rehace esta única imagen. Es mucho más barato que descubrirlo con todas las tomas hechas.
  - Como referencia se sube `ancla.png` **sin** acabado; el acabado se pone una sola vez, en el montaje.
- Revisa: sin letras ni logos de marcas reales, escala creíble (las puertas miden ~2 m, las mesas ~75 cm).

## Paso 3D · Partir, subir y guardar los ids oficiales
1. Parte cada hoja para sacar la cara sola:
   ```bash
   uv run scripts/partir_hoja.py mi-serie/personajes/NOMBRE/hoja.png --nombre NOMBRE --orden FACE,PROFILE,BACK,BODY -o mi-serie/personajes/NOMBRE/piezas
   ```
   (Si no tiene `uv`, instálalo; el script trae sus dependencias.) Copia `piezas/NOMBRE__FACE.png` a `personajes/NOMBRE/cara.png`.
2. Revisa que la cara quedó completa y centrada. Si quedó cortada, recórtala tú con otra herramienta y muéstrasela.
3. **Todas las imágenes que se suben miden al menos 1024 px de lado** (si no, reescálalas antes): Happy Wan rechaza las imágenes chicas.
4. Sube `cara.png` y `hoja.png` de cada personaje, cada foto de lugar y el ancla. Anota cada `media_id` en `mi-serie/REFS_OFICIALES.txt` con este formato exacto (una línea por imagen):
   ```
   # personaje | pieza | media_id | archivo
   ANA | cara | 1a2b3c… | personajes/ANA/cara.png
   ANA | hoja | 4d5e6f… | personajes/ANA/hoja.png
   ANA | hoja@disfraz | 7a8b9c… | personajes/ANA/estados/disfraz/hoja.png
   LUGAR | COCINA | … | lugares/COCINA.png
   ESTILO | ancla | … | estilo/ancla.png
   ```
5. Muéstrale la lista. Desde ahora **este archivo manda**: no se vuelven a subir las hojas en cada toma, se usan estos ids. Si una hoja cambia, se sube la nueva y se reemplaza su línea (avisando).

Cierra diciéndole que sigue la skill **guion-de-episodio**.
