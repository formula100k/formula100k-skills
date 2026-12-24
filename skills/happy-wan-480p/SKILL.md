---
name: happy-wan-480p
description: Quinta skill de «Mi primera serie». Optimiza el modelo de video Happy Wan de Higgsfield a 480p para series con personajes consistentes. Sube los previs del block-in y las voces, arma un prompt por escena con todas las reglas que evitan los errores típicos (cara que cambia, ropa que se mezcla, personaje tieso que habla quieto, diálogo acelerado al final, logos que aparecen, gente que cambia de asiento), calcula el costo, pide permiso, lanza 1 toma por escena, la baja y la revisa. Activar con «lanza las tomas», «graba mi episodio con IA», «cuánto cuesta mi episodio», «relanza la escena 2», «revisa esta toma», «Happy Wan». Necesita REFS_OFICIALES.txt (hojas-de-personaje), escenas.json (guion-de-episodio) y los previs (block-in-blender).
---

# Happy Wan 480p

Happy Wan hace el video con el diálogo hablado por los personajes, en un solo clip de hasta 45 s. Lo hace bien si le das tres cosas: **cómo se ven** (las hojas), **dónde está la cámara** (el block-in) y **cómo hablan** (el prompt con tiempos). Esta skill junta las reglas que salieron de muchas tomas rechazadas; están en `references/reglas.md` y los scripts ya las aplican.

## Reglas de siempre
- Español neutro, de tú, sin palabras técnicas.
- Haz SOLO el paso que te pidieron. Muestra el resultado, pide el OK y detente.
- **Siempre 480p y 1 toma por escena.** Nunca 2 o 4 variantes «para elegir». Si una sale mal, se corrige el prompt y se relanza solo esa.
- **Nada se lanza sin permiso**: antes calcula el costo de todas las tomas con la herramienta de Higgsfield que estima el costo de video, di el total y el saldo, y espera su «sí».
- El look, la luz, la óptica, los colores, la cámara y el ritmo salen de `mi-serie/ficha_visual.json`: el script los pone iguales en todos los prompts. Nunca los escribas a mano en una sola toma, porque esa toma se vería de otra película.
- Lee `mi-serie/REFS_OFICIALES.txt`: esos ids mandan. No vuelvas a subir hojas que ya tienen id.
- Antes de reemplazar un archivo, avisa. Al cerrar cada paso, una línea en `mi-serie/avance.md`.
- Si Higgsfield responde que no hay créditos, díselo con esas palabras y detente.

## Cómo se sube un archivo a Higgsfield
Pedir subida (te da una dirección y un `media_id`) → `curl -X PUT --data-binary @archivo "<dirección>"` con el tipo que te indique → confirmar la subida. Las imágenes miden al menos 1024 px de lado (las chicas fallan con «Algo salió mal»).

## Paso 6A · Preparar, calcular y pedir permiso
1. **Previs:** sube cada `mi-serie/ep01/blockin/escNN_previs.mp4` y anota su id en `mi-serie/ep01/medias.json`: `{"esc01": {"previs": "<id>"}, …}`.
2. **Voces (opcional, recomendado si hay 2 o más personajes):** si `mi-serie/voces/NOMBRE.mp3` existe (de 2 a 45 s, solo esa voz, sin música), súbela y anótala en REFS_OFICIALES como `NOMBRE | voz | <id> | voces/NOMBRE.mp3`. Si no tiene, ofrécele hacer una muestra de 8 a 15 s con las voces de Higgsfield (texto neutro en español con el timbre de la biblia) y que la apruebe escuchándola. Sin muestra, el prompt describe la voz con palabras (funciona, pero puede variar entre escenas).
3. **Inglés:** en `escenas.json` escribe `set_en` y `luz_en` de cada escena y `accion_en` de cada plano (y `tono_en` si el tono es raro). El diálogo se queda en español. Objetos concretos y sin marca: «plain matte black laptop, blank lid with no logo».
4. Arma los prompts:
   ```bash
   python3 scripts/armar_prompts.py mi-serie/ep01
   ```
   Tiene que decir **LISTO ✓**. Si dice qué falta, arréglalo (o dile qué skill lo hace) y vuelve a correrlo.
5. Lee cada `mi-serie/ep01/prompts/escNN.txt` contra `references/reglas.md` (lista de revisión). Corrige lo que haga falta en `escenas.json`, no a mano en el prompt, y vuelve a armar.
6. Calcula el costo de cada pedido de `mi-serie/ep01/lote.json` (mismos parámetros) y súmalo. Dile: cuántas escenas, cuántos segundos, cuántos créditos en total y su saldo. **Espera su «sí».**

## Paso 6B · Lanzar
1. Lanza los pedidos de `lote.json` en lote (de a 12 como máximo), con `model: happy_wan`, `resolution: 480p`, `aspect_ratio: 9:16` y la duración de cada escena. Anota cada job en `mi-serie/ep01/jobs.json`: `{"esc01": {"job": "<id>", "estado": "lanzado"}}`.
2. Espera a que terminen (consultando los jobs, sin lanzarlos de nuevo). Si uno falla, anota el error y no relances todavía.
3. Baja cada video terminado a `mi-serie/ep01/tomas/escNN.mp4` (si ya existe, guarda el viejo como `escNN_v1.mp4`).
4. Dile cuántas salieron, cuántas fallaron y por qué, en palabras simples.

## Paso 6C · Revisar y relanzar solo las malas
Por cada toma:
```bash
python3 scripts/verificar.py mi-serie/ep01/tomas/esc01.mp4
```
- Mira tú la tira de cuadros (`escNN_tira.jpg`) contra las hojas: ¿misma cara y ropa? ¿letras, logos, bloques grises? ¿alguien cambió de lugar o de asiento? ¿alguien gigante o en miniatura? ¿Respeta los cortes del previs y la luz de la prueba de look (`mi-serie/estilo/ancla.png`)? El grano y el halo no se juzgan aquí: se ponen en el montaje.
- Lee el ritmo: ⚠ arriba de 4 palabras por segundo o si el final va más rápido.
- Ábrele el video para que lo vea y pregúntale si se entiende todo.

Si una toma falla, busca la causa en la tabla de `references/reglas.md` («Si sale…»), corrige `escenas.json`, vuelve a armar **solo esa** (`python3 scripts/armar_prompts.py mi-serie/ep01 esc02`), di el costo, pide permiso y relánzala. Máximo 2 intentos por escena; si sigue mal, cámbiale algo a la escena (más corta, menos personajes en cuadro, otro plano).

Cuando todas estén aprobadas, márcalas `"estado": "aprobada"` en `jobs.json` y dile que sigue la skill **montaje-de-mi-serie**.
