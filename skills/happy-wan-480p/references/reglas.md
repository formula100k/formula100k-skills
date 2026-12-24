# Reglas de Happy Wan 480p (aprendidas a punta de tomas rechazadas)

## Lo que el modelo acepta
- Duración: de 2 a 45 s por clip. Resolución: se pide **480p** (si no se dice, sale en 720p y cuesta más).
- `image_references`: hasta 50 (lo sano: 8 o menos). `video_references`: hasta 10 videos que sumen ≤45 s. `audio_references`: hasta 10 audios de 2 a 45 s cada uno.
- `start_image` (cuadro inicial) **no se puede combinar con referencias**. Nunca lo uses en una serie: sin referencias, el personaje sale distinto.

## Lista de revisión de cada prompt
1. Arranca con el **look** de la biblia más la estética de la ficha visual (óptica, luz, composición, colores y texturas) y pide el mismo look en todos los cuadros.
2. Cada personaje en cuadro tiene **su cara + UNA hoja** (la del estado de esa escena). Nunca dos hojas del mismo personaje: el modelo mezcla los trajes.
3. Dice la **altura y la escala real** («1.65 m tall, real-world scale»). Si el guion dice «se ve chiquito», el prompt dice que es por el encuadre, no por su tamaño.
4. Dice qué imagen es qué («image 1 = ANA face…») y que se copien tal cual.
5. Lleva el **block-in como video de referencia** y dice qué color de bloque es cada personaje y que nunca se vean los bloques grises.
6. Si hay asientos fijos, lleva **SEATING LOCK**.
7. Lleva la **regla de actuación**: hablan MIENTRAS hacen algo.
8. Lleva el **ritmo** de la ficha: de 2,2 a 2,7 palabras por segundo, el número exacto de planos, el final al mismo ritmo que el principio, 1 o 2 s de reacción muda al final.
9. Cada réplica con su tiempo, su tono y el **timbre de voz** («deep adult male voice…»). Si hay voces subidas: «AUDIO 1 = ANA», en el mismo orden en que se subieron, y solo las de quienes hablan en esa escena.
10. Objetos concretos y sin marca; sin letras ni música.

## Si sale…
| Problema | Por qué pasa | Arreglo |
|---|---|---|
| Se come cortes o junta planos | La toma es larga y lleva muchos | Escena de 10 a 20 s; o baja un nivel el ritmo de esa escena sin pasar de 3 planos cada 10 s |
| Se ve plano, con luz pareja, sin ambiente | El lugar no tiene una fuente de luz clara | Di en `luz_en` una sola fuente con nombre y posición, y que el resto quede en sombra |
| El diálogo se acelera al final y no se entiende | Demasiadas palabras para la duración | Escena ≤110 palabras en 45 s; pártela con guion-de-episodio (`--partir`) |
| Habla quieto, tieso, mirando a cámara | Faltó acción o block-in | Una acción física por réplica en el guion + el previs como referencia |
| Le cambió la cara | Faltó la cara en las refs, o la imagen era chica | Cara + hoja de REFS_OFICIALES, imágenes ≥1024 px |
| Se mezcló la ropa o apareció otro traje | Dos hojas del mismo personaje | Solo la hoja del estado de esa escena |
| Tiene los dos brazos y en el guion perdió uno | El modelo copia la hoja antes que el texto | Hoja por estado (hojas-de-personaje, 2B) |
| Aparecen letras raras («TIRED», nombres) | La hoja tenía rótulos | Rehacer la hoja sin letras |
| Sale un logo de marca real | El modelo pinta logos aunque digas «sin marca» | Describe el objeto concreto: «blank lid with no logo» |
| Alguien gigante o en miniatura | El prompt habló del tamaño en el cuadro | Escala explícita + «se ve pequeño solo por el encuadre» |
| Cambian de asiento o de lado | Sin bloqueo de posiciones | `asientos_fijos: true` + block-in |
| Voz de otro personaje (una mujer con voz de hombre) | Voces sin asignar | Subir muestras y «AUDIO n = NOMBRE» |
| «Algo salió mal» al instante | Imagen de referencia muy chica | Reescalar a ≥1024 px |
| «Puede contener contenido sensible» | Casi siempre es el previs, no las hojas | Revisar el block-in (figuras, poses) y volver a renderizar |
| Se ven los bloques grises | El prompt no dijo que es solo guía | La frase «render everything in the final look» tiene que estar |
