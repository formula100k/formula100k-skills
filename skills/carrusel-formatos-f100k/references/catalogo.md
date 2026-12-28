# CATÁLOGO DE FORMATOS DE CARRUSEL · FÓRMULA 100K

> El catálogo que lee la skill `carrusel-formatos-f100k`. **106 fichas**: F01–F20 (referencias miradas slide por slide)
> y G01–G86 (los carruseles del Grimorio, dos mecánicas de la guía maestra de 25 estilos y las fichas sumadas después;
> G41–G74, el 3-nov-2026, y G75–G86, el 28-dic-2026, desde outliers de Instagram). Cada ficha tiene una categoría (listas, tutoriales,
> opinión, historias, casos, comparaciones, noticias, interactivos, estéticos).
> Las métricas de las referencias son las que se leyeron al revisarlas; son de esas cuentas, no un resultado prometido.
> Los prompts de imagen NO están probados con generación real todavía: son v1 razonados desde las referencias.
> Las capturas de las referencias no vienen en este paquete: usa la descripción de cada ficha y su enlace público, si lo tiene.

---

## EL SISTEMA: 3 PERILLAS

Un carrusel se decide girando tres perillas, en este orden:

1. **MECÁNICA** — qué HACE el carrusel con la atención (decide el guion).
   Se elige por el OBJETIVO: guardado, comentario, seguidor, conexión, venta.
2. **SOPORTE** — dónde VIVE el texto (decide la estética).
   Libreta, foto con tarjeta, dos fotos partidas, pizarra, tipografía pura…
3. **MOTOR** — con qué se FABRICA (decide la herramienta y el costo).
   - **A · Tus fotos + HTML** (gratis, texto perfecto): carrusel-render / clonador.
   - **B · Imagen IA** (Nano Banana / Higgsfield): soportes físicos, personajes, objetos.
   - **C · Híbrido**: la IA hace el fondo SIN texto y el texto se pone encima en HTML.

**Regla de oficio (razonada, no medida):** si una slide lleva más de ~25 palabras o
una lista, NO le pidas el texto al modelo de imagen — usa el motor C. Los modelos de
imagen se equivocan con tildes, eñes y listas largas, y un error en la slide 1 mata la
confianza en todo el carrusel.

**El error que evita este sistema:** confundir soporte con formato. "Carrusel en
libreta" no es un formato: es un soporte. Una libreta puede llevar un tutorial, una
chuleta o una frase. Lo que retiene es la mecánica; el soporte solo frena el scroll.

### Mecánicas (qué hace)

| Código | Mecánica | Objetivo principal |
|---|---|---|
| M1 | Tutorial comando → resultado | Guardado + comentario |
| M2 | Paso a paso numerado | Guardado |
| M3 | Lista con remate por ítem | Guardado + compartido |
| M4 | Anáfora (un prefijo que se repite) | Compartido + seguidor |
| M5 | Frase partida (arriba el setup, abajo el golpe) | Compartido |
| M6 | Historia de origen con edades | Conexión + venta |
| M7 | Personificación (el concepto habla) | Comentario + seguidor |
| M8 | Chuleta densa + slide de seguir | Guardado + seguidor |
| M9 | Ranking / comparación | Guardado + debate |
| M10 | Mapa (concepto central y ramas) | Guardado |
| M11 | Collage de muchas señales | Tiempo de permanencia |
| M12 | Opinión fuerte escenificada (hot take) | Comentario |
| M13 | Checklist (un ítem por slide) | Guardado |
| M14 | Noticia del nicho (qué pasó → por qué te importa) | Alcance + autoridad |
| M15 | Test de identidad (¿qué tipo de X eres?) | Comentario + etiquetas |
| M16 | Lo que te dicen vs lo que pasa (mito / realidad) | Guardado + comentario |
| M17 | Biblioteca de recursos | Guardado + comentario |
| M18 | Glosario (término + definición + ejemplo) | Guardado + compartido |
| M19 | Mini caso de estudio con tu dato | Venta + guardado |
| M20 | Molde para copiar (texto fijo + [huecos]) | Comentario + guardado |
| M21 | Frase cortada entre slides (swipe-reveal) | Tiempo de permanencia + comentario |
| M22 | Frases sueltas (una por slide) | Compartido |
| M23 | Errores propios confesados | Conexión + autoridad |
| M24 | Confesión a partir de una pregunta íntima | Comentario (historias) |
| M25 | De A a B con antesala («no es tu culpa» antes de los pasos) | Guardado + venta |
| M26 | Antes / después | Venta |
| M27 | Preguntas frecuentes en chat (objeciones respondidas) | Venta |
| M28 | Vitrina de lo que construiste (N cosas, cada una con su pantalla funcionando) | Comentario + guardado |
| M29 | Explicador de tendencia (qué es → por qué ahora → bonus) | Guardado + seguidor |
| M30 | Presentación por gustos (quién eres, no qué vendes) | Conexión + seguidor |
| M31 | La excusa y su efecto invisible (A│B) | Compartido + guardado |
| M32 | Reporte del mes (una ficha igual por ítem, con su demo) | Comentario + autoridad |
| M33 | Capturas que cuentan una historia (patrón marcado a mano) | Alcance + conexión |
| M34 | Yo de antes / yo de ahora, una creencia por slide (rótulo fijo) | Comentario + conexión |
| M35 | Falso reclamo que termina en beneficios (cliente en evidencia) | Venta + comentario |
| M36 | Secuencia cuadro a cuadro: algo se abre, se acerca o se aclara al deslizar | Tiempo de permanencia + compartido |
| M37 | Premio por un logro chiquito (un reconocimiento por slide) | Compartido + etiquetas |
| M38 | Calendario del mes (un emoji o una idea por día) | Guardado + compartido |
| M39 | Del sueño dibujado a la foto real (mismo encuadre) | Conexión + compartido |
| M40 | Identidad en una frase («soy X, obvio Y») | Compartido + comentario |
| M41 | Pares de tableros: lo que te inspiró → lo que hiciste | Guardado + seguidor |
| M42 | Meme gráfico de una sola imagen (el último elemento es el remate) | Compartido |
| M43 | Duelo por rondas: una variable, dos formas de hacerlo, veredicto | Guardado + comentario |
| M44 | Frase acumulada (una palabra más por slide, giro al final) | Compartido + tiempo de permanencia |
| M45 | De 1 insumo a N piezas (la foto original siempre a la vista) | Guardado + venta |
| M46 | Un miedo por slide con su respuesta corta | Compartido + conexión |
| M47 | Escalera de niveles (lo mismo reescrito, cada nivel dice qué se agregó) | Guardado + comentario |
| M48 | Desambiguación: tres cosas que se confunden, una ficha gemela por cada una | Guardado + compartido |
| M49 | Reto de N días (una tarea por slide, título fijo) | Guardado + compartido |
| M50 | Tu equipo de IA por puestos (organigrama en portada; un puesto por slide con lo que entrega) | Guardado + comentario |
| M51 | Caso de marca famosa en lecciones (el acto + la cifra en portada; una lección con dato verificable por slide) | Guardado + compartido |
| M52 | Una cifra real por slide sobre tu foto (cada deslizada paga un número) | Guardado + comentario |
| M53 | Mapa que se abre rama por rama (el mapa es el índice; una rama por slide) | Guardado + compartido |
| M54 | Hype vs. realidad: cada promesa medida en dos barras (opinión, no medición) + veredicto | Comentario + guardado |
| M55 | Plan completo escrito en la nota del celular, como si tomaras su cuenta | Guardado + compartido |
| M56 | Detalles que solo nota quien sabe (un detalle de oficio por slide, probado con su foto) | Guardado + seguidor |
| M57 | Anatomía con medidas (una parte por slide, cada una con su número y su unidad) | Guardado |
| M58 | La frase que te dijeron + fotos que la desmienten (el prejuicio en la portada, la prueba en imágenes sin texto) | Compartido + comentario |
| M59 | Informe en máquina de escribir (tesis polémica + números + tabla de comparación + verdad incómoda) | Comentario + guardado |
| M60 | Adelanto de la carta (la historia en fragmentos, se corta al empezar la solución) | Comentario + conexión |
| M61 | Cuaderno de trabajo para rellenar (un día por slide, con casillas vacías) | Guardado + comentario |
| M62 | Tres niveles en filas fijas (la misma categoría en 3 niveles; el último cierre queda vacío) | Compartido + comentario |
| M63 | Consejo y fotograma que lo prueba (un consejo por slide + la captura de tu video que lo muestra hecho) | Guardado + seguidor |
| M64 | La búsqueda exacta y lo que trae (una palabra para el buscador por slide + sus resultados reales) | Guardado + compartido |
| M65 | La paleta que sale de un objeto (3 colores medidos en una foto real por slide, con su código y de dónde salen) | Guardado + compartido |
| M66 | Historia en grabados (una escena real por lámina, el desenlace con su cifra y la lección al final) | Guardado + compartido |
| M67 | Tour de una sola herramienta (analogía en la portada + una pantalla real por lámina con su para qué) | Guardado + compartido |
| M68 | Pares que combinan (una dupla por slide: dos imágenes reales que funcionan juntas, cada una con su nombre) | Guardado + comentario |
| M69 | Piedra, papel o tijera (el error común en la tijera pierde contra la decisión en la piedra; solo cambian los rótulos) | Compartido + comentario |
| M70 | Tus ideas como videos de YouTube (cada lámina es una tarjeta de video con título en primera persona, vistas reales y un comentario fijado tuyo) | Guardado + seguidor |
| M71 | Tu anécdota en viñetas de cómic (frase-lección en portada + tu historia real en viñetas con narrador y globos hasta la moraleja) | Compartido + conexión |
| M72 | La misma frase, dos lecturas (la misma frase arriba y abajo; dos imágenes le cambian el sentido, de la derrota a la libertad) | Compartido + comentario |
| M73 | Carta «no quiero / sí quiero» (portada «confesiones de X a Y» + un malentendido aclarado por slide) | Guardado + comentario |
| M74 | Video en fotogramas subtitulados (dos cuadros del mismo video por slide; los subtítulos, leídos en orden, cuentan la reflexión completa) | Guardado + conexión |
| M75 | «Si te gusta esto, te va a gustar aquello» (portada con algo que todos conocen + una recomendación tuya por slide unida por un rasgo en común) | Guardado + compartido |
| M76 | Arma tu combo (portada «arma tu X: un juego» + una categoría por slide con opciones numeradas; la gente comenta su código) | Comentario + venta |
| M77 | Cartas de preguntas (portada con la tesis «antes de X, háganse estas preguntas» + una pregunta abierta por slide, sin responderla) | Compartido + guardado |
| M78 | Tú eliges: mismo precio, dos caminos (lo que se gasta vs. lo que te hace crecer, con el mismo número debajo y sin veredicto) | Comentario + compartido |
| M79 | Le preguntamos a tu audiencia (la pregunta de tus historias en la portada + una respuesta real por slide, firmada con quién la dijo) | Comentario + conexión |
| M80 | La copia perfecta vs. lo que viviste (arriba una imagen impecable «¿hecha con IA?», abajo la foto real con «No. Yo me acuerdo de…») | Comentario + conexión |
| M81 | La frase que se completa abajo (arriba lo que crees o pides, terminado en coma; abajo el giro que la completa; variante: el giro siempre igual) | Guardado + comentario |
| M82 | Lo mejor y lo peor de cada categoría (una categoría por slide: la mejor opción en foto grande + la peor en un círculo + una frase que nombra a las dos) | Guardado + comentario |
| M83 | Se arma capa por capa (mismo encuadre cenital en todas las slides; cada una suma un elemento rotulado hasta la pieza terminada) | Guardado + compartido |
| M84 | Tema al centro, objetos alrededor (una categoría por slide: su nombre al centro y 7 u 8 objetos reales con una acción de 2 a 5 palabras) | Guardado + comentario |
| M85 | Diálogo en una sola escena (dos personas, el escenario no cambia; cada slide es una frase de ella y una respuesta tuya que abre la siguiente) | Compartido + conexión |
| M86 | Una metáfora dibujada que avanza (el problema es un objeto; el mismo personaje choca, lo desarma y termina cruzándolo) | Guardado + compartido |
| M87 | Un día por horas (cada lámina es una hora: arriba tu vida, abajo el trabajo que quedó hecho) | Compartido + venta |
| M88 | El alegato por comparaciones (un límite, situaciones cotidianas donde la misma regla no se discute y el remate «conmigo es igual») | Compartido + comentario |
| M89 | «Si se ve así, el problema es…» (una señal visible por lámina, su causa y una acción; cierra con cómo se ve bien) | Guardado + comentario |
| M90 | El mismo objeto en N estilos (el objeto no cambia; cambia solo el estilo y ninguno gana) | Comentario + guardado |
| M91 | De menor a mayor (una opción por lámina, cada una más potente que la anterior; la mejor promesa queda al final) | Guardado + comentario |
| M92 | Lo que le pedirías a tu rubro (un deseo que aún no existe y, al deslizar, cómo se vería) | Comentario + compartido |
| M93 | Mira lo que otros hicieron con esto (una pieza real de la comunidad por slide, con nombre, @ y sus palabras) | Comentario + compartido |
| M94 | El cementerio (lo que desapareció por un cambio: qué era, qué lo reemplazó y la ironía final) | Compartido + comentario |
| M95 | Todo lo que hizo por mí en 24 horas (un ayudante aparece haciendo cada tarea; titular en pasado y con exclamación) | Comentario + guardado |

### Soportes (dónde vive)

| Código | Soporte | Motor natural |
|---|---|---|
| S1 | Dos fotos apiladas con frase partida | A |
| S2 | Fondo blanco + captura de pantalla | A |
| S3 | Libreta abierta sostenida con la mano | C |
| S4 | Hoja de cuaderno espiral con bolígrafo azul | C |
| S5 | Agenda / planner con letra a mano | C |
| S6 | Tu foto fija + tarjeta que cambia | A |
| S7 | Tu foto a sangre + texto con itálicas | A |
| S8 | Cuadrícula editorial de 4 cuadrantes | C |
| S9 | Etiquetas de papel rasgado sobre foto | A |
| S10 | Garabatos dibujados sobre tu foto | A |
| S11 | Pizarra / rotafolio en estudio | B o C |
| S12 | Tipografía gigante con degradado | A |
| S13 | Ilustración kawaii con tarjeta | B + A |
| S14 | Collage de recortes con etiquetas | B + A |
| S15 | Objetos reales en fila con cifras | B + A |
| S16 | Tabla tier list / mapa de ramas | A |
| S17 | Slide tipográfica plana con PIEL de la guía maestra (Bold 01 · Minimalista 02 · Dark neón 03 · Pastel emoji 05 · Glass 07 · Dato gigante 09 · Brutalist 16 · Y2K 19 · Acid 20) | A |
| S18 | Editorial revista (serif + sans en columnas) · estilo 04 | A |
| S19 | Imagen IA + bloque de texto partido · estilo 10 | C |
| S20 | Doble paleta (mito ❌ / realidad ✅ · antes / después · A│B) · estilos 12 y 15 | A |
| S21 | Casillas de checklist · estilo 13 | A |
| S22 | Chat / DM con burbujas · estilo 14 | A |
| S23 | Recibo / ticket / pase de abordar · estilo 17 | A |
| S24 | Editor de código / terminal · estilo 18 | A |
| S25 | Bento grid (tiles desiguales) · estilo 21 | A |
| S26 | Periódico / portada impresa · estilo 23 | A |
| S27 | Nota del celular / tuit · estilo 24 | A |
| S28 | Barra de progreso / stepper · estilo 25 | A |
| S29 | Fondo de color plano + pantalla en marco tipo tablet (captura o grabación) | A |
| S30 | Papel hueso + una sola letra manuscrita roja | C |
| S31 | Blanco + dos ilustraciones idénticas lado a lado | B + A |
| S32 | Ficha de revista + celular con el ejemplo en movimiento | A |
| S33 | Capturas reales de conversación + trazo rojo a mano | A |
| S34 | Collage de fotos propias + tipografía a color | A |
| S35 | Pantalla partida con rótulo fijo «antes / ahora» sobre tus fotos | A |
| S36 | Aviso serio en portada (señal de advertencia) + fotos oscurecidas con texto chico | A |
| S37 | Fondo plano + un solo objeto centrado que cambia de estado slide a slide | A o C |
| S38 | Escarapelas y medallas sobre crema | A |
| S39 | Tarjeta blanca de calendario con un emoji por día | A |
| S40 | Dibujo a crayón arriba + tu foto real abajo, mismo encuadre | C |
| S41 | Nota de papel al centro de un bodegón cenital de objetos | C |
| S42 | Cuadrícula de celdas redondeadas con rótulo arriba y pie entre llaves | A |
| S43 | Blanco o hueso + línea con picos o fila de íconos | A |
| S44 | Dos tarjetas lado a lado con etiqueta ✖ / ✔ y barra de navegación | A |
| S45 | Libreta abierta al centro con letra a mano; el fondo cambia | A o C |
| S46 | Cuadrícula de 9 + la foto original en un recuadro | B + A |
| S47 | Foto tranquila a sangre con texto chico al centro | A |
| S48 | Hoja con el texto reescrito + etiqueta de nivel + medidor | A |
| S49 | Tres tarjetas gemelas + una ficha por cosa con su color | A |
| S50 | Papel de color + tarjeta al centro + marco ilustrado en portada y cierre | A |
| S51 | Papel claro + organigrama de tarjetas + nombre subrayado en su color + captura de lo que entrega + tarjeta de terminal con 3 tareas | A |
| S52 | Maqueta de revista: cabecera con filete, antetítulo en versalitas, titular serif, imagen ancha y dos columnas (resumen itálico + dato) | A |
| S53 | Foto tuya a sangre + tarjeta plana tipo app con la cifra + rótulo enorme debajo | A |
| S54 | Papel claro + árbol de líneas finas en tinta + término subrayado a mano con un color por rama | A |
| S55 | Papel liso + dos barras lado a lado + tu recorte que reacciona en medio | A |
| S56 | Tu foto de ambiente a sangre + captura plana de la app de Notas encima | A |
| S57 | Foto o captura real a sangre, tranquila, + rótulo de 2–4 palabras en sans pesada clara encima | A |
| S58 | Papel liso o cuadriculado + la medida enorme en sans pesada + flechas y notas a mano que la señalan en el propio slide | A |
| S59 | Tu foto a sangre con la frase chica entre comillas + «…ajá»; después, imágenes reales grandes sin texto | A |
| S60 | Hoja blanca de informe: titulares numerados en sans negra, cuerpo en letra de máquina, tabla gris y foto en B/N | A |
| S61 | Collage de 4 fotos tuyas + tarjeta del post en la portada; carta en papel claro sobre color liso, nombre arriba y firma abajo | A |
| S62 | Papel claro liso + cabecera «Día n:» en caja con línea que cruza + casillas, líneas y tablas vacías con ejemplo en gris | A |
| S63 | Tres franjas horizontales fijas (clara, oscura, media), nivel grande a la izquierda y su imagen a la derecha | A |
| S64 | Fondo liso + título en serif grande + 1–3 fotogramas verticales de tu video en tarjetas redondeadas | A |
| S65 | Barra de búsqueda con lupa arriba + cuadrícula de 4–6 resultados reales debajo + 1 línea de para qué | A |
| S66 | Papel liso claro + 2–3 manchas de color planas con su #hex arriba + la foto del objeto debajo | A |
| S67 | Papel claro + texto corto arriba + grabado a línea en un cuadro con filete + pie en serif itálica | A |
| S68 | Portada con tu foto y la analogía enorme + papel liso con la función arriba, la captura real en marco de dispositivo y «para qué» abajo | A |
| S69 | Lámina partida en dos fotos reales a sangre (arriba / abajo) + nombre en serif mayúscula sobre cada una + franja de papel en la costura | A |
| S70 | La misma foto en todas las slides: dos manos enfrentadas (tijera / piedra) sobre pared lisa con su sombra + un rótulo serif sobre cada mano | A |
| S71 | Tarjeta de video plana a sangre: foto arriba + barra de avance + título + vistas + canal con botón + botones + comentario fijado | A |
| S72 | Portada con frase-lección enorme y tu personaje dibujado + láminas de 3–6 viñetas con marco negro, cajas de narrador y globos | A |
| S73 | Lámina partida en dos mitades a sangre con una foto cada una + la misma frase en una etiqueta de papel en las dos | A |
| S74 | Papel liso claro + hoja de carta con renglones y cinta al centro: el «no quiero» en negrita arriba y el «solo quiero» en serif debajo | A |
| S75 | Dos fotogramas de tu video hablando a cámara apilados a lo ancho, cada uno con su subtítulo en serif blanca abajo y la palabra clave en el acento | A |
| S76 | Fondo de un solo color + foto grande de cada recomendación con miniatura de lo conocido arriba, nombre subrayado, ficha de 3 datos y la razón en 2 frases | A |
| S77 | Papel claro + título «Elige tu…» arriba + grilla 2×2 de fotos reales de producto con un número grande en círculo y su nombre debajo | A |
| S78 | Foto real de tu mundo desenfocada de fondo + carta impresa al centro (esquinas redondeadas, sombra) con una pregunta en sans gruesa en mayúsculas y tu marca chica abajo | A |
| S79 | Rótulo fijo «Tú eliges:» arriba + dos fotos reales iguales lado a lado con un círculo «o» al medio, lo que es cada una en serif y el mismo precio o tiempo debajo | A |
| S80 | Foto real a sangre con velo cálido + globo de chat claro con la pregunta o la respuesta y la firma entre corchetes en serif itálica debajo | A |
| S81 | Lámina partida en dos mitades a sangre: arriba la imagen perfecta con una píldora «¿Hecha con IA?», abajo la foto real con el recuerdo en una tarjeta con borde de acento | A |
| S82 | Lámina partida en dos fotos a sangre: la primera mitad de la frase en una etiqueta clara sobre el corte, el giro en una etiqueta del acento justo debajo | A |
| S83 | Foto real a sangre de la mejor opción + círculo con aro de color con la peor + franja plana abajo con la frase «la mejor es X, la peor Y» en condensada | A |
| S84 | Base cenital fija al centro + un elemento nuevo por slide con rótulo chico en letra de máquina (lo nuevo resaltado, lo anterior en gris) + número de capa arriba y consejo abajo | A |
| S85 | Fondo liso + nombre de la categoría grande al centro + rejilla de objetos reales recortados (3 arriba, 1 a cada lado, 3 abajo) con su acción debajo | A |
| S86 | Misma escena fija en todas las slides + una persona a cada lado + frase de ella arriba a la izquierda y respuesta abajo a la derecha, un color por persona y línea hacia quien habla | A |
| S87 | Fondo liso + título e idea corta arriba + dibujo a línea con color sobre una línea de piso: mismo personaje y mismo objeto que cambia de estado en cada slide | A |
| S88 | Foto arriba y fondo liso abajo con la hora sobre el corte + una tarjeta que prueba la tarea + una cinta de un solo trazo que cruza todas las láminas | A |
| S89 | Cartel tipográfico a color plano que cambia por lámina: título condensado enorme + respuesta en serif itálica + foto real de la comparación abajo | A |
| S90 | Ficha de diagnóstico repetida: frase fija + foto con la señal rotulada + problema en grande + caja «Qué hacer», con fondo alternado | A |
| S91 | El mismo objeto recortado, en la misma posición, con el fondo, la letra y el color del estilo de esa lámina | A |
| S92 | Portada con barras que suben y la foto de cada opción encima; dentro, una opción por lámina con la escalerita del escalón y la misma medida en todas | A |
| S93 | Parejas de láminas: el pedido en letra enorme y luego la maqueta sobre una foto real, rotulada «idea, no existe» | A |
| S94 | Tarjeta de publicación: persona y @ arriba, su frase, la foto grande de lo que hizo y dos datos; portada con las piezas inclinadas alrededor del título | A |
| S95 | Lápida ilustrada por slide con nombre, foto y dos frases + un personaje chico que pasea por todo el cementerio; portada con todas las lápidas | A |
| S96 | Ayudante ilustrado con el mismo diseño en todas las slides y el objeto de la tarea en la mano + titular grande + frase corta; fondos lisos que se alternan y foto real en la portada | A |

Los estilos 06 (gradiente), 08 (scrapbook), 11 (full bleed) y 22 (data-viz) ya eran soportes de la v1:
S12, S14, S7 y S16/S15. Los **prompts de cada estilo** viven en la guía maestra
(`CARRUSELES/guia-maestra-carruseles-claude.md`, en la skill `references/estilos-guia-maestra.md`).

---

## LAS 20 FICHAS

Cada ficha: referencia real · anatomía slide por slide · por qué funciona (lo que se VE,
no lo que se supone) · error típico · prompt copiable · skill que lo fabrica.

---

### F01 · Causa y consecuencia ("¿por qué te pasó esto?")
- **Mecánica:** M5 frase partida · **Soporte:** S1 dos fotos apiladas · **Motor:** A
- **Referencia:** @kennithlee_ (74,6K seguidores) · 6.100 likes · 16 comentarios · 5 slides · https://www.instagram.com/p/Dc4PCI6nz9f/
- **Anatomía:**
  1. Slides 1-4: cada slide son 2 fotos personales apiladas. Arriba "dejé de [acción]", abajo "y [lo que pasó con la gente]". Ej.: "dejé de explicarme" / "y me malinterpretaron".
  2. Las fotos son de carrete real (casa, café, calle, playa), no de sesión.
  3. Texto blanco, fino, centrado justo en la línea de cada foto.
  4. Slide final: el REENCUADRE. Arriba "no alejaste a la gente", abajo "solo dejaste de doblarte para retenerla".
- **Por qué funciona:** el lector reconoce la consecuencia como propia ("eso me pasó") y la slide final le cambia la culpa de lugar. Portada = ya es la mecánica: no hay slide de título.
- **Error típico:** poner una portada con título ("5 señales de…"). Mata la sorpresa: la primera frase partida ES el gancho.
- **Prompt:**
```
Escribe un carrusel de 5 slides en formato "frase partida" sobre [TEMA: un cambio que hiciste en tu vida o negocio, ej. subir precios].
Cada slide tiene DOS mitades:
- ARRIBA: "dejé de [acción concreta]" o "empecé a [acción concreta]" (máx. 5 palabras).
- ABAJO: "y [consecuencia incómoda que vino después]" (máx. 6 palabras).
Slides 1-4 siguen ese molde, cada una más dura que la anterior.
Slide 5 es el reencuadre: ARRIBA "no [la culpa que te echaron]", ABAJO "solo [la verdad que eso significaba]".
Reglas: minúsculas, sin emojis, sin título de portada, sin CTA en las slides (el CTA va en el caption).
Para cada mitad sugiere qué foto MÍA usar (lugar + qué estoy haciendo), de carrete, nada posado.
Devuelve una tabla: slide | texto arriba | foto arriba | texto abajo | foto abajo.
```
- **Skill:** `carrusel-formatos-f100k` (plantilla split) · alternativa hoy: `clonador-carrusel-formula100k` con el link de la referencia.

---

### F02 · Pantalla dividida: casos en serie
- **Mecánica:** M5 frase partida + M4 anáfora · **Soporte:** S1 · **Motor:** A (o B para las fotos de lugares)
- **Referencia:** @businessbulls.in (1,64M seguidores) · 2.409 likes · 17 comentarios · 6 slides · https://www.instagram.com/p/Dc-MNF-im1r/
- **Anatomía:**
  1. Cada slide: foto de las personas ARRIBA, foto del resultado (logo en edificio, producto) ABAJO.
  2. Texto arriba repetido en todas: "DOS AMIGOS SE UNIERON…". Texto abajo cambia: "Y FUNDARON GOOGLE."
  3. Texto en mayúsculas bold; el de abajo en amarillo sobre degradado negro.
  4. 6 casos, sin slide de cierre; logo de la cuenta y "swipe" arriba.
- **Por qué funciona:** la repetición crea ritmo y la mitad de abajo es un mini-premio en cada swipe. Es el mismo motor que F01 aplicado a negocios: la frase partida cruza nichos (desarrollo personal y negocios).
- **Error típico:** cambiar el texto de arriba en cada slide. La anáfora se rompe y ya no hay ritmo.
- **Prompt:**
```
Crea un carrusel de 6 slides en formato "pantalla dividida en serie" sobre [TEMA: ej. clientas que empezaron sin seguidores].
Frase fija de ARRIBA (igual en las 6 slides, máx. 5 palabras, termina en "…"): [ej. "EMPEZÓ CON 200 SEGUIDORES…"].
Frase de ABAJO (cambia en cada slide, empieza con "Y", máx. 6 palabras): el resultado concreto y verificable de cada caso.
Ordena los casos de menos a más impactante.
Para cada slide dime: foto de arriba (la persona o el antes) y foto de abajo (el resultado visible: producto, local, pantalla con cifra).
Estilo: mayúsculas bold, texto de abajo en [COLOR DE ACENTO] sobre degradado oscuro.
Solo casos reales que yo te dé; si falta un dato, déjalo como [FALTA DATO], no lo inventes.
```
- **Skill:** `carrusel-formatos-f100k` (plantilla split) · `carrusel-caso-exito-f100k` si son alumnas (verifica cifras).

---

### F03 · Tutorial comando → resultado
- **Mecánica:** M1 · **Soporte:** S2 fondo blanco + captura · **Motor:** A (capturas reales)
- **Referencia:** @profesiondelfuturo (4,89M seguidores) · 8.469 likes · 149 comentarios · 8 slides · https://www.instagram.com/p/DdMlaYVoA7e/
- **Anatomía:**
  1. Portada: señal de STOP + "Deja de publicar imágenes así" + 2 ejemplos feos reales + "Usa estos 3 comandos →".
  2. Slide par: "Sube la foto y escribe: /comando" + captura del chat con el comando subrayado en rojo.
  3. Slide impar: una línea de qué hace + el RESULTADO a sangre.
  4. Se repite comando → resultado 3 veces.
  5. Cierre: CTA a taller gratuito.
- **Por qué funciona:** alterna promesa y prueba cada swipe; el lector ve el resultado antes de decidir si guarda. La portada con el "antes feo" hace que se sienta aludido.
- **Error típico:** meter dos comandos en una slide o poner el resultado antes del comando. El orden instrucción → premio es la mecánica.
- **Prompt:**
```
Arma un carrusel tutorial de 8 slides "comando → resultado" para [HERRAMIENTA] y [RESULTADO que quiere mi cliente ideal].
Slide 1: "Deja de [error visible que comete mi audiencia]" + describe 2 ejemplos del error + "Usa estos 3 [prompts/comandos] →".
Slides 2, 4 y 6: "Ahora escribe:" + el prompt/comando EXACTO (cópialo tal cual, corto) + qué captura de pantalla tomar.
Slides 3, 5 y 7: una línea de lo que logra ("Crea una publicidad limpia y sin cara de IA") + qué resultado mostrar a pantalla completa.
Slide 8: CTA "Comenta [PALABRA] y te mando [recurso]".
Reglas: fondo blanco, título negro bold arriba, máximo 12 palabras por slide. Los prompts deben funcionar de verdad: si no estás segura de que existe un comando, escríbelo como prompt completo en vez de inventar un atajo.
```
- **Skill:** `capturas-tutorial-formula100k` (capturas) + `carrusel-render-formula100k` (maqueta).

---

### F04 · Tutorial en libreta
- **Mecánica:** M2 paso a paso · **Soporte:** S3 libreta sostenida · **Motor:** C
- **Referencia:** @karoempowerment (340K seguidores) · likes ocultos · **894 comentarios** · 5 slides · https://www.instagram.com/p/DdHSQg1mJ_1/
- **Anatomía:**
  1. Foto cenital de una libreta abierta sostenida por una mano, sobre madera; misma foto en todas.
  2. Portada: "Cómo pedirle a ChatGPT que muestre tu perfil a +1 MILLÓN de personas" + "(aunque tengas pocos seguidores)". La cifra con resaltador amarillo.
  3. Slides 2-4: "1. Dale contexto…" con lista de viñetas y una frase final resaltada.
  4. Cierre: "¿Quieres el MÉTODO completo…? Comenta: MÉTODO y te lo envío por privado."
- **Por qué funciona:** la letra a mano se lee como nota personal, no como anuncio; el paréntesis "(aunque tengas pocos seguidores)" quita la objeción en la portada. El CTA de palabra clave explica los 894 comentarios.
- **Error típico:** la referencia salta del paso 2 al 4. Numera siempre corrido: un salto se nota y resta confianza.
- **Prompt:**
```
Escribe un carrusel de 5 slides "tutorial en libreta" sobre [RESULTADO DESEADO] usando [HERRAMIENTA].
Slide 1: "Cómo [lograr resultado con cifra concreta]" + en paréntesis la objeción que quitas: "(aunque [limitación de mi audiencia])". Marca con **asteriscos** la frase que va con resaltador.
Slides 2-4: "N. [Paso en 3-5 palabras]" + máx. 5 viñetas cortas + una frase final resaltada que explique por qué importa.
Slide 5: "¿Quieres [el método completo]?" + "Comenta: [PALABRA]" + "y te lo envío por privado."
Máx. 45 palabras por slide (tiene que parecer escrito a mano). Numera corrido.
Luego dame el prompt de imagen para el FONDO (sin texto): foto cenital de una libreta abierta de hojas color hueso sostenida por una mano, sobre mesa de madera cálida, luz de ventana suave, página en blanco, formato 4:5.
```
- **Skill:** `carrusel-formatos-f100k` (plantilla libreta: fondo IA + fuente manuscrita HTML).

---

### F05 · Hábitos 10/10 en cuadrícula editorial
- **Mecánica:** M3 lista con remate · **Soporte:** S8 cuadrícula de 4 · **Motor:** C
- **Referencia:** @jun_yuh (5,31M seguidores) · dos posts: 20.348 likes / 99 comentarios y 5.118 likes / 311 comentarios · 8 slides cada uno · https://www.instagram.com/p/Dcd2kFKEfY3/ · https://www.instagram.com/p/DdEqGYwESZ8/
- **Anatomía:**
  1. Portada: foto personal a sangre + "10/10 hábitos para [resultado]" + subtítulo en itálica ("y literalmente cualquiera puede hacerlos…").
  2. "10/10" es una NOTA, no la cantidad: cada post trae 6 hábitos.
  3. Cada slide: 4 cuadrantes. Arriba izq. foto tuya; arriba der. imagen artística metafórica (pintura, objeto); abajo izq. otra imagen metafórica; abajo der. bloque negro con texto.
  4. Título del hábito en blanco cruzando el centro.
  5. Bloque negro en 3 capas: explicación normal · *una línea en itálica* · **remate en negrita**.
  6. Cierre: pregunta abierta ("¿qué hace a alguien inolvidable para ti?") o CTA "comenta EARN".
- **Por qué funciona:** el collage de foto real + arte hace que un consejo común se vea de revista; el remate en negrita da la frase para capturar y compartir. El cierre con pregunta sacó 311 comentarios; el que no la tenía, 99.
- **Error típico:** escribir 10 hábitos porque dice "10/10". Son 6, y cada uno necesita su slide.
- **Prompt:**
```
Crea un carrusel "10/10 hábitos" de 8 slides para [RESULTADO que quiere mi audiencia].
Slide 1: "10/10 hábitos para [resultado]" + subtítulo en itálica que quite la barrera ("y cualquiera puede empezar hoy…").
Slides 2-7 (6 hábitos): 
- TÍTULO del hábito (máx. 7 palabras, en minúsculas).
- BLOQUE de 3 capas: 1 frase que explica · 1 frase en *itálica* que matiza · 1 **remate en negrita** citable.
- IMAGEN METAFÓRICA 1 y 2: dos prompts de imagen artística que representen el hábito sin texto (ej. "pintura al óleo de un árbol con raíces enormes").
- FOTO MÍA sugerida (qué estoy haciendo).
Slide 8: una pregunta abierta que invite a responder con su experiencia.
Reglas: tono calmado, nada de "tienes que". La cuadrícula es: foto mía arriba izquierda, imágenes metafóricas en los otros dos cuadrantes, texto en bloque negro abajo derecha.
```
- **Skill:** `carrusel-formatos-f100k` (plantilla cuadrícula) + `banana` para las imágenes metafóricas.

