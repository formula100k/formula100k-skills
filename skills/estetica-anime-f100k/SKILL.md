---
name: estetica-anime-f100k
description: Estética de anime REAL para cortos y series con IA, medida sobre cuadros de anime y no con «anime style» en el prompt. Trae 8 estilos con su receta probada - combate (tipo Baki), pose (tipo JoJo), silueta (tipo Devilman), deporte (tipo Haikyuu), tierno (vida diaria), linea-viva (dibujado a mano), cel90 (anime de los 90) y pincel (carboncillo y acuarela) - más una compuerta que mide si la imagen o el video se ven como ese estilo y un acabado sin créditos que limpia la textura y anima «en doses», y un método para dibujar un personaje propio POR CÓDIGO, sin créditos (rostro con pelo al viento, o cuerpo y manos calcados de un humano 3D). Usar SIEMPRE que se genere un personaje, lugar, toma o serie en anime, y cuando digan «estilo Baki», «tipo JoJo», «como Devilman», «estilo Haikyuu», «dibujado a mano», «que parezca anime de verdad», «se ve a cómic», «se ve a webtoon», «se ve a IA», «mejora el trazo del anime», «anime por código», «anime sin créditos», «como Vendaval», «color exacto a la línea». Solo decide el LOOK - NO decide guion, cámara ni montaje.
argument-hint: "[estilo] [personaje, escena o video a revisar]"
---

# Estética anime · FÓRMULA 100K

Convierte un personaje en un cuadro que se lee como anime de un estilo concreto, y mide si lo logró antes de gastar en video.

> **Qué está probado (27-dic-2026, segunda ronda).** Recetas generadas con Nano Banana 3 en 1k y puestas al lado de cuadros reales. Pasan la compuerta: `combate`, `pose`, `deporte`, `tierno`, `linea-viva`, `cel90` y las variantes `CUADRO_SOMBRA` (silueta) y `CUADRO_SUAVE` (pincel). El `CUADRO` principal de `silueta` y el de `pincel` están aprobados a ojo, pero NO pasan la compuerta: ver «Qué vigilar». **Sin probar:** `CUADRO_EXAGERADO_SIN_PROBAR` de `linea-viva` y los bloques `LOOK` dentro de un prompt de video. La primera toma de video siempre es una prueba.

## Lo que aprendimos generando
1. **El orden decide el estilo.** Foto de la persona + hoja en fondo blanco dio el MISMO webtoon genérico en tres estilos distintos, aunque el texto de cada uno era otro. Primero va **un cuadro del estilo, sin foto**; la hoja sale de ese cuadro.
2. **El estilo vive en la luz.** Con luz pareja y de frente no hay sombras, y sin sombras no hay estilo. En `combate` la hoja pierde fuerza por eso: el cuadro manda.
3. **Cerca y con pocos objetos.** Un plano medio lleno de cosas sale a ilustración de cuento. Primer plano y fondo de 1 a 3 formas grandes sale a anime.
4. **Las arrugas dibujadas con línea lo vuelven cómic.** El volumen se pide con formas de sombra.
5. **El video copia lo que le das.** Una hoja que parece cómic da un video que parece cómic; ningún acabado cambia el dibujo.
6. **Pasar el medidor no basta: hay que exagerar.** La primera ronda pasaba y se veía tibia. Lo que la acercó al estilo real fue pedir la deformación y la sombra como protagonistas:
   - `combate`: mandíbula más ancha que la frente, un ojo más grande que el otro, brillo de piedra mojada y un halo rosado que invade el borde de la cara.
   - `pose`: más de media cara en una sola sombra dura, con cuñas de negro puro bajo los ojos, la nariz y la mandíbula.
   - `silueta`: cara estirada como goma, líquido que vuela y dibujo crudo, no bonito.
   - `linea-viva`: tiembla la LÍNEA, no el color. El trazo se corta, se repasa y cambia de grosor, pero cada color llena exacto hasta su línea, sin huecos ni derrames.
   - `pincel`: aquí sí, la acuarela no llena la forma y la línea de carboncillo se corta.

## Qué vigilar en cada receta
| Estilo | Lo que suele salir mal | Qué corregir |
|---|---|---|
| `pose` | la piel entera queda oscura | pide más «islas» de piel clara |
| `silueta` | dientes uno por uno y boca roja | la boca va en gris azulado y los dientes son una sola tira |
| `pincel` | se va a boceto con textura de papel | pide cara de pocos trazos y piel lisa, o usa `CUADRO_SUAVE` |