---

### F06 · Personificación en scrapbook
- **Mecánica:** M7 · **Soporte:** S4 hoja espiral + stickers 3D · **Motor:** B + C
- **Referencia:** @profesiondelfuturo (4,89M) · 26.961 likes · 693 comentarios · 9 slides · https://www.instagram.com/p/DdPBiLxICxV/
- **Anatomía:**
  1. Hoja de cuaderno espiral, letra manuscrita en bolígrafo azul, subrayados rojos.
  2. Portada: el personaje viejo habla: "Soy ChatGPT, me hice viejo y me quedé atrás. Pero tranquilo…" (abuelito 3D con bastón).
  3. Slide 2: "Estos son los duros de hoy" + los 4 personajes en stickers.
  4. Slides 3-6: cada herramienta en primera persona: "Soy Claude, el mejor en analizar datos. Envíame los archivos…".
  5. Slide 7: "Y él es [el creador]" como personaje más, junto al abuelito.
  6. Slide 8: CTA curso gratuito. Slide 9: "Siempre lo amaremos, abuelito" (cierre emotivo y gracioso).
- **Por qué funciona:** convierte una lista de herramientas (aburrida) en un reparto de personajes con conflicto (el viejo vs. los nuevos). El creador entra como un personaje más de la historia: el CTA no se siente como corte.
- **Error típico:** personajes que solo dicen su función. Cada uno necesita una personalidad y una frase que la delate.
- **Prompt:**
```
Crea un carrusel de 9 slides en formato "personificación" sobre [LISTA DE CONCEPTOS/HERRAMIENTAS/ERRORES de mi nicho].
Elige un PERSONAJE VIEJO (lo que la gente todavía usa) y 4 PERSONAJES NUEVOS.
Slide 1: el viejo habla en primera persona: "Soy [X], me hice viejo y me quedé atrás." + "Pero tranquilo…"
Slide 2: "Estos son los [duros/reyes/nuevos] de hoy" + los 4 nuevos juntos.
Slides 3-6: "Soy [Y]" + qué hace en 1 frase + una frase de personalidad en segunda persona ("Tú me das la idea y yo…").
Slide 7: "Y ella es [MI NOMBRE]" + qué te enseña.
Slide 8: CTA a [RECURSO].
Slide 9: despedida emotiva y graciosa al personaje viejo.
Para cada personaje dame un prompt de sticker: "personaje 3D estilo Pixar de [objeto/concepto] con [rasgo de personalidad], cuerpo completo, contorno blanco de sticker, fondo transparente".
Todo el texto va escrito a mano en azul sobre hoja de cuaderno espiral; máx. 20 palabras por slide.
```
- **Skill:** `banana` (stickers) + `carrusel-formatos-f100k` (plantilla hoja espiral).

---

### F07 · Chuleta en lapicero (2 slides)
- **Mecánica:** M8 · **Soporte:** S4 hoja rayada + bolígrafo · **Motor:** C
- **Referencia:** @profesiondelfuturo (4,89M) · **41.979 likes** · 429 comentarios · **2 slides** · https://www.instagram.com/p/DdMAhxsHKa6/
- **Anatomía:**
  1. Slide 1: título subrayado ("Atajos útiles de computadora") + un nodo central encerrado ("Ctrl") + una llave que abre ~30 filas "atajo — qué hace". Densa a propósito.
  2. Slide 2: casi vacía. "Créame, esta cuenta no le va a aparecer otra vez, así que ¡Sígala!"
- **Por qué funciona:** la slide 1 es imposible de memorizar → se guarda. La slide 2 usa escasez ("no te va a aparecer otra vez") para convertir el guardado en seguidor. Es el post con más likes de toda la lista con solo 2 slides.
- **Error típico:** repartir la chuleta en 8 slides "para que se lea mejor". La densidad es el gancho: tiene que parecer una hoja que vale la pena capturar.
- **Prompt:**
```
Hazme una chuleta de 2 slides sobre [TEMA con muchos datos cortos: atajos, prompts, frases, medidas].
Slide 1: título corto subrayado + 1 concepto central en un recuadro + 20 a 30 filas con formato "[dato] — [qué hace en 1-3 palabras]", agrupadas en ramas si hay categorías. Todo tiene que caber en UNA hoja.
Slide 2: una sola frase que invite a seguirme con escasez honesta, en mis palabras, tuteando. Ej.: "Créeme: esta cuenta no te va a volver a aparecer. Sígueme."
Verifica cada dato: si no estás 100% segura de uno, quítalo. Un dato falso en una chuleta arruina el guardado.
Formato visual: letra manuscrita azul sobre hoja de cuaderno rayada con margen rojo y espiral a la izquierda.
```
- **Skill:** `carrusel-formatos-f100k` (plantilla hoja espiral, texto en HTML: 30 filas NO se piden al modelo de imagen).

---

### F08 · Consejo en agenda
- **Mecánica:** M2 paso a paso íntimo · **Soporte:** S5 agenda/planner · **Motor:** C
- **Referencia:** @fedecaball (1,15M seguidores) · 5.814 likes · **1.602 comentarios** · 4 slides · https://www.instagram.com/p/Dbv24imETWE/
- **Anatomía:**
  1. Foto cercana de una agenda con pestañas (D · M · A), letra de molde a mano sobre renglones.
  2. Slide 1: el hábito como instrucción: "Adopta el hábito de subir esta historia todos los domingos por la mañana…"
  3. Slides 2-3: cómo se hace (sticker "Regalo", qué escribir, qué regalar) con ✓.
  4. Slide 4: el porqué ("Las ventas empiezan en una conversación") + "Si quieres que analice tu perfil, comenta ANÁLISIS".
- **Por qué funciona:** 4 slides, una sola acción concreta para el domingo. Se siente como un secreto anotado, no como un curso. El CTA ofrece algo personal (análisis) → 1.602 comentarios.
- **Error típico:** dar 5 hábitos. La potencia está en UNA acción con día y hora.
- **Prompt:**
```
Escribe un carrusel de 4 slides "consejo en agenda" con UNA sola acción que mi audiencia puede hacer esta semana para [RESULTADO].
Slide 1: "Adopta el hábito de [acción concreta] todos los [día] por la [momento]…" (termina en puntos suspensivos).
Slide 2: cómo se hace, en 3 frases cortas (dónde, qué poner, qué escribir literal entre comillas).
Slide 3: qué ofrecer o qué hacer después, con 3 opciones marcadas con ✓ + la frase clave de fondo.
Slide 4: el porqué en 2 frases + "Si quieres que [ayuda personal], comenta: [PALABRA] y te escribo por mensaje."
Máx. 35 palabras por slide. Tutea (nada de voseo). Tono de nota personal.
Fondo (sin texto): foto de cerca de una agenda de papel gris claro con pestañas de mes y renglones, luz natural, formato 4:5.
```
- **Skill:** `carrusel-formatos-f100k` (plantilla agenda).

---

### F09 · Tu foto fija + tarjeta
- **Mecánica:** M2 paso a paso · **Soporte:** S6 · **Motor:** A
- **Referencia:** @karoempowerment (340K) · likes ocultos · 73 comentarios · 5 slides · https://www.instagram.com/p/DdNER9QGI1l/
- **Anatomía:**
  1. La MISMA selfie de fondo en las 5 slides (mirada fuera de cámara, luz cálida).
  2. Encima, una tarjeta blanca con bordes redondeados en el tercio inferior que cambia en cada slide.
  3. Tarjeta: número en círculo de color · título con palabras resaltadas en rosa · ✓ o íconos · ícono de la herramienta.
  4. Portada: "Cómo pedirle a ChatGPT atraer 1.000 seguidores todos los días a tu Instagram" con la cifra en caligrafía.
  5. Cierre: tarjeta con "Comenta SEPTIEMBRE" + descripción de la masterclass.
- **Por qué funciona:** tu cara da confianza en cada swipe sin producir 5 fotos; la tarjeta hace que el contenido se vea ordenado. Barato de fabricar: 1 foto + 5 tarjetas.
- **Error típico:** tarjeta tapándote la cara. Va en el tercio inferior o al lado de tu mirada.
- **Prompt:**
```
Crea un carrusel de 5 slides "foto fija + tarjeta" sobre [CÓMO LOGRAR X con Y].
Todas las slides usan la misma foto mía de fondo; solo cambia la tarjeta.
Slide 1 (tarjeta portada): "Cómo [lograr resultado con cifra]" — marca la cifra para ir en caligrafía.
Slides 2-4 (tarjeta paso): número · título de máx. 8 palabras con 2 palabras a resaltar entre **asteriscos** · 3 viñetas con ✓ (o el prompt exacto entre comillas si el paso es "pídele esto").
Slide 5 (tarjeta CTA): "Comenta [PALABRA]" + 2 líneas de qué recibe.
Máx. 40 palabras por tarjeta. Dime qué foto mía funciona mejor (mirada, encuadre, espacio libre abajo).
```
- **Skill:** `carrusel-organico-f100k` (foto + bloques de texto) o `carrusel-render-formula100k` (foto hero + tarjeta).

---

### F10 · Anáfora sobre fotos de tu vida (marca personal)
- **Mecánica:** M4 · **Soporte:** S7 foto a sangre · **Motor:** A
- **Referencia:** @jun_yuh (5,31M) · 9.047 likes · 105 comentarios · 11 slides · https://www.instagram.com/p/Dc3-q8tkRup/
- **Anatomía:**
  1. Portada: "si aguantas la vergüenza UN MES, puedes cambiar tu vida…" sobre selfie en el gym.
  2. Slide 2: la tesis ("a la gente no le da vergüenza ser mala en algo; le da vergüenza que la VEAN siendo mala").
  3. Slides 3-8: prefijo pequeño fijo "avergüénzate…" + frase grande con una palabra en *itálica* + remate pequeño abajo a la derecha ("todo experto tiene pruebas de haber sido principiante").
  4. Cada slide es una foto distinta de tu vida real (bolos, calle, cuaderno, noche).
  5. Slide 9-10: la conclusión. Slide 11: "sígueme para ver qué pasa si sigo" (reto de 30 días).
- **Por qué funciona:** el prefijo repetido marca el ritmo y cada foto real prueba que tú lo vives. El cierre convierte el carrusel en el capítulo 1 de un reto → seguir tiene sentido.
- **Error típico:** fotos de banco o todas en el mismo lugar. La variedad de escenas reales ES la prueba.
- **Prompt:**
```
Crea un carrusel de 11 slides con anáfora sobre [CREENCIA que frena a mi audiencia].
Slide 1: "si aguantas [incomodidad] durante [plazo corto], puedes [cambio grande]…"
Slide 2: la tesis en 2 frases: lo que la gente cree vs. lo que de verdad le pasa.
Slides 3-8: 
- PREFIJO fijo, igual en las 6 (máx. 3 palabras + "…"): [ej. "atrévete a…"]
- FRASE grande (máx. 10 palabras), marca 1 palabra en *itálica*.
- REMATE pequeño (máx. 9 palabras) que da la vuelta.
Slides 9-10: la conclusión en 2 frases.
Slide 11: "sígueme para ver qué pasa en [el reto/plazo]".
Para cada slide sugiere una foto MÍA distinta de mi vida real (lugar + acción). Nada de fotos posadas.
```
- **Skill:** `carrusel-render-formula100k` (patrón hero background) · `clonador-carrusel-formula100k` con el link.

---

### F11 · Historia de origen con edades
- **Mecánica:** M6 · **Soporte:** S7 + collages de 3 fotos · **Motor:** A
- **Referencia:** @jun_yuh (5,31M) · 9.163 likes · 149 comentarios · 14 slides (2 son video) · https://www.instagram.com/p/DcV_B4eETq5/
- **Anatomía:**
  1. Portada: foto de infancia real + "9 años. lo único que quería era mantener la paz…"
  2. Slides 2-4: el contexto familiar con fotos viejas (traducía para su papá).
  3. Una FRASE MOTIVO que se repite y muta: "no hagas escándalo" / "no destaques" / "quédate callado" → "hasta que 'quédate callado' se volvió… 'soy callado'".
  4. Marcas de edad como capítulos: 9 · 19 ("encontré una cámara… otra forma de esconderme") · 25.
  5. Giro: "hasta que empecé a contar historias que me daban miedo" + "y poco a poco 'quédate callado' desapareció".
  6. Hoy: "el niño que pasó años sin querer ser visto… ahora le habla a millones".
  7. Puente a oferta: "por eso creé [producto]… no porque el mundo necesite más contenido, sino porque tú también necesitas recuperar tu voz". CTA "comenta MY VOICE".
- **Por qué funciona:** la frase motivo que cambia de forma es el hilo que se sigue swipe a swipe; las edades dan sensación de avance. El producto aparece como el final lógico de la historia, no como anuncio.
- **Error típico:** contar la historia sin frase motivo. Sin un hilo que mute, son 14 fotos con texto.
- **Prompt:**
```
Convierte mi historia en un carrusel de 12-14 slides "historia de origen con edades". Mi historia en bruto: [PEGA TU HISTORIA].
1. Encuentra la FRASE MOTIVO: algo que me dijeron o me dije que me marcó (máx. 4 palabras).
2. Estructura:
- Slide 1: "[edad] años." + lo que quería o temía entonces (máx. 12 palabras, termina en "…").
- Slides 2-4: el contexto que creó la frase motivo.
- Slides 5-7: la frase motivo repetida y MUTANDO hasta volverse identidad ("[frase]" → "soy [adjetivo]").
- Slide 8: "[edad]" + el primer intento de salir (que en realidad fue otra forma de esconderme).
- Slide 9-10: el giro: qué hice distinto y cómo la frase empezó a desaparecer.
- Slide 11: hoy, con un dato concreto y verdadero.
- Slide 12: el puente: por qué creé [MI PRODUCTO] "no porque…, sino porque tú también…".
- Slide 13: CTA "comenta [PALABRA] para [qué recibe]".
Minúsculas, máx. 20 palabras por slide, 1 palabra en *itálica* por slide. Para cada slide indica qué foto mía de esa EDAD usar. No inventes hechos: si falta algo, pregúntame.
```
- **Skill:** `storytelling-filosofico-f100k` / `guionizacion-humanizada` (voz) + `carrusel-render-formula100k`.

---

### F12 · Etiquetas de papel sobre foto
- **Mecánica:** M6 historia (lista de veces) · **Soporte:** S9 · **Motor:** A
- **Referencia:** del banco de estilos del catálogo (sin link ni métricas) · portada "Tengo 37 años y estas son TODAS las veces que empecé de nuevo" · ~9 slides.
- **Anatomía:**
  1. Foto tuya de espaldas caminando (no se ve la cara: es universal).
  2. La frase partida en tiras de papel kraft y rosa, rasgadas y un poco giradas, apiladas.
  3. Palabras clave ("37", "TODAS") en letra hueca gigante sobre tira rosa.
  4. Garabatos rosas mínimos (estrella, rayitas).
  5. Slides siguientes: una "vez que empecé de nuevo" por slide, con año/edad.
- **Por qué funciona:** la cifra de edad + "TODAS" promete una lista honesta de fracasos; el papel rasgado dice "hecho a mano, real".
- **Error típico:** tiras perfectamente alineadas. El desorden leve es lo que se ve humano.
- **Prompt:**
```
Crea un carrusel "etiquetas de papel" de 9 slides con el gancho: "Tengo [MI EDAD] años y estas son TODAS las veces que [empecé de nuevo / fracasé / cambié de rumbo]".
Slide 1: divide el gancho en 6-8 tiras cortas (1-3 palabras cada una). Marca con [GRANDE] la edad y la palabra TODAS.
Slides 2-8: una vez por slide: "[edad o año]:" + qué dejé + qué aprendí (máx. 14 palabras, repartidas en 3-4 tiras).
Slide 9: dónde estoy hoy + pregunta: "¿cuántas veces has empezado de nuevo tú?"
Para cada slide sugiere una foto mía de esa etapa (de espaldas o sin mirar a cámara si es posible).
Estilo: tiras de papel kraft y rosa rasgadas, levemente giradas, letra redondeada negra.
```
- **Skill:** `carrusel-render-formula100k` (scrapbook crema ya trae papel y washi tape).

---

### F13 · Dibujado sobre tu foto
- **Mecánica:** presentación / "conóceme" · **Soporte:** S10 · **Motor:** A
- **Referencia:** del banco de estilos del catálogo (sin link ni métricas) · portada "New here? Let's get started — a lil about me".
- **Anatomía:**
  1. Tu foto en plano medio, centrada, con mucho cielo o pared libre arriba.
  2. Contorno amarillo dibujado alrededor de tu silueta.
  3. Texto manuscrito amarillo en el espacio libre + flechas que apuntan a ti ("nací en 2000 → Capricornio").
  4. Flecha "→" arriba a la derecha invitando al swipe.
  5. Slides siguientes: mismo lenguaje de garabatos sobre otras fotos; el texto se relaciona con el lugar o el cuerpo.
- **Por qué funciona:** los garabatos que apuntan a ti crean "diálogo visual": el ojo sigue la flecha hasta tu cara. Ideal para post fijado de bienvenida.
- **Error típico:** foto sin espacio libre. Si el texto va encima de la cara o de un fondo cargado, no se lee.
- **Prompt:**
```
Crea un carrusel de 6 slides "dibujado sobre mi foto" para mi post fijado de bienvenida.
Slide 1: "¿Nueva por aquí?" + "Empecemos" + 3 datos míos cortos con flecha hacia mí (ej. "mamá de 2 →").
Slides 2-5: un dato por slide sobre quién soy, qué hago, a quién ayudo y un resultado real; cada texto debe SEÑALAR algo de la foto (una flecha al café, un círculo a la laptop).
Slide 6: "Si te quedas, esto vas a encontrar:" + 3 temas + "sígueme".
Máx. 15 palabras por slide, letra manuscrita amarilla, contorno dibujado alrededor de mi silueta.
Para cada slide dime qué foto mía necesito y DÓNDE tiene que haber espacio libre (arriba, izquierda…).
```
- **Skill:** `carrusel-formatos-f100k` (`templates/garabato.html`: notas manuscritas, flechas, círculos, subrayados y contorno suelto con coordenadas sobre tu foto) · `clonador-carrusel-formula100k` si tienes la captura de la referencia.

---

### F14 · Masterclass escenificada (hot take en rotafolio)
- **Mecánica:** M12 · **Soporte:** S11 · **Motor:** B (o foto real en estudio)
- **Referencia:** del banco de estilos del catálogo (sin link ni métricas) · "Hot take: si hablas de 'equilibrio vida-trabajo' a los 22, te estás juntando con la gente equivocada".
- **Anatomía:**
  1. Foto de estudio: tú de pie junto a un rotafolio blanco, fondo de color saturado (morado), luz de set, boom de micrófono.
  2. En el rotafolio: "Hot take:" subrayado + la opinión escrita a mano, con la frase clave resaltada en amarillo y entre comillas.
  3. Slides siguientes: más hojas del rotafolio, primeros planos del texto, ángulos distintos "de cámara".
- **Por qué funciona:** el set de estudio da autoridad de clase; la letra a mano en la pizarra hace la opinión personal. La opinión polémica pide comentario.
- **Error típico:** una "opinión fuerte" que todos comparten. Si nadie la discutiría, no es hot take.
- **Prompt:**
```
Crea un carrusel de 5 slides "masterclass escenificada" con una opinión polémica sobre [TEMA DE MI NICHO].
Primero dame 3 hot takes candidatos y dime cuál genera más debate sin ser ofensivo.
Slide 1: "Opinión impopular:" + la opinión en máx. 22 palabras, con la frase clave entre comillas para resaltar en amarillo.
Slides 2-4: una hoja nueva del rotafolio por slide: el argumento, la evidencia, la excepción.
Slide 5: "¿Estás de acuerdo o no? Te leo en comentarios."
Prompt de imagen (sin texto en la hoja; el texto se pone después): "[descripción de mí], de pie con las manos atrás junto a un rotafolio blanco en un set de grabación con fondo morado saturado, luz de estudio, boom de micrófono entrando por arriba, foto realista, formato 4:5, hoja del rotafolio EN BLANCO".
```
- **Skill:** `higgsfield-carrusel-generador` (foto con tu cara) + texto en HTML · o foto real + `carrusel-render-formula100k`.

---

### F15 · Tipografía gigante con degradado
- **Mecánica:** M3 lista / M9 · **Soporte:** S12 · **Motor:** A (+ B para el objeto recortado)
- **Referencia:** del banco de estilos del catálogo · @marketingharry "WHY GOOD CONTENT GETS IGNORED" (sin métricas) · 10 slides.
- **Anatomía:**
  1. Portada: fondo blanco limpio; titular ultra bold en mayúsculas, negro sólido + UNA palabra en degradado brillante (rosa → naranja).
  2. Debajo, un objeto o rostro recortado provocador (bebé bostezando = contenido que aburre).
  3. Formas 3D flotantes de color en las esquinas + contador "1/10".
  4. Slides intermedias: fondo blanco o gris muy claro, bloques tipográficos jerárquicos, sin ruido.
- **Por qué funciona:** la palabra en degradado es lo único de color → es lo que se lee primero; la foto literal (bebé bostezando) traduce el concepto en medio segundo.
- **Error típico:** degradado en todo el titular. Solo UNA palabra, la emocional.
- **Prompt:**
```
Crea un carrusel de 10 slides "tipográfico con degradado" sobre [PROBLEMA de mi audiencia].
Slide 1: titular de máx. 5 palabras en mayúsculas; marca con [DEGRADADO] la ÚNICA palabra emocional. Propón un objeto o rostro recortado que traduzca el titular literalmente (con humor).
Slides 2-9: una razón por slide: título de 4-6 palabras + 2 líneas de explicación + 1 dato o ejemplo.
Slide 10: resumen en 1 frase + "guárdalo".
Estilo: fondo blanco, tipografía sans ultra bold negra, palabra clave en degradado [COLOR 1] → [COLOR 2], formas 3D flotantes de color en las esquinas, contador "N/10" arriba a la derecha.
Prompt de imagen del recorte: "[objeto/rostro] recortado sobre fondo blanco puro, foto de estudio, alto detalle, sin texto".
```
- **Skill:** `carrusel-render-formula100k` o `clonador-carrusel-formula100k` · `banana` para el recorte.

---

### F16 · Ilustrado kawaii
- **Mecánica:** M2 / M3 educativo · **Soporte:** S13 · **Motor:** B + A
- **Referencia:** del banco de estilos del catálogo · "Clínica Somno — Aprende a descansar en tus días libres" (sin métricas).
- **Anatomía:**
  1. Portada: personaje tierno ilustrado en el centro (con la emoción del problema: ojos en espiral, gato colgando).
  2. Fondo blanco con detalles mínimos; titular bold azul oscuro + subtítulo azul claro con palabras resaltadas.
  3. Slides intermedias: 1 consejo por slide, una escena del personaje + recuadro de bordes redondeados con la información.
- **Por qué funciona:** el personaje exagera la emoción del lector (agotamiento) sin mostrar a una persona real; el recuadro redondeado separa "dibujo" de "dato".
- **Error típico:** cambiar el diseño del personaje entre slides. Genera primero una hoja de personaje y úsala de referencia.
- **Prompt:**
```
Crea un carrusel ilustrado kawaii de 7 slides para [NEGOCIO] sobre [PROBLEMA COTIDIANO de su cliente].
Primero define UN personaje: aspecto, ropa, color de pelo, 1 rasgo distintivo (lo repetimos igual en todas).
Slide 1: titular educativo en 2 niveles (bold oscuro + subtítulo claro) + escena del personaje sintiendo el problema de forma exagerada y tierna.
Slides 2-6: 1 consejo por slide: título de pregunta ("¿Cómo volver a dormir?") + escena del personaje haciendo el consejo + recuadro redondeado con máx. 25 palabras.
Slide 7: cierre con el personaje feliz + CTA a [SERVICIO].
Prompt de ilustración por slide: "ilustración kawaii de [personaje], trazo limpio, colores pastel azul y amarillo, fondo blanco, sin texto".
```
- **Skill:** `carrusel-ilustrado-formula100k` (hoy hace Xiaohei blanco y negro: adaptar el estilo al pedirlo) · `banana`.

---

### F17 · Tier list
- **Mecánica:** M9 ranking · **Soporte:** S16 tabla por niveles · **Motor:** A
- **Referencia:** @lucureau (426K seguidores) · 2.220 likes · 62 comentarios · **1 slide** · https://www.instagram.com/p/DbMiGmbgOhX/
- **Anatomía:**
  1. Título "Tier List de formatos de contenido".
  2. 4 filas S · A · B · C con colores rojo → verde y una etiqueta con opinión ("Viraliza 90% de las veces", "Ni debería ser opción").
  3. En cada fila, 3 miniaturas con nombre corto debajo.
  4. Caption: "¿Tú cambiarías algo?".
- **Por qué funciona:** todos tienen opinión sobre un ranking → debate en comentarios. Se entiende de un vistazo.
- **Error típico:** un ranking "diplomático" donde todo sale bien. La fila C polémica es la que trae comentarios.
- **Prompt:**
```
Hazme una tier list de [8-12 opciones de mi nicho: herramientas, formatos, estrategias].
Filas: S (etiqueta con opinión fuerte), A, B, C (etiqueta que provoque: "ni debería ser opción").
Pon al menos UNA opción popular en C y explica por qué en 1 línea (ahí está el debate).
Para cada opción: nombre de máx. 3 palabras + qué miniatura usar.
Si hago versión carrusel: slide 1 la tabla completa; slides 2-5 una fila por slide con el porqué de cada posición; slide 6 "¿qué moverías tú? coméntalo".
Caption: termina con una pregunta que pida su propia tier list.
```
- **Skill:** gap → `carrusel-formatos-f100k` (plantilla tabla) · hoy: `carrusel-render-formula100k` a mano.

---

### F18 · Comparación visual con cifras
- **Mecánica:** M9 · **Soporte:** S15 objetos en fila · **Motor:** B + A
- **Referencia:** @estaciondemusculacion (5,75M seguidores) · **194.212 likes** · 819 comentarios · 5 slides · https://www.instagram.com/p/DbeQ2lwkTkq/
- **Anatomía:**
  1. Fondo negro. Titular serif crema "CAMPEONES DE PROTEÍNA" + subtítulo en naranja que rompe una creencia ("NO SE NECESITA POLVO") + "Valores aproximados por 100 g".
  2. 6 alimentos reales apilados en columnas, ordenados de mayor a menor, con la cifra grande arriba (31 g, 29 g…) y el nombre abajo.
  3. Slides 2-4: el mismo molde con otro nutriente ("LA NARANJA NO ES LA GANADORA").
  4. Slide 5: "SÍGUEME para más consejos de…".
- **Por qué funciona:** la altura de las columnas ES el gráfico: se entiende sin leer. El subtítulo que contradice una creencia ("la naranja no gana") da la sorpresa. Con 4 tablas iguales se guarda como referencia.
- **Error típico:** cifras inventadas o sin unidad. Un dato falso en una comparación la vuelve polémica por la razón equivocada.
- **Prompt:**
```
Crea un carrusel de 5 slides "comparación visual con cifras" sobre [VARIABLE MEDIBLE de mi nicho: precio, tiempo, calorías, alcance, comisiones].
Slides 1-4, mismo molde:
- TITULAR: "CAMPEONES DE [X]" (o "LOS [N] MÁS [X]").
- SUBTÍTULO que rompa una creencia ("[lo que todos creen] NO ES EL GANADOR").
- NOTA de unidad ("valores aproximados por…").
- 6 elementos de mayor a menor: nombre corto + cifra + unidad.
Slide 5: "SÍGUEME para más [tema]".
Usa SOLO datos verificables y dime la fuente de cada cifra; si no hay fuente fiable, marca [VERIFICAR].
Prompt de imagen por slide (sin texto): "6 columnas de [elementos] apilados verticalmente sobre fondo negro, alturas de mayor a menor de izquierda a derecha, foto de producto de estudio, luz lateral dramática, formato 4:5". Las cifras y títulos se ponen después en HTML.
```
- **Skill:** `banana` (fondos) + `carrusel-formatos-f100k` (capa de cifras) · `infografia-reel-formula100k` para versión video.

---

### F19 · Mapa visual
- **Mecánica:** M10 · **Soporte:** S16 concepto central + ramas · **Motor:** A
- **Referencia:** @delimonada (77,5K seguidores) · **23.306 likes** · 295 comentarios · **1 slide** · https://www.instagram.com/p/DPt-2VHDvFW/
- **Anatomía:**
  1. Fondo gris claro, minimalista. En el centro, grande: "Hazme un Videíto".
  2. Líneas finas en ángulo recto a ~13 ramas: planeación, guion visual, grabación "(y mil tomas fallidas)", corrección de color, subida con copy…
  3. Handle abajo entre líneas. Caption: "me faltaron agregar más puntos 😅".
- **Por qué funciona:** revela el trabajo invisible detrás de algo que parece simple ("un videíto") → se comparte a clientes que regatean. Con 77K seguidores sacó 23K likes: sale de tu audiencia.
- **Error típico:** ramas sin humor ni detalle. Los paréntesis honestos ("y mil tomas fallidas") son los que se comparten.
- **Prompt:**
```
Hazme un mapa visual de 1 slide que muestre todo el trabajo invisible detrás de "[LO QUE MIS CLIENTES CREEN QUE ES FÁCIL, ej. 'hazme un logo rapidito']".
Centro: esa frase tal como la dice el cliente (con el diminutivo si aplica).
12-14 ramas: cada una un paso real del proceso en máx. 4 palabras; en 3 de ellas agrega un paréntesis honesto y con humor.
Ordena las ramas en sentido horario siguiendo el proceso real.
Estilo: fondo gris muy claro, texto negro, líneas finas en ángulo recto, centro en tipografía bold grande, mucho aire.
Caption: 2 líneas + "¿qué me faltó?".
```
- **Skill:** gap → `carrusel-formatos-f100k` (plantilla mapa) · alternativa: `excalidraw-diagram`.

---

### F20 · Collage de muchas señales
- **Mecánica:** M11 · **Soporte:** S14 recortes con etiquetas · **Motor:** B + A
- **Referencia:** @cvcwellness (370K seguidores) · **27.777 likes** · 696 comentarios · 4 slides · https://www.instagram.com/p/DTrVUEsjsTC/
- **Anatomía:**
  1. Slides 1-3: fondo negro, título serif ("How to Exit the Matrix") + subtítulo en itálica.
  2. 25-30 recortes (objetos, personas, estatuas, productos) con una etiqueta blanca de 2-4 palabras cada uno ("bloquea la luz azul", "cultiva tu comida"); tachones rojos en lo que hay que dejar.
  3. Slide 4: cambia a lienzo claro tipo póster con la oferta ("DM o comenta REWILD") + testimonios en capturas.
- **Por qué funciona:** el cerebro intenta identificar cada recorte uno por uno → tiempo de permanencia alto; se siente "mucha información". La oferta llega cuando el lector ya invirtió atención.
- **Error típico:** menos de 15 elementos. La densidad es el gancho; con pocos parece un moodboard.
- **Prompt:**
```
Crea un carrusel "collage de señales" de 4 slides sobre [TRANSFORMACIÓN que ofrezco].
Slides 1-3: cada una con un título tipo manifiesto ("Cómo salir de [problema]", "Tu [plan] para [año]", "La auditoría de [tema]") + subtítulo en itálica.
Para cada una, 20-25 elementos: acción de máx. 4 palabras + qué recorte visual la representa (objeto o figura reconocible). Marca con [TACHAR] lo que hay que dejar de hacer.
Slide 4: oferta en formato póster: pregunta + 4 beneficios con • + "comenta [PALABRA] y te mando info" + dónde van 2 testimonios reales.
Prompt de imagen por recorte: "[objeto] recortado, fondo transparente, estilo collage de revista vintage".
No uses marcas registradas en los recortes ni afirmaciones de salud sin respaldo.
```
- **Skill:** `banana` (recortes) + `carrusel-formatos-f100k` (composición) · hoy: `carrusel-render-formula100k` (scrapbook).

---

## LAS 25 FICHAS G (lo que la v1 dejó fuera + 10 sumadas el 17-sep)

G01–G13 vienen de la **Guía de Formatos del Grimorio** (carruseles con `soporte: 'carrusel'`); su
anatomía completa vive en `references/grimorio-carruseles.md`.
G14 y G15 son mecánicas que solo vivían dentro de la guía maestra de 25 estilos (estilos 15 y 14).
G16–G25 se sumaron el 17-sep-2026 desde carruseles reales: mirados slide por slide y convertidos en ficha.
G16 trae además una 2ª referencia anclada (carpetas de escritorio) que usa su misma mecánica con otro soporte.
El VISUAL detallado y los prompts por plataforma (Claude · Gemini · ChatGPT · HTML en cualquier chat)
de las fichas están en `prompts-por-plataforma.md`.

Cuatro carruseles del Grimorio NO son ficha nueva porque su mecánica ya estaba:
`carrusel-paso-a-paso` → M2 (F04, F08, F09) · `carrusel-comparativo` → M9 (F18, con maqueta A│B en S20) ·
`carrusel-storytelling` → M6 (F11, F12) · `infografia-ia` → M10 (F19).

---

### G01 · Checklist guardable
- **Mecánica:** M13 · **Soporte:** S21 casillas (alternativa S4 hoja espiral con `check`) · **Motor:** A
- **Grimorio:** `carrusel-checklist` · **Referencia:** @savingwithben · ≈1.780 likes · https://www.instagram.com/p/DOsxgAViKxq/ (la del Grimorio, @serinformarketing DKMXMKotQef, está MUERTA: «Media not found» el 14-sep) · ojo: trae 12 tareas por slide, un checklist por tipo de persona
- **Anatomía:** 1) promesa de revisión + miedo a equivocarte ("Antes de publicar… revisa todo esto") · 2) qué te juegas si lo saltas · 3-7) un ítem por slide con su casilla · penúltima: el error que casi todos cometen · cierre: "guárdalo para tu próxima [tarea]".
- **Por qué funciona:** se guarda como herramienta que vas a volver a usar; cada ítem que el lector NO hace es un impulso de guardar.
- **Error típico:** ítems vagos ("revisa la calidad"). Cada casilla tiene que poder marcarse sí/no en 5 segundos.
- **Prompt de guion:**
```
Escribe un carrusel checklist de 8 slides para [MI NICHO] sobre lo que hay que revisar ANTES de [TAREA CONCRETA].
Slide 1: "Antes de [tarea]… revisa esto" + el miedo concreto a equivocarse (máx. 12 palabras).
Slide 2: qué pierdes si te saltas la revisión, con una consecuencia real (no "te irá mal").
Slides 3-7: un ítem por slide. Formato: verbo en imperativo + objeto concreto (máx. 8 palabras) + 1 línea de cómo comprobarlo.
Cada ítem debe poder responderse sí/no en 5 segundos.
Slide 8: el error que casi todos cometen + "Guárdalo para tu próxima [tarea]".
Tutea. Entrégalo en tabla slide | texto grande | texto chico.
```
- **Fabrica:** `carrusel-formatos-f100k` (papel.html `check` o HTML S21).

---

### G02 · Noticia del nicho
- **Mecánica:** M14 · **Soporte:** S26 periódico (alternativa S17 dark neón) · **Motor:** A
- **Grimorio:** `carrusel-noticias` · **Referencia:** @ramiro.cubria · 11.586 likes · 12.640 comentarios · https://www.instagram.com/p/DWkCiIHiYkz/ · ojo: la bajada práctica es un paso a paso y el CTA pide comentar para recibir un PDF
- **Anatomía:** 1) titular + etiqueta "ÚLTIMA HORA" o fecha · 2-3) qué pasó en lenguaje simple · 4-5) por qué te importa a ti · cierre: tu opinión + CTA.
- **Por qué funciona:** la actualidad da urgencia y te vuelve la fuente del nicho.
- **Error típico:** contar la noticia y no bajarla a la vida del lector. Sin slides 4-5 es un resumen de prensa.
- **Prompt de guion:**
```
Tengo esta noticia de mi nicho: [PEGA EL LINK O EL TEXTO + FECHA].
Escribe un carrusel de 6 slides tipo portada de periódico:
Slide 1: titular de máx. 10 palabras + etiqueta "ÚLTIMA HORA" o la fecha real.
Slides 2-3: qué pasó, en frases de máx. 20 palabras, sin jerga. Cita la fuente.
Slides 4-5: "Qué cambia para ti si eres [mi cliente ideal]": 2 consecuencias prácticas.
Slide 6: mi opinión en 1 frase + "Comenta [PALABRA] si quieres que te explique cómo aplicarlo".
No inventes datos que no estén en la fuente; si falta algo, márcalo [VERIFICAR]. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S26).

---

### G03 · ¿Qué tipo de X eres?
- **Mecánica:** M15 · **Soporte:** S17 piel pastel emoji (alternativa S13 ilustrado, un personaje por tipo) · **Motor:** A (o B + A)
- **Grimorio:** `que-tipo-eres` · **Referencia:** @rayamarketing_ · 2.678 likes · https://www.instagram.com/p/DW-KAnFjLtC/ · cada tipo se muestra como «kit» de 5 objetos
- **Anatomía:** 1) la pregunta · 2-N) un arquetipo por slide: nombre + descripción + rasgo reconocible · cierre: "comenta cuál eres / etiqueta al tipo 3".
- **Por qué funciona:** todo el mundo quiere saber "cuál soy" y etiquetar a alguien.
- **Error típico:** arquetipos genéricos (el "organizado", el "creativo"). El rasgo tiene que ser una escena que da vergüenza reconocer.
- **Prompt de guion:**
```
Escribe un carrusel "¿Qué tipo de [ROL DE MI CLIENTE] eres?" de 6 slides.
Slide 1: la pregunta + "desliza y elige".
Slides 2-5: 4 arquetipos. Para cada uno: número + nombre con humor (2-3 palabras) + 1 emoji + 2 frases de descripción + "Te delata:" y una escena concreta y un poco vergonzosa (máx. 15 palabras).
Que ningún tipo sea "el correcto": cada uno tiene una fortaleza y un punto ciego.
Slide 6: "¿Cuál eres? Comenta el número" + "etiqueta a quien es el 3".
Tutea. Tabla slide | texto grande | texto chico.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S17) · `carrusel-ilustrado-formula100k` si va con personajes.

---

### G04 · Lo que nadie te dice de X (mito / realidad)
- **Mecánica:** M16 · **Soporte:** S20 doble paleta · **Motor:** A
- **Grimorio:** `carrusel-secreto` · también estilo 12 «Mitos vs realidad» de la guía maestra · **Referencia:** @marinaaurorabustamante · 514 likes · https://www.instagram.com/p/DO6cdKjERYw/ · **solo estilo**: la referencia NO trae el molde «lo que te dicen / lo que pasa» (cada slide es un consejo); falta un ejemplo que muestre la mecánica
- **Anatomía:** 1) "Lo que nadie te dice de [tema]" + a quién le hablas · 2) lo que SÍ te dicen todos, entre comillas · 3-7) una verdad por slide: "Lo que te dicen:" arriba / "Lo que pasa:" abajo + un detalle de tu experiencia · penúltima: la verdad más incómoda, sola y grande · cierre: una línea de alivio + guardar.
- **Por qué funciona:** el vacío de información da curiosidad y la honestidad te separa del mar de tips.
- **Error típico:** "verdades" que todo el mundo ya dice. Si tu competencia la publicaría igual, no es secreto.
- **Prompt de guion:**
```
Escribe un carrusel "Lo que nadie te dice de [TEMA DESEADO por mi cliente]" de 8 slides, para [QUIÉN ESTÁ POR EMPEZAR].
Slide 1: el título + a quién le hablo.
Slide 2: la frase que todos repiten, entre comillas.
Slides 3-7: 5 verdades. Cada una en 2 bloques: "Lo que te dicen:" (máx. 8 palabras) / "Lo que pasa:" (máx. 20 palabras) + un detalle real de mi experiencia: [PEGA 5 COSAS QUE TE PASARON].
Slide 8: la verdad más incómoda sola + "y aun así vale la pena si…" + "guárdalo".
No uses verdades que diría cualquiera de mi nicho. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S20).

---

### G05 · Biblioteca de recursos
- **Mecánica:** M17 · **Soporte:** S25 bento (alternativa S2 fondo blanco + captura) · **Motor:** A
- **Grimorio:** `carrusel-recursos` · **Referencia:** @brandcrops · 182 likes · 47 comentarios · https://www.instagram.com/p/DRAIqFmjJMa/ · ojo: agrupa 5 herramientas por slide, sin slide de flujo
- **Anatomía:** 1) "Herramientas que nos salvan en el día a día" · 2-6) una por slide: nombre + para qué sirve + caso de uso · penúltima: cómo combinarlas · cierre: "comenta [palabra] y te mando la lista completa".
- **Por qué funciona:** nadie memoriza 6 herramientas: las archiva. El "comenta y te mando" multiplica comentarios.
- **Error típico:** listar herramientas que no usas. Sin un caso de uso tuyo por herramienta es una lista de Google.
- **Prompt de guion:**
```
Escribe un carrusel de 8 slides con [N=5] herramientas/recursos que YO uso para [RESULTADO de mi nicho]. Mis herramientas: [LISTA + para qué las uso].
Slide 1: "[N] herramientas que me ahorran [TIEMPO/DINERO CONCRETO]".
Slides 2-6: una por slide → nombre + precio (gratis/pago) + "Para:" (máx. 10 palabras) + "Yo la uso cuando…" (un caso real, máx. 15 palabras). Indica la captura de pantalla que va en cada slide.
Slide 7: cómo las combino en un flujo de 3 pasos.
Slide 8: "Comenta [PALABRA] y te mando la lista con links".
No inventes precios: márcalos [VERIFICAR]. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S25) + `capturas-tutorial-formula100k` para las capturas.

---

### G06 · Glosario de tu nicho
- **Mecánica:** M18 · **Soporte:** S18 editorial revista (alternativa S4 hoja espiral) · **Motor:** A
- **Grimorio:** `carrusel-glosario` · **Referencia:** @cem.ve · 14 likes · https://www.instagram.com/p/DQxIMFgFKbC/ · **solo estilo** (2 términos por slide, sin ejemplo) · candidato mejor sin anclar: @glorymar.negron · 13.956 likes · https://www.instagram.com/p/DT0-BIUkdJs/
- **Anatomía:** 1) la jerga que confunde, nombrada · 2-7) un término por slide: término grande + definición en una frase + mini-ejemplo de tu rubro en letra chica · cierre: "guárdalo" + seguir.
- **Por qué funciona:** quita la sensación de estar perdido y se comparte a principiantes.
- **Error típico:** definir con otra palabra técnica. La definición sin ejemplo no se entiende.
- **Prompt de guion:**
```
Escribe un carrusel glosario de 8 slides con los 6 términos que más confunden a [PRINCIPIANTE de mi nicho].
Slide 1: "¿No entiendes qué es [término 1], [término 2] o [término 3]? Este es tu glosario".
Slides 2-7: TÉRMINO en mayúsculas + cómo se pronuncia si es en inglés + definición de máx. 15 palabras SIN usar otra palabra técnica + "Ejemplo:" de mi rubro (máx. 15 palabras).
Slide 8: "Guárdalo para cuando lo vuelvas a leer" + "¿qué palabra te falta? coméntala".
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S18 o papel.html).

---

### G07 · Mini caso de estudio
- **Mecánica:** M19 · **Soporte:** S17 piel dato gigante (09) + capturas reales (S2) · **Motor:** A
- **Grimorio:** `carrusel-caso-estudio` · **Referencia:** @soldea · 283 likes · https://www.instagram.com/p/DWkGZMUj8fU/
- **Anatomía:** 1) gancho con el hallazgo ("mis mejores resultados no vienen de…") · 2) el dato concreto · 3-6) qué hiciste distinto + por qué funcionó · cierre: la lección replicable + guardar.
- **Por qué funciona:** tu dato propio da la credibilidad que el consejo genérico no tiene.
- **Error típico:** el dato sin captura. Si no se ve la prueba, se lee como humo.
- **Prompt de guion:**
```
Tengo este resultado real: [DATO + PERIODO + CAPTURA DISPONIBLE] y esto fue lo que cambié: [LO QUE HICISTE].
Escribe un mini caso de estudio de 7 slides:
Slide 1: el hallazgo que contradice lo esperado (máx. 12 palabras).
Slide 2: el número grande + unidad + periodo + "captura:" (qué captura va).
Slides 3-6: una decisión por slide → qué hice (máx. 10 palabras) + por qué creo que funcionó (máx. 20) + qué NO sé todavía si aplica.
Slide 7: la lección en 1 frase que el lector puede probar esta semana + "guárdalo".
Usa SOLO mis números. Nada de promedios que no te di. Tutea.
```
- **Fabrica:** `carrusel-caso-exito-f100k` (cifras verificadas) o `carrusel-formatos-f100k` (HTML S17-09).

---

### G08 · Molde para copiar
- **Mecánica:** M20 · **Soporte:** S27 nota del celular (mensajes) o S24 terminal (prompts) · **Motor:** A
- **Grimorio:** `carrusel-plantilla` · **Referencia:** @estebaneras.a · 140 comentarios · https://www.instagram.com/p/DSGer-tD5PG/ · **solo estilo**: es un tutorial con capturas, no un molde con [huecos]; falta un ejemplo que muestre la mecánica
- **Anatomía:** 1) la promesa del molde y lo que ahorra · 2) el resultado de usarlo (captura o número) · 3-6) un bloque del molde por slide, texto fijo escrito y [huecos] resaltados + ejemplo relleno en letra chica · cierre: CTA de palabra clave para recibirlo en texto.
- **Por qué funciona:** el lector se lleva un activo que usa esa semana; el "comenta y te lo mando" llena comentarios.
- **Error típico:** huecos sin ejemplo. "[tu propuesta de valor]" sin un ejemplo relleno no lo completa nadie.
- **Prompt de guion:**
```
Este es un mensaje/guion que uso en mi negocio y funciona: [PEGA EL TEXTO REAL + qué resultado te dio].
Conviértelo en un carrusel molde de 7 slides:
Slide 1: "[El mensaje que uso para X], listo para copiar" (máx. 12 palabras).
Slide 2: el resultado real de usarlo + qué captura va.
Slides 3-6: un bloque del molde por slide, con el texto fijo tal cual y los huecos entre [CORCHETES EN MAYÚSCULAS]. Debajo: "Ejemplo:" con ese bloque ya relleno para [cliente ficticio de mi rubro].
Slide 7: "Comenta [PALABRA] y te lo mando en texto para copiar".
No cambies mi texto salvo para quitar datos privados. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S27 o S24).

---

### G09 · Frase cortada entre slides (swipe-reveal)
- **Mecánica:** M21 · **Soporte:** S17 piel bold (01) con el corte SIEMPRE abajo a la derecha · **Motor:** A
- **Grimorio:** `carrusel-swipe-embudo` · **Referencia:** @emprendeconcata · 560 likes · 248 comentarios · https://www.instagram.com/p/DY48PjolruI/ · **solo estilo**: es una lista de reglas, NO tiene frases cortadas entre slides; falta un ejemplo que muestre la mecánica
- **Anatomía:** 1) afirmación que reencuadra y termina cortada ("El problema no es tu precio, es…") · cada slide abre completando la anterior y cierra con otra cortada · el corte en el mismo lugar · penúltima: la revelación completa, la única que no termina cortada · cierre: CTA que cobra la tensión.
- **Por qué funciona:** cada swipe paga una deuda pequeña → deslizamiento completo (tiempo de permanencia).
- **Error típico:** que el corte no genere pregunta ("y además…"). Sin frases partidas es una lista.
- **Prompt de guion:**
```
Escribe un carrusel swipe-reveal de 7 slides para [MI NICHO] sobre [CREENCIA QUE QUIERO ROMPER].
Regla: cada slide termina con una frase CORTADA en "…" que solo se completa al abrir la siguiente, y la siguiente EMPIEZA con "…" completándola.
El corte debe caer justo antes de la palabra que cambia el sentido (nunca en "y", "pero", "además").
Slide 1: "No es [lo que creen], es…".
Slides 2-5: cada una completa + reabre (máx. 25 palabras por slide).
Slide 6: la revelación completa, SIN corte.
Slide 7: "Comenta [PALABRA] y te mando [recurso]".
Muéstrame las 7 slides seguidas para leer el hilo de corrido. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S17-01).

---

### G10 · Frases sueltas
- **Mecánica:** M22 · **Soporte:** S17 piel minimalista (02) o S7 tu foto a sangre · **Motor:** A
- **Grimorio:** `carrusel-frases` · **Referencia:** sin referencia válida · la del Grimorio (@impulsanegocios.es DTZv391Dh2E) está ROTA: es una sola imagen horizontal hecha con IA con texto ilegible, no un carrusel
- **Anatomía:** 1) "5 frases que te impulsan a…" · 2-6) una frase por slide, grande, mucho aire, misma tipografía; UNA palabra resaltada en color · cierre: "¿con cuál te quedas? coméntalo".
- **Por qué funciona:** se reenvían como identidad y el "cuál te quedas" da comentarios de bajo esfuerzo.
- **Error típico:** frases de Pinterest. Si no suenan a ti, nadie las asocia a tu cuenta.
- **Prompt de guion:**
```
Escribe 5 frases MÍAS (no citas famosas) para [MI CLIENTE] cuando [MOMENTO DIFÍCIL CONCRETO].
Básate en cosas que he dicho o vivido: [PEGA 3-5 IDEAS O FRASES TUYAS].
Cada frase: máx. 14 palabras, con una imagen concreta (no "cree en ti"), y marca con ==palabra== la ÚNICA palabra que carga el sentido.
Slide 1: "[N] frases para cuando [momento]".
Slide 7: "¿Con cuál te quedas? Comenta el número".
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S17-02) · `carrusel-render-formula100k` si va sobre tus fotos.

---

### G11 · Errores propios
- **Mecánica:** M23 · **Soporte:** S7 tu foto a sangre + MAYÚSCULAS en la parte clave · **Motor:** A
- **Grimorio:** `carrusel-errores-propios` · **Referencia:** @tania.villalobosc · 113 likes · https://www.instagram.com/p/Da5tAScFtVQ/ (cazada por mecánica el 14-sep; el Grimorio no tenía)
- **Anatomía:** 1) "¿Qué errores cometí como [profesión] cuando empecé?" + foto tuya real, no posada · 2-N) una confesión por slide: fecha, situación, qué hiciste; la parte clave en MAYÚSCULAS; cierre de peso · reflexión: "me dolieron, pero me hicieron mejor" · cierre: "¿cuál te sorprendió más?".
- **Por qué funciona:** contar un error con fecha compra más autoridad que un acierto: solo lo cuenta quien ya lo superó.
- **Error típico:** errores del espectador disfrazados de propios ("no publicaba seguido"). Tiene que dar un poco de vergüenza.
- **Prompt de guion:**
```
Soy [PROFESIÓN]. Estos son errores reales que cometí cuando empecé: [LISTA con año y qué pasó].
Escribe un carrusel de 7 slides:
Slide 1: "¿Qué errores cometí como [profesión] cuando empecé?".
Slides 2-5: un error por slide → año + situación concreta + qué hice. La parte clave EN MAYÚSCULAS (máx. 5 palabras). Termina con una frase de peso corta.
Slide 6: "Estos errores me dolieron, pero me hicieron mejor. Ojalá alguien me lo hubiera contado antes."
Slide 7: "¿Cuál te sorprendió más?" / "¿Qué hubieras hecho tú?".
No suavices ni conviertas el error en consejo. Máx. 35 palabras por slide. Tutea.
```
- **Fabrica:** `carrusel-render-formula100k` (tu foto + texto) · `carrusel-formatos-f100k` (split.html portada).

---

### G12 · Confesión a partir de una pregunta
- **Mecánica:** M24 · **Soporte:** S22 chat (la pregunta en burbuja) → S27 nota del celular para la respuesta · **Motor:** A
- **Grimorio:** `carrusel-confesion-personal` · **Referencia:** sin ejemplo público verificado todavía
- **Anatomía:** 1) la conversación + la pregunta íntima (el gancho es la pregunta) · 2-4) la situación cotidiana que contrasta con lo que esperan de ti · valida la objeción del lector · aprendizaje: 2 consejos numerados · cierre: VARIAS preguntas abiertas.
- **Por qué funciona:** la pregunta ajena da permiso para hablar de lo personal, y el cierre con varias preguntas llena los comentarios de historias.
- **Error típico:** una pregunta cómoda. Si no te da pudor contestarla, el formato no sirve.
- **Prompt de guion:**
```
Ayer [QUIÉN: paciente/clienta/alumna] me preguntó: "[PREGUNTA ÍNTIMA SOBRE MI OFICIO]". La verdad es: [TU RESPUESTA HONESTA, sin pulir].
Escribe un carrusel de 7 slides:
Slide 1: la pregunta tal cual, como mensaje recibido (máx. 15 palabras) + "y me hizo pensar…".
Slides 2-4: mi respuesta honesta en primera persona, con una escena cotidiana concreta (máx. 30 palabras por slide).
Slide 5: "Y entiendo que te sientas así, porque [objeción común de mi rubro]".
Slide 6: 2 consejos numerados que salen de lo que conté.
Slide 7: 3 preguntas abiertas: "¿te ha pasado?", "¿qué le dirías a alguien así?", [una propia].
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S22 + S27).

---

### G13 · De A a B con antesala
- **Mecánica:** M25 · **Soporte:** S28 barra de progreso (la barra NO avanza en la antesala: arranca en el primer paso) · **Motor:** A
- **Grimorio:** `carrusel-de-a-a-b` · **Referencia:** sin ejemplo público verificado todavía
- **Anatomía:** 1) "Cómo ir de [problema] a [resultado]" + "guía realista, sin hacks" · 2-3) validación emocional + 3 razones por las que cuesta, ninguna culpa al lector · 4) "funciona mejor si estás en [situación]" · pasos, uno por slide · reencuadre: "no necesitas hacerlo perfecto" · cierre: recurso con palabra clave.
- **Por qué funciona:** quien está en A no falla por falta de pasos, falla porque cree que el problema es suyo; la antesala le quita la culpa.
- **Error típico:** saltarse la antesala. Sin las slides 2-4 es un paso a paso más.
- **Prompt de guion:**
```
Escribe un carrusel "Cómo ir de [PROBLEMA FRECUENTE] a [RESULTADO DESEADO]" de 10 slides para [MI CLIENTE].
Slide 1: el título + "una guía realista, sin hacks mágicos".
Slide 2: "Esto es lo más difícil del proceso: [emoción concreta]".
Slide 3: 3 razones por las que le cuesta a la mayoría. Ninguna culpa al lector.
Slide 4: "Esta guía funciona mejor si estás en [situación inicial]". Di a quién NO le sirve.
Slides 5-8: un paso por slide → "Paso N de 4" + acción ultra específica (máx. 12 palabras) + cómo sabes que lo hiciste bien.
Slide 9: "No necesitas hacerlo perfecto: empieza con [acción pequeña] y repítela [tiempo]".
Slide 10: "Comenta [PALABRA] y te mando [recurso]".
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S28).

---

### G14 · Antes / después
- **Mecánica:** M26 · **Soporte:** S1 dos fotos reales apiladas con rótulo fijo (o S20 doble paleta si el cambio es un número) · **Motor:** A
- **Origen:** estilo 15 «Antes / después dramático» de la guía maestra (no estaba en las 20 ni en el Grimorio como carrusel) · **Referencia:** @isabellaescobar · ≈16.061 likes · https://www.instagram.com/p/DXXrlp5jaRw/ (cazada por mecánica) · alternativa de servicio: @clinicaaeon.cl · https://www.instagram.com/p/DZKj2b-jqWJ/
- **Anatomía:** 1) par de fotos reales del MISMO tema: arriba el comienzo, abajo hoy, con el rótulo fijo («PRIMERO EMPIEZAS» / «LUEGO MEJORAS») · 2-N) otro par (cocina ↔ cocina, empaque ↔ empaque, puesto ↔ local) con el MISMO rótulo · variante con datos: split ANTES/DESPUÉS en doble paleta fría → cálida con la cifra y su prueba · cierre: pregunta («¿qué te pareció el cambio?») o CTA.
- **Por qué funciona:** el rótulo que no cambia hace que el ojo solo compare las fotos, y la foto fea del inicio es la que conecta (la referencia, con el mismo texto en las 4 slides, pasa de 16K likes).
- **Error típico:** un "después" sin prueba o con fotos que no son del mismo caso. Nunca inventes el resultado.
- **Prompt de guion:**
```
Tengo estos pares de fotos REALES de mi negocio: [LISTA: foto del inicio → foto de hoy, del mismo tema].
Arma un carrusel antes/después de [4-6] slides:
Rótulo fijo para todas (máx. 3 palabras arriba y 3 abajo): propón 3 opciones del tipo "PRIMERO EMPIEZAS / LUEGO MEJORAS" que suenen a mí.
Slides: un par por slide, ordenados del cambio más pequeño al más impactante. Para cada uno dime qué foto va arriba y cuál abajo, y que ambas muestren LA MISMA COSA.
Si el cambio se mide (ventas, clientas, seguidores): una slide en doble paleta con ANTES [dato] / DESPUÉS [dato] + qué captura lo prueba.
Última slide: "¿qué te pareció el cambio?" o CTA a [servicio].
Usa solo fotos y datos reales. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S20) · `carrusel-caso-exito-f100k` si es caso de clienta.

---

### G15 · Preguntas frecuentes en chat
- **Mecánica:** M27 · **Soporte:** S22 chat / DM con burbujas · **Motor:** A
- **Origen:** estilo 14 «FAQ tipo chat» de la guía maestra · **Referencia:** @taboadanunez.dental · https://www.instagram.com/p/DW6k_ktEWgT/ (cazada por mecánica; pocas métricas, usa burbuja de diálogo sobre un objeto del rubro, no pantalla de chat)
- **Anatomía:** 1) "Las [N] preguntas que me hacen antes de comprar [oferta]" · 2-N) una pregunta por slide en burbuja gris (lado del cliente) + tu respuesta en burbuja de color (tu lado), con hora y "visto" · cierre: "¿tienes otra? escríbeme [PALABRA] por DM".
- **Por qué funciona:** responde objeciones de venta en el formato donde de verdad se hacen (el DM) y se lee como conversación, no como anuncio.
- **Error típico:** preguntas inventadas y cómodas. Copia las que te llegan de verdad, con sus palabras.
- **Prompt de guion:**
```
Estas son preguntas REALES que me llegan por DM antes de comprar [MI OFERTA]: [PEGA 5 MENSAJES tal cual].
Escribe un carrusel de 7 slides en formato chat:
Slide 1: "Las 5 preguntas que me hacen antes de [comprar/agendar]".
Slides 2-6: una por slide → burbuja cliente (la pregunta con sus palabras, máx. 20) + burbuja mía (respuesta honesta, máx. 35 palabras, sin evadir precio ni tiempos). Pon hora a cada mensaje.
Slide 7: "¿Tienes otra? Escríbeme [PALABRA] por DM".
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S22).

---

### G16 · Vitrina de lo que construiste (N cosas que hice)
- **Mecánica:** M28 · **Soporte:** S29 fondo de color plano + pantalla en marco (captura o grabación) · **Motor:** A (capturas o grabaciones reales)
- **Origen:** carrusel sumado al recetario el 17-sep-2026 · **Referencia:** @nicolebrener_digital · 18.922 likes · **23.700 comentarios** · 7 slides (3 son video) · https://www.instagram.com/p/Dcy5upWjA22/ · ojo: el original vosea («metés», «registrás») y en la slide 3 los montos no cuadran; copia la forma, no el texto
- **Anatomía:** 1) portada con TU foto real (celebrando, en tu espacio de trabajo) + titular apilado «5 apps que [dejé de pagar] y las hice con [herramienta]» + stickers + el logo de la herramienta · 2-6) un ítem por slide sobre el MISMO fondo de color: «N. [Nombre que dice el beneficio]» + 1 línea de qué hace + la pantalla real en un marco tipo tablet que se sale por los lados (en 2 o 3 slides, la grabación de la pantalla usándose) · cierre: «Comenta [PALABRA]» entre stickers + qué te llevas («y te comparto una guía para crear las tuyas»).
- **Por qué funciona:** cada slide es PRUEBA, no promesa: la pantalla funcionando convence de que tú también puedes, y el CTA regala justo lo que falta para hacerlo (los prompts). Por eso 23.700 comentarios con 18.900 likes: la gente comenta más de lo que da like. Los nombres venden el ahorro («sin suscripción») y el fondo único hace que el ojo solo mire la pantalla.
- **Error típico:** mostrar maquetas bonitas que no usas o capturas vacías (sin datos): se nota y el CTA pierde fuerza. Otro: cambiar el fondo o el marco en cada slide; la serie tiene que verse como UNA colección.
- **Prompt de guion:**
```
Tengo estas [N] cosas REALES que construí y uso en mi negocio: [LISTA: nombre de la herramienta/app/plantilla + qué problema me resuelve + si tengo captura o grabación].
Escribe un carrusel vitrina de [N+2] slides:
Slide 1 (portada): titular apilado de máx. 12 palabras del tipo "[N] [cosas] que [dejé de pagar / uso cada día] y las hice con [herramienta]" + qué foto mía usar (celebrando o trabajando, en mi espacio).
Slides 2 a N+1: una por slide → "N. [Nombre que dice el beneficio, máx. 5 palabras]" + 1 línea de qué hace, con un dato concreto (máx. 16 palabras) + qué pantalla mostrar (con datos de ejemplo cargados, nunca vacía) y si va captura o grabación de 10-25 s.
Ordénalas de la más útil para [mi cliente ideal] a la más curiosa.
Última slide: "Comenta [PALABRA]" + qué le mandas por privado (los prompts, la plantilla o la guía para hacer la suya).
Solo cosas que construí de verdad. Tutea.
```
- **Fabrica:** `capturas-tutorial-formula100k` (capturas y grabaciones) + `carrusel-formatos-f100k` (HTML S29) · `portada-video-carrusel-formula100k` si una slide va en video.

---

### G17 · Hilo de tuits: comando → resultado
- **Mecánica:** M1 + pausa de like a mitad · **Soporte:** S27 tuit sobre fondo blanco (avatar + nombre + ✓) · **Motor:** A (capturas reales)
- **Origen:** carrusel sumado al recetario el 17-sep-2026 · **Referencia:** @marceloalaminoo · 40.120 likes · 118 comentarios · 14 slides · https://www.instagram.com/p/DdM3nuWgczR/ · ojo: sus «comandos» (/together, /skinpro, /deblur…) NO existen en ChatGPT y usa fotos de famosos; copia la forma, nunca eso
- **Anatomía:** 1) tuit-instrucción: «Envía [tu foto/tu texto] a [herramienta] y escribe:» + el comando o prompt en bold en su propia línea + el ANTES (la foto o el texto de partida) · 2) tuit-resultado: «Va a [lo que logra]» con el verbo en bold + el DESPUÉS en el mismo marco redondeado · 3-6) otro par instrucción → resultado; a veces van lado a lado (texto a la izquierda, foto vertical a la derecha) · cada 5-6 slides (en la referencia, la 7): pausa de like sin imagen «❤️ Antes de continuar, dale like si te gusta este tipo de contenido» · penúltima: el truco más vistoso (una cuadrícula de versiones) · cierre: tuit largo con tu oferta en 3 párrafos + captura de prueba.
- **Por qué funciona:** el tuit con avatar se lee como consejo de una persona, no como anuncio, y cada par da la recompensa en el siguiente swipe. La pausa de like a mitad pide la acción cuando el lector ya recibió valor: por eso esta referencia tiene 40.000 likes y apenas 118 comentarios (pidió like, no comentario).
- **Error típico:** inventar atajos que no existen («escribe /skinpro»): la alumna lo prueba, no pasa nada y pierdes confianza. Escribe el prompt completo que SÍ funciona. Otro: poner el antes y el después en la misma slide (se pierde el swipe).
- **Prompt de guion:**
```
Arma un carrusel tipo hilo de tuits de [8-12] slides con [3-5] trucos de [HERRAMIENTA] para [RESULTADO que quiere mi cliente ideal].
Cada truco son 2 slides:
- INSTRUCCIÓN: "[Sube/Pega] [qué] en [herramienta] y escribe:" + el prompt EXACTO que funciona (máx. 20 palabras, en bold, en su propia línea) + qué ANTES mostrar (captura o foto de partida).
- RESULTADO: "Va a [verbo en bold] [lo que logra]" (máx. 20 palabras) + qué DESPUÉS mostrar, del mismo caso.
Después del truco 2, una slide sola sin imagen: "❤️ Antes de continuar, dale like si quieres más trucos de [herramienta]".
Ordena los trucos del más fácil al más vistoso.
Última slide: tuit de 3 párrafos cortos → a quién ayudo + qué logran + mi oferta o CTA "Comenta [PALABRA]".
No inventes comandos con barra (/algo) que no existan: si es un prompt, escríbelo completo. Nada de fotos de famosos ni de terceros sin permiso. Tutea.
```
- **Fabrica:** `capturas-tutorial-formula100k` (capturas) + `carrusel-formatos-f100k` (HTML S27).

---

### G18 · Ranking histórico en tabla (1 sola imagen)
- **Mecánica:** M9 ranking · **Soporte:** S16 tabla · **Motor:** A
- **Origen:** carrusel sumado al recetario el 17-sep-2026 · **Referencia:** @somoscosmosoficial · 13.737 likes · **523 comentarios** · 1 imagen · https://www.instagram.com/p/DdXD3Zkxw9g/ · ojo: no es carrusel, es UNA imagen que resuelve todo el dato
- **Anatomía:** 1) es UNA sola slide: titular en mayúsculas con el rango de años entre paréntesis · 2) cabecera negra con las columnas: la unidad de tiempo y los puestos que comparas (máx. 4) · 3) una fila por año con fondo alternado, un ícono o bandera redonda por celda + el nombre en bold y el lugar en gris · cierre: al pie, línea fina con la FUENTE citada y tu logo.
- **Por qué funciona:** el lector encuentra su año, su marca o su equipo y discute (523 comentarios con 13.700 likes: se comenta mucho para lo que se da like). Al ser una sola imagen se guarda y se reenvía como si fuera una captura de referencia.
- **Error típico:** inventar o redondear los datos y no citar la fuente. Este formato solo funciona si el dato se puede verificar; si no, el debate se vuelve en tu contra. Segundo error: meter 10 columnas y que no se lea en el celular (máx. 4).
- **Prompt de guion:**
```
Tengo estos datos históricos verificables de mi nicho: [PEGA LA TABLA O EL LINK DE LA FUENTE + AÑOS].
Arma UNA sola imagen tipo tabla de ranking:
Titular en mayúsculas de máx. 10 palabras + el rango de años entre paréntesis.
Columnas (máx. 4): la unidad de tiempo + los puestos que compares.
Una fila por año, con el nombre en bold y el detalle (ciudad, marca, categoría) en gris debajo. Dime qué ícono redondo va en cada celda (bandera, logo, foto).
Al pie: «Fuente: [nombre real]» y una línea de contexto de máx. 25 palabras para el caption.
No inventes ni completes datos que no estén en la fuente: lo que falte, márcalo [VERIFICAR]. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S16 · plantilla `datos.html`).

---

### G19 · Explicador editorial de tendencia (+ bonus guardable)
- **Mecánica:** M29 · **Soporte:** S18 editorial revista con un solo color de acento (alternativa: S14 collage pastel) · **Motor:** A (tus fotos y clips) o C
- **Origen:** carrusel sumado al recetario el 17-sep-2026 · **Referencia:** @vilmanunez · likes ocultos · 281 comentarios · 8 slides (2 en video) · https://www.instagram.com/p/DdZRe0MEpzZ/ · **alternativa en collage pastel:** @juliabroome · 7.058 likes · https://www.instagram.com/p/DdUJcKPlOrc/
- **Anatomía:** 1) portada: la pregunta «¿Qué es [la tendencia]?» con la palabra clave en cursiva de color + tu recorte · 2) la tesis en tipografía gigante («[la tendencia] no es una moda») + una caja con el reencuadre · 3-4) qué es, en 2-3 frases cortas, con UNA sola frase resaltada · 5) el concepto en una palabra gigante o en una gráfica dibujada a mano con etiquetas · 6) «por qué ahora» con el dato o el cambio que lo explica · 7) la verdad incómoda (lo que nadie dice de la tendencia) · penúltima: el BONUS guardable (lista numerada densa: 30 ganchos, 10 ideas, 8 plantillas) · cierre: «Comenta [PALABRA]» y qué recibe.
- **Por qué funciona:** te pone como quien EXPLICA la tendencia, no como quien la sigue; y la slide-bonus le da una razón concreta para guardar y para comentar la palabra. La tesis en la slide 2 («no es una moda») es lo que convierte una noticia en una opinión que vale seguir.
- **Error típico:** explicar la tendencia y no bajarla a qué hace el lector el lunes. Segundo: mezclar 3 colores de acento y perder el aire editorial (uno solo).
- **Prompt de guion:**
```
La tendencia de mi nicho que quiero explicar es: [NOMBRE + qué está pasando + link o dato de dónde lo viste].
Escribe un carrusel explicador de 9 slides:
Slide 1: «¿Qué es [la tendencia]?» y qué palabra va resaltada.
Slide 2: la tesis en máx. 8 palabras del tipo «[la tendencia] no es [lo que todos creen]» + una frase que reencuadre (máx. 20 palabras).
Slides 3-4: qué es exactamente, en frases de máx. 20 palabras, con UNA frase para resaltar por slide.
Slide 5: el concepto en UNA palabra gigante, o descríbeme una gráfica simple (curva, pirámide, dos columnas) con sus etiquetas.
Slide 6: por qué ahora: el cambio real que lo explica (cita la fuente si es un dato).
Slide 7: la verdad incómoda que casi nadie dice de esta tendencia.
Slide 8 (la que se guarda): una lista numerada de [10-30] [ganchos/ideas/plantillas] para empezar hoy, de una línea cada uno.
Slide 9: «Comenta [PALABRA]» + qué le mandas.
Un solo color de acento. No inventes datos; lo que no tengas, márcalo [VERIFICAR]. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S18) · los clips de portada con `portada-video-carrusel-formula100k`.

---