## Flujo
Antes de cada imagen o video, di cuántos créditos cuesta y espera el OK. Una imagen por vez.
1. **Elegir UN estilo** con la tabla y las imágenes de `ejemplos/`. No se mezclan dos en un corto.
2. **Cuadro de estilo.** Toma `CUADRO` (o su variante) de `plantillas/estilos.json` y reemplaza lo que va entre llaves, en inglés. **Sin foto adjunta**: si el personaje es una persona real, describe sus rasgos con palabras (cejas, nariz, labios, lunares, pelo). El resto del texto no se toca.
3. **Compuerta:** `python scripts/medir_look.py cuadro.png --estilo X`. Ponlo al lado de `ejemplos/X.jpg`. Si no pasa, lee qué falló, corrige ESO en el prompt y repite. No muevas los límites para que pase.
4. **Hoja de personaje.** Con el cuadro aprobado como única referencia, usa `_hoja` y copia dentro 4 o 5 rasgos del cuadro. Revisa: misma cara y ropa en las 4 vistas, y que no se haya vuelto webtoon.
5. **Referencias del video:** el cuadro de estilo primero (manda la cara y el dibujo) y la hoja después (manda el cuerpo y la ropa).
6. **Prompt del video:** `LOOK` + `NO` + `_comun_no`, sin cambiar palabras entre clips, más este bloque de ritmo:
   `Limited TV animation: each drawing is held for 2 or 3 frames, poses snap from one key drawing to the next, the body stays still while only mouth, hair or cloth moves. Long still holds before each strong line.`
7. **Una toma de prueba en borrador** y OK antes de lanzar el resto.
8. **Acabado, sin créditos,** toma por toma y antes de montar: `python scripts/acabado_anime.py toma.mp4 toma-anime.mp4 --estilo X`. Los planos con cámara móvil quedan a 24 para que no salten. Revisa la boca de quien habla.
9. **Compuerta del video:** `medir_look.py toma-anime.mp4 --estilo X` y comparación lado a lado.

Los scripts necesitan `ffmpeg` y corren así: `uv run --with opencv-python-headless --with numpy python scripts/...`

## Los 8 estilos
| Estilo | Trazo | Sombra | Color y luz | Fondo | Movimiento | Para |
|---|---|---|---|---|---|---|
| **combate** | fino, café, solo en el contorno | masas cafés: un borde duro y otro aerografiado + brillo claro | natural, luz de lado | pintado, desenfocado, sin línea | mirada larga, golpe con barrido | duelos, objeciones |
| **pose** | negro, grueso en párpado y mandíbula | triángulos de negro puro + 1 tono plano | paleta irreal que cambia entera en la frase clave | con línea negra | pose que se congela | revelaciones, moda |
| **silueta** | finísimo y torpe; ninguno en `CUADRO_SOMBRA` | ninguna, o todo una sola forma negra | 3 o 4 colores planos | vacío | cara y cuerpo que se estiran | miedo, transformación |
| **deporte** | café, puntas afinadas | 1 tono cálido, poca | luz de día, un color contra su opuesto | pintado, limpio | la línea se engrosa en el clímax | metas, equipo |
| **tierno** | finísimo, café | 1 tono rosado | pastel luminoso, turquesa | cielo y una mancha verde | cara que se simplifica en el chiste | casa, mascotas |
| **linea-viva** | tiembla, pocas líneas | ninguna en la piel | mate, ocres, mucho blanco | 3 o 4 formas grandes | pantalla partida | historia personal |
| **cel90** | negro fino calcado | tapa media cara, borde duro | apagado + 1 acento | oscuro, casi vacío | cámara quieta, paneos | noche, nostalgia |
| **pincel** | carboncillo que se corta | ninguna | acuarela que no llena | se pierde en blanco | línea que se vuelve garabato | memoria, cuentos |

## Por código, sin créditos: «Vendaval»
Para un personaje propio que pasa de la calma al grito en 7 s. Plantilla: `por-codigo/vendaval.html`, con un personaje de muestra que se cambia en `por-codigo/personaje.js` y sonido propio con `por-codigo/sonido.py`; método: `references/por-codigo.md`. Muestra: `ejemplos/vendaval.jpg`. No usa la compuerta: se revisa a ojo.

## Por código, sin créditos: «Calco»
Para planos con cuerpo, manos o algo que viene hacia la cámara. Un humano 3D pone la anatomía y el código pone la línea y el color. Aprobado el 27-dic-2026. Plantilla: `por-codigo/calco.html`; método: `references/por-codigo-calco.md`. Muestra: `ejemplos/calco.jpg`. La pose incluida se recolorea sin Blender; una pose nueva sí lo pide, con un humano 3D propio. Se revisa con su prueba de fugas y a ojo.

**¿Cuál uso?** Rostro, emoción y pelo al viento → Vendaval. Cuerpo, manos y escorzo → Calco.

## Reglas
- **Nunca** escribas en el prompt el nombre de una serie, un estudio o un autor, ni subas sus cuadros como referencia. Se describe la técnica y los personajes son inventados o eres tú.
- **El rayado no es sinónimo de anime.** Solo `pose` lo usa, en tres lugares: nariz, pómulo y cuello.
- «Dibujado a mano» se dice con la línea (tiembla, se corta, cambia de grosor), no con textura de papel.
- La compuerta es **necesaria, no suficiente**: mide manchas y líneas, no si el dibujo gusta. Decide la comparación lado a lado.
- El fondo blanco de una hoja infla «zonas lisas». Para juzgar el estilo se mide el cuadro, no la hoja.

Medidas, fuentes y resultados: `references/mediciones.md`.