### G20 · Cosas que me hacen muy yo (presentación en collage)
- **Mecánica:** M30 · **Soporte:** S34 collage de fotos propias + tipografía a color · **Motor:** A
- **Origen:** carrusel sumado al recetario el 17-sep-2026 · **Referencia:** @t3chwithpao · 2.055 likes · 12 comentarios · 12 slides · https://www.instagram.com/p/DdSUhZCFGRj/ · ojo: lo publicó al llegar a 70K seguidores, como presentación
- **Anatomía:** 1) portada: tu selfie a sangre + el titular repartido en 3 renglones flotantes de colores distintos («cosas / que me hacen / muy yo») + estrellas pegadas · 2-N) una cosa que te gusta por slide: 2 a 5 fotos TUYAS recortadas y ladeadas sobre fondo crema (o una foto a sangre) + el nombre de esa cosa en 1-3 renglones, cada renglón de un color · cierre: tu foto + «compartir [tu tema] :)» y tu @ chico.
- **Por qué funciona:** te presenta por lo que amas, no por lo que vendes, y eso hace que el lector se quede (ve su propia vida en tus fotos). Es el post que explica quién eres cuando llega gente nueva de un video viral.
- **Error típico:** usar fotos de banco o de sesión: el formato vive de que las fotos sean de tu carrete. Segundo: solo gustos personales y ninguno que roce lo que haces (la última slide debe conectar con tu tema).
- **Prompt de guion:**
```
Estas son [8-10] cosas que me hacen muy yo, con las fotos que tengo de cada una: [LISTA: cosa + qué fotos tengo].
Arma un carrusel de presentación de [N+2] slides:
Slide 1: el titular repartido en 3 renglones cortos («cosas / que me hacen / muy yo» o una versión mía) y qué selfie usar.
Slides 2 a N+1: una cosa por slide. Nómbrala como la diría yo hablando (máx. 6 palabras, con humor si aplica), dime cuántas fotos poner y cuál va más grande, y si lleva una nota chica al pie.
Ordena: empieza por las más cotidianas y deja para el final 2 que tengan que ver con lo que hago.
Última slide: «compartir [mi tema]» + mi @.
Solo cosas verdaderas y fotos mías reales. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S34) · `carrusel-render-formula100k` si el collage va con tus fotos maquetadas.

---

### G21 · Día por día en papel (la semana en 9 slides)
- **Mecánica:** M3 lista con remate por ítem · **Soporte:** S30 papel hueso + una sola letra manuscrita roja · **Motor:** C (fondo de papel + texto en HTML)
- **Origen:** carrusel sumado al recetario el 17-sep-2026 · **Referencia:** @marceloalaminoo · 18.361 likes · 673 comentarios · 9 slides · https://www.instagram.com/p/DdUsXSxAcOx/ · ojo: en portugués y sus horarios NO tienen fuente
- **Anatomía:** 1) portada: solo el titular manuscrito en 2 renglones a media altura, sin adornos · 2-8) un día por slide: el día en caja alta arriba + los datos concretos en una línea separados por puntos medios + 3-4 renglones de por qué · cierre: párrafo de 4 renglones con el CTA y la palabra a comentar subrayada a mano.
- **Por qué funciona:** convierte una tabla aburrida en algo que parece la libreta de alguien que sí lo probó, y la unidad de tiempo por slide hace que el lector busque SU día (por eso se guarda y se comenta).
- **Error típico:** repetir datos de internet como verdad («el mejor horario es 7:30»). Si no son tus números, el formato te deja expuesto: dilo desde TU prueba («esto me pasó a mí en 30 publicaciones»).
- **Prompt de guion:**
```
Quiero un carrusel de [7-9] slides con una unidad de tiempo por slide (lunes a domingo, mes a mes o etapa por etapa) sobre [TEMA].
Mis datos reales son: [PEGA TUS NÚMEROS O TU EXPERIENCIA. Si no tienes datos, dilo y el carrusel se escribe como prueba propia, no como verdad general].
Slide 1: el titular en 2 renglones, máx. 8 palabras, escrito como si lo anotara a mano.
Slides 2 a N: el nombre de la unidad arriba en mayúsculas + el dato concreto en una línea (sepáralo con · ) + 3 renglones de por qué, en lenguaje hablado.
Última slide: 4 renglones con el CTA y la palabra a comentar (esa palabra va subrayada).
Máx. 40 palabras por slide (es letra a mano). No inventes cifras: lo que no tenga fuente, escríbelo como mi experiencia. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (plantilla `papel.html` con la letra manuscrita).

---

### G22 · La excusa y lo que no se ve (A│B ilustrado)
- **Mecánica:** M31 · **Soporte:** S31 blanco + dos ilustraciones idénticas lado a lado · **Motor:** B (ilustración IA) + A (texto en HTML)
- **Origen:** carrusel sumado al recetario el 17-sep-2026 · **Referencia:** @leo_fit · **82.051 likes** · 176 comentarios · 6 slides · https://www.instagram.com/p/DdFFVx9Dycl/ · contenido de salud: se copia SOLO la forma
- **Anatomía:** 1) titular = la EXCUSA con las palabras del lector («Me da flojera [hacer X]») + dos imágenes del MISMO objeto lado a lado (izquierda sin el hábito, derecha con el hábito) + un pie en cursiva bajo cada una diciendo qué se está viendo · 2-4) otra excusa, misma composición, cambiando solo el objeto · penúltima: la comparación con señales (⚠️ / ❤️) en los pies · cierre: una sola imagen partida al medio + la frase que nombra lo invisible.
- **Por qué funciona:** el titular es la frase exacta que el lector se dice a sí mismo, así que se siente descubierto; y al ver el efecto que NO se ve, la excusa se le cae sola. Es el formato más compartido de los que entraron el 17-sep (82K likes).
- **Error típico:** dos imágenes que no son comparables (distinto encuadre, distinto objeto) o inventar una consecuencia que no puedes sostener. Y nunca uses este formato con cuerpos, dietas o salud: en negocio se traduce a tu perfil, tus ventas o tu lista.
- **Prompt de guion:**
```
Quiero un carrusel de [5-6] slides con el molde «la excusa y lo que no se ve» para [MI CLIENTE IDEAL] sobre [TEMA DE NEGOCIO].
Slides 1 a N-1: cada una empieza con la EXCUSA literal que dice mi cliente ideal (máx. 6 palabras, entre las que él mismo usa) y compara lo MISMO en dos estados: izquierda sin el hábito, derecha con el hábito.
Para cada slide dime: qué objeto se ilustra (el perfil, la bandeja de mensajes, la lista, el cuaderno de números), qué cambia exactamente entre izquierda y derecha, y el pie en cursiva de cada lado (máx. 10 palabras, empezando por «Tu…»).
Penúltima: la misma comparación con ⚠️ de un lado y ❤️ del otro.
Última: la frase que nombra lo invisible («No todo lo que cambia [al hacer X] se ve en [lo visible]») + una línea al pie.
Nada de salud, cuerpos ni dietas. No prometas resultados que no puedas sostener. Tutea.
Luego dame el prompt de imagen de cada par (sin texto en la imagen): dos versiones del mismo objeto, mismo ángulo, mismo tamaño, fondo blanco.
```
- **Fabrica:** `banana` (las dos ilustraciones sin texto) + `carrusel-formatos-f100k` (HTML S31).

---

### G23 · Reporte de tendencias del mes (ficha por tendencia)
- **Mecánica:** M32 · **Soporte:** S32 ficha de revista + celular con el ejemplo en movimiento · **Motor:** A
- **Origen:** carrusel sumado al recetario el 17-sep-2026 · **Referencia:** @marketing.with.m · 27.446 likes · **1.151 comentarios** · 13 slides (11 en video) · https://www.instagram.com/p/DctDEXRjFis/ · ojo: en inglés y su portada usa recortes de famosas (no se copia)
- **Anatomía:** 1) portada: «¿Qué va a ser tendencia en [mes]?» en serif con la mitad en color + tu foto (nunca recortes de famosas) · 2-N) una ficha por tendencia, SIEMPRE igual: cabecera fija (tu marca a la izquierda, la sección a la derecha), el número de ficha al margen, el nombre de la tendencia entre comillas y, en columna a la izquierda, tres rótulos en bold: «¿Qué es?» / «Por qué funciona» (viñetas) / «Para quién es» (rubros); a la derecha, un celular con el ejemplo funcionando · cierre: tu foto + pregunta + «Comenta [PALABRA]».
- **Por qué funciona:** se lee como un informe, no como una opinión, y cada ficha le dice al lector si le sirve A ÉL («para quién es»). El ejemplo en video prueba que la tendencia existe: por eso tiene 1.151 comentarios pidiendo el recurso.
- **Error típico:** cambiar el orden o los rótulos entre fichas (se pierde el efecto de informe) y mostrar videos de otras personas sin acreditarlas: la referencia los acredita uno por uno en el caption. Hazlo igual.
- **Prompt de guion:**
```
Estas son las [5-10] tendencias de mi nicho para [MES] con el ejemplo que tengo de cada una: [LISTA: nombre + link o descripción del video].
Arma un carrusel-reporte de [N+2] slides:
Slide 1: «¿Qué va a ser tendencia en [mes]?» y qué foto mía usar.
Slides 2 a N+1: una ficha por tendencia, con estos 3 bloques siempre en el mismo orden:
  «¿Qué es?» → 2 frases de máx. 20 palabras.
  «Por qué funciona» → 3 viñetas de máx. 12 palabras.
  «Para quién es» → creadoras y rubros concretos.
  Y dime qué ejemplo va en el celular (clip de 6-15 s) y a quién hay que acreditar.
Última slide: pregunta + «Comenta [PALABRA]» + qué le mandas.
Numera las fichas. No inventes tendencias: si una no tiene ejemplo real, fuera. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML S32) · `radar-formatos-f100k` para cazar las tendencias con prueba.

---

### G24 · Capturas que cuentan una historia (círculo rojo)
- **Mecánica:** M33 · **Soporte:** S33 capturas reales de conversación + trazo rojo a mano · **Motor:** A (capturas reales)
- **Origen:** carrusel sumado al recetario el 17-sep-2026 · **Referencia:** @dulceamor.floral · **1.383.432 likes** · 3.860 comentarios · 19 slides · https://www.instagram.com/p/Dcm-xz3jFeU/ · el carrusel más visto de los que entraron el 17-sep
- **Anatomía:** 1) cada slide es UNA captura real de conversación (a veces 2 o 3 pegadas), sobre fondo blanco, con un círculo o subrayado ROJO a mano marcando el dato que se repite · 2) las capturas van en orden de fecha, así el patrón se revela solo · 3) no hay ni una palabra escrita por ti en las slides · cierre: la última captura, sin CTA; el significado lo pone el caption en una sola frase.
- **Por qué funciona:** el lector hace el trabajo de descubrir el patrón (el mismo cliente pidiendo lo mismo mes a mes) y eso emociona mucho más que si lo explicas. Son capturas: se leen como prueba, no como publicidad.
- **Error típico:** publicar conversaciones sin permiso o con datos visibles (nombre, foto, teléfono). Tapa todo y pide permiso. Y jamás fabriques las capturas: aquí lo único que conmueve es que son verdad.
- **Prompt de guion:**
```
Tengo estas capturas REALES de conversaciones con [clientas / mi equipo / mi familia] que repiten un mismo patrón: [DESCRIBE QUÉ SE REPITE y desde cuándo].
Ayúdame a armarlo como carrusel de [8-19] slides:
1) Dime en qué orden van las capturas para que el patrón se descubra solo (normalmente, orden de fecha).
2) En cada una, qué exactamente hay que marcar con el círculo rojo (siempre el MISMO dato).
3) Qué tengo que tapar en cada captura antes de publicar (nombres, fotos, teléfonos, direcciones).
4) El caption: UNA sola frase que nombre lo que el lector acaba de descubrir, sin explicarlo de más.
Sin texto propio en las slides. Si una captura no aporta al patrón, dime que la saque. Tutea.
```
- **Fabrica:** `capturas-tutorial-formula100k` (limpiar y tapar datos) + `carrusel-formatos-f100k` (HTML S33: el trazo rojo).

---

### G25 · Yo de antes / yo de ahora (una creencia por slide)
- **Mecánica:** M34 · **Soporte:** S35 pantalla partida con rótulo fijo sobre tus fotos (variante con objetos sobre fondo blanco) · **Motor:** A (tus fotos reales)
- **Origen:** carrusel sumado al recetario el 17-sep-2026 · **Referencia:** @dramyshah · **10.864 likes** · 114 comentarios · 10 slides · https://www.instagram.com/p/DcL5tGSFcnN/ (cazada por mecánica; es de salud: mírala por el molde, no por lo que afirma) · la misma mecánica en mentalidad, en video: @lifewithlellian https://www.instagram.com/p/Dch3gFaNuy8/
- **Anatomía:** 1) portada: el rótulo desnudo («Yo de antes» arriba / «Yo de ahora» abajo) sobre dos fotos tuyas de épocas o momentos distintos · 2-N) una CREENCIA por slide: arriba lo que pensabas o hacías, abajo lo que haces hoy, con el MISMO rótulo en todas · el par no prueba nada, nombra un cambio de cabeza · cierre: «¿cuál de estas te pasa todavía?» + comenta el número.
- **Por qué funciona:** el rótulo repetido es una anáfora visual: el ojo deja de leerlo y solo compara. Y como cada par es una creencia, no un resultado, la lectora se reconoce en el «antes» y comenta cuál es el suyo — por eso pide comentario y no guardado.
- **Error típico:** convertirlo en un antes/después de resultados (eso es G14, y pide prueba). Aquí el «ahora» es una decisión, no una cifra. El otro error: cambiar el rótulo en cada slide; se rompe el ritmo.
- **Prompt de guion:**
```
Arma un carrusel «yo de antes / yo de ahora» de [6-8] slides sobre [TEMA: ej. cómo me relaciono con publicar].
Rótulo fijo para todas: propón 3 opciones del tipo «yo de antes: / yo de ahora:» que suenen a mí.
Slides: una situación concreta por slide (la que provoca la escena: un video con pocas vistas, la página en blanco, decir el precio).
  - Arriba: lo que yo pensaba o hacía, en máximo 8 palabras y en pasado.
  - Abajo: lo que hago hoy, en máximo 8 palabras y en presente. Una decisión, no una cifra.
Ordena de la situación más común a la más íntima.
Para cada slide dime qué foto mía va arriba y cuál abajo (pueden ser dos fotos cualquiera mías: no tienen que probar nada).
Cierre: «¿cuál de estas te pasa todavía?» + comenta el número.
Solo creencias que yo te dé; si falta una, déjala como [FALTA DATO]. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S35, split horizontal sobre tus fotos) · `carrusel-render-formula100k` si quieres el collage de fotos.

---

## LAS 15 FICHAS DE OCTUBRE (G26–G40, sumadas el 5-oct-2026)

Salen de las referencias de carrusel de octubre: cada una se miró lámina por lámina (o cuadro por cuadro,
si era video) y se fabricó primero como carrusel real de prueba.
Se copia la MECÁNICA, nunca el look de la cuenta.
Tres avisos de honestidad:
- G26, G27 y G28 se vieron como miniatura dentro de los reportes de tendencias de @yoursocialteam: las
  métricas que figuran son las del reporte, no las de un carrusel hecho con ese formato.
- G30, G35, G36, G38 y G39 nacen de un video: aquí se llevan a láminas.
- Ninguna tiene todavía la prueba con Nano Banana (solo el ejemplo hecho con Claude en HTML).

Las piezas de octubre que NO son ficha nueva porque su mecánica ya estaba (ver auditoría):
lista de tendencias → G23 · mockups con URL y «cosas que fabriqué» → G16 · una skill por lámina con su recurso → G05 ·
collage «maxxing» → F20 · carnet y hábitos en scrapbook, collage del mes → G20 · meme tipográfico de una frase por lámina → G09.

---

### G26 · Cliente en evidencia (el falso reclamo)
- **Mecánica:** M35 · **Soporte:** S36 aviso serio en la portada + fotos oscurecidas con texto chico · **Motor:** A (tus fotos reales)
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @yoursocialteam · reporte de tendencias de carrusel donde aparece como «cliente en evidencia» · **14.762 likes** · 17.391 comentarios (son las del reporte, no las del formato) · https://www.instagram.com/p/Ddw6x4jnb9w/
- **Anatomía:** 1) portada: «[Nombre], no me pagaste.» con una señal de advertencia y una línea chica de último aviso · 2-N) una lámina por cosa concreta que hiciste por esa persona, contada todavía con tono de reclamo («el lunes te…») sobre una foto oscurecida · penúltima: la confesión («ok, lo admito: no hay drama, solo quería que vieras todo lo que incluye») · cierre: qué vendes en una línea + comenta la palabra.
- **Por qué funciona:** la portada promete un conflicto y nadie se va sin saber qué pasó. Cada lámina es en realidad un beneficio de tu oferta, pero se lee con atención de chisme y no con la guardia de «me están vendiendo».
- **Error típico:** usar el nombre de una clienta real o que parezca una denuncia de verdad (el nombre es inventado, genérico o un personaje, como una herramienta). El otro: estirar el engaño sin confesar, o listar características en vez de cosas concretas que hiciste.
- **Prompt de guion:**
```
Arma un carrusel «cliente en evidencia» de [6-7] slides para vender [MI OFERTA] a [MI CLIENTA IDEAL].
Portada: «[NOMBRE INVENTADO o personaje], no me pagaste.» + una línea chica de último aviso. Dame 3 opciones de portada.
Slides 2 a N-2: una cosa concreta por slide que mi oferta hace por la clienta, dicha como reclamo y con día o momento
  («el lunes te armé…», «el martes te revisé…»). Máximo 16 palabras. Solo cosas que yo te confirme que incluye.
Penúltima: la confesión en 2 renglones: no hay drama, solo quería que vieras todo lo que incluye.
Cierre: qué vendo en una línea + «comenta [PALABRA] y te mando [REGALO]».
Nunca uses el nombre de una persona real. Si falta un dato de la oferta, déjalo como [FALTA DATO]. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S36) · `carrusel-render-formula100k` si las fotos son tuyas trabajando.

---

### G27 · Desliza y pasa algo (carrusel interactivo cuadro a cuadro)
- **Mecánica:** M36 · **Soporte:** S37 fondo plano + un solo objeto centrado que cambia de estado · **Motor:** A (emoji u objeto recortado) o C (objeto generado sin texto)
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @yoursocialteam · reporte de «carruseles interactivos» (galleta de la fortuna, desliza para acercar, desliza para revelar) · **13.999 likes** · 8.629 comentarios (son las del reporte) · https://www.instagram.com/p/Dc3aKP8Ecw4/ · el de «estás ASÍ de cerca» también aparece en https://www.instagram.com/p/Dd6b1iSEWbC/
- **Anatomía:** 1) portada: el objeto cerrado y una orden corta («ábrela», «mantén y desliza») · 2-N) el MISMO encuadre en todas las láminas y el objeto un paso más avanzado: la galleta se parte y asoma el papel, la mano y la frase se acercan, o la imagen borrosa se aclara · penúltima: el mensaje completo, que antes no se podía leer · cierre: qué hacer con ese mensaje + comenta la palabra.
- **Por qué funciona:** si mantienes el dedo y deslizas, las láminas se animan como un cuaderno de dibujos que se hojea rápido. La gente pasa todas las láminas (y vuelve) para ver el final: es tiempo de permanencia puro, y el mensaje llega como premio.
- **Error típico:** mover el encuadre entre láminas (se rompe la ilusión: el objeto tiene que estar clavado en el mismo punto). Pasarte de 6 pasos. Y que el premio sea una frase genérica: lo que sale de la galleta tiene que valer el viaje.
- **Prompt de guion:**
```
Arma un carrusel interactivo «desliza y pasa algo» de [5-6] slides sobre [TEMA] para [MI CLIENTA IDEAL].
Elige UNA variante y dime por qué: (a) se abre (galleta, sobre, caja) · (b) se acerca (una mano y una frase que crecen) · (c) se aclara (imagen borrosa que se define).
Portada: el objeto cerrado + una orden de 2-4 palabras.
Slides 2 a N-2: describe el estado del objeto en cada paso (qué cambió respecto de la anterior). Casi sin texto.
Penúltima: el mensaje completo en máximo 16 palabras. Dame 3 opciones: tiene que ser algo que mi clienta quiera reenviar.
Cierre: una línea que lo aterriza + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S37: la misma caja y el mismo punto en todas las slides; solo cambia el estado del objeto).

---

### G28 · Premios y medallas (un reconocimiento por lámina)
- **Mecánica:** M37 · **Soporte:** S38 escarapelas y medallas sobre fondo crema · **Motor:** A
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @yoursocialteam · reporte de tendencias visuales donde aparece como «premios y medallas» · **11.237 likes** · 12.343 comentarios (son las del reporte) · https://www.instagram.com/p/Ddgii8-EaIM/
- **Anatomía:** 1) portada: «acércate a recoger el premio que te mereces» + una cuadrícula de escarapelas · 2-N) un premio por lámina: «Premio a [un logro chiquito y específico que solo tu clienta entiende]» dentro o debajo de una medalla grande · penúltima: el premio mayor, que es justo lo que tu oferta ayuda a lograr · cierre: «etiqueta a quien se ganó el suyo» + comenta la palabra.
- **Por qué funciona:** reconocerse en un logro mínimo da ternura y risa a la vez, y eso se manda a una amiga. Cada medalla es una etiqueta lista: «esta eres tú».
- **Error típico:** premios genéricos («premio a la constancia»): el chiste está en el detalle. Ironía que humilla en vez de abrazar. Y ojo: son reconocimientos simbólicos, no un sorteo; no prometas premios de verdad.
- **Prompt de guion:**
```
Arma un carrusel «premios» de [6-7] slides para [MI CLIENTA IDEAL] sobre [TEMA: ej. crear contenido].
Portada: una invitación a recoger su premio, en máximo 10 palabras.
Slides 2 a N-2: un premio por slide con la forma «Premio a [logro chiquito y muy específico]». Máximo 12 palabras.
  Que sean cosas que ella hizo esta semana y nadie le aplaudió. Ordena de la más común a la más tierna.
Penúltima: «Y el premio mayor: [lo que mi oferta le ayuda a lograr]».
Cierre: «etiqueta a quien se ganó el de la slide [N]» + «comenta [PALABRA] y te mando [REGALO]».
Nada de premios reales ni sorteos. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S38: la escarapela se dibuja en CSS o va como emoji grande).

---

### G29 · Calendario del mes en emojis (1 sola imagen)
- **Mecánica:** M38 · **Soporte:** S39 tarjeta blanca de calendario con un emoji por día · **Motor:** A
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @lifestyle.debi · **10.510 likes** · 26 comentarios · 1 imagen · https://www.instagram.com/p/Dd9DzGUMfo9/
- **Anatomía:** 1) una sola imagen: el nombre del mes en grande, la fila de los días de la semana y un emoji debajo de cada número; cada emoji es una micro tarea o un plan · 2) variante en carrusel: una lámina por semana, y cada día lleva su idea escrita y, si la tienes, la miniatura del ejemplo · cierre: en la versión de una imagen no hay; la leyenda de los emojis va en el caption y pide guardarlo.
- **Por qué funciona:** se entiende sin leer y se guarda porque sirve todo el mes. Además invita a jugar: la gente comenta qué le toca el día de su cumpleaños o manda «el 14 somos tú y yo».
- **Error típico:** emojis que nadie descifra sin leyenda. Empezar el mes en el día equivocado (revisa en qué día cae el 1). Y para tu propio plan de contenido, un emoji no alcanza: usa la variante por semanas, con la idea de cada día.
- **Prompt de guion:**
```
Arma un calendario de [MES Y AÑO] para [MI CLIENTA IDEAL] sobre [TEMA: ej. su mes de contenido].
Primero dime en qué día de la semana cae el 1 y cuántos días tiene el mes.
Luego dame la tabla día por día: número · emoji · micro tarea en máximo 5 palabras.
Repite a propósito las tareas que son rutina (el mismo emoji el mismo día de la semana) y deja días de descanso.
Entrega también la leyenda para el caption: cada emoji y qué significa, en una sola línea, + «comenta [PALABRA] y te mando [REGALO]».
Si quiero la versión en carrusel: una slide por semana con la idea de cada día escrita, sin depender del emoji.
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S39: una cuadrícula de 7 columnas; los emojis salen de una fuente de emojis, no se le piden a un modelo de imagen).

---

### G30 · Del dibujo a la foto («de algún día a día uno»)
- **Mecánica:** M39 · **Soporte:** S40 dibujo a crayón arriba + tu foto real abajo, mismo encuadre · **Motor:** C (el dibujo se genera desde tu foto, sin texto; los rótulos van en HTML)
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @stevenwommack · **594.165 reproducciones** · 2.508 comentarios · es un video que enseña a hacerlo; el formato en sí es una imagen partida · https://www.instagram.com/p/Dd4E5zGszKE/
- **Anatomía:** 1) portada: el primer par: arriba el dibujo infantil a crayón con el rótulo «de “algún día”», abajo tu foto real del mismo lugar con «a “día uno”» · 2-N) un par por lámina con el mismo rótulo y el mismo encuadre arriba y abajo · cierre: una frase sobre haberlo imaginado antes de saber cómo + comenta la palabra.
- **Por qué funciona:** el dibujo de crayones activa la niña que lo soñó; la foto de abajo prueba que pasó. Como el encuadre es el mismo, el ojo hace clic solo y no hace falta explicar nada.
- **Error típico:** decir que el dibujo es tuyo de niña si lo generaste (di que lo redibujaste, o no afirmes nada). Usar fotos que no son tuyas. Encuadres que no coinciden: si arriba hay una torre a la derecha, abajo también.
- **Prompt de guion:**
```
Arma un carrusel «de algún día a día uno» de [5-6] slides con mis fotos reales.
Te paso [4] sueños que ya cumplí y la foto de cada uno: [LISTA].
Para cada slide dame: el sueño en máximo 6 palabras (va en el pie del dibujo) y qué foto mía va abajo.
Rótulos fijos en todas: «de “algún día”» arriba y «a “día uno”» abajo.
Ordena del más chico al que más me costó.
Cierre: una frase de máximo 14 palabras sobre haberlo dibujado antes de saber cómo + «comenta [PALABRA] y te mando [REGALO]».
Para generar cada dibujo desde la foto: «Redibuja esta foto como un dibujo infantil hecho con crayones de cera sobre papel blanco: mismos elementos y mismo encuadre, trazos gruesos e irregulares, colores primarios, relleno rayado que se sale de las líneas, sin texto».
Solo sueños que yo te dé. Tutea.
```
- **Fabrica:** `banana` o `higgsfield-carrusel-generador` (el dibujo a crayón desde tu foto, sin texto) + `carrusel-formatos-f100k` (HTML libre S40).

---

### G31 · «Soy X, obvio Y» sobre un bodegón de objetos
- **Mecánica:** M40 · **Soporte:** S41 nota de papel al centro de un bodegón visto desde arriba · **Motor:** C (el bodegón se genera sin texto; la frase va en HTML)
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @prettylittlemarketer · **12.881 likes** · 57 comentarios · 1 imagen · https://www.instagram.com/p/DdYRjlOODXc/
- **Anatomía:** 1) una imagen o la portada: una bandeja o canasta vista desde arriba, llena de los objetos del oficio, y al centro una nota con «[lo que haces], obvio [lo que solo quien lo vive entiende]» · 2-N) en carrusel: una bandeja por tipo de persona de tu audiencia, cada una con sus objetos y su frase · cierre: «¿cuál es la tuya?» + comenta la palabra.
- **Por qué funciona:** es una frase de identidad: quien se reconoce la comparte para decir «esta soy yo». Los objetos premian el zoom y cada uno es un guiño más.
- **Error típico:** una frase que explica en vez de guiñar («trabajo mucho» no; «soy la modelo, la fotógrafa y la que empaca» sí). Objetos genéricos. Y pedirle la frase al modelo de imagen: va encima, en HTML.
- **Prompt de guion:**
```
Arma un carrusel «soy X, obvio Y» de [1 o 7-9] slides para [MI AUDIENCIA].
Si es de varias slides, dame [6] tipos de persona dentro de mi audiencia (ej. por rubro).
Para cada uno: la frase «[Lo que hace], obvio [el detalle que solo ella entiende]» en máximo 14 palabras
  + 8 objetos concretos que irían en su bandeja + una nota chica de remate de máximo 7 palabras.
La última bandeja es la mía: [LO QUE HAGO] y el detalle que me distingue.
Cierre: «¿cuál es la tuya?» + «comenta [PALABRA] y te mando [REGALO]».
Para generar cada bodegón: «Foto cenital de una bandeja con [OBJETOS], luz suave de estudio, fondo de color plano, un espacio libre al centro para una nota, sin texto ni marcas».
Tutea.
```
- **Fabrica:** `banana` o `higgsfield-carrusel-generador` (los bodegones, sin texto) + `carrusel-formatos-f100k` (HTML libre S41).

---

### G32 · Inspiración vs. mi versión (pares de cuadrículas)
- **Mecánica:** M41 · **Soporte:** S42 cuadrícula de celdas redondeadas con rótulo arriba y pie entre llaves · **Motor:** A
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @tixrob.dsgn · **18.904 likes** · 61 comentarios · 9 slides · en el original los pares son «moodboard / branding» · https://www.instagram.com/p/DdjikdMjRVi/
- **Anatomía:** 1) portada: una foto desenfocada a sangre y «[A] vs [B]» en dos letras distintas · 2-N) pares de láminas: primero el tablero A (lo que te inspiró), enseguida el tablero B (lo que hiciste con eso), con la misma cuadrícula y un pie con el nombre y la descripción entre llaves · cierre: la lección en una línea + comenta la palabra.
- **Por qué funciona:** enseña criterio sin decir una palabra: el salto de un tablero al otro es la prueba. La gente va y vuelve entre el par para comparar, y lo guarda como ejemplo de proceso.
- **Error típico:** mostrar trabajo ajeno sin crédito (lo que no es tuyo va con su usuario en el pie). Que B sea una copia de A: se copia el formato, no el tema. Celdas con texto que no se lee.
- **Prompt de guion:**
```
Arma un carrusel «[A] vs [B]» de [6-8] slides con pares de tableros.
Mis pares son: [LISTA de 3 pares: qué guardé o de dónde partí → qué hice].
Rótulos fijos: «[A]» arriba en las slides impares y «[B]» en las pares (propón 3 parejas de rótulos que suenen a mí).
Para cada tablero: nombre corto + descripción entre llaves de máximo 8 palabras + qué 6-9 imágenes van en las celdas.
Portada: «[A] vs [B]». Cierre: una lección de máximo 10 palabras + «comenta [PALABRA] y te mando [REGALO]».
Si una imagen no es mía, dime dónde va el crédito. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S42: cuadrícula con celdas de tamaños mezclados y tus imágenes reales).

---

### G33 · Meme de una sola imagen (gráfica o fila de íconos)
- **Mecánica:** M42 · **Soporte:** S43 fondo blanco o hueso + una línea con picos o una fila de íconos · **Motor:** A
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @iampascio · **25.222 likes** · 107 comentarios · 1 imagen («momentos cumbre de mi vida») · https://www.instagram.com/p/DdW4yfpqIo6/ · la variante de fila de íconos («mi sistema de apoyo actual»): @leadgenman https://www.instagram.com/p/DdW12UmNhLf/
- **Anatomía:** 1) una sola imagen: un título en minúsculas y 3-4 elementos con su etiqueta; los primeros son los esperables y el último es el remate, desproporcionado a propósito · cierre: no lleva; el caption remata en una línea y, si hay llamado, va ahí.
- **Por qué funciona:** se lee en dos segundos y se manda sin pensar. La exageración sobre algo que solo tu nicho entiende funciona como contraseña: quien se ríe, es de las tuyas.
- **Error típico:** más de 4 elementos. Explicar el chiste dentro de la imagen. Usar logos de marcas ajenas como íconos: mejor emojis u objetos.
- **Prompt de guion:**
```
Arma un meme de UNA imagen para [MI AUDIENCIA] sobre [TEMA].
Elige el molde: (a) gráfica de picos «momentos cumbre de mi vida» · (b) fila de íconos «lo que me sostiene esta semana:».
Dame 5 versiones. En cada una: título en minúsculas + 3 o 4 elementos con emoji y etiqueta de máximo 6 palabras.
Los primeros elementos son lo que cualquiera pondría; el último es el remate y tiene que ser algo que solo mi nicho entiende.
Caption de una línea para cada versión.
Sin cifras inventadas y sin logos de marcas. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S43: la línea de picos es un trazo SVG; los íconos son emojis grandes).

---

### G34 · Principiante vs. pro (duelo por rondas con veredicto)
- **Mecánica:** M43 · **Soporte:** S44 dos tarjetas lado a lado con etiqueta ✖ / ✔ y barra de navegación abajo · **Motor:** A
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @adarshxdesign · **4.643 likes** · 1.657 comentarios · 7 slides · https://www.instagram.com/p/DdO_OYPkrfY/ · la misma mecánica en video, con dos personas y un producto cada una: @dealswithty_ · 19.667.207 reproducciones https://www.instagram.com/p/Dd7cqd8iSxf/
- **Anatomía:** 1) portada: «[A] vs [B]» y la promesa («la misma idea: una se ignora y la otra se guarda») · 2-N) una RONDA por lámina: arriba el nombre de la variable, a la izquierda cómo lo hace A, a la derecha cómo lo hace B, y debajo de cada tarjeta un veredicto de 3-4 palabras · penúltima: el marco completo o el veredicto final · cierre: comenta la palabra.
- **Por qué funciona:** cada ronda aísla una sola variable, así que la lectora se diagnostica sola: «yo hago la de la izquierda». El lado pro es una mini lección que se guarda, y el duelo invita a opinar.
- **Error típico:** cambiar dos cosas en la misma ronda (ya no se sabe qué hizo la diferencia). Caricaturizar al principiante: tiene que ser lo que tu clienta hace de verdad. Rondas sin veredicto. No es G04 (mito y realidad) ni G14 (el mismo objeto en dos momentos): aquí compiten dos formas de hacer lo mismo.
- **Prompt de guion:**
```
Arma un carrusel «[A] vs [B]» por rondas de [6-7] slides sobre [TEMA] para [MI CLIENTA IDEAL].
Portada: «[A] vs [B]» + una promesa de máximo 12 palabras.
Slides 2 a N-2: una ronda por slide. Para cada una:
  - nombre de la variable en 1-3 palabras (ej. el gancho, el contexto, el cierre)
  - A: cómo lo hace, con un ejemplo literal de máximo 10 palabras + veredicto de 3-4 palabras
  - B: cómo lo hace, con un ejemplo literal de máximo 14 palabras + veredicto de 3-4 palabras
Una sola variable cambia por ronda. A es lo que mi clienta hace hoy, sin burla.
Penúltima: el veredicto final en una frase. Cierre: «comenta [PALABRA] y te mando [REGALO]».
Sin cifras inventadas. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S44) · con dos personajes en vez de tarjetas: `carrusel-render-formula100k` con dos recortes tuyos.

---

### G35 · La frase que se escribe sola (una palabra más por lámina)
- **Mecánica:** M44 · **Soporte:** S45 libreta abierta al centro con letra a mano; el fondo cambia · **Motor:** A (libreta en HTML) o C (fondos generados sin texto)
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @kreyshnaa · **55.320 likes** · 133 comentarios · 405.388 reproducciones · es un video cuadro a cuadro: aquí se lleva a láminas · https://www.instagram.com/p/DcD8tI3Pd6l/
- **Anatomía:** 1) portada: la libreta en blanco y una nota chica («desliza y léelo despacio») · 2-N) la misma libreta en el mismo lugar: en cada lámina aparece un tramo más de la frase y lo ya escrito se queda; una palabra clave va en otro color y el fondo cambia · penúltima: la frase completa, con la última palabra en rojo en la otra página · cierre: una línea que la aterriza + comenta la palabra.
- **Por qué funciona:** obliga a leer al ritmo de quien escribe, y la última palabra es el giro. Al terminar queda una sola frase, que es lo que se comparte. No es G09: allá cada lámina trae un pedazo distinto; aquí la frase se acumula.
- **Error típico:** una frase larga (máximo ~9 palabras). Mover la libreta entre láminas. Un final previsible: si la última palabra se adivina en la lámina 3, no hay giro.
- **Prompt de guion:**
```
Arma un carrusel «la frase que se escribe sola» de [6-7] slides para [MI CLIENTA IDEAL].
Dame 5 frases de máximo 9 palabras con la forma «No confundas [A] con [B]» u otra con giro en la última palabra,
  sobre [TEMA]. Marca en cada una: la palabra que va en otro color y la palabra final (el giro).
Con la que yo elija: parte la frase en [4-5] tramos, uno nuevo por slide (lo anterior se queda escrito).
Portada: la libreta en blanco + una nota de 4-5 palabras.
Cierre: una línea de máximo 12 palabras que la aterriza + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S45: la libreta es una caja fija; el texto usa una fuente manuscrita y se acumula slide a slide).

---

### G36 · Una foto, nueve publicaciones (lo que sale de 1 sola foto de producto)
- **Mecánica:** M45 · **Soporte:** S46 cuadrícula de 9 + la foto original en un recuadro chico · **Motor:** B + A (las variaciones se generan desde tu foto; el texto va en HTML)
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @loislillian.socials · **9.253 likes** · 132 comentarios · 438.381 reproducciones · es un video · https://www.instagram.com/p/Dc1r-T8iArD/ · en carrusel, una idea por lámina con la foto original en un recuadro: @secretsocials_ https://www.instagram.com/p/DdRtkr8Ckdw/
- **Anatomía:** 1) portada: el problema dicho como lo diría tu clienta («necesito 9 posts para el viernes y solo tengo 1 foto») y la foto sola · 2) la respuesta: la cuadrícula de 9 completa · 3-N) los pasos o las ideas, una por lámina, siempre con la foto original chica en una esquina · cierre: con qué lo hiciste + comenta la palabra.
- **Por qué funciona:** es un antes y después de esfuerzo, no de resultado: se ve lo poco que hacía falta. El recuadro con la foto original es lo que lo vuelve creíble, y quien vende productos lo guarda para repetirlo.
- **Error típico:** esconder la foto original (sin ella parece una sesión cara). Mostrar productos de marcas conocidas como si fueran clientas tuyas. No decir con qué herramienta se hizo.
- **Prompt de guion:**
```
Arma un carrusel «una foto, nueve publicaciones» de [6-8] slides para [MI CLIENTA IDEAL, que vende PRODUCTO].
Te paso la foto de mi producto: [DESCRÍBELA].
Portada: el problema en boca de mi clienta, máximo 14 palabras.
Slide 2: una palabra de alivio + la cuadrícula.
Dame las 9 ideas de imagen que salen de esa foto (escenario, ángulo o uso distinto en cada una), en 4-6 palabras cada una.
Slides 3 a N-1: los pasos (máximo 10 palabras por paso) o las mejores ideas, una por slide.
Cierre: con qué lo hice, en una línea + «comenta [PALABRA] y te mando [REGALO]».
No cambies el producto: ni su forma, ni su color, ni su etiqueta. Tutea.
```
- **Fabrica:** `higgsfield-carrusel-generador` o `banana` (las variaciones desde tu foto real) + `carrusel-formatos-f100k` (HTML libre S46).

---

### G37 · Un miedo por lámina (pregunta en portada, respuesta corta)
- **Mecánica:** M46 · **Soporte:** S47 foto tranquila a sangre con texto chico al centro · **Motor:** A (tus fotos reales)
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @belleviesysy · **7.610 likes** · 11 comentarios · 11 slides · https://www.instagram.com/p/Ddnc8xXiara/
- **Anatomía:** 1) portada: la pregunta («¿qué te da tanto miedo?») sobre una foto con profundidad · 2-N) un miedo por lámina en dos renglones: el miedo, punto y coma, y la respuesta corta que lo desarma · cierre: una línea que da permiso + comenta la palabra (el original termina sin cierre).
- **Por qué funciona:** el texto chico sobre una foto grande obliga a frenar. Cada lámina es una frase que se puede reenviar sola, y como se lee rápido la gente llega al final.
- **Error típico:** respuestas con tono de sermón (la respuesta acompaña, no regaña). Fotos con mucho ruido donde el texto no se lee. Mezclar miedos de dos audiencias distintas. No es G12 (una confesión tuya) ni G15 (objeciones de compra en chat): aquí son los miedos de ella, dichos con calma.
- **Prompt de guion:**
```
Arma un carrusel «un miedo por lámina» de [8-9] slides para [MI CLIENTA IDEAL] sobre [TEMA: ej. publicar].
Portada: una pregunta de máximo 8 palabras: «¿Qué te da tanto miedo de [TEMA]?».
Slides 2 a N-1: un miedo por slide con la forma «[El miedo]; [respuesta que lo desarma]». Máximo 14 palabras en total.
  Usa los miedos que ella dice con sus palabras: [LISTA, o sácalos de mi manual de negocio].
  Ordena del más común al más íntimo.
Para cada slide dime qué tipo de foto mía va detrás (tranquila, con aire, sin caras de frente si no hace falta).
Cierre: una línea que da permiso («puedes tener miedo y hacerlo igual») + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-render-formula100k` (tus fotos a sangre) o `carrusel-formatos-f100k` (HTML libre S47).

---

### G38 · Lo mismo en 5 niveles (reescrito nivel por nivel)
- **Mecánica:** M47 · **Soporte:** S48 hoja con el texto reescrito + etiqueta de nivel + medidor que se llena · **Motor:** A
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @martinwang.mp4 · **424.187 reproducciones** · 13.941 likes · 1.814 comentarios · es un video: aquí se lleva a láminas · https://www.instagram.com/p/Dczr8MGgHeo/
- **Anatomía:** 1) portada: «el mismo [gancho], 5 niveles» · 2-N) un nivel por lámina: una etiqueta con lo que se le agregó, el texto reescrito con la parte nueva resaltada y un medidor que se va llenando · cierre: «no cambió el tema, cambió cómo lo dije» + comenta la palabra.
- **Por qué funciona:** enseña por contraste acumulado: como el tema no cambia, se ve exactamente qué hizo cada mejora. La lectora ubica en qué nivel está el suyo y lo guarda para reescribir.
- **Error típico:** inventar las vistas de cada nivel (el original muestra contadores; si no son tuyos, usa un medidor sin cifras). Cambiar de tema entre niveles. Saltos que no dicen qué se agregó.
- **Prompt de guion:**
```
Arma un carrusel «lo mismo en 5 niveles» de [7] slides sobre [QUÉ SE MEJORA: un gancho, una bio, un precio dicho en voz alta].
Rubro del ejemplo: [RUBRO]. Punto de partida (nivel 1): [TEXTO BÁSICO].
Para cada nivel dame: nombre de lo que se agrega en 2-4 palabras · el texto reescrito (máximo 18 palabras),
  marcando entre ** la parte nueva · una nota de máximo 9 palabras que diga qué cambió para quien lo lee.
Cada nivel conserva lo ganado en el anterior. El tema no cambia nunca.
Portada: «El mismo [X], 5 niveles». Cierre: una línea de aprendizaje + «comenta [PALABRA] y te mando [REGALO]».
Sin cifras de vistas ni resultados inventados. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S48).

---

### G39 · Se ven iguales, no lo son (tres cosas, tres trabajos)
- **Mecánica:** M48 · **Soporte:** S49 tres tarjetas gemelas + una ficha por cosa, cada una con su color · **Motor:** A
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @sanjai.builds · **196.075 reproducciones** · 2.619 comentarios · es un video animado: aquí se lleva a láminas · https://www.instagram.com/p/DeEym5Ns7lb/
- **Anatomía:** 1) portada: «se ven iguales.» sobre tres tarjetas casi idénticas · 2) el giro: «no lo son» y, en una palabra, para qué sirve cada una · 3-5) una ficha por cosa con la MISMA estructura (para quién es, de qué habla, cómo sabes que funcionó) y el ejemplo concreto a la vista · penúltima: el resumen, una línea por cosa · cierre: comenta la palabra.
- **Por qué funciona:** nombra una confusión que la lectora ya tenía y se la ordena en tres cajones. La portada y el giro son dos láminas de pura curiosidad; las fichas gemelas hacen que comparar sea automático.
- **Error típico:** etiquetas abstractas sin mostrar la cosa: tres fotos iguales con una palabra encima no explican nada; cada ficha tiene que enseñar el ejemplo real. Más de tres cosas. Una estructura que cambia de ficha en ficha.
- **Prompt de guion:**
```
Arma un carrusel «se ven iguales, no lo son» de [7] slides para [MI CLIENTA IDEAL].
Las tres cosas que confunde: [A], [B] y [C] (ej. tres tipos de publicación, tres herramientas, tres servicios).
Portada: «Se ven iguales.» Slide 2: «No lo son.» + una palabra por cosa que diga su trabajo.
Slides 3-5: una ficha por cosa con las MISMAS tres líneas, máximo 9 palabras cada una:
  para quién es · de qué habla o qué hace · cómo sabes que funcionó.
  Y dime qué ejemplo concreto se ve en la slide (una publicación, una pantalla, un objeto): no vale una foto genérica.
Penúltima: resumen de una línea por cosa, con el mismo verbo al inicio.
Cierre: «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S49) · las capturas del ejemplo con `capturas-tutorial-formula100k`.

---

### G40 · Reto de N días (un ítem por lámina, título fijo)
- **Mecánica:** M49 · **Soporte:** S50 papel de color + una tarjeta al centro + marco ilustrado en portada y cierre · **Motor:** A
- **Origen:** sumada el 5-oct-2026 · **Referencia:** @fable · **7.944 likes** · 24 comentarios · 9 slides · https://www.instagram.com/p/DdmiXXqkSMW/
- **Anatomía:** 1) portada con marco: el nombre del reto y cuántos días dura · 2-N) el mismo título arriba en todas y UNA tarjeta al centro por día, con su imagen · cierre con marco: dónde está la lista completa + comenta la palabra.
- **Por qué funciona:** es coleccionable: cada lámina es una casilla que se puede tachar. El título repetido arriba funciona como sello, y la gente lo guarda para empezar «el lunes» y lo manda a la amiga con quien lo haría.
- **Error típico:** ponerle fechas o premios (envejece y se vuelve sorteo: el reto es atemporal y se empieza cuando quieras). Más de 9 días en un carrusel. Tarjetas sin imagen: lo que se colecciona es la portada de cada ítem.
- **Prompt de guion:**
```
Arma un carrusel «reto de [N] días» de [N+2] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Nombre del reto: dame 3 opciones de máximo 5 palabras.
Slides 2 a N+1: un día por slide: «Día [n]» + el nombre del ítem en máximo 4 palabras + qué imagen va en la tarjeta.
Ordena de lo más fácil a lo más retador.
Portada: el nombre + «[un ítem distinto cada día]». Cierre: dónde está la lista completa + «comenta [PALABRA] y te mando [REGALO]».
Sin fechas y sin premios: se empieza cuando quieras. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S50; el marco se dibuja con SVG o emojis de temporada).

---

## LAS FICHAS DE NOVIEMBRE (G41–G74, sumadas el 3-nov-2026 desde Top Carousels)

Salieron de la revisión de 146 outliers de Top Carousels: solo mecánicas que aparecen en 2+ cuentas distintas. Sumadas el 3-nov-2026.

### G41 · Tu equipo de IA por puestos (cada herramienta es un cargo)
- **Mecánica:** M50 · **Soporte:** S51 papel claro + organigrama de tarjetas + un puesto por lámina con el nombre subrayado en su color, la captura de lo que entrega y una tarjeta de terminal con 3 tareas · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @albert.olgaard · **17.172 likes** · 7.003 comentarios · 7 slides · https://www.instagram.com/p/DcnHxFDgv2y/
- **Anatomía:** 1) portada: el acto en una frase («No contraté a nadie. Armé un equipo de IA») + el organigrama: tú arriba como directora y debajo 3–4 tarjetas con el nombre de cada puesto y un verbo · 2-N) un puesto por lámina: rótulo «Puesto n · cargo» arriba, «[NOMBRE] + lo que hace» con el nombre subrayado en su color, la captura o el documento real de lo que entrega y una tarjeta de terminal con 3 tareas («> Caza referencias virales») · cierre: tu foto de directora + con cuántos puestos se empieza + comenta la palabra.
- **Por qué funciona:** convierte herramientas sueltas en algo que toda emprendedora entiende: un equipo con cargos. El organigrama de la portada es el índice (sabes cuántos puestos faltan) y la promesa es «tu equipo sin contratar». Cada puesto se guarda como receta y la gente comenta para pedir el suyo.
- **Error típico:** puestos sin entregable (si no hay captura de lo que hizo, es una lista de apps, no un equipo). Más de 5 puestos. Nombrar la herramienta o la mecánica técnica en vez del cargo («skill», «agente», «tokens»). Que el organigrama y las láminas no coincidan en nombres, colores u orden. Prometer que trabaja sola: la directora sigues siendo tú.
- **Prompt de guion:**
```
Arma un carrusel «mi equipo de IA por puestos» de [N+2] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Portada: el acto en máximo 8 palabras (dame 3 opciones, del tipo «No contraté a nadie. Armé un equipo») + el organigrama: yo como directora arriba y [N] puestos debajo (entre 3 y 5), cada uno con un nombre corto y un verbo.
Slides 2 a N+1: un puesto por slide: «Puesto [n] · [cargo]» + «[NOMBRE] [lo que hace]» en máximo 8 palabras + qué captura o documento real va al centro (lo que ese puesto me entrega) + 3 tareas de máximo 5 palabras cada una, con verbos que se pueden hacer.
Ordena los puestos en el orden en que trabajan (uno le pasa al otro).
Cierre: con cuántos puestos se empieza + «comenta [PALABRA] y te mando [REGALO]».
Nada de jerga técnica: si alguien que nunca usó IA no lo entiende, reescríbelo. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S51: organigrama y tarjetas en HTML + tu recorte del kit) · las capturas de lo que entrega cada puesto con `capturas-tutorial-formula100k`.

---

### G42 · Caso de marca famosa en lecciones (una revista que enseña con datos)
- **Mecánica:** M51 · **Soporte:** S52 maqueta de revista: cabecera con filete fino, antetítulo en versalitas, titular serif enorme, imagen ancha del caso y dos columnas (resumen en serif itálica + dato y «por qué importa») · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @camillemoore · **17.174 likes** · 286 comentarios · 8 slides · https://www.instagram.com/p/DcjbH6mlIuE/
- **Anatomía:** 1) portada: cabecera «Caso de marca» + el acto y el resultado en cifra en un titular serif («Gastó 4.500 dólares en un video y sumó 12.000 clientes en 48 horas») sobre la imagen del caso · 2-N) una lección por lámina: antetítulo «Lección n · idea», titular serif de 2 renglones con la frase del acto, imagen ancha, y abajo dos columnas: a la izquierda el resumen en serif itálica, a la derecha el dato con año y cifra y una línea «por qué importa» · cierre: el desenlace en cifra + comenta la palabra.
- **Por qué funciona:** se lee como una nota de revista de negocios: tiene autoridad prestada (una marca que todos conocen) y datos con año que se pueden comprobar. Cada lámina paga una lección aplicable, así que se guarda, y se comparte porque «mira lo que hizo esta marca» es fácil de mandar.
- **Error típico:** contar la historia sin lección (eso es una curiosidad, no un caso). Cifras sin fuente o copiadas de otro post sin verificar (busca la nota original). Más de 5 lecciones. Lecciones que solo sirven para una multinacional: cada «por qué importa» tiene que poder hacerlo una emprendedora con su celular. Usar fotos de la persona famosa: usa la imagen del producto, una captura de su contenido o tu propia foto en la lección.
- **Prompt de guion:**
```
Arma un carrusel «caso de marca en lecciones» de [N+2] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Marca o caso: [MARCA]. Usa SOLO datos públicos con fuente (nota de prensa, entrevista, informe) y dime la fuente de cada cifra. Si un dato no tiene fuente, no lo uses.
Portada: el acto + el resultado en cifra en máximo 14 palabras (dame 3 opciones).
Slides 2 a N+1: una lección por slide (entre 2 y 5): antetítulo «Lección [n] · [idea en 4 palabras]» + titular de máximo 8 palabras con lo que hizo la marca + un resumen de máximo 10 palabras + el dato con año y cifra en máximo 35 palabras + «por qué importa» en máximo 15 palabras, aplicado a una emprendedora como [MI CLIENTA IDEAL].
Cierre: el desenlace en cifra + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S52: maqueta de revista en HTML; la imagen del caso como tarjeta plana o captura real con `capturas-tutorial-formula100k`, y tus fotos del kit en las lecciones).

---

### G43 · Una cifra real por lámina sobre tu foto (cada deslizada paga un número)
- **Mecánica:** M52 · **Soporte:** S53 foto tuya a sangre + tarjeta plana tipo app con la cifra + rótulo enorme debajo · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @madlertravel · **8.746 likes** · 290 comentarios · 11 slides · https://www.instagram.com/p/DdrRQieE0ab/
- **Anatomía:** 1) portada: tu foto a sangre + la promesa en cifra en letra gruesa abajo («N cifras reales de…») · 2-N) UNA cifra por lámina: tu foto distinta a sangre, una tarjeta plana tipo app al centro (etiqueta chica + el número enorme) y, debajo, el rótulo de qué mide (2–3 palabras) con una línea chica de contexto · cierre: la última cifra (la más grande o la más tuya) + comenta la palabra.
- **Por qué funciona:** cada deslizada paga un premio concreto: un número. La tarjeta tipo app se lee como una captura de verdad (prueba, no opinión) y la foto real dice «esto me pasó a mí». La gente comenta para preguntar «¿cómo?» y lo guarda como referencia de lo posible.
- **Error típico:** inventar o redondear cifras (si no tienes el número con su fuente, no hay carrusel: usa minutos, piezas o pasos que sí puedes probar). Meter dos cifras en la misma lámina. Explicar el cómo en cada lámina (eso es G07): aquí el cómo va en el regalo. Fotos de banco o la misma foto en todas.
- **Prompt de guion:**
```
Arma un carrusel «una cifra real por lámina» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Usa SOLO estas cifras reales, con su fuente: [PEGA TUS CIFRAS]. Si no hay cifra con fuente, no la inventes: cámbiala por minutos, piezas o pasos que yo pueda probar.
Portada: la promesa en cifra en máximo 8 palabras (dame 3 opciones).
Slides 2 a N-1: UNA cifra por slide: etiqueta de la tarjeta (2–3 palabras, como la nombra la app) + el número + un rótulo de qué mide (máximo 3 palabras) + una línea de contexto de máximo 8 palabras. Dime qué foto mía va de fondo en cada una.
Ordena de la cifra más chica a la más grande.
Cierre: la última cifra + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S53: tus fotos del carrete a sangre + la tarjeta en HTML) · si la cifra sale de una app, la captura real con `capturas-tutorial-formula100k`.

---

### G44 · Mapa que se abre rama por rama (el índice es un árbol)
- **Mecánica:** M53 · **Soporte:** S54 papel claro + árbol de líneas finas en tinta + término subrayado a mano con un color por rama · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @reputeforge · **334.224 likes** · 436 comentarios · 9 slides · https://www.instagram.com/p/DPCEqJ3EiHj/
- **Anatomía:** 1) portada: «[Tu tema] es…» a la izquierda y una línea que se sale por el borde derecho (obliga a deslizar) · 2) el mapa: la línea llega a un nudo que se abre en 5–6 ramas, cada una con su término subrayado en su color · 3-N) una rama por lámina: número + término subrayado con el mismo color del mapa + definición de 2–3 líneas con un ejemplo, mucho aire alrededor · cierre: el mapa chico con todas las ramas + comenta la palabra.
- **Por qué funciona:** el mapa es el índice: en la lámina 2 ya sabes cuánto falta y qué viene, y el color de cada subrayado te dice en qué rama vas. Reduce un tema grande («marketing», «finanzas») a 6 palabras, y eso es lo que se guarda y se manda a quien está empezando.
- **Error típico:** más de 6 ramas (el árbol se vuelve una lista). Definiciones largas: cada rama cabe en 3 líneas. Cambiar el color o el orden de las ramas entre el mapa y su lámina. Ramas que no son del mismo nivel (mezclar un paso con una herramienta).
- **Prompt de guion:**
```
Arma un carrusel «mapa que se abre rama por rama» de [N+3] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Slide 1: «[TEMA] es…» en máximo 5 palabras (dame 3 opciones). Slide 2: el mapa con [N] ramas (entre 5 y 6), cada una de máximo 3 palabras y todas del mismo nivel, en el orden en que se hacen.
Slides 3 a N+2: una rama por slide: «[n]. [rama]» + la palabra que va subrayada + una definición de máximo 25 palabras que incluya un ejemplo concreto de mi nicho.
Cierre: el mapa completo en chico + «comenta [PALABRA] y te mando [REGALO]».
Nada de jerga sin explicar. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S54; el árbol y los subrayados a mano se dibujan con SVG).

---

### G45 · Hype vs. realidad en barras (dos barras por promesa y un veredicto)
- **Mecánica:** M54 · **Soporte:** S55 papel liso + dos barras lado a lado + tu recorte que reacciona en medio · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @artem.novitckii · **24.693 likes** · 5.320 comentarios · 5 slides · https://www.instagram.com/p/DbDiZ5OlHVe/ (la misma mecánica en @olli.rasmussen: https://www.instagram.com/p/DeZjFVZALGO/ y https://www.instagram.com/p/Ddj0z3UgNL9/)
- **Anatomía:** 1) portada: «[Tema]: Hype vs. Realidad» + una barra de muestra + el aviso «mi opinión, no es una medición» · 2-N) una herramienta o promesa por lámina, SIEMPRE en el mismo encuadre: arriba su nombre (o su logo real), al centro dos barras («lo que prometen» en rojo y «lo que entrega» en azul) con tu recorte en medio reaccionando, abajo un veredicto de 2 líneas · cierre: «¿cuál mido después?» + comenta la palabra.
- **Por qué funciona:** el gráfico hace la crítica antes de leer: la diferencia de altura se entiende en medio segundo. Como es una opinión con postura, la gente entra a comentar para darte la razón o para pelearte una barra, y eso empuja el alcance. El encuadre fijo vuelve la serie coleccionable.
- **Error típico:** ponerle porcentajes o puntajes como si fueran datos medidos (es tu opinión: dilo en la lámina y deja las barras sin números). Destrozar todo por igual: necesitas al menos una que SÍ cumple, o pierdes credibilidad. Cambiar el encuadre de una lámina a otra.
- **Prompt de guion:**
```
Arma un carrusel «Hype vs. Realidad» de [N+2] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Slides 2 a N+1: una promesa o herramienta de moda por slide: su nombre en máximo 5 palabras, qué tan alta va la barra de «lo que prometen» y la de «lo que entrega» (alta, media o baja, sin números) y un veredicto de máximo 2 líneas que explique la diferencia.
Al menos una tiene que salir bien parada.
Portada: «[TEMA]: Hype vs. Realidad» + «mi opinión, no es una medición».
Cierre: «¿cuál mido después?» + «comenta [PALABRA] y te mando [REGALO]». Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S55; barras planas en CSS, sin números ni brillos; tu recorte de tus recortes cambia de cara según el veredicto).

---

### G46 · Te armo tu plan en una nota del celular (como si tomara tu cuenta)
- **Mecánica:** M55 · **Soporte:** S56 tu foto de ambiente a sangre + captura plana de la app de Notas encima · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @tinnaloaizaofficial · **15.929 likes** · 408 comentarios · 5 slides · https://www.instagram.com/p/DcN6FzSGaqf/ (la misma mecánica en @andrewcodesmith: https://www.instagram.com/p/DVgkuY6jpJB/)
- **Anatomía:** 1) portada: «Así planearía tu [semana / ruta] si tomara tu cuenta» en serif grande sobre tu foto · 2) nota «El plan»: lo primero que harías y en qué partes divides el trabajo, con resaltados de color · 3) nota «Tu semana»: la lista con casillas, un día o paso por renglón · cierre: nota con lo que falta para empezar + «comenta [PALABRA]» seleccionado en amarillo, como texto marcado.
- **Por qué funciona:** se siente como un mensaje privado de una experta: la nota del celular es íntima y se ve hecha a mano, no diseñada. El «si tomara tu cuenta» hace que cada persona lo lea como SU plan, y una lista con casillas se guarda para cumplirla.
- **Error típico:** decorar la nota (la gracia es que parezca la app de verdad, plana y sin adornos). Poner más de 8 renglones por nota. Fotos de banco de fondo: van las tuyas, tranquilas, que no compitan con la nota. Fechar el plan: así envejece; escríbelo para cualquier semana.
- **Prompt de guion:**
```
Arma un carrusel «así planearía tu [semana de contenido] si tomara tu cuenta» de 4 slides para [MI CLIENTA IDEAL] sobre [TEMA].
Escríbelo como una nota del celular que le mandarías a ella: frases cortas, en segunda persona.
Slide 2 «El plan»: lo primero que tiene que tener claro + en qué 3 partes divides el trabajo, con una línea por parte.
Slide 3 «Tu semana»: de lunes a domingo, un renglón por día con qué publicar y para qué (atraer, nutrir o convertir). Sin fechas.
Cierre: lo que necesita para empezar + «comenta [PALABRA] y te mando [REGALO]».
Marca qué frases van resaltadas (máximo 1 por párrafo). Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S56; la nota se arma en HTML plano imitando la app de Notas, sobre fotos de tus fotos que no tapen tu cara).

---

### G47 · Detalles que solo nota quien sabe (cada lámina enseña tu criterio)
- **Mecánica:** M56 · **Soporte:** S57 foto o captura real a sangre, tranquila, + rótulo de 2–4 palabras en sans pesada clara encima · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @suprabha.bhandi · **10.710 likes** · 42 comentarios · 5 slides · https://www.instagram.com/p/Dd3uf8HDugF/
- **Anatomía:** 1) portada: tu foto a sangre + «Detalles que noto como [tu oficio] en [lo que miras]» en letra gruesa, con tu nombre chico arriba · 2-N) UN detalle de oficio por lámina: la foto o captura real que lo prueba ocupa la lámina (recortada en lo que importa) y encima un rótulo de 2–4 palabras, sin explicación larga · cierre: el último detalle + comenta la palabra.
- **Por qué funciona:** no enseña pasos, enseña CRITERIO: el detalle que la gente ve todos los días y no sabe nombrar. Quien lo lee siente que se lleva el ojo de una experta («ahora lo voy a notar en todos lados») y lo guarda para revisar lo suyo. La prueba es la imagen, no el texto: por eso cada rótulo es tan corto.
- **Error típico:** detalles obvios que cualquiera ya sabe (ahí no hay criterio). Rótulos largos que explican en vez de nombrar. Imágenes que no muestran el detalle (una foto bonita que no prueba nada) o íconos en vez de la captura real. Mezclar detalles de cosas distintas (perfil, reel y oferta en el mismo carrusel).
- **Prompt de guion:**
```
Arma un carrusel «detalles que solo nota quien sabe» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Portada: «Detalles que noto como [MI OFICIO] en [TEMA]» en máximo 10 palabras (dame 3 opciones).
Slides 2 a N: UN detalle por slide, que mi clienta ve todos los días pero no sabe nombrar. Para cada uno: un rótulo de 2 a 4 palabras + qué foto o captura real mía lo prueba y qué parte hay que recortar. Nada obvio y nada inventado: si no tengo la imagen que lo prueba, cambia el detalle.
Todos los detalles sobre la misma cosa ([TEMA]), del más fácil de ver al más fino.
Cierre: el último detalle + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S57: tus fotos del carrete y tus capturas a sangre, recortadas en el detalle) · capturas limpias con `capturas-tutorial-formula100k`.

---

---

### G48 · Anatomía con medidas (una parte por lámina, con su medida)
- **Mecánica:** M57 · **Soporte:** S58 papel liso o cuadriculado + la medida enorme en sans pesada + flechas y notas a mano que señalan la medida en el propio slide · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @redonadida · **15.673 likes** · 184 comentarios · 10 slides · https://www.instagram.com/p/DOsMdr3jvyp/
- **Anatomía:** 1) portada: «La anatomía de [lo que enseñas]» + un plano simple (la cosa dibujada en líneas, con sus partes numeradas) · 2-N) UNA parte por lámina: el nombre de la parte chico arriba, la MEDIDA enorme (un número con su unidad: px, palabras, segundos, pasos) y 1–2 líneas de por qué esa medida; una flecha a mano señala la medida aplicada en el mismo slide («esto mide 110 px») · cierre: la última parte + comenta la palabra.
- **Por qué funciona:** convierte un oficio difuso («haz buenos carruseles») en números que se pueden copiar y comprobar. La lectora lo guarda como plantilla para la próxima vez que se siente a crear: no tiene que entender teoría, tiene que respetar 3 medidas. Y el slide se demuestra a sí mismo: la medida que enseña es la que usa.
- **Error típico:** medidas inventadas o sin fuente («usa 37 px») o que no se pueden comprobar. Meter dos partes en una lámina. Explicar en párrafo en vez de dejar que el número mande. Que el propio slide rompa la medida que predica (una portada de 15 palabras que dice «máximo 7»).
- **Prompt de guion:**
```
Arma un carrusel «anatomía con medidas» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Portada: «La anatomía de [TEMA]» en máximo 8 palabras (dame 3 opciones) + las partes que vas a medir, numeradas.
Slides 2 a N: UNA parte por slide. Para cada una: el nombre de la parte (2–3 palabras), la medida exacta con su unidad (px, palabras, segundos, pasos) y 1–2 líneas de por qué. Solo medidas que yo uso de verdad o que se pueden comprobar; si no sabes la mía, pregúntame y no la inventes.
En cada slide, una nota a mano que señale la medida aplicada en ese mismo slide.
Cierre: la última parte + «comenta [PALABRA] y te mando [REGALO]». Planta [PALABRA] chica en el pie de los slides anteriores.
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S58: papel o cuadrícula del kit, medida en Inter Tight 900 y flechas a mano en Caveat).

---

### G49 · La frase que te dijeron + fotos que la desmienten (la prueba no se explica, se ve)
- **Mecánica:** M58 · **Soporte:** S59 portada con tu foto a sangre y la frase entre comillas chica al centro + «…ajá»; después, solo imágenes reales a gran tamaño, sin texto · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @suprabha.bhandi · **12.734 likes** · 22 comentarios · 10 slides · https://www.instagram.com/p/Dbf85Y5l1rh/
- **Anatomía:** 1) portada: tu foto a sangre, tranquila, y encima, chica y centrada, la frase que te dijeron (o que tu clienta ideal se repite) entre comillas + una respuesta de 1–2 palabras con sorna («…ajá», «…claro») · 2-N) UNA imagen real por lámina que desmiente la frase, grande y sin explicación (a lo sumo un número chico) · cierre: la última prueba + comenta la palabra.
- **Por qué funciona:** pone a la lectora del lado de quien tiene razón sin discutir: la frase es un prejuicio que ella también escuchó y las imágenes lo tumban solas. El silencio de las láminas obliga a mirar (más tiempo por slide) y el «…ajá» le da tono de complicidad, que es lo que se comenta y se comparte.
- **Error típico:** explicar cada foto (mata la gracia). Imágenes que no desmienten nada o que son de otra persona. Una frase que nadie dice de verdad (hombre de paja). Texto de la portada grande y gritón: aquí va chico y casi susurrado.
- **Prompt de guion:**
```
Arma un carrusel «la frase que te dijeron + fotos que la desmienten» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Portada: dame 5 frases reales que mi clienta ideal escucha o se repite sobre [TEMA] (entre comillas, máximo 10 palabras) + una respuesta de 1–2 palabras con sorna. Elige la más común y dime por qué.
Slides 2 a N: UNA imagen real mía por slide que desmiente la frase (mi trabajo, mi resultado, mi proceso). Dime qué imagen va en cada una y en qué orden, de la prueba más clara a la más fuerte. Sin texto en las imágenes; si una prueba necesita explicación, cámbiala. Nada inventado: si no tengo la imagen, no la pongas.
Cierre: la última prueba + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S59: tu foto del kit en la portada y tus piezas reales a gran tamaño sobre fondo oscuro de mesa).

---

### G50 · Informe en máquina de escribir (tesis + pruebas + tabla)
- **Mecánica:** M59 · **Soporte:** S60 hoja blanca de informe: titulares numerados en sans negra, cuerpo en letra de máquina de escribir, una tabla gris de comparación y una foto en blanco y negro · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @livmanish · **24.132 likes** · 888 comentarios · 6 slides · https://www.instagram.com/p/DYeF7rHk6WK/ (mismo molde: https://www.instagram.com/p/DY_lZ93k3By/, 11.647 likes)
- **Anatomía:** 1) portada: la TESIS en una línea tipo «pov: [creencia que se cae]» sobre hoja blanca + tu recorte en blanco y negro abajo a un lado · 2) «1. los números.»: el dato que sostiene la tesis en letra de máquina, centrado, con una foto en B/N · 3) «2. [A] vs. [B].»: una tabla gris de 3 columnas que compara lo que se mide, y una caja negra con la conclusión en una línea · 4) «3. la verdad incómoda.»: la frase que pica, en 2–4 renglones + comenta la palabra. Pie igual en todas: tu usuario a la izquierda y una flecha a la derecha.
- **Por qué funciona:** se lee como un informe y no como una opinión: numerado, con datos y con una tabla que la lectora puede revisar sola. La tesis polémica de la portada trae los comentarios (de acuerdo o en contra) y la tabla trae los guardados. La letra de máquina le da tono de «reporte serio» sin necesidad de diseño cargado.
- **Error típico:** una tesis sin datos (queda en opinión). Cifras sin fuente o redondeadas a conveniencia. Tablas con demasiadas filas o con celdas que dicen lo mismo. Poner el remate antes de la prueba. Llenar la hoja: aquí el blanco es parte del informe.
- **Prompt de guion:**
```
Arma un carrusel «informe en máquina de escribir» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Portada: la tesis en una línea que tumbe una creencia de mi clienta, estilo «pov: …» (dame 3 opciones, máximo 10 palabras).
Slide 2 «1. los números.»: los datos que la sostienen, SOLO cifras mías con fuente (dime de dónde sale cada una); si no tengo, pregúntame y no inventes.
Slide 3 «2. [A] vs. [B].»: una tabla de 3 columnas y 4–5 filas (lo que se mide · A · B) + una conclusión de una línea.
Slide 4 «3. la verdad incómoda.»: la frase que pica en 2–4 renglones cortos + «comenta [PALABRA] y te mando [REGALO]».
Todo en minúsculas, frases cortas. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S60: hoja blanca, Space Mono del kit para el cuerpo, Inter Tight 800 para los titulares y tu recorte en B/N).

---

### G51 · Adelanto de la carta en recortes (fotos + carta en papel)
- **Mecánica:** M60 · **Soporte:** S61 collage de 4 fotos tuyas + tarjeta del post en la portada; después la carta en papel claro sobre un color liso, con el nombre de la carta arriba y tu firma abajo · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @itshannahzhang · **6.181 likes** · 888 comentarios · 9 slides · https://www.instagram.com/p/DZBRvjVkme8/
- **Anatomía:** 1) portada: collage de 4 fotos tuyas a sangre y, encima, la tarjeta del post como se ve en la app de la carta (título, bajada, tu nombre con tu foto chica y los botones de reaccionar) · 2-N) un fragmento de la carta por lámina: papel claro sobre un color liso, el nombre de la carta arriba, un subtítulo en negrita y 2–4 párrafos cortos en serif, tu firma abajo · cierre: el primer paso de la carta + comenta la palabra y te mando el resto.
- **Por qué funciona:** se lee como una carta a una amiga, no como un carrusel: la primera persona y los detalles reales ganan la confianza, y cortar la carta justo cuando empieza la solución deja el vacío que se llena comentando. El collage de fotos de la portada le pone cara y vida a quien escribe antes de leer una sola línea.
- **Error típico:** párrafos largos que nadie lee en el celular (más de 4 por lámina). Contar la solución entera en el carrusel (ya no hay razón para comentar). Una historia sin números ni detalles que se puedan comprobar. Fotos de banco en el collage en vez de las tuyas.
- **Prompt de guion:**
```
Arma un carrusel «adelanto de la carta» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Portada: el título de la carta en máximo 14 palabras, con un resultado o una cifra real mía (dame 3 opciones) + una bajada de 1 línea + qué 4 fotos mías van en el collage.
Slides 2 a N-1: un fragmento por slide: un subtítulo en negrita + 2 a 4 párrafos cortos en primera persona, como si le escribiera a una amiga. Primero lo que pasó (con mis números reales), después lo que creí que era, y al final el giro. Nada inventado: si no tengo el dato, quítalo.
Cierre: el paso 1 de la solución en 2 líneas + «comenta [PALABRA] y te mando [REGALO]». No cuentes los demás pasos.
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S61: tus fotos del carrete en el collage, la carta en papel claro con cinta) · para escribir la carta con tu voz, `guionizacion-humanizada`.

---

### G52 · Cuaderno de trabajo para rellenar (un día por lámina, con casillas)
- **Mecánica:** M61 · **Soporte:** S62 papel claro liso + cabecera «Día n:» en caja con una línea que cruza la lámina + casillas, líneas y tablas vacías con un ejemplo en gris · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @matthgray · **7.544 likes** · 3.402 comentarios · 10 slides · https://www.instagram.com/p/DUqsNDLEdIG/
- **Anatomía:** 1) portada: una etiqueta en caja arriba («CUADERNO DE TRABAJO») y la promesa al centro, en sans gruesa + serif itálica, con el plazo entre paréntesis en el color de acento · 2-N) un día por lámina: cabecera «Día n: [tarea]» en caja con la línea que cruza, una pregunta grande en gris, y 1–3 bloques para rellenar (rótulo en mayúsculas con un triángulo de color + casillas, líneas o tabla), una frase corta abajo y el número de página · cierre: el último día + casillas para marcar lo hecho + comenta la palabra.
- **Por qué funciona:** no se lee, se USA: cada lámina es una hoja para completar, así que se guarda para hacerla con calma (y se le hace captura para llenarla en el celular). La cabecera repetida y el número de página le dan forma de cuaderno de verdad, y el plazo corto («en 3 días») baja el esfuerzo.
- **Error típico:** llenar las casillas con la respuesta (deja de ser un cuaderno y se vuelve una lista). Casillas sin ejemplo: quien empieza no sabe qué poner (va uno en gris en la primera casilla). Más de 3 bloques por lámina. Días que no siguen un orden (cada uno se apoya en el anterior). Ponerle fechas.
- **Prompt de guion:**
```
Arma un carrusel «cuaderno de trabajo» de [N+2] slides para [MI CLIENTA IDEAL] sobre [TEMA], para hacerlo en [N] días.
Portada: «[promesa en máximo 6 palabras]» + «(en [N] días)» (dame 3 opciones).
Slides 2 a N+1: un día por slide: «Día [n]: [tarea en máximo 4 palabras]» + una pregunta corta + 1 a 3 bloques para rellenar (rótulo en mayúsculas + casillas, líneas o tabla vacía) + un ejemplo corto en gris solo en la primera casilla + una frase de 1 línea abajo.
Cada día se apoya en el anterior, del más fácil al más difícil.
Cierre: el último día + 3 casillas para marcar lo que ya hizo + «comenta [PALABRA] y te mando [REGALO]».
Sin fechas. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S62: casillas y tablas en HTML, ejemplo en letra a mano gris) · para la versión imprimible, el mismo HTML a PDF.

---

### G53 · Tres niveles en filas fijas (la misma categoría en 3 niveles)
- **Mecánica:** M62 · **Soporte:** S63 tres franjas horizontales fijas de 3 tonos (clara, oscura, media), el nombre del nivel grande a la izquierda y lo que usa ese nivel a la derecha · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @classyboy.0 · **14.312 likes** · 275 comentarios · 5 slides · https://www.instagram.com/p/DTQb0J-CBIH/
- **Anatomía:** todas las láminas tienen el MISMO armado: 3 franjas iguales, cada una con su nivel (de menos a más) en letra grande a la izquierda y, a la derecha, la imagen de lo que usa o hace ese nivel. Cambia solo la categoría (una por lámina, con un rótulo chico arriba) · 1) la categoría más reconocible · 2-N) una categoría por lámina, siempre en los mismos 3 niveles · cierre: la categoría-giro, donde el nivel más alto queda VACÍO (no lo necesita) + comenta la palabra.
- **Por qué funciona:** se entiende sin leer: el ojo compara de arriba abajo y en un segundo se ubica en un nivel. Eso provoca el «yo soy la de arriba» que se comenta y se comparte con la amiga. El cierre vacío es el remate: el nivel alto se define por lo que dejó de usar.
- **Error típico:** cambiar los niveles o el orden de las franjas entre láminas (se rompe la comparación). Poner texto largo en vez de la imagen de lo que usa cada nivel. Niveles que se burlan de quien empieza (tiene que dar ganas de subir, no vergüenza). Terminar sin el giro.
- **Prompt de guion:**
```
Arma un carrusel «tres niveles» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Los 3 niveles (de menos a más), en 1 palabra cada uno, iguales en todas las slides: dame 3 opciones de trío.
Slides 1 a N-1: una categoría por slide (rótulo de 1–2 palabras) y, para cada nivel, qué usa o qué hace en esa categoría + qué imagen real o captura lo muestra. Empieza por la categoría que mi clienta reconoce más rápido.
Cierre: una categoría-giro en la que el nivel más alto queda vacío porque ya no lo necesita + «comenta [PALABRA] y te mando [REGALO]».
Nada de burlarse del primer nivel. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S63: 3 franjas fijas; a la derecha capturas o mockups planos de la app de verdad, sin íconos).

---

### G54 · Consejo y fotograma que lo prueba (cada consejo trae la captura de tu video que lo muestra)
- **Mecánica:** M63 · **Soporte:** S64 fondo liso + título en serif grande + 1–3 fotogramas verticales de tu video en tarjetas redondeadas · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @connornewell__ · **1.454 likes** · 917 comentarios · 10 slides · https://www.instagram.com/p/Dd7RgzVEpK8/
- **Anatomía:** 1) portada: un fotograma tuyo a sangre + «Cómo [hacer el video] con [lo que usas]» en serif grande · 2) opcional: el resumen en 5–6 viñetas cortas · 3-N) UN consejo por lámina: título de 2–4 palabras + 1–2 líneas que dicen qué hacer + de 1 a 3 fotogramas de TU video que muestran ese consejo hecho · cierre: el último consejo + comenta la palabra.
- **Por qué funciona:** el consejo deja de ser opinión: el fotograma es la prueba de que tú lo haces y de cómo se ve hecho. Quien lo lee puede copiarlo mirando la imagen, por eso lo guarda, y la imagen real le dice «esta persona sí graba», que es lo que la hace seguirte.
- **Error típico:** fotogramas que no muestran el consejo (una cara bonita que no prueba nada). Usar capturas de videos de otros. Consejos largos que se leen como un artículo. Mezclar temas (grabar, editar y publicar en el mismo carrusel). Fotogramas con subtítulos o textos a medio cortar.
- **Prompt de guion:**
```
Arma un carrusel «consejo y fotograma que lo prueba» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Portada: «Cómo [hacer X] con [lo que uso]» o «Lo que tiene [un X que funciona]» en máximo 8 palabras (dame 3 opciones).
Slides 2 a N: UN consejo por slide: un título de 2 a 4 palabras + 1 o 2 líneas con lo que hay que hacer + qué fotograma de MIS videos lo prueba (el segundo exacto o la escena). Si no tengo el fotograma que lo muestra, cambia el consejo.
Del consejo más fácil al más fino, todos sobre [TEMA].
Cierre: el último consejo + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S64: fotogramas sacados de tus videos con ffmpeg, en tarjetas 9:16) · si el fotograma lleva subtítulos que estorban, elige otro segundo o recórtalo.

---

### G55 · La búsqueda exacta y lo que trae (la palabra que escribes en el buscador + los resultados reales)
- **Mecánica:** M64 · **Soporte:** S65 barra de búsqueda con lupa arriba + cuadrícula de resultados reales debajo · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @sumincreates · **35.736 likes** · 22 comentarios · 6 slides · https://www.instagram.com/p/DV58MT9Dwhw/
- **Anatomía:** 1) portada: tu foto o una imagen del estilo + «Busca esto en [buscador]» y la promesa (qué consigues) · 2-N) UNA búsqueda por lámina: la barra con la lupa y la palabra EXACTA (en el idioma en que funciona) + 4 a 6 resultados reales de esa búsqueda + 1 línea con para qué sirve · cierre: la última búsqueda + comenta la palabra.
- **Por qué funciona:** es un atajo que se usa en 10 segundos: copias la palabra, la pegas y te sale lo mismo. Los resultados de verdad prueban que la palabra sirve, así que la gente guarda el carrusel como lista de búsquedas y se lo manda a la amiga que hace contenido.
- **Error típico:** palabras genéricas que traen de todo («aesthetic», «fondos bonitos»). Resultados armados o generados que no salen de esa búsqueda. Resultados con caras de otras personas o marcas visibles. Traducir la palabra cuando el buscador funciona mejor en inglés (se pone tal cual y se explica en español). Más de 6 resultados por lámina.
- **Prompt de guion:**
```
Arma un carrusel «la búsqueda exacta y lo que trae» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Buscador: [Pinterest / Google / el que uses].
Portada: «Busca esto en [buscador]» + lo que consigue en máximo 8 palabras (dame 3 opciones).
Slides 2 a N: UNA búsqueda por slide: la palabra exacta para escribir (en el idioma en que funciona mejor) + para qué sirve en 1 línea de máximo 6 palabras. Yo hago la búsqueda y pongo 4 a 6 resultados reales: si una palabra no trae buenos resultados, cámbiala.
Del uso más básico al más específico, todos sobre [TEMA].
Cierre: la última búsqueda + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S65: la barra se dibuja en HTML y los resultados son capturas reales de la búsqueda, sin caras de otras personas ni marcas).

---

### G56 · La paleta que sale de un objeto (los colores sacados de una foto real, con su código)
- **Mecánica:** M65 · **Soporte:** S66 papel liso claro + 2–3 manchas de color planas arriba con su código + la foto del objeto debajo · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @reynardlowell · **43.139 likes** · 1.392 comentarios · 11 slides · https://www.instagram.com/p/DeKVaEMmHBw/
- **Anatomía:** 1) portada: una foto con colores fuertes a sangre + «La paleta de [lo tuyo] está en [de dónde sale]» · 2-N) UN objeto por lámina: arriba 2 o 3 manchas de color planas con su código (#hex) y de qué parte salen, abajo la foto real del objeto · cierre: la última paleta + comenta la palabra.
- **Por qué funciona:** convierte algo cotidiano en una decisión de marca lista para usar: el código se copia y se pega en Canva o en la IA. Ver de dónde sale cada color hace que la gente mire su propio carrete con otros ojos, lo guarda para su próxima pieza y comenta su foto.
- **Error típico:** colores inventados que no salen de la foto (el código se mide en la foto). Manchas con brillo o degradado. Fotos de bancos de imágenes o de otras personas en vez de las tuyas. Más de 3 colores por lámina. Poner la foto chica y la paleta sin decir de qué parte sale.
- **Prompt de guion:**
```
Arma un carrusel «la paleta que sale de un objeto» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Portada: «La paleta de [tu marca / tu contenido] está en [tu carrete / tu casa]» en máximo 9 palabras (dame 3 opciones).
Slides 2 a N: UNA foto mía por slide: qué foto, qué 3 colores saco de ella (de qué parte exacta) y un nombre corto para la paleta (ej.: «gris, madera y crema»). Yo mido el código de cada color en la foto: no inventes códigos.
Ordena de la paleta más tranquila a la más fuerte.
Cierre: la última paleta + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S66: manchas planas con border-radius irregular, código en mono; el hex se mide en la foto con un cuentagotas o con canvas, promediando una zona chica).

---

### G57 · Historia en grabados (una escena por lámina hasta la lección)
- **Mecánica:** M66 · **Soporte:** S67 papel claro + texto corto centrado arriba + un grabado a línea (rayado, cruzado, punteado) en un cuadro con filete fino + pie en serif itálica · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @sahilbloom · **114.232 likes** · 462 comentarios · 14 slides · https://www.instagram.com/p/DVTcOfEjmum/ · también @jasonrewired_ · 21.716 likes · 54 comentarios · 14 slides · https://www.instagram.com/p/DeIedMcE4kJ/
- **Anatomía:** 1) portada: el nombre de la historia en letra enorme + una bajada con la promesa («por qué…») + un grabado grande de la escena clave, sin marco · 2-N) UNA escena por lámina: arriba 1 o 2 frases de la historia (quién, cuándo, qué pasó), al centro el grabado de ese momento en un cuadro con filete, abajo la frase que empuja a la siguiente · cierre: el desenlace (con su cifra solo si la fuente la da) + la lección en una frase + comenta la palabra. Sirve igual para la historia de una marca famosa, la de una repostera que empezó en su cocina o la de una clienta de una coach, siempre que sea real.
- **Por qué funciona:** se lee como un libro ilustrado: cada lámina deja la historia a medias y el grabado hace que se sienta antigua y verdadera, así que nadie se va antes del final. La lección llega cuando ya te importa el desenlace, y la gente lo guarda y lo manda «para que veas esto».
- **Error típico:** historias inventadas o «de internet» sin fuente (tiene que ser real y verificable: cita de dónde salen la fecha y la cifra). Usar una cifra que dijo la propia marca como si fuera un dato auditado. Meter la lección en la portada o a la mitad. Más de 2 frases por lámina. Grabados de caras de personas famosas: dibuja objetos, lugares y manos. Ilustraciones de colores o en 3D en vez de línea de grabado.
- **Prompt de guion:**
```
Arma un carrusel «historia en grabados» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Historia: un caso REAL y verificable de una marca o persona que vendió gracias a su contenido (de mi rubro, [MI RUBRO], o de otro). Dime la fuente de cada fecha y cada cifra; si un dato no tiene fuente, no lo uses. Si la historia es mía o de una clienta mía, usa solo cifras que yo te dé.
Portada: el nombre de la historia en máximo 5 palabras (dame 3 opciones) + una bajada «Por qué [lección en positivo]» en máximo 9 palabras.
Slides 2 a N-1: UNA escena por slide, en orden: 1 o 2 frases de máximo 25 palabras en total + qué se ve en el grabado (objetos y lugar, sin caras de famosos) + un pie de máximo 12 palabras que deje la escena a medias.
Cierre: el desenlace con su fecha (y su cifra solo si tiene fuente) + la lección en máximo 12 palabras + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S67: el grabado se dibuja en SVG con patrones de rayado, cruzado y punteado y un leve temblor de trazo con feTurbulence; o se genera como «engraving, black ink on white» y se pone sobre el papel).

---

### G58 · Tour de una sola herramienta (una pantalla por lámina, con su para qué)
- **Mecánica:** M67 · **Soporte:** S68 portada con tu foto usando la herramienta y la analogía en letra enorme + láminas de papel liso con el nombre de la función arriba y la captura real de esa pantalla en un marco de dispositivo · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @theedgarr · **15.902 likes** · 39 comentarios · 6 slides · https://www.instagram.com/p/DY5JAb3FWXk/ · también @digibutterflyplanners · 13.422 likes · 65 comentarios · 5 slides · https://www.instagram.com/p/DdrzojXkTPh/
- **Anatomía:** 1) portada: tu foto con la herramienta a la vista + «te muestro el [algo que todos conocen] de [lo tuyo]» (la analogía en letra enorme) · 2-N) UNA pantalla por lámina: arriba qué haces ahí en una frase, al centro la captura real de esa pantalla, abajo «para qué» en una línea · cierre: la última pantalla + comenta la palabra. Sirve para cualquier herramienta que uses de verdad: la agenda de citas de una fotógrafa, el sistema de pedidos de una repostera, la app de seguimiento de una coach.
- **Por qué funciona:** la analogía explica la herramienta en dos palabras («el GPS de», «el Duolingo de») y cada lámina es una pantalla que la gente reconoce: se siente como ver la app por dentro antes de bajarla. Como cada captura trae su para qué, se guarda para configurarla después y se manda a quien la necesita.
- **Error típico:** inventar pantallas o usar mockups de la app que no son los reales. Más de una función por lámina. Capturas tan chicas que no se leen. Decir solo qué hace el botón y no para qué te sirve. Una analogía que necesita explicación. Mostrar precios o créditos en la captura sin querer.
- **Prompt de guion:**
```
Arma un carrusel «tour de una sola herramienta» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Herramienta: [HERRAMIENTA] (la que yo uso de verdad; yo saco las capturas).
Portada: «te muestro el [algo que todos conocen] de [lo tuyo]» en máximo 8 palabras (dame 3 analogías distintas) + qué foto mía va (usando la herramienta).
Slides 2 a N: UNA pantalla por slide, en el orden en que se usa: qué captura saco + qué haces ahí en máximo 7 palabras + «para qué» en máximo 18 palabras, dicho como resultado para [MI CLIENTA IDEAL].
Cierre: la última pantalla + «comenta [PALABRA] y te mando [REGALO]».
No inventes funciones: usa solo lo que se ve en mis capturas. Si mencionas un resultado, usa solo cifras que yo te dé. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S68: la captura va recortada en un marco oscuro de esquinas redondas con `overflow:hidden`; las capturas se sacan de la app real, con el atajo de captura del celular o de la compu, y se recortan sin redibujarlas).

---

### G59 · Pares que combinan (una dupla por lámina: dos imágenes reales, una arriba y otra abajo, con su nombre)
- **Mecánica:** M68 · **Soporte:** S69 lámina partida en dos fotos reales a sangre (arriba / abajo), cada una con su nombre en serif mayúscula + franja de papel en la costura con por qué combinan · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @chef.marykh · **81.270 likes** · 155 comentarios · 8 slides · https://www.instagram.com/p/DbC7hAuERJB/ · y @matterlore · **10.302 likes** · 48 comentarios · 10 slides · https://www.instagram.com/p/Dc9A2AuCgUP/
- **Anatomía:** 1) portada: la primera dupla + el nombre de la serie («Duplas que [venden / funcionan]») en una franja de papel entre las dos fotos · 2-N) UNA dupla por lámina: arriba una imagen, abajo la que combina con ella, cada una con su nombre corto y, en la costura, una línea a mano con por qué juntas funcionan (ej.: una repostera, «TUS MANOS» + «TU PASTEL»; una coach, «TU SESIÓN» + «SU MENSAJE»; una fotógrafa, «TU CÁMARA» + «TU GALERÍA») · cierre: la última dupla + comenta la palabra.
- **Por qué funciona:** el par se entiende en medio segundo y da ganas de decir «esa no la había pensado». Cada lámina es una receta corta que se copia tal cual, la serie se puede seguir con «parte 2» y la gente comenta cuál dupla le falta o cuál probaría primero.
- **Error típico:** duplas que no se explican solas (si hay que leer un párrafo para entender por qué combinan, no es par). Nombres largos encima de la foto. Imágenes de banco o íconos en vez de tus fotos, tu producto y las pantallas reales de lo que nombras. Más de una dupla por lámina.
- **Prompt de guion:**
```
Arma un carrusel «pares que combinan» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Nombre de la serie: dame 3 opciones de máximo 4 palabras (ej.: «Duplas que venden»).
Slides 1 a N: UNA dupla por slide: nombre de arriba y nombre de abajo (máximo 3 palabras cada uno, empiezan con «tu»), qué foto mía, de mi producto o qué captura real va en cada mitad, y una línea de máximo 8 palabras con por qué juntas funcionan.
Ordena de la dupla más fácil de copiar hoy a la más estratégica.
La portada lleva la primera dupla + el nombre de la serie. Cierre: la última dupla + «comenta [PALABRA] y te mando [REGALO]».
Nada de imágenes de banco: si una mitad es una pantalla (tu página, un mensaje, tu agenda), es la captura de verdad. Usa solo cifras que yo te dé; si no tienes una, no la pongas. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S69: dos `.mitad` con object-fit cover, nombre en Instrument Serif mayúscula sobre una caja plana tinta con borde papel, costura de papel de 70 px con la línea en Caveat).

---

### G60 · Piedra, papel o tijera (el error pierde, la decisión gana; la misma foto en todas)
- **Mecánica:** M69 · **Soporte:** S70 la MISMA foto en todas las láminas (dos manos enfrentadas sobre una pared lisa, tijera a la izquierda y piedra a la derecha, con su sombra) + un rótulo serif encima de cada mano · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @savvy_stacey · **3.922 likes** · 42 comentarios · 5 slides · https://www.instagram.com/p/Ddtz9nBkalk/
- **Anatomía:** 1) portada: la foto de las dos manos + «Piedra, papel o tijera» y de qué va (ej.: «versión: contenido que vende») + la primera ronda · 2-N) la MISMA foto, idéntica, y solo cambian los dos rótulos: sobre la tijera el error común, sobre la piedra la decisión que le gana (ej.: una repostera, «Hornear sin pedidos confirmados» / «Abrir pedidos y luego hornear»; una coach, «Regalar sesiones para que te conozcan» / «Cobrar desde la primera sesión»; una fotógrafa, «Mostrar solo fotos terminadas» / «Mostrar cómo dirige la sesión») · cierre: la última ronda + comenta la palabra.
- **Por qué funciona:** la piedra siempre le gana a la tijera, así que la foto da el veredicto sin explicar nada. Como la imagen no cambia, el ojo va directo a los rótulos y cada pasada se lee en un segundo. La gente se reconoce en la tijera, lo guarda y lo manda a la amiga que «hace exactamente eso».
- **Error típico:** cambiar la foto o la posición de las manos entre láminas (se pierde el juego). Rótulos largos que tapan las manos. Poner el error sobre la piedra (el que pierde es siempre la tijera). Usarlo para consejos de salud o de finanzas personales. Errores que nadie comete, puestos solo para quedar bien.
- **Prompt de guion:**
```
Arma un carrusel «piedra, papel o tijera» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Portada: «Piedra, papel o tijera» + «versión: [tu tema]» en máximo 6 palabras.
Slides 1 a N: UNA ronda por slide: en TIJERA el error que tu clienta comete hoy y en PIEDRA la decisión que le gana, cada uno en máximo 7 palabras, con un verbo al inicio.
Que cada error sea algo que de verdad hace (si no se reconoce, no comenta).
Ordena del error más común al más caro.
Cierre: la última ronda + «comenta [PALABRA] y te mando [REGALO]».
Usa solo cifras que yo te dé; si no tienes una, no la pongas.
La foto es la misma en todas: solo cambian los dos rótulos. Nada de salud ni de finanzas personales. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S70: papel liso, las dos manos (tu foto recortada en PNG o, mientras tanto, un dibujo de línea en SVG) en la misma posición en todas las slides, sombra con drop-shadow desplazado hacia abajo; rótulos en Instrument Serif con la etiqueta «TIJERA · PIERDE» / «PIEDRA · GANA» en Space Mono).

---

### G61 · Tus ideas como videos de YouTube (una tarjeta de video por lámina)
- **Mecánica:** M70 · **Soporte:** S71 tarjeta de video plana a sangre: foto arriba con barra de avance, título, vistas, canal con botón, botones y un comentario fijado · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @thejosephplacido · **174.463 likes** · 277 comentarios · 4 slides · https://www.instagram.com/p/DbtluypE9IX/ (mismo molde: https://www.instagram.com/p/Dc8fjmICAkM/, 243.528 likes)
- **Anatomía:** 1) portada = el primer «video»: tu foto arriba, la barra de avance a un tercio y el título en primera persona con el resultado (el acto + lo que pasó) · 2-N) un «video» por lámina, en orden: misma tarjeta, otra foto, otro título y la barra que avanza; abajo un comentario fijado tuyo con la lección en una frase · cierre: el «video» que falta («el próximo es el tuyo»), con 0 vistas y el comentario fijado que dice «comenta [PALABRA]».
- **Por qué funciona:** el ojo ya sabe leer una tarjeta de video: título que promete, vistas que prueban y un comentario que remata. Cada momento de tu recorrido se vuelve un episodio que da ganas de «abrir», y la barra que avanza de lámina en lámina hace sentir que la serie se termina al final. El comentario fijado es el lugar natural para la lección y para el CTA.
- **Error típico:** inventar vistas o comentarios de terceros (las cifras son tuyas y reales; el comentario es TUYO, fijado). Copiar el logo de la plataforma o su rojo exacto. Títulos que describen en vez de contar el acto («Mi video de tortas» en vez de «Mostré cómo decoro una torta por dentro y me pidieron 3 para el fin de semana»; «Mi sesión de coaching» en vez de «Conté el error que me costó una clienta y me escribieron para contarme el suyo»). Cambiar el molde entre láminas: la tarjeta es idéntica, solo cambian foto, título, cifras y comentario.
- **Prompt de guion:**
```
Arma un carrusel «tus ideas como videos de YouTube» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Cada slide es UNA tarjeta de video: título en primera persona (máximo 14 palabras: el acto + lo que pasó, ej.: «Mostré cómo preparo una sesión de fotos por dentro y [lo que pasó de verdad]»), la línea de vistas y un comentario fijado mío con la lección en una frase.
Usa SOLO cifras reales que yo te dé (vistas, comentarios, seguidores, ventas); si no hay cifra, pon «reel de Instagram» sin número. No inventes comentarios de otras personas.
Ordena los «videos» como un recorrido: del primero al más reciente.
Dime qué foto mía va arriba en cada slide.
Cierre: «El próximo video es [lo de mi clienta ideal]», 0 vistas, y en el comentario fijado «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S71: tarjeta plana sin brillos, foto a sangre arriba con `object-fit:cover`, barra de avance en el acento de tu marca que crece de lámina en lámina, íconos de botones en SVG de línea, sin logo de la plataforma).

---

### G62 · Tu anécdota en viñetas de cómic (frase-lección + viñetas hasta la moraleja)
- **Mecánica:** M71 · **Soporte:** S72 portada con la frase-lección en grande y tu personaje dibujado + láminas de viñetas con marco negro, textos de narrador y globos · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @thetinywisdom · **66.957 likes** · 278 comentarios · 14 slides · https://www.instagram.com/p/DTfSUAtCem6/ (mismo molde: https://www.instagram.com/p/DeW6BKtCSPp/, 39.909 likes)
- **Anatomía:** 1) portada: la frase-lección en letra enorme (la moraleja dicha como verdad incómoda) + tu personaje dibujado haciendo lo que la frase critica · 2-N) tu anécdota real en viñetas: 3 a 6 por lámina, con cajas de narrador («Por mucho tiempo…», «Hasta que…», «Entonces…») y globos de diálogo o de pensamiento; una lámina para el problema, otra para el giro · cierre: la viñeta de lo que haces ahora + la moraleja en grande + comenta la palabra.
- **Por qué funciona:** el cómic baja la guardia: se lee como entretenimiento y no como consejo. La portada promete una lección y las viñetas la ganan con una historia que la gente reconoce como suya («yo también hago eso»), por eso la comentan y la mandan. Las cajas de narrador le dan ritmo de historia (antes, quiebre, después) sin tener que escribir párrafos.
- **Error típico:** una anécdota inventada o «de un amigo» (tiene que ser tuya y real, con su cifra si la tiene: la repostera que horneaba todo lo que le pedían, la coach que regalaba sesiones, la fotógrafa que cobraba por hora). Viñetas llenas de texto: cada una dice una sola cosa. Dibujar caras de famosos o de gente real que no eres tú. Soltar la moraleja al principio y en el cierre con palabras distintas: es la misma frase, la portada la plantea y el cierre la confirma.
- **Prompt de guion:**
```
Arma un carrusel «mi anécdota en viñetas» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Portada: la frase-lección en máximo 7 palabras, dicha como verdad incómoda (dame 3 opciones) + qué hago yo dibujada en la portada.
Slides 2 a N-1: mi anécdota REAL en viñetas, de 3 a 6 por slide. Por cada viñeta: texto de narrador o globo (máximo 14 palabras) + qué se ve dibujado. Orden: cómo lo hacía antes → el momento en que me di cuenta (con la cifra real si la hay) → qué cambié.
Usa solo cifras que yo te dé: si no te di una cifra, cuéntalo sin número.
Cierre: una viñeta de lo que hago ahora + la moraleja en grande (la misma idea de la portada) + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S72: viñetas con borde negro de 5 px, personaje dibujado en SVG de línea simple, plano y sin brillos, con la ropa en el acento de tu marca; textos en Caveat; la portada con la frase en Inter Tight 900 + Instrument Serif itálica).

---

### G63 · La misma frase, dos lecturas (arriba y abajo, dos imágenes que la cambian)
- **Mecánica:** M72 · **Soporte:** S73 lámina partida en dos mitades a sangre, una foto en cada una + la MISMA frase encima de las dos · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @victorianpoetry · **783.137 likes** · 6.642 comentarios · 7 slides · https://www.instagram.com/p/DdsZXLtDalO/
- **Anatomía:** 1) portada: ya es el primer par, con la frase más reconocible de tu clienta repetida arriba y abajo, cada mitad con su foto · 2-N) UNA frase por lámina: arriba la lectura que la hunde (foto que pesa), abajo la lectura que la suelta (foto que respira), con las mismas palabras exactas (ej.: una repostera, «Me dijeron que es caro.» → «…y bajé mi precio» / «…no era mi clienta»; una coach, «Nadie me ve.» → «…y me escondo» / «…y pruebo sin miedo»; una fotógrafa, «Publiqué y nadie compró.» → «…entonces no sirvo» / «…ya sé qué no repetir») · cierre: el último par en dos mitades más bajas + «¿cuál de las dos te dices tú?» + comenta la palabra.
- **Por qué funciona:** nadie lee una frase sola: la lee con lo que tiene delante. Ver la misma frase cambiar de sentido con solo cambiar la imagen hace que tu clienta se reconozca en la de arriba y quiera ser la de abajo, sin que nadie le dé un sermón. Se comparte porque cada lámina sirve como mensaje para la amiga que está en la de arriba, y se comenta con «yo soy la de arriba».
- **Error típico:** cambiar una palabra entre las dos mitades (si la frase no es idéntica, se pierde el truco). Fotos que no cuentan nada y dejan todo el peso en el texto. Frases de autoayuda que no tienen que ver con lo que vendes. Explicar la lección con un párrafo: como mucho un pie de 3–5 palabras por mitad.
- **Prompt de guion:**
```
Arma un carrusel «la misma frase, dos lecturas» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Las fotos que tengo: [LISTA DE MIS FOTOS].
Dame [N] frases cortas (de 2 a 5 palabras) que mi clienta se dice cuando intenta [LO QUE MI CLIENTA QUIERE LOGRAR]; tienen que poder leerse como derrota y como libertad sin cambiar ni una palabra.
Por cada frase: cuál de mis fotos va arriba (la lectura que pesa) y cuál abajo (la que respira), y un pie de máximo 5 palabras para cada mitad que empiece con «…».
Ordena de la frase más común a la más íntima. La primera va en la portada.
Cierre: el último par + «¿Cuál de las dos te dices tú?» + «comenta [PALABRA] y te mando [REGALO]».
Usa solo cifras que yo te dé. Tutea. Nada de frases de autoayuda genéricas.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S73: dos `div` de 671 px con la foto a sangre y una raya de papel de 8 px entre ellas; la frase en una etiqueta de papel plana, idéntica en las dos mitades; el pie en un papelito blanco, en el acento de tu marca arriba y en tinta abajo).

---

### G64 · Carta «no quiero / sí quiero» (cada lámina aclara un malentendido)
- **Mecánica:** M73 · **Soporte:** S74 una foto real de tu lugar o tu producto de fondo (algo oscurecida) + una hoja de carta al centro con cinta y una polaroid con lo que nombra la lámina · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @victoriamiretti · **8.413 likes** · 83 comentarios · 15 slides · https://www.instagram.com/p/DcctsFhjVrE/
- **Anatomía:** 1) portada: «Confesiones de [quién] a [quién]», con las dos partes resaltadas (ej.: de la novia a su fotógrafa; de la paciente a su nutricionista; de la clienta a la repostera que no se atreve a venderle) · 2-N) UN malentendido por lámina: en negrita «No quiero [lo que la otra persona teme]» y debajo, en otra letra, «Solo quiero [lo que de verdad busco]» con el porqué en 1 o 2 frases · cierre: la última confesión firmada + comenta la palabra.
- **Por qué funciona:** pone en palabras lo que la otra parte nunca dice en voz alta. Si la carta es de tu clienta a ti, le quita a quien te lee el miedo a vender (o a comprar) con la voz de la otra parte: «no me molesta que me vendas, me molesta no entender qué gano». Se guarda para releerla antes de publicar y se comenta con «esto me pasa».
- **Error típico:** que el «no quiero» sea un reproche y no un miedo real de la otra parte. Párrafos largos de 6 líneas por lámina (máximo 2 frases debajo). Presentarla como testimonio real de una clienta con nombre: es una carta en su voz, no una cita. Mezclar dos malentendidos en la misma lámina.
- **Prompt de guion:**
```
Arma un carrusel «carta: no quiero / sí quiero» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Lo que mis clientas me dicen o me preguntan: [SUS DUDAS Y QUEJAS REALES].
Portada: «Confesiones de [quién habla] a [quién la lee]» en máximo 12 palabras (dame 3 opciones; ej.: de la novia a su fotógrafa, de la paciente a su nutricionista).
Slides 2 a N: un malentendido por slide: «No quiero [lo que [MI CLIENTA IDEAL] cree que molesta]» en máximo 10 palabras + «Solo quiero [lo que de verdad se busca]» con el porqué en 1 o 2 frases.
Ordena del malentendido más común al más íntimo. Es una carta en su voz, no un testimonio: sin nombres. Usa solo cifras que yo te dé.
Cierre: la última confesión firmada («— [quién habla]») + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S74: foto real de fondo, hoja blanca con renglones suaves y cinta en el acento de tu marca al centro, y una polaroid con tu foto; «No quiero» en sans 900, «Solo quiero» en serif itálica con la parte clave en negrita; firma a mano en el acento).

---

### G65 · Tu video en fotogramas subtitulados (dos cuadros por lámina que, leídos en orden, cuentan tu reflexión completa)
- **Mecánica:** M74 · **Soporte:** S75 dos fotogramas de tu propio video hablando a cámara, uno sobre otro a lo ancho, cada uno con su subtítulo en serif blanca abajo · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @wethinkdeeply · **110.394 likes** · 233 comentarios · 6 slides · https://www.instagram.com/p/Db3OOXWDXbw/ · también @jasonrewired_ · 18.585 likes · 86 comentarios · 11 slides · https://www.instagram.com/p/DaT3M7Ak-tj/ · y @the_female_lead · 26.094 likes · 63 comentarios · 3 slides · https://www.instagram.com/p/DeND1i4DCE9/
- **Anatomía:** 1) portada: los dos primeros fotogramas; arriba la frase que engancha («Si te tiembla la voz al empezar a hablar,») y abajo su remate corto («tranquila: a todas nos tiembla.») · 2-N) cada lámina sigue la frase: dos cuadros del MISMO video (mismo encuadre, solo cambian el gesto y las manos) y cada uno con su pedazo de subtítulo; una idea por lámina, partida en dos medias frases que se leen de corrido · cierre: el remate de la reflexión arriba y abajo, dicho por ti, «Comenta [PALABRA] y te mando [REGALO]». Las palabras clave van en el color de tu marca; el resto, blanco.
- **Por qué funciona:** se lee como un reel pero se consume a tu ritmo: la gente ve tu cara, tu gesto y tu lugar (confianza) y aun así puede guardar la frase. Cada subtítulo deja la frase abierta, así que hay que deslizar para terminarla. Lo grabas una vez y te sirve dos veces: reel y carrusel.
- **Error típico:** usar fotogramas donde tienes los ojos cerrados o la boca torcida (elige cuadros con gesto). Poner la frase entera en un solo cuadro y el otro de relleno: los dos cuadros cuentan. Subtítulos de 3 líneas: máximo 12 palabras por cuadro. Confundirlo con G54: en G54 el fotograma prueba un consejo y va sin subtítulos; aquí los fotogramas con subtítulo SON el texto del carrusel. Usar cuadros de videos de otras personas o de películas.
- **Prompt de guion:**
```
Arma un carrusel «mi video en fotogramas subtitulados» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Tengo un video hablando a cámara donde digo esto: [PEGA LA TRANSCRIPCIÓN O LA IDEA].
Convierte la reflexión en [N x 2] subtítulos de máximo 12 palabras cada uno, dos por slide (cuadro de arriba y cuadro de abajo), que leídos en orden cuenten la idea completa.
Slide 1: arriba la frase que engancha a [MI CLIENTA IDEAL] (dame 3 opciones), abajo su remate corto.
Slides 2 a N: una idea por slide, partida en dos medias frases que dejen la frase abierta para deslizar.
Cierre: arriba el remate de toda la reflexión; abajo «comenta [PALABRA] y te mando [REGALO]».
Marca en cada subtítulo la palabra clave que va en color. Dime en qué segundo de mi video busco cada fotograma (el gesto que va con la frase). Usa solo cifras que yo te dé. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S75: dos cuadros de 1080×671 apilados a sangre con una línea fina entre ellos, subtítulo en serif blanca con sombra suave abajo de cada cuadro y la palabra clave en tu acento; en la portada una etiqueta chica de «video» y «desliza»; una barra de progreso entre los cuadros; tu @ solo en el cierre).

---

### G66 · «Si te gusta esto, te va a gustar aquello» (portada con algo que todos conocen + una recomendación tuya por lámina)
- **Mecánica:** M75 · **Soporte:** S76 fondo de un solo color, foto grande de cada recomendación y una miniatura de lo conocido arriba, con nombre subrayado, ficha corta y la razón en 2 frases · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencia:** @bymarinamay · **112.296 likes** · 748 comentarios · 11 slides · https://www.instagram.com/p/DHTt05toS4F/ · también @interiordesign.addicts · 49.478 likes · 223 comentarios · 7 slides · https://www.instagram.com/p/DOn_3s6iPhA/ · y @bevarabia · 2.550 likes · 6 comentarios · 10 slides · https://www.instagram.com/p/DZFGTCdFnp7/
- **Anatomía:** 1) portada: «Si te gusta [algo que tu clienta ya conoce y quiere], te van a gustar estas [N]», con foto de lo conocido (la planta que todas tienen, el postre que todas piden, la serie del momento, el corte de pelo de moda) · 2-N) una recomendación TUYA por lámina: rótulo «si te gusta [el rasgo que comparten]…», miniatura de lo conocido, foto grande de lo que recomiendas, el nombre subrayado, una ficha de 3 datos y la razón en 2 frases · cierre: la última recomendación + «comenta [PALABRA] y te mando [REGALO]».
- **Por qué funciona:** se cuelga de algo que la gente ya ama, así que la portada no necesita explicación: «ah, yo tengo una». Cada lámina parte de un rasgo que ya le gusta y la lleva a algo tuyo, sin vender de frente. Se guarda como lista de compras y se comparte con la amiga que tiene lo mismo.
- **Error típico:** que la recomendación no comparta ningún rasgo con lo conocido (el rótulo «si te gusta…» tiene que ser verdad). Elegir algo conocido que tu clienta ideal no conoce o no quiere. Más de 2 frases de razón. Recomendar productos de otras marcas con su logo en la foto: recomienda lo tuyo o lo del rubro. Mezclar dos recomendaciones en la misma lámina.
- **Prompt de guion:**
```
Arma un carrusel «si te gusta esto, te va a gustar aquello» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Lo que vendo o recomiendo: [MIS PRODUCTOS O SERVICIOS].
Portada: «Si te gusta [algo que [MI CLIENTA IDEAL] ya conoce y quiere], te van a gustar estas [N]» (dame 3 opciones de lo conocido).
Slides 2 a N: una recomendación por slide: rótulo «si te gusta [el rasgo que comparte con lo conocido]…» en máximo 8 palabras, el nombre, una ficha de 3 datos cortos y la razón en máximo 2 frases.
Ordena de la más fácil de probar a la más especial. Usa solo precios y cifras que yo te dé.
Cierre: la última recomendación + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S76: un solo color de fondo en todas, foto grande al centro, miniatura enmarcada de lo conocido arriba a la derecha, nombre en grotesca 900 subrayado, ficha en letra de máquina con etiquetas en el acento y la razón a la derecha; numeración 01 / 03).

---

### G67 · Arma tu combo (una categoría por lámina con opciones numeradas; la gente comenta su código)
- **Mecánica:** M76 · **Soporte:** S77 una categoría por lámina («Elige tu…») con 4 a 6 opciones en fotos reales de tu producto, cada una con su número grande y su nombre · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencias:** @sftclm · **25.994 likes** · 373 comentarios · 9 slides · https://www.instagram.com/p/DdtqHzNCJ6Y/ — @girls.in.research · 4.135 likes · 46 comentarios · 8 slides · https://www.instagram.com/p/Da2N7Gwk0j8/ — @studio_2am · 2.777 likes · 273 comentarios · 8 slides · https://www.instagram.com/p/DbwUAo5Eoop/
- **Anatomía:** 1) portada: «Arma tu [lo que se arma]» presentado como un juego (ej.: arma tu juego de joyas, arma tu torta, arma tu sesión de fotos) + la regla en una línea: «elige un número por lámina y anótalo» · 2-N) UNA categoría por lámina («Elige tu collar», «Elige el relleno», «Elige el fondo») con 4 a 6 opciones numeradas del 1 al 4 (o al 6), foto real de cada una y un nombre corto; todas las láminas con el mismo número de opciones y la misma grilla · cierre: la última categoría + «comenta [PALABRA] con tu código (ej.: 2 · 4 · 1)» y lo que le mandas a cambio.
- **Por qué funciona:** convierte tu catálogo en un juego. Nadie siente que le estás vendiendo: está eligiendo. Comentar un código cuesta 3 segundos, así que comenta mucha más gente que con una pregunta abierta, y cada comentario es una persona que ya armó en su cabeza el producto que te compraría. Con ese código sabes qué combinación pide tu audiencia y le respondes con algo concreto (la foto de su combo, el precio).
- **Error típico:** opciones sin foto real (íconos o dibujos) o con fotos de estilos que no vendes. Más de 6 opciones por lámina o categorías con distinto número de opciones (se pierde quien juega). Láminas con dos categorías juntas. Olvidar la regla en la portada o el ejemplo de código en el cierre: la gente no sabe cómo comentar. No es «esto o aquello» (dos opciones y un voto): aquí cada lámina suma una pieza y el comentario es la combinación completa.
- **Prompt de guion:**
```
Arma un carrusel «arma tu combo» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Mis productos u opciones reales, con foto: [LISTA POR CATEGORÍA].
Portada: «Arma tu [lo que se arma]» como un juego, en máximo 8 palabras (dame 3 opciones) + la regla en una línea: «elige un número por lámina y anótalo».
Slides 2 a N: una categoría por slide, «Elige tu [categoría]», con 4 opciones numeradas del 1 al 4: nombre corto de máximo 4 palabras + un detalle de máximo 6 palabras (material, sabor, color). Mismo número de opciones en todas.
Ordena de la pieza principal a la de remate. Usa solo opciones que de verdad vendo y cifras que yo te dé.
Cierre: la última categoría + «comenta [PALABRA] con tu código (ej.: [PALABRA] 2 · 4 · 1) y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S77: fondo papel claro con punteado suave, título «Elige tu…» en serif gruesa con la categoría en itálica, grilla 2×2 de fotos reales con bordes redondeados y un círculo con el número grande en el acento de tu marca, nombre en serif itálica y detalle chico debajo; pasos marcados con puntos arriba a la derecha y la caja del CTA plana en el cierre).

---

### G68 · Cartas de preguntas en la mano (una pregunta que da que pensar por lámina, impresa en una carta)
- **Mecánica:** M77 · **Soporte:** S78 una carta impresa con UNA pregunta en mayúsculas, sostenida en la mano o apoyada sobre una foto real de tu mundo · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @werenotreallystrangers · **462.857 likes** · 221 comentarios · 6 slides · https://www.instagram.com/p/Dc_XBYiEZjU/
- **Anatomía:** 1) portada: una foto real de tu mundo con la tesis en una frase («antes de [decisión], háganse/hazte estas preguntas») y una carta asomando · 2-N) UNA pregunta por lámina, impresa en una carta blanca con letra gruesa en mayúsculas y el nombre de tu marca chico abajo, como un mazo de verdad; arriba el «Pregunta 1 de 3» y, si hace falta, una nota a mano de una línea que dice para qué sirve esa pregunta · cierre: la última carta + «comenta [PALABRA] y te mando el mazo completo».
- **Por qué funciona:** una buena pregunta se queda dando vueltas más que un consejo. Quien lee se la responde en silencio, la guarda para hacerla después o se la manda a alguien («respóndeme esta»): por eso se comparte tanto. Y como cada pregunta sale de lo que tú ves en tu trabajo, la lectora siente que la conoces antes de contratarte. El mazo completo es un regalo natural para el comentario.
- **Error típico:** preguntas genéricas que sirven para cualquier rubro («¿qué te hace feliz?») o que se contestan con sí o no. Dos preguntas en la misma carta. Responder la pregunta en la misma lámina (le quitas el silencio a quien lee). Diseñar la carta como un post y no como un objeto: tiene que parecer una carta que se puede tocar (bordes redondeados, sombra, el nombre chico abajo). Preguntas de pareja, salud o dinero personal sacadas de la referencia: toma solo la mecánica y pregunta sobre lo que tú resuelves.
- **Prompt de guion:**
```
Arma un carrusel «cartas de preguntas» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Las decisiones o dudas que mis clientas tienen antes de comprarme: [SUS DUDAS REALES].
Portada: «antes de [decisión], [hazte / háganse] estas [N] preguntas» en máximo 10 palabras (dame 3 opciones).
Slides 2 a N: UNA pregunta por slide, en máximo 14 palabras, abierta (no se contesta con sí o no), que haga pensar y que salga de mi trabajo + una nota de máximo 8 palabras que diga para qué sirve.
Ordena de la más fácil a la que más incomoda. No respondas las preguntas. Usa solo cifras que yo te dé.
Cierre: la última pregunta + «comenta [PALABRA] y te mando [REGALO]» (ej.: el mazo completo para imprimir).
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S78: foto real de tu mundo de fondo, desenfocada y algo oscurecida; carta blanca al centro con esquinas redondeadas, sombra y otra carta del color de tu marca asomando detrás; pregunta en sans muy gruesa en mayúsculas en el acento, número en serif itálica arriba y el nombre de tu marca chico abajo; nota a mano en una etiqueta plana debajo; en la portada, foto arriba y bloque de color con la tesis).

---

### G69 · Tú eliges: mismo precio, dos caminos (lo que se gasta vs. lo que te hace crecer, sin veredicto)
- **Mecánica:** M78 · **Soporte:** S79 rótulo fijo «Tú eliges:» arriba + dos fotos del mismo tamaño lado a lado (lo que se gasta y lo que te hace crecer) con el mismo precio o el mismo tiempo debajo de cada una · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @kienobifilms · **25.995 likes** · 262 comentarios · 7 slides · https://www.instagram.com/p/DcoS2swEZeo/
- **Anatomía:** 1) portada: «Tú eliges:» enorme + «mismo precio, dos caminos» y ya el primer par · 2-N) el MISMO rótulo y UN par por lámina: a la izquierda algo que tu clienta ya compra sin pensar (un gasto que se consume), a la derecha lo que la acerca a lo que quiere (lo que vendes o lo que tu oficio pide), con el mismo precio o el mismo tiempo debajo de cada uno (ej.: una escuela de baile, «tres tragos el viernes / un mes de salsa los viernes, $35»; una profe de inglés, «una hora de series con subtítulos / una hora de conversación»; una repostera, «un pastel del súper / un taller para hacerlo tú») · cierre: el último par + «Ninguna está mal. Tú decides.» + comenta la palabra.
- **Por qué funciona:** al poner el mismo número debajo de las dos cosas, la comparación la hace quien lee, no tú. No hay flecha, ni tachón, ni «gana»: la lectora se juzga sola, y como nadie la regaña, no se defiende; comenta cuál elige, lo manda a su amiga y se queda con la idea de que tu clase cuesta lo mismo que algo que ya paga sin pensar.
- **Error típico:** marcar un ganador (tachar el gasto, poner un ✓ verde, decir «la buena es…»): eso es G60, donde el error pierde; en G69 nadie gana y decide quien lee. Comparar cosas que no cuestan lo mismo de verdad (pierde la confianza). Sermonear en el texto («deja de gastar en…»). Fotos de distinto tamaño o con distinto trato (la grande parece la correcta). Usarlo con finanzas personales, salud o deudas.
- **Prompt de guion:**
```
Arma un carrusel «Tú eliges: mismo precio, dos caminos» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Lo que vendo y cuánto cuesta de verdad: [MIS PRODUCTOS O SERVICIOS CON SU PRECIO REAL].
Portada: «Tú eliges:» + «mismo precio, dos caminos» y el primer par.
Slides 1 a N: UN par por slide: a la izquierda algo que [MI CLIENTA IDEAL] ya compra o hace sin pensar (máximo 6 palabras), a la derecha lo que la acerca a [TEMA] (máximo 6 palabras), y debajo de cada uno el MISMO precio o el mismo tiempo.
Usa solo precios reales que yo te dé o tiempos cotidianos (una hora, un sábado); si no tienes el precio, usa tiempo.
Sin veredicto: no taches, no digas cuál es mejor, no sermonees.
Ordena del par más cotidiano al más sorprendente.
Cierre: el último par + «Ninguna está mal. Tú decides.» + «comenta [PALABRA] y te mando [REGALO]».
Tutea. Nada de salud ni de finanzas personales.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S79: fondo liso claro con una franja de color detrás de las fotos, «Tú eliges:» en una grotesca 800 enorme centrada, dos fotos reales iguales con marco blanco y esquinas redondeadas, un círculo con «o» entre las dos en tu acento, lo que es cada cosa en serif debajo y el precio en grotesca 800 del mismo color en las dos).

---

### G70 · Le preguntamos a tu audiencia (la pregunta en un globo + una respuesta real por lámina, firmada con quién la dijo)
- **Mecánica:** M79 · **Soporte:** S80 una foto real a sangre por lámina, con un tono cálido parejo + un globo de chat claro con la pregunta o la respuesta y debajo, entre corchetes, quién la dijo · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencias:** @qissagoi.ae · **5.000 likes** · 24 comentarios · 5 slides · https://www.instagram.com/p/DYPS-T7CTMP/ — @the_female_lead · **29.396 likes** · 166 comentarios · 8 slides · https://www.instagram.com/p/DdjwQ34jXeT/
- **Anatomía:** 1) portada: rótulo «Le preguntamos a…» + la pregunta que hiciste en historias dentro de un globo, firmada «[Nosotras, en historias]» o «[Yo, a mis clientas]» · 2-N) UNA respuesta real por lámina, copiada tal cual (o recortada sin cambiarle el sentido) en el globo, con la parte que más pega en negrita, y debajo, entre corchetes, el tipo de persona que la dio, sin nombre (ej.: una agencia de viajes, «[Viajera que se animó sola]»; una repostera, «[Mamá que encargó su primer pastel]»; una profe de inglés, «[Alumna que estudia de noche]») · cierre: la última respuesta + comenta la palabra.
- **Por qué funciona:** la voz no es la tuya: es la de gente como quien lee, y eso se cree más que cualquier consejo tuyo. La firma entre corchetes deja que cada lectora se reconozca en una («esa soy yo») sin exponer a nadie. Y sin decirlo, demuestra que tienes una comunidad que te contesta: al terminar, la gente quiere dejar su respuesta en los comentarios.
- **Error típico:** inventar las respuestas o pulirlas hasta que suenan a ti (se nota y se pierde la gracia: usa solo lo que de verdad te respondieron). Poner nombres y apellidos sin permiso. Globos con párrafos de 6 líneas (máximo 3 frases). Preguntas de sí o no, que no dan respuestas para contar. Mezclar dos respuestas en el mismo globo.
- **Prompt de guion:**
```
Arma un carrusel «le preguntamos a tu audiencia» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
La pregunta que hice en historias: [MI PREGUNTA]. Las respuestas que recibí, tal cual: [PEGA LAS RESPUESTAS REALES Y QUIÉN LAS DIO].
Portada: rótulo «Le preguntamos a [quiénes]» en máximo 5 palabras + la pregunta en un globo, firmada «[Nosotras, en historias]».
Slides 1 a N: UNA respuesta por slide, copiada de las que te di (puedes recortarla, no cambiarle el sentido), en máximo 3 frases, con la parte que más pega en negrita; debajo, entre corchetes, el tipo de persona que la dio, sin nombre (máximo 6 palabras).
Elige las que más se repiten o las que más sorprenden; ordena de la más práctica a la más emotiva.
No inventes respuestas ni cifras.
Cierre: la última respuesta + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S80: foto real a sangre con un velo plano de tu color cálido en multiplicar, globo de chat claro con esquinas muy redondas y colita, la pregunta en serif y las respuestas en sans con la parte clave en negrita del segundo color, la firma entre corchetes en serif itálica blanca debajo del globo, número de lámina en un chip).

---

### G71 · La copia perfecta vs. lo que viviste (arriba la imagen impecable «¿hecha con IA?», abajo la foto real con el recuerdo)
- **Mecánica:** M80 · **Soporte:** S81 lámina partida en dos mitades a sangre: arriba la imagen perfecta con la etiqueta «¿Hecha con IA?», abajo la foto real e imperfecta con el recuerdo en una tarjeta · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @_zacblake_ · **21.244 likes** · 83 comentarios · 7 slides · https://www.instagram.com/p/DeKgVAQAMCO/
- **Anatomía:** 1) portada: la pregunta que se hace tu clienta ahora que la IA lo hace todo («Si la IA ya hace [lo que tú vendes] perfecto, ¿para qué te contrato?»), con una foto tuya trabajando · 2-N) un par por lámina: arriba la imagen impecable, sin gente o con gente sin historia, con la etiqueta «¿Hecha con IA?» (pregunta, no afirmación); abajo la foto real del mismo tipo de momento y la respuesta «No. Yo me acuerdo de que [algo que solo sabe quien estuvo ahí]», con la parte que duele o emociona en negrita · cierre: el último par en mitades más bajas + la frase que lo resume («La IA copia la foto. El recuerdo es tuyo.») + comenta la palabra.
- **Por qué funciona:** responde la duda que todos tienen ahora («¿para qué pago si la IA lo hace?») sin discutir ni atacar a la IA: la deja ganar en lo perfecto y le quita lo único que no puede tener, lo vivido. Cada recuerdo es tan concreto que quien lee pone el suyo («yo me acuerdo de…») y lo comenta. Sirve a cualquier negocio que vende algo hecho a mano o en persona: fotografía, repostería, eventos, viajes, talleres.
- **Error típico:** escribir el recuerdo en general («fue un día mágico») en vez de un detalle que solo vive quien estuvo (la sobrina dormida, el papá que no soltaba). Poner arriba una imagen fea para que pierda: la de arriba tiene que ser bonita de verdad, si no el contraste no pesa. Afirmar que la foto de arriba es de IA cuando no lo es: va como pregunta. Usar fotos de abajo que no son tuyas ni de tus clientas (con permiso). Convertirlo en un sermón contra la IA.
- **Prompt de guion:**
```
Arma un carrusel «la copia perfecta vs. lo que viviste» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Las fotos reales que tengo de mis clientas o de mi trabajo: [LISTA DE MIS FOTOS Y QUÉ PASÓ EN CADA UNA].
Portada: la duda de [MI CLIENTA IDEAL] en máximo 14 palabras, con la forma «Si la IA ya hace [lo que vendo] perfecto, ¿para qué [contratarme / comprarte]?» (dame 3 opciones).
Slides 2 a N: un par por slide. Arriba: qué imagen perfecta y sin historia pongo (con la etiqueta «¿Hecha con IA?»). Abajo: cuál de mis fotos reales va y el recuerdo en primera persona de la clienta: «No. Yo me acuerdo de que [un detalle concreto que solo sabe quien estuvo ahí]», en máximo 14 palabras, con la parte que emociona marcada para ir en negrita.
Ordena del recuerdo más simpático al más emotivo. Nada de sermones contra la IA. Usa solo cifras que yo te dé.
Cierre: el último par + una frase de 2 partes que lo resuma («La IA copia [X]. [Lo vivido] es tuyo.») + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S81: dos `div` de 671 px con la foto a sangre y una raya de 8 px entre ellas; etiqueta «¿Hecha con IA?» en una píldora plana en letra de máquina sobre la mitad de arriba; el recuerdo en una tarjeta clara con borde izquierdo en el acento de tu marca, «No.» en sans 900 versalitas y la frase en serif itálica con la parte clave en sans 900).

---

### G72 · La frase que se completa abajo (dos fotos por lámina: arriba lo que crees o lo que pides, abajo el giro)
- **Mecánica:** M81 · **Soporte:** S82 lámina partida en dos fotos a sangre; la frase empieza en una etiqueta sobre la de arriba y se completa con el giro en otra etiqueta sobre la de abajo · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels · **Referencias:** @chrispnavarro · **66.169 likes** · 184 comentarios · 6 slides · https://www.instagram.com/p/DTS1p7PFCli/ — @heygurlceo · **36.486 likes** · 45 comentarios · https://www.instagram.com/p/DcEnEs4iG09/ — @highvaluegirls · **24.944 likes** · 36 comentarios · https://www.instagram.com/p/DdZ00rGDhmi/ — @madlertravel · **2.396 likes** · 3 comentarios · https://www.instagram.com/p/Dc6W7AWEs23/ — @creatorkarro · **46.716 likes** · 219 comentarios · https://www.instagram.com/p/DbIuD5pDJLS/ — @vision9motion · **24.151 likes** · 6 comentarios · https://www.instagram.com/p/DckGc1_GsXX/ (variante: el giro de abajo es siempre la misma frase)
- **Anatomía:** 1) portada: ya es el primer par, con un rótulo chico arriba que dice de qué va («Lo que nadie te dice de [tu producto]») · 2-N) UNA frase por lámina partida en dos: arriba, sobre la primera foto, lo que la gente cree o lo que pide, terminado en coma («Corta la mecha,»); abajo, sobre la segunda foto, el giro que la completa, corto y en otra letra («antes de cada encendido.»). Cada foto muestra su mitad (arriba lo que hace la gente, abajo cómo se ve hecho bien) · cierre: el último par en mitades más bajas + una pregunta para comentar («¿Cuál no sabías?») + comenta la palabra. **Variante:** el giro de abajo es SIEMPRE la misma frase corta («Ese es el punto.», «Y está bien.») y lo que cambia es la queja de arriba.
- **Por qué funciona:** la coma de arriba deja la frase abierta y obliga a mirar abajo; el giro llega como remate, en dos o tres palabras, y se queda en la cabeza. Cada lámina es un consejo completo que cabe en una sola mirada, se guarda como lista y se comenta con «la tercera no la sabía».
- **Error típico:** confundirla con G63: en G63 la MISMA frase va arriba y abajo y la cambian las fotos; aquí la frase empieza arriba y se completa con un giro abajo (son dos mitades de una oración, no dos copias). Un giro largo que explica en vez de rematar (máximo 5 palabras). Fotos que no muestran lo que dice cada mitad. Arriba y abajo con la misma letra y el mismo color: el giro tiene que verse distinto.
- **Prompt de guion:**
```
Arma un carrusel «la frase que se completa abajo» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Las fotos que tengo: [LISTA DE MIS FOTOS].
Dame [N] consejos o creencias de mi rubro partidos en dos: la parte de arriba es lo que la gente cree, hace o pide (máximo 6 palabras, termina en coma) y la de abajo es el giro que la completa (máximo 5 palabras, termina en punto). Leídas juntas, tienen que formar UNA sola oración.
Por cada par: qué foto mía va arriba (lo que hace la gente) y cuál abajo (cómo se ve hecho bien).
Portada: el primer par + un rótulo de máximo 7 palabras que diga de qué va (ej.: «Lo que nadie te dice de [MI PRODUCTO]»).
Ordena del consejo más fácil al más sorprendente. Usa solo cifras que yo te dé o números cotidianos (horas, minutos, pasos).
Cierre: el último par + una pregunta para comentar («¿Cuál no sabías?») + «comenta [PALABRA] y te mando [REGALO]».
Si prefieres la variante, el giro de abajo es siempre la misma frase de 2 a 4 palabras y arriba cambia la queja de [MI CLIENTA IDEAL].
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S82: dos `div` de 671 px con la foto a sangre y una raya de 8 px; la mitad de la frase de arriba en una etiqueta clara justo sobre el corte, en serif 900; el giro en una etiqueta del acento de tu marca justo debajo del corte, en serif itálica más grande, para que las dos se lean como una sola oración).

---

### G73 · Lo mejor y lo peor de cada categoría (foto grande de la mejor opción + un círculo con la peor)
- **Mecánica:** M82 · **Soporte:** S83 foto real a sangre de la MEJOR opción + un círculo con borde de color con la PEOR arriba a la derecha + una franja plana abajo con la frase que nombra a las dos · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencia:** @nutrition.protocols · **25.647 likes** · 185 comentarios · 5 slides · https://www.instagram.com/p/DdXDNCzCHlq/
- **Anatomía:** 1) portada = la primera categoría ya resuelta (sin lámina de título aparte; como mucho un rótulo chico «lo mejor y lo peor para cada uso») · 2-N) UNA categoría por lámina con la misma composición: la foto grande es la mejor opción, el círculo es la peor, y abajo una sola frase con la fórmula «La mejor [categoría] es [X]. La peor, [Y].» con la mejor en el color «bien» y la peor en el color «mal» · cierre: la última categoría + comenta la palabra.
- **Por qué funciona:** cada lámina es un veredicto de un vistazo: la foto dice cuál elegir y el círculo cuál evitar antes de leer. Ordena una decisión que a tu clienta le da miedo tomar sola (qué comprar, qué pedir, qué evitar) y la deja guardada como lista de consulta. Y como es tajante, se comenta: «yo tengo la peor en mi casa», «¿y la de tal?».
- **Error típico:** poner la peor en grande y la mejor en el círculo (la foto grande es siempre lo que recomiendas). Mezclar dos categorías en una lámina o escribir un párrafo debajo: es UNA frase con la fórmula. Usar fotos de stock que no se parecen a lo que vendes. Nombrar marcas reales como «la peor»: habla de materiales, tipos o métodos, no de competidores. Dar como dato un «es lo más sano / lo que más dura» que no puedes sostener: usa tu criterio de oficio, sin cifras que no sean tuyas.
- **Prompt de guion:**
```
Arma un carrusel «lo mejor y lo peor de cada categoría» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Las decisiones que mis clientas me consultan antes de comprar: [SUS DUDAS REALES].
Elige [N] categorías concretas de uso (ej.: para la mesa, para el exterior, para el baño). Para cada una: la MEJOR opción (la que yo recomiendo y vendo o uso) y la PEOR (un material, tipo o método, nunca una marca).
Cada slide es UNA frase: «La mejor [categoría] es [X]. La peor, [Y].» en máximo 16 palabras + qué foto va grande (la mejor) y cuál en el círculo (la peor).
La slide 1 ya es la primera categoría (la más común); dame 3 opciones de rótulo chico para ponerle encima.
Sin cifras ni porcentajes que yo no te dé. Ordena de la decisión más común a la más específica.
Cierre: la última categoría + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S83: foto real de la mejor opción a sangre arriba, círculo con borde claro y aro en el color «mal» con la peor, etiquetas «LA MEJOR / LA PEOR» en píldora, franja plana abajo en el color oscuro de tu marca con la frase en letra condensada en mayúsculas, la mejor en el color «bien» y la peor en el «mal»).

---

### G74 · Se arma capa por capa (mismo encuadre cenital; cada lámina suma un elemento rotulado)
- **Mecánica:** M83 · **Soporte:** S84 el mismo encuadre cenital fijo en todas las láminas (una tabla, un plato, una mesa) + en cada lámina aparece un elemento nuevo con su rótulo chico, hasta la pieza terminada · **Motor:** A
- **Origen:** sumada el 3-nov-2026 desde Top Carousels (vista en una sola cuenta) · **Referencias:** @oneplategirluk · **38.805 likes** · 87 comentarios · 5 slides · https://www.instagram.com/p/DYIE38djB1g/ · misma cuenta y mismo molde: https://www.instagram.com/p/DYNR2TtjI3Y/ (35.932 likes · 32 comentarios), https://www.instagram.com/p/Dcl-SMqDH76/ (32.816 likes · 25 comentarios), https://www.instagram.com/p/DWjuHilDBZw/ (8.877 likes) y https://www.instagram.com/p/DWoy1uHDDUp/ (5.357 likes)
- **Anatomía:** 1) portada: la base con el primer elemento ya puesto y rotulado + el título de qué se arma («una tabla para 6, capa por capa») · 2-N) el MISMO encuadre, desde arriba, sin mover la cámara: en cada lámina se suma un elemento (o una capa del mismo tipo) con su rótulo; lo nuevo resaltado y lo anterior en gris · cierre: la pieza terminada con todos los rótulos + comenta la palabra.
- **Por qué funciona:** es el «antes y después» estirado en pasos: el ojo busca qué cambió y desliza para ver lo siguiente. Muestra tu oficio sin explicarlo (el orden, las cantidades, dónde va cada cosa) y la última lámina es tu producto terminado, que es lo que se vende. Se guarda como receta o guía de armado.
- **Error típico:** mover la cámara o cambiar el fondo entre láminas: se pierde el «qué cambió». Sumar tres cosas de golpe sin rótulo. Rótulos largos (es el nombre, máximo 3 palabras; el consejo va abajo, aparte). Diferencia con G27: allá un objeto cambia de estado para revelar un mensaje; aquí se enseña cómo se arma algo y se nombra cada parte.
- **Prompt de guion:**
```
Arma un carrusel «se arma capa por capa» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. La pieza que voy a armar frente a la cámara: [QUÉ ES Y PARA CUÁNTAS PERSONAS O QUÉ USO].
Divide el armado en [N] capas en el orden real en que lo hago. Por capa: el nombre del elemento que se suma (máximo 3 palabras, es el rótulo) + un consejo de oficio de 1 frase que explica por qué va ahí o así.
Portada: la base con la primera capa + un título de qué se arma en máximo 8 palabras (dame 3 opciones).
Dime qué foto tomar en cada slide: la cámara cenital fija, el mismo fondo, solo cambia lo que se suma.
Sin cifras que yo no te dé.
Cierre: la pieza terminada + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S84: fondo liso con textura suave, la base cenital al centro en la misma posición en todas las láminas, cada elemento como foto real rotulada con letra de máquina; lo nuevo en píldora del acento y lo anterior en gris; título serif arriba con el número de capa y el consejo abajo).

---

## LAS FICHAS DE DICIEMBRE (G75–G86, sumadas el 28-dic-2026)

Salieron de carruseles virales de noviembre y diciembre de 2026. Las vistas en una sola cuenta lo dicen en su ficha.

### G75 · Tema al centro, objetos alrededor (una categoría por lámina, con 7 u 8 objetos reales y su acción)
- **Mecánica:** M84 · **Soporte:** S85 fondo liso con el nombre de la categoría grande al centro y 7 u 8 objetos reales recortados en rejilla alrededor, cada uno con su acción debajo · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre · **Referencias:** @artem.novitckii · **8.796 likes** · 4.348 comentarios · 7 slides · https://www.instagram.com/p/De4AwvFlFga/ — @ashharrisprod · **2.226 likes** · 2.459 comentarios · 8 slides · https://www.instagram.com/p/DhFfS0OkpKN/ — @growithalex · **2,8 mil likes** · 1,4 mil comentarios · 7 slides
- **Anatomía:** 1) portada: el tema en una frase corta al centro («Ordena tu casa un rincón a la vez») y 8 objetos grandes alrededor, algunos saliéndose del borde · 2-N) UNA categoría por lámina: su nombre grande al centro («La cocina») y 7 u 8 objetos reales alrededor (tres arriba, uno a cada lado del título, tres abajo), cada uno con una acción de 2 a 5 palabras debajo («Tablas de pie, no apiladas») · cierre: «Comenta [PALABRA]» enorme y los mismos objetos ya reunidos en un solo lugar (una caja, una mesa, una bolsa).
- **Por qué funciona:** se entiende de un vistazo: el ojo cae en el nombre del centro y después recorre los objetos como si fuera una vitrina. Cada objeto recuerda su consejo sin leer mucho, y como cada lámina trae 7 u 8, la gente guarda el carrusel para volver cuando le toque esa categoría. La palabra del cierre pide algo concreto y por eso junta comentarios.
- **Error típico:** poner objetos de adorno que no tienen que ver con su acción, o acciones largas que ya no caben debajo. Mezclar categorías en una misma lámina. Usar íconos o emojis en lugar de objetos reales: se pierde la vitrina. Diferencia con F20: F20 apila 20 o más señales sueltas; aquí van 7 u 8 ordenadas por categoría, con el nombre al centro.
- **Prompt de guion:**
```
Arma un carrusel «tema al centro, objetos alrededor» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN].
Divide el tema en [N] categorías que mi clienta ya reconoce (lugares, momentos o etapas). El nombre de cada una va al centro en máximo 2 palabras.
Por categoría dame 8 cosas que ella puede hacer hoy. Cada una: un objeto real que se pueda fotografiar + una acción de 2 a 5 palabras que se entienda sola.
Portada: el tema en una sola frase de máximo 8 palabras (dame 3 opciones) + 8 objetos sacados de las láminas de adentro.
Dime qué foto necesito de cada objeto: solo, con luz pareja y fondo liso, para recortarlo.
No repitas objetos entre categorías. Sin cifras que yo no te dé.
Cierre: «comenta [PALABRA] y te mando [REGALO]» con los objetos reunidos en un solo lugar.
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S85: fondo liso cálido, título serif de dos líneas al centro con la categoría en el color de acento, rejilla de 3 + 2 + 3 objetos recortados en PNG con sombra suave y su acción en negrita debajo; portada y cierre en un fondo más vivo).

---

### G76 · Diálogo en una sola escena (dos personas, el mismo escenario y un intercambio por lámina)
- **Mecánica:** M85 · **Soporte:** S86 la misma escena en todas las láminas, con una persona a cada lado; la frase de quien pregunta arriba a la izquierda y la respuesta más abajo a la derecha, cada una en su color y unida por una línea a quien habla · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre · **Referencias:** @hormozi · **48.558 likes** · 4.972 comentarios · 11 slides · https://www.instagram.com/p/DgeAajJCD24/ — @garyvee · **80.186 likes** · 217 comentarios · 4 slides · https://www.instagram.com/p/DfOFS1sjBaW/
- **Anatomía:** 1) portada: ya es el primer intercambio, con la queja que tu clienta repite («Tengo el clóset lleno y nada que ponerme») y una respuesta que no espera («Porque compras prendas, no looks») · 2-N) el MISMO escenario y las mismas dos personas: ella dice una frase, tú le respondes con otra; solo cambian el gesto y el objeto del que hablan · cierre: la última duda y el remate que la resuelve + comenta la palabra. Se lee de izquierda a derecha y de arriba abajo.
- **Por qué funciona:** se lee como una conversación ajena que uno escucha de paso: cada respuesta deja abierta la siguiente pregunta y por eso se desliza. La clienta se reconoce en la primera frase y recibe el consejo sin sentir que la regañan. Como la escena no cambia, toda la atención se va a las frases, y quien conoce a alguien así se lo manda.
- **Error típico:** dar un párrafo a cada persona: es una frase por lado. Cambiar de escenario o de ropa entre láminas: parece otra conversación. Poner la respuesta más arriba que la pregunta. Usar la cara o las palabras de una persona real sin su permiso. Diferencia con G65: allá una sola persona reflexiona en fotogramas; aquí son dos que se responden.
- **Prompt de guion:**
```
Arma un carrusel «diálogo en una sola escena» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. La queja que más me repiten, con sus palabras: [FRASE REAL].
Son dos personas: ella (mi clienta) y yo. Están en un solo lugar de mi trabajo: [LUGAR]. El lugar no cambia nunca.
Por slide: una frase de ella y una respuesta mía, de máximo 10 palabras cada una, como se habla de verdad.
Cada respuesta tiene que provocar la siguiente pregunta. Nada de discursos ni de regaños.
Portada: su queja + la respuesta que menos espera (dame 3 opciones). Tiene que entenderse sin ver el resto.
Dime en cada slide qué gesto hace cada una y qué objeto tienen en la mano.
Cierre: su última duda, mi remate y «comenta [PALABRA] y te mando [REGALO]».
Tutea. Si basas la charla en una clienta real, avísame que necesito su permiso.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S86: una escena ilustrada a color que se repite idéntica, dos personajes de cuerpo entero uno frente al otro, frases grandes sobre la pared lisa, un color de letra por persona y una línea corta hacia quien habla).

---

### G77 · Una metáfora dibujada que avanza (el problema es un objeto que cambia de estado hasta que se puede cruzar)
- **Mecánica:** M86 · **Soporte:** S87 dibujo a línea con color sobre fondo liso: el mismo personaje y el mismo objeto-problema en todas las láminas, con un título y una idea corta arriba · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre (vista en una sola cuenta) · **Referencias:** @hormozi · **5.206 likes** · 800 comentarios · 10 slides · https://www.instagram.com/p/DgTmcIHiMF9/
- **Anatomía:** 1) portada: el problema convertido en un objeto que estorba, con nombre propio («La torre de pedidos que frena tu pastelería»), y tu personaje frente a él · 2) choca: lo que casi todas intentan y por qué no alcanza · 3-N) lo rompe o lo desarma: una causa y su solución por lámina, y en cada una el objeto cambia · cierre: el MISMO objeto ya sirve para pasar (la torre es escalera) + el remate en una frase + comenta la palabra.
- **Por qué funciona:** un problema de negocio es difícil de imaginar; una torre que se te cae encima, no. El dibujo explica antes que el texto, y como el objeto quedó a medias en cada lámina, se desliza para ver qué pasa con él. Con el personaje repetido la clienta se ve a sí misma, y la imagen final le queda como resumen para guardar o mandar.
- **Error típico:** cambiar de metáfora a mitad de camino (una torre, luego un río, luego una balanza): se pierde el hilo. Usar el dibujo de adorno, sin que el objeto cambie. Personaje distinto en cada lámina. Copiar mascotas o memes ajenos. Diferencia con F16 y G62: G62 cuenta una anécdota en viñetas; aquí el mismo objeto-problema cambia de estado y sostiene toda la explicación.
- **Prompt de guion:**
```
Arma un carrusel «metáfora dibujada que avanza» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. El problema que frena a mi clienta: [PROBLEMA]. La causa real, según mi experiencia: [CAUSA]. Lo que le recomiendo: [SOLUCIÓN].
Primero dame 3 objetos que podrían SER ese problema. Cada uno tiene que poder estorbar, romperse o desarmarse, y al final servir para pasar. Elige el mejor y dime por qué.
Con ese objeto escribe: portada (nombre del objeto + a quién frena, máximo 9 palabras), choque (lo que intenta y no alcanza), desarme (una causa y su solución por slide) y cruce (el mismo objeto ya le sirve).
Por slide: título de máximo 7 palabras + una idea de 1 o 2 frases + qué se ve en el dibujo: dónde está el personaje, qué hace y en qué estado está el objeto.
El personaje es siempre el mismo: [CÓMO ES, QUÉ ROPA O HERRAMIENTA LO IDENTIFICA].
Sin cifras que yo no te dé.
Cierre: el remate en una frase + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S87: fondo liso de color, título redondo y grande arriba con la parte clave en acento, idea corta debajo y, sobre una línea de piso, el personaje y el objeto dibujados en SVG con contorno oscuro y color plano).

---

### G78 · Un día por horas (tu vida arriba, el trabajo hecho abajo)
- **Mecánica:** M87 · **Soporte:** S88 lámina partida: arriba la foto de lo que haces a esa hora, en el corte un reloj, abajo el trabajo que avanzó; una cinta de un solo trazo pasa de una lámina a la siguiente · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre (vista en una sola cuenta) · **Referencias:** @claudeai · **9.716 likes** · 233 comentarios · 7 slides · https://www.instagram.com/p/Dg-l1zVGoBM/
- **Anatomía:** 1) portada: foto a sangre con el título («Un día de [LO QUE CUIDAS] sin que tú lo atiendas»), dos avisos cortos de tareas ya hechas y la cinta que sale por el borde derecho · 2-N) UNA hora por lámina: arriba la foto y «Mientras [haces algo de tu vida]…»; en el corte, la hora; abajo, «[lo que ya quedó hecho]» en una frase y una tarjeta que lo prueba (un aviso, una lista marcada, un chat). La cinta entra por la izquierda a la misma altura por la que salió · cierre: la última hora del día con la misma estructura, más baja, y comenta la palabra.
- **Por qué funciona:** vende el resultado sin hablar del servicio: quien lee se ve desayunando o cenando mientras algo se resuelve. La hora ordena la historia y hace que quiera llegar a la noche. La cinta cortada en el borde pide deslizar, y la tarjeta baja la promesa a una tarea concreta.
- **Error típico:** confundirla con G21: allá es la semana contada en papel; aquí cada lámina enfrenta tu vida y el trabajo que avanza a esa misma hora. Poner arriba también trabajo (se pierde el contraste). Una tarjeta vaga como «todo listo» en vez de la tarea exacta. Horas desordenadas. Una cinta que no coincide entre láminas o que pasa encima del texto. Prometer tareas que no haces.
- **Prompt de guion:**
```
Arma un carrusel «un día por horas» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Lo que hago por mi clienta en un día normal: [LISTA DE TAREAS REALES].
Elige [N] horas en orden, de la mañana a la noche. Por cada hora dame:
- arriba: «Mientras [algo agradable de su vida]…» (máximo 6 palabras) y qué foto poner;
- abajo: el trabajo que quedó hecho a esa hora, en una frase de máximo 9 palabras;
- la tarjeta que lo prueba: un aviso, una lista de 3 cosas marcadas o un chat de 2 mensajes, con detalles concretos.
Portada: «Un día de [LO QUE CUIDO] sin que tú lo atiendas» (dame 3 opciones de máximo 9 palabras) + dos avisos cortos de tareas hechas.
Usa solo tareas que yo te di. Sin cifras que yo no te dé.
Cierre: la última hora del día + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S88: foto de 680 px arriba con un velo parejo y la frase en serif blanca; la hora en una placa sobre el corte; abajo, la frase del trabajo y una tarjeta plana. La cinta es UN solo trazo SVG de 4320 px de ancho: cada lámina muestra su tramo con el `viewBox` corrido 1080 px, por detrás de los textos y las tarjetas).

---

### G79 · El alegato por comparaciones (un límite en portada, ejemplos cotidianos y el remate)
- **Mecánica:** M88 · **Soporte:** S89 cartel tipográfico: título enorme en mayúsculas + respuesta en serif itálica, un color de fondo distinto por lámina y la foto real de la comparación abajo · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre (vista en una sola cuenta) · **Referencias:** @prclarity.co · **2.195 likes** · 78 comentarios · 12 slides · https://www.instagram.com/p/DgFp0ZVFbIk/ — misma cuenta y mismo molde: https://www.instagram.com/p/DgK1C3zFUoS/ (1.602 likes · 43 comentarios · 12 slides)
- **Anatomía:** 1) portada: tu límite en UNA frase («Sin anticipo no aparto tu fecha.»), con la palabra que pesa enorme · 2-N) una comparación por lámina: un lugar cotidiano donde esa misma regla existe y nadie la discute («El avión no te guarda el asiento.») + una o dos frases que muestran qué pasa ahí · en versiones largas, entre las comparaciones y el final van 2 o 3 láminas con la razón de fondo (qué pagan de verdad, qué dejas de hacer) · cierre: «Conmigo es igual» + el remate en una frase + la razón humana + comenta la palabra.
- **Por qué funciona:** nadie se siente regañado: primero dice que sí al avión y al salón, y cuando llega tu caso ya aceptó la regla. Convierte una incomodidad de cobrar en una frase que otras colegas comparten porque la querían decir y no sabían cómo.
- **Error típico:** confundirla con G10 o G35: no son frases sueltas que se puedan cambiar de orden; cada comparación empuja al mismo remate. Mezclar dos límites en un carrusel. Comparaciones que no tienen la misma regla (si el ejemplo se puede discutir, se cae el alegato). Tono de pelea contra la clienta: el límite es firme, la voz es tranquila. Nombrar marcas reales.
- **Prompt de guion:**
```
Arma un carrusel «alegato por comparaciones» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. El límite que me cuesta sostener: [MI LÍMITE]. La razón real: [POR QUÉ LO NECESITO].
Portada: mi límite en UNA frase de máximo 7 palabras (dame 3 opciones y marca qué palabra va enorme).
Luego busca [N] situaciones cotidianas donde esa MISMA regla existe y nadie la discute (un pasaje, un salón, un hotel, un cine). Por cada una:
- título: qué no hace ese lugar por ti (máximo 8 palabras);
- respuesta: qué pasa ahí, en 1 o 2 frases cortas.
Descarta las comparaciones que alguien podría discutir y ordénalas de la más obvia a la más parecida a mi negocio.
Remate: «Conmigo es igual: [LA REGLA DICHA A FAVOR DE LA CLIENTA]» + una frase con mi razón real.
Tono firme y tranquilo, sin regañar. Sin nombrar marcas ni cifras que yo no te dé.
Cierre: «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S89: un color plano por lámina; título en grotesca condensada de 124 px en mayúsculas y respuesta en serif de 76 px con la parte clave en itálica; foto real de la comparación en los 680 px de abajo y una franja fija con el @ y el número. En la versión de solo texto se quita la foto y se agranda el título).

---

### G80 · «Si se ve así, el problema es…» (la señal a la vista, el diagnóstico y qué hacer)
- **Mecánica:** M89 · **Soporte:** S90 ficha de diagnóstico repetida: la misma frase arriba, la foto de la señal con un rótulo, el problema en grande y una caja «Qué hacer»; el color de fondo cambia por lámina · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre (vista en una sola cuenta) · **Referencias:** cuenta de estadística · **2.618 likes** · 20 comentarios · 7 slides · https://www.instagram.com/p/DaJJ30fDe-l/
- **Anatomía:** 1) portada: la promesa de aprender a leer una señal («Tu miga te dice qué salió mal») con la foto de lo que se va a revisar · 2) opcional: dónde mirar o cómo sacar la foto para comparar · 3-N) UNA señal por lámina, siempre igual: «Si tu [COSA] se ve así…» + la foto con la señal marcada + «El problema es que [causa]» + una línea que explica por qué + «Qué hacer:» con una acción · cierre: cómo se ve cuando está bien («no le cambies nada») + «¿Cuál se parece más a la tuya?» + comenta la palabra.
- **Por qué funciona:** quien lee no tiene que saber el nombre de su problema: mira la foto, la compara con la suya y se reconoce. Como cada lámina trae causa y arreglo, se guarda para la próxima vez, y la pregunta final se responde con una palabra.
- **Error típico:** confundirla con F01: F01 parte de una consecuencia contada; aquí la señal SE VE y la lectora la compara con la suya. Fotos que no se distinguen entre sí. Diagnosticar algo que la foto no muestra. Dar tres causas posibles y ninguna acción. Cambiar el orden de los bloques entre láminas: la repetición es lo que permite comparar. No usarla para salud ni para nada que necesite a un profesional que revise en persona.
- **Prompt de guion:**
```
Arma un carrusel «si se ve así, el problema es…» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Lo que mi clienta puede mirar o fotografiar: [LA COSA QUE DA SEÑALES].
Las fallas que más veo: [LISTA DE FALLAS REALES Y SU CAUSA].
Por cada falla dame, siempre en este orden:
- «Si tu [COSA] se ve así…»;
- qué se tiene que ver en la foto y un rótulo de máximo 5 palabras que nombre la señal;
- «El problema es que [CAUSA]» (máximo 5 palabras) + 1 frase que explique por qué pasa;
- «Qué hacer:» una sola acción que pueda hacer la próxima vez.
Usa solo causas que yo te di; si una señal puede tener varias, dime cuál es la más común y márcalo.
Portada: «Tu [COSA] te dice [QUÉ]» (dame 3 opciones de máximo 8 palabras).
Cierre: cómo se ve cuando está bien + «¿Cuál se parece más a la tuya?» + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S90: título fijo de 92 px, foto de 940 × 510 px con esquinas redondeadas, rótulo de la señal en una placa y, si hace falta, un círculo a mano sobre el detalle; el problema en 88 px, una explicación de 43 px y la caja «Qué hacer» anclada abajo. La misma posición en todas las láminas; solo cambian la foto, el texto y el color de fondo).

---

### G81 · El mismo objeto en N estilos (cambia solo el estilo; cada lámina es su propia muestra)
- **Mecánica:** M90 · **Soporte:** S91 el mismo objeto, en la misma posición, vestido con un estilo distinto en cada lámina; el fondo, la letra y el color también son de ese estilo · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre · **Referencias:** @marvelloux.academy · **775 likes** · 9 comentarios · 12 slides · https://www.instagram.com/marvelloux.academy/ (enlace a la cuenta: no se guardó el de la publicación) — en video: @theaigeekk · **18.578 likes** · **14.872 comentarios** · https://www.instagram.com/p/DfVYSrSxCJp/
- **Anatomía:** 1) portada: el objeto repetido con sus estilos lado a lado + una frase que dice qué es lo mismo y qué cambia («La misma mermelada con tres etiquetas distintas») · 2-N) un estilo por lámina: número + nombre del estilo escrito con la letra de ese estilo, el MISMO objeto grande al centro, y una frase con sus rasgos y para quién va («Una palabra y un color. Para vender en tiendas de diseño.») · cierre: el último estilo + «¿Cuál te llevas? 1, 2 o 3» + comenta la palabra.
- **Por qué funciona:** al dejar quieto el objeto, el ojo ve solo el estilo y lo entiende sin que se lo expliquen. Cada lámina sorprende porque parece de otro carrusel, y se desliza para ver el siguiente. Votar por un número es el comentario más fácil que existe, y quien está por encargar algo parecido lo guarda como muestrario.
- **Error típico:** cambiar también el objeto, el ángulo o el texto: si se mueve todo, ya no se compara nada. Confundirla con G38: en G38 cada nivel mejora al anterior; aquí ningún estilo es mejor, cada uno sirve para algo distinto, y por eso no se dice cuál gana. Nombrar el estilo y dejar la lámina con el diseño de siempre: el fondo y la letra también tienen que ser la muestra. Poner diez estilos que se parecen (mejor pocos y bien distintos).
- **Prompt de guion:**
```
Arma un carrusel «el mismo objeto en [N] estilos» para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. El objeto que se repite en todas las láminas: [UN PRODUCTO, PIEZA O ESPACIO MÍO, CON SU FOTO].
Elige [N] estilos de mi rubro que se vean MUY distintos entre sí. Ninguno es mejor que otro: cada uno sirve para algo.
Por cada estilo dame: el nombre en 1 a 3 palabras, los 2 rasgos que lo definen, para quién o para qué sirve (todo en una frase de máximo 12 palabras), los colores en hex, el tipo de letra y cómo queda el fondo.
Lo que NO cambia en ninguna lámina: el objeto, su posición, su tamaño y el texto que lleva.
Portada: el objeto con los [N] estilos lado a lado + una frase de máximo 8 palabras que diga qué es lo mismo y qué cambia (dame 3 opciones).
Sin cifras que yo no te dé.
Cierre: «¿Cuál te llevas?» para que respondan con un número + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S91: una sola foto del objeto recortada sin fondo, usada en todas las láminas; el estilo va encima como una capa de código —etiqueta, color, letra— con una sombra suave para que siga la forma; cada lámina tiene su fondo y su tipografía).

---

### G82 · De menor a mayor (portada con barras que suben y una opción por lámina, cada una más potente que la anterior)
- **Mecánica:** M91 · **Soporte:** S92 portada con barras que suben y la foto de cada opción encima; dentro, una opción por lámina con una escalerita que marca en qué escalón vas · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre (vista en una sola cuenta) · **Referencia:** @artem.novitckii · **8.149 likes** · **3.144 comentarios** · 12 slides · https://www.instagram.com/p/DgmdTsOFsTP/
- **Anatomía:** 1) portada: título con el orden dicho («Tres cafés, del más suave al más intenso») + una barra por opción, cada una más alta, con su foto arriba · 2-N) una opción por lámina, de la menor a la mayor: el nombre enorme, una frase de qué la hace distinta, una foto o prueba de cómo se ve, LA MISMA medida en todas (aquí, cuánta agua lleva por cada gramo de café) y la escalerita con el escalón encendido · cierre: la más potente + comenta la palabra. Con más de 5 opciones, el CTA puede ir en su propia lámina con todas las fotos juntas.
- **Por qué funciona:** la portada promete que lo mejor está al final, y la única forma de verlo es deslizar. La escalerita dice cuánto falta y nadie quiere quedarse a mitad de la subida. Como todas se miden con la misma vara, la lectora se ubica («yo voy por la segunda») y lo comenta.
- **Error típico:** que las barras suban y las opciones no: si la 4 no es más potente que la 3, se rompe la promesa; elige UNA medida y ordena por esa. Mostrar en la portada cuál es la última con su nombre y su explicación completa (basta con la foto y el nombre). Confundirla con F17 o G18: esas clasifican todo de una vez, en una sola tabla; aquí hay que deslizar para llegar al más potente. «Mayor» no es «mejor»: di para quién va cada escalón. Inventar puntajes («9 de 10»): la medida tiene que poder comprobarse.
- **Prompt de guion:**
```
Arma un carrusel «de menor a mayor» con [N] opciones para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Las opciones que manejo: [LISTA DE PRODUCTOS, MÉTODOS, TÉCNICAS O HERRAMIENTAS].
Primero elige UNA sola vara para ordenarlas (más suave a más intenso, más fácil a más difícil, más barato a más caro…) y dime por qué esa. Tiene que ser algo que se pueda medir o comprobar.
Ordénalas de menor a mayor con esa vara. Si dos empatan, deja solo una.
Por cada opción: el nombre (máximo 3 palabras), una frase de qué la hace distinta (máximo 12 palabras), el dato de la vara (la MISMA medida en todas) y qué foto o captura mía la demuestra.
Portada: un título de máximo 9 palabras que diga el orden («[N] [COSAS], de la más [X] a la más [Y]»). Dame 3 opciones.
Si no te di un dato, pregúntamelo: no inventes puntajes ni cifras.
Cierre: la opción más potente + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S92: portada con barras planas de alto creciente y la foto redondeada de cada opción sobre su barra; en las internas el color de fondo se vuelve más fuerte en cada escalón, con la escalerita arriba a la derecha y la medida dibujada con íconos repetidos).

---

### G83 · Lo que le pedirías a tu rubro (deseos que aún no existen: el pedido y, al deslizar, cómo se vería)
- **Mecánica:** M92 · **Soporte:** S93 parejas de láminas: en una el pedido con letra enorme, en la siguiente la maqueta de cómo se vería, rotulada «idea, no existe» · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre (vista en una sola cuenta) · **Referencia:** @guille.colladomk · **2.400 likes** · 101 comentarios · 14 slides · https://www.instagram.com/p/DhOKF2RCKeU/
- **Anatomía:** 1) portada: a quién se lo pides y que todavía no existe («Lo que le pido a mi maleta y todavía no existe») · 2) el pedido número 1, en letra enorme, con la molestia real que lo provoca en una frase · 3) «Se vería así»: la maqueta de esa idea sobre una foto real, con la etiqueta «IDEA · NO EXISTE» y dos notas de cómo funcionaría · se repite la pareja pedido + maqueta de 3 a 6 veces · cierre: «¿Qué le pides tú?» + comenta la palabra.
- **Por qué funciona:** el pedido dice en voz alta una molestia que tu clienta vive y nadie nombra, y ella piensa «¡por fin!». La maqueta va en la lámina siguiente, así que hay que deslizar para verla. Demuestra que conoces el rubro por dentro, sin presumir. Y todos tienen un deseo propio para sumar en los comentarios, que de paso te dicen qué les duele.
- **Error típico:** confundirla con G02: esto NO es una noticia; si alguien cree que ya salió, pierdes su confianza. Lo imaginado va rotulado SIEMPRE, dentro de la imagen y no solo en el texto de la publicación. Pedir algo que ya existe (búscalo antes). Pedidos vagos («que sea mejor»): tiene que ser una función que se pueda dibujar. Quedarse en la queja sin enseñar cómo se vería. Usar el logo o la pantalla de una marca real de forma que parezca un anuncio suyo.
- **Prompt de guion:**
```
Arma un carrusel «lo que le pedirías a [MI RUBRO, PRODUCTO O HERRAMIENTA]» para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Las molestias que más escucho de mis clientas: [LISTA].
Dame [N] deseos (de 3 a 6) que TODAVÍA NO EXISTAN. Antes de proponer cada uno, busca si ya existe algo así; si existe, cámbialo.
Por cada deseo: el pedido en máximo 6 palabras («Que lave mi ropa mientras vuelo»), la molestia real que lo provoca en una frase con un poco de humor, y cómo se vería: qué foto uso, qué le agrego encima y 2 notas cortas de cómo funcionaría.
Escribe «IDEA · NO EXISTE» en cada lámina donde se vea lo imaginado.
Portada: a quién se lo pido + que todavía no existe, en máximo 10 palabras (dame 3 opciones).
Sin cifras que yo no te dé y sin fechas de lanzamiento.
Cierre: «¿Qué le pides tú?» + «comenta [PALABRA] y te mando [REGALO]».
Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S93: fondo plano de color, el objeto recortado sin fondo, el pedido en mayúsculas muy gruesas con el remate en letra manuscrita; la maqueta se arma montando dos fotos reales o una pantalla dibujada, con la etiqueta roja «IDEA · NO EXISTE» y notas blancas unidas por una línea).

---

### G84 · Mira lo que otros hicieron con esto (una pieza real de tu comunidad por lámina, con crédito)
- **Mecánica:** M93 · **Soporte:** S94 tarjeta de publicación con el nombre, el @ y las palabras de quien lo hizo + la foto grande de su pieza; portada con las piezas inclinadas alrededor del título · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre · **Referencias:** @openai · **20.991 likes** · 286 comentarios · 16 slides · https://www.instagram.com/p/Dg-L5bdG2z8/ — @technology · **7.777 likes** · 82 comentarios · 14 slides · https://www.instagram.com/p/Dgv5SkpjfM2/
- **Anatomía:** 1) portada: 5 o 6 fotos de piezas asomando arriba y abajo + una frase al centro («Mira lo que tejieron con nuestra lana») · 2-N) una tarjeta por lámina: quién la hizo (nombre y @), lo que esa persona cuenta en 1 o 2 frases, la foto grande de lo que hizo y dos datos para repetirlo (qué es y con qué lo hizo) · cierre: la pieza más fácil de imitar + comenta la palabra y te mando cómo se hace.
- **Por qué funciona:** la prueba no la das tú: la dan personas con nombre que ya lo hicieron. Cada lámina abre una curiosidad nueva («¿y la siguiente qué hizo?»), quien aparece la comparte con su gente, y quien mira piensa «eso lo puedo hacer yo».
- **Error típico:** confundirla con G70: allá son respuestas a una pregunta; aquí son cosas hechas, así que la foto de la pieza manda. Publicar sin permiso o sin crédito: pide permiso por mensaje, escribe el @ y etiqueta. Corregir las palabras de la persona hasta que suenen a anuncio. Fotos chicas o de catálogo: tienen que ser las que esa persona te mandó.
- **Prompt de guion:**
```
Arma un carrusel «mira lo que otros hicieron con esto» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Lo que usaron: [MI PRODUCTO, CLASE, RECETA O MÉTODO].
Las piezas que me dieron permiso de mostrar: [POR CADA UNA: NOMBRE, @, QUÉ HIZO, QUÉ ME ESCRIBIÓ, FOTO].
Usa SOLO esas personas y sus palabras. Puedes acortarlas, pero no inventes frases, nombres ni resultados. Si me falta alguna, dime qué pedirle.
Portada: una frase de máximo 8 palabras que empiece con «Mira lo que…» y diga con qué lo hicieron (dame 3 opciones).
Por slide: nombre y @, su frase (máximo 18 palabras), qué pieza es y con qué la hizo (máximo 6 palabras cada dato).
Ordena de la más llamativa a la más fácil de imitar.
Cierre: la más fácil + «comenta [PALABRA] y te mando [REGALO: CÓMO SE HACE ESA PIEZA]».
Escríbeme también el mensaje corto para pedir permiso a cada persona. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S94: tarjeta clara de 952 px con esquinas de 44 px sobre un color liso distinto en cada lámina; círculo con la inicial o la foto de la persona, nombre y @, su frase en serif de 50 px, foto de 600 px de alto y dos datos abajo; portada con seis fotos inclinadas y el título al centro).

---

### G85 · El cementerio (lo que desapareció por un cambio: qué era, qué lo reemplazó y la ironía final)
- **Mecánica:** M94 · **Soporte:** S95 cada lámina es una lápida con el nombre de lo que se fue, su foto y dos frases; un personaje chico pasea por el cementerio de la portada al cierre · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre (vista en una sola cuenta) · **Referencias:** @okaashish · **17.289 likes** · 233 comentarios · 11 slides · https://www.instagram.com/p/DemPt4GD_N8/
- **Anatomía:** 1) portada: «El cementerio de [tu rubro]» + una línea que dice qué cambio lo causó («Lo que el celular dejó sin trabajo») + las lápidas con el dibujo de cada cosa · 2-N) una lápida por lámina: el nombre, su foto, qué era en 1 o 2 frases con un recuerdo que se sienta, y «lo reemplazó…»; si aún queda algo vivo, se dice abajo («Todavía respira: en talleres y escuelas») · penúltima o última) «La ironía»: lo que el cambio no pudo reemplazar o lo que se perdió por el camino · cierre: comenta la palabra (puede ir en la misma lámina de la ironía).
- **Por qué funciona:** la nostalgia hace comentar («yo todavía tengo uno») y enviar a quien vivió esa época. El cementerio convierte una lista de datos en un paseo: ya ves las lápidas en la portada y quieres saber de quién es cada una. La ironía del final te deja a ti como quien entiende el cambio.
- **Error típico:** confundirla con G02 o G25: no es una noticia ni una opinión sobre lo que viene; solo entran cosas que de verdad desaparecieron o casi. Un año, una cifra o un cierre que no puedas comprobar no va. Dar por muerto algo que se sigue usando: dilo con «todavía respira». Burlarte de quien aún lo usa. Terminar sin la ironía: queda una lista de cosas viejas.
- **Prompt de guion:**
```
Arma un carrusel «el cementerio» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. El cambio que transformó mi rubro: [QUÉ CAMBIÓ].
Propón 8 objetos, oficios o costumbres de mi rubro que desaparecieron o casi por ese cambio. Marca cuáles siguen vivos en algún lugar y no los des por muertos. Yo elijo [N].
Por cada uno: nombre (máximo 4 palabras), qué era con un detalle que se pueda recordar (máximo 18 palabras) y qué lo reemplazó (máximo 15 palabras).
Pon un año o una cifra solo si me das el enlace de la fuente. Si no, escríbelo sin número.
Portada: «El cementerio de [MI RUBRO]» + una línea de máximo 8 palabras con el cambio que lo causó.
La ironía: 2 frases sobre lo que el cambio no pudo reemplazar, conectadas con lo que yo hago.
Cierre: «comenta [PALABRA] y te mando [REGALO]». Dime qué foto o dibujo va en cada lápida. Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S95: noche lisa, pasto dibujado en SVG y una lápida de 900 px con la foto enmarcada; nombre en letra gótica legible, textos en sans humanista de 45 px, un letrero de madera clara para lo que sigue vivo y un fantasma chico que acompaña todo el recorrido).

---

### G86 · Todo lo que hizo por mí en 24 horas (un ayudante que aparece HACIENDO cada tarea)
- **Mecánica:** M95 · **Soporte:** S96 un ayudante con cara, brazos y siempre el mismo diseño, dibujado en plena tarea + titular en pasado con exclamación + una frase de cómo pasó; fondos lisos de dos colores que se alternan · **Motor:** A
- **Origen:** sumada el 28-dic-2026 desde las referencias de noviembre y diciembre (vista en una sola cuenta) · **Referencias:** @juliaanasantos · **20.302 likes** · 34.267 comentarios · 7 slides · https://www.instagram.com/p/DgkY-76FTLw/
- **Anatomía:** 1) portada: foto real de ti o de tu lugar con el ayudante metido en la escena + «Todo lo que [mi ayudante] hizo por mí en 24 horas» · 2-N) una tarea por lámina: el titular en pasado y con exclamación («¡Cubrió el turno de la tarde!»), una o dos frases que cuentan qué pasó, y el ayudante HACIENDO esa tarea con el objeto en la mano y la prueba a la vista (la hoja, la lista, el pedido) · cierre: lo que ganaste tú («¡Y me dejó salir a las 6!»), el ayudante en grande saludando + comenta la palabra para recibir lo mismo que usaste.
- **Por qué funciona:** una herramienta aburrida se vuelve alguien que trabaja para ti, y a ese alguien se le toma cariño. El pasado con exclamación suena a chisme feliz, no a lista de funciones, y cada tarea hace pensar «yo también necesito uno». Como el regalo es justo lo que hizo el trabajo, pedirlo es el paso natural: la referencia tuvo más comentarios que likes.
- **Error típico:** confundirla con G16: allá enseñas lo que TÚ construiste con pantallas; aquí el protagonista es el ayudante y sus tareas. Poner al ayudante parado y sonriendo: tiene que estar haciendo la tarea. Cambiarle la cara, el color o las proporciones entre láminas. Contar tareas que no pasaron o que no cabían en ese tiempo. Usar la mascota de una marca ajena: dibuja la tuya a partir de tu herramienta.
- **Prompt de guion:**
```
Arma un carrusel «todo lo que hizo por mí en 24 horas» de [N] slides para [MI CLIENTA IDEAL] sobre [TEMA].
Mi negocio: [QUÉ VENDO Y A QUIÉN]. Mi ayudante es: [UNA PLANTILLA, LIBRETA, APARATO, SISTEMA O PRODUCTO QUE DE VERDAD USO].
Lo que hizo en un día real: [LISTA DE TAREAS QUE SÍ PASARON]. Usa solo esas y no inventes resultados ni cifras.
Por tarea: un titular en pasado con exclamación (máximo 7 palabras, empieza con el verbo), 1 o 2 frases de qué pasó (máximo 20 palabras) y qué está haciendo el ayudante en el dibujo, con qué objeto en la mano y qué prueba se ve al lado.
Diseña al ayudante una sola vez: forma, colores, cara, brazos y zapatos. Repite esa descripción igual en todas las láminas.
Portada: «Todo lo que [MI AYUDANTE] hizo por mí en 24 horas» + qué foto mía va de fondo.
Ordena las tareas según la hora en que pasaron.
Cierre: lo que gané yo ese día + «comenta [PALABRA] y te mando [REGALO: LO MISMO QUE USÉ]». Tutea.
```
- **Fabrica:** `carrusel-formatos-f100k` (HTML libre S96: el ayudante es un solo dibujo SVG hecho por código que se reutiliza cambiando brazos, boca y objetos; titular de 112 px arriba, frase de 46 px, fondo liso que alterna dos colores y una foto real solo en la portada con el título en cintas planas).

---

## EN OBSERVACIÓN (Top Carousels, 3-nov-2026)

Vacía: las 9 mecánicas que estaban aquí (vistas en una sola cuenta) pasaron a G48–G56 el 3-nov-2026.

## MAPA DE SKILLS

| Qué necesitas | Skill que ya existe | Cubre fichas |
|---|---|---|
| Escribir el guion de cualquier carrusel | `carrusel-viral-formula100k` | todas |
| Clonar el estilo de un link o captura | `clonador-carrusel-formula100k` | F01, F02, F10, F13, F15 (hoy es el conector universal) |
| Maquetar con tus fotos (scrapbook / editorial oscuro) | `carrusel-render-formula100k` | F09, F10, F11, F12, F15 |
| Tu foto + bloques de texto | `carrusel-organico-f100k` | F09 |
| Ilustraciones consistentes | `carrusel-ilustrado-formula100k` | F16 (adaptando estilo) |
| Fotos IA con tu cara | `higgsfield-carrusel-generador` | F14 |
| Imágenes sueltas (recortes, fondos, stickers) | `banana` | F05, F06, F18, F20 |
| Capturas de pantalla limpias | `capturas-tutorial-formula100k` | F03 |
| Caso de éxito con cifras verificadas | `carrusel-caso-exito-f100k` | F02 |
| Portada que se mueve | `portada-video-carrusel-formula100k` | cualquiera |

**Huecos que tenía la v1 y cómo quedaron (14-sep):**
1. Soportes de papel con texto fiel (F04, F06, F07, F08) → `papel.html`, y ahora el texto cae sobre los renglones.
2. Composiciones partidas y en cuadrícula (F01, F02, F05) → `split.html` (F05 sigue provisional sin arte IA).
3. Datos visuales (F17, F18, F19) → `datos.html` (F18 con fondo IA sin probar).
4. Garabatos sobre tu foto (F13) → `garabato.html`.
5. Router → `carrusel-formatos-f100k`, que ahora cubre las 60 fichas y entrega prompts para Gemini, ChatGPT y cualquier chat.
6. Fichas G y estilos de la guía maestra → HTML libre revisado por `build.js`.

| Qué necesitas | Skill |
|---|---|
| Cualquier ficha G en HTML | `carrusel-formatos-f100k` (HTML libre + estilo del soporte) |
| Hacerlo fuera de Claude Code | `prompts-por-plataforma.md` (Gemini · ChatGPT · HTML en cualquier chat) |

## ANEXO · CÓMO SE MAPEAN LAS FUENTES

Las fichas G01–G13 salen de la Guía de Formatos del Grimorio; los 25 estilos de `estilos-guia-maestra.md`
son SOPORTES y pieles, cada uno mapeado a S1–S28.

### Grimorio → catálogo
| Grimorio | Queda como |
|---|---|
| `carrusel-checklist` | G01 |
| `carrusel-noticias` | G02 |
| `que-tipo-eres` | G03 |
| `carrusel-secreto` | G04 |
| `carrusel-recursos` | G05 |
| `carrusel-glosario` | G06 |
| `carrusel-caso-estudio` | G07 |
| `carrusel-plantilla` | G08 |
| `carrusel-swipe-embudo` | G09 |
| `carrusel-frases` | G10 |
| `carrusel-errores-propios` | G11 |
| `carrusel-confesion-personal` | G12 |
| `carrusel-de-a-a-b` | G13 |
| `carrusel-paso-a-paso` | alias M2 → F04 / F08 / F09 |
| `carrusel-comparativo` | alias M9 → F18, con maqueta A│B en S20 |
| `carrusel-storytelling` | alias M6 → F11 / F12 |
| `infografia-ia` | alias M10 → F19 |

### Guía maestra → soportes
| Estilo | Soporte | Lo usan |
|---|---|---|
| 01 Bold statement | S17 (piel) | G09 |
| 02 Minimalista limpio | S17 (piel) | G10 |
| 03 Dark neón tech | S17 (piel) | G02 (alternativa) |
| 04 Editorial revista | S18 | G06 |
| 05 Pastel & emoji | S17 (piel) | G03 |
| 06 Gradiente fluido | S12 | F15 |
| 07 Glassmorphism | S17 (piel) | cualquier ficha tipográfica |
| 08 Scrapbook humano | S14 | F20, F06 |
| 09 Dato gigante | S17 (piel) | G07 |
| 10 Split imagen IA + texto | S19 | F16, F14 (alternativa) |
| 11 Full bleed atmosférico | S7 | F10, F11, G11 |
| 12 Mitos vs realidad | S20 | G04 |
| 13 Checklist | S21 | G01 |
| 14 FAQ tipo chat | S22 | G15, G12 |
| 15 Antes / después | S20 | G14 |
| 16 Brutalist / swiss | S17 (piel) | F14 (versión tipográfica), G04 (alternativa) |
| 17 Recibo / ticket | S23 | G05 (versión «la cuenta»), ofertas |
| 18 Code editor / terminal | S24 | G08 (prompts), F03 (alternativa) |
| 19 Y2K chrome | S17 (piel) | G03 (audiencia joven) |
| 20 Acid maximalista | S17 (piel) | G09 (nichos creativos) |
| 21 Bento grid | S25 | G05 |
| 22 Data-viz | S16 / S15 | F17, F18, F19 |
| 23 Newspaper | S26 | G02 |
| 24 Notes-app / tweet | S27 | G08, G12 |
| 25 Progress bar | S28 | G13, F04 (alternativa) |

### Avisos sobre las referencias
- **Sin referencia real todavía:** G10, G12, G13.
- **Sin captura (solo descripción):** F12, F13, F14, F15, F16.
- **F20 y G02:** no se muestran las capturas originales (contenido de salud peligroso y una persona real ridiculizada). Se copia la mecánica, nunca ese contenido.
