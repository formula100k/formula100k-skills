---
name: guion-de-episodio
description: Tercera skill de «Mi primera serie». Escribe el guion de un episodio con la biblia aprobada, lo pasa a escenas de máx. 45 s y 110 palabras (las parte si se pasa; lo ideal son tomas de 10 a 20 s), hace que un personaje pida la palabra del regalo, y desglosa cada escena en planos (mínimo 3 cada 10 segundos) con la cámara y el ritmo de la ficha visual, todo en mi-serie/epNN/guion.md (para leer) y mi-serie/epNN/escenas.json (lo que leen block-in-blender, happy-wan-480p y montaje-de-mi-serie). Activar con «escribe el episodio 1», «guion de mi serie», «mide el ritmo de mi guion», «desglosa en planos», «parte esta escena». NO genera imágenes ni video.
---

# Guion de episodio

El guion no solo dice qué pasa: también decide si el video se va a entender. Si una escena trae demasiadas palabras, el modelo de video acelera el final y nadie entiende nada. Por eso aquí se mide.

## Reglas de siempre
- Español neutro, de tú. Una pregunta por mensaje.
- Haz SOLO el paso que te pidieron. Muestra el resultado, pide el OK y detente.
- Lee `mi-serie/biblia.md` (tiene que estar aprobada), `mi-serie/ficha_visual.json` (estética, cámara y ritmo) y `mi-serie/REFS_OFICIALES.txt`. Solo escribes con personajes y lugares que ya tienen hoja o foto; si hace falta uno nuevo, dile que primero lo haga con hojas-de-personaje.
- Antes de reemplazar un archivo, avisa. Al cerrar cada paso, una línea en `mi-serie/avance.md`.
- La carpeta del episodio es `mi-serie/ep01/` (o el número que toque).

## Cómo se escribe una escena que funciona en video
- **Una escena = un clip de máximo 45 s y máximo 110 palabras de diálogo.** Más corto es mejor: **de 10 a 20 s**, porque cada toma lleva muchos cortes y el modelo se pierde en las largas.
- **Los personajes hablan MIENTRAS hacen algo** (cocinan, manejan, buscan algo, se pelean por un objeto). Nunca «se detiene y habla a cámara»: el modelo deja al personaje tieso.
- Réplicas cortas (de 4 a 15 palabras). Mejor muchas réplicas cortas que un monólogo.
- Cada escena termina con 1 o 2 segundos de reacción sin diálogo.
- Acciones que se ven: lo que se piensa no se filma. «Está nerviosa» → «se truena los dedos y no mira a Luis».
- Objetos con nombre concreto y sin marca: «una laptop negra mate sin logo», no «su Mac».
- Siglas como se escriben normalmente («3D», no «tres D»): el modelo las pronuncia bien.
- **Un objeto que vuelve:** algo raro se ve desde la primera escena sin que nadie lo explique, reaparece a la mitad y remata el final. Así se queda en la cabeza.
- **Alguien escucha:** en cada escena hay una reacción muda que vale tanto como la réplica.
- **El regalo es la salida del problema, no un anuncio.** El problema de su clienta causa el drama, el regalo ayuda a resolverlo y en la última escena un personaje pide la palabra con su propia forma de hablar («Comenta RECETA y te la mando, pero no le digas a Luis»). La palabra va en MAYÚSCULAS en el texto. Después puede ir un remate corto. Si la biblia dice `regalo: ninguno`, se salta.
- El primer segundo engancha: la primera escena arranca con conflicto o con algo raro, no con un saludo.

## Paso 4A · El guion
Pregúntale de qué trata el episodio (si no lo sabe, propón 3 ideas de una línea con los personajes de la biblia y que elija). Escribe `mi-serie/ep01/guion.md` así:
```
# Episodio 1 · Título
## esc01 · Lugar · día/noche · personajes
Acción en presente, corta.
ANA (molesta, mientras abre el refri): ¿Otra vez te comiste mi pastel?
LUIS (con la boca llena, escondiendo el plato): ¿Cuál pastel?
(Reacción: Ana lo mira fijo. Luis traga.)
```
Antes de mostrarlo, léelo como en voz alta: si una línea suena a anuncio o nadie la diría así, cámbiala. Muéstraselo y espera su OK. Corrige lo que diga.

## Paso 4B · Medir el ritmo
1. Pasa el guion aprobado a `mi-serie/ep01/escenas.json` con el formato de `assets/escenas.ejemplo.json`: arriba `serie`, `episodio`, `estilo`, `look`, `regalo` (`{"que": "…", "palabra": "RECETA"}`, o no lo pongas si no hay) y `personajes` (altura, un color de block-in distinto y chillón para cada uno, y la voz en inglés, todo de la biblia); por escena `id`, `lugar`, `set` (qué hay y dónde, en metros), `luz`, `duracion`, `asientos_fijos`, `personajes`, `posiciones` y `lineas` (quién, tono, texto, plano). Los planos van provisionales (3 iguales) hasta el 4C.
2. Corre:
   ```bash
   python3 scripts/revisar_escenas.py mi-serie/ep01/escenas.json --partir --tiempos
   ```
   - `--partir` corta, por réplicas enteras, cualquier escena de más de 110 palabras o cuyo diálogo pida más de 20 s (quedan esc01a, esc01b…).
   - `--tiempos` pone cuándo empieza y termina cada réplica a la velocidad de su ritmo (de 2,2 a 2,7 palabras por segundo), con aire entre réplicas.
3. Dile en simple qué cambió («la escena 2 era muy larga y la partí en dos de 30 s»), cuánto dura el episodio en total y espera su OK.

## Paso 4C · Desglose en planos
**La regla: mínimo 3 planos cada 10 segundos, con corte seco.** Cuántos exactamente lo dice el ritmo de la ficha (3, 4 o 5). Empieza con la propuesta automática, que ya trae encuadres variados, lentes y movimientos de su cámara y cortes a quien escucha:
```bash
python3 scripts/revisar_escenas.py mi-serie/ep01/escenas.json --planos
```
(Reemplaza los planos que hubiera: úsalo solo al empezar el desglose. Si ya había planos trabajados, avísale antes.)

La propuesta es un punto de partida. **Tú escribes la `accion` de cada plano** y cambias lo que la historia pida, sin dejar huecos entre planos:
- Dos planos seguidos nunca muestran lo mismo desde el mismo encuadre: se ve como un salto.
- Un `inserto` es un detalle que cuenta algo (la mano, el objeto que vuelve, el celular). Di cuál es en `accion`; en el block-in se apunta con `foco`.
- Cierra el cuadro cuando sube la emoción y vuelve a abrirlo para el remate.
- Se permite **un** movimiento distinto al de su cámara por escena, para el momento más fuerte.
- Usa las 3 capas: algo cerca del lente, el personaje y algo vivo al fondo. Escríbelo en la `accion` cuando importe.

| Campo | Opciones | Pista |
|---|---|---|
| `encuadre` | general · medio · primer plano · inserto · plano-contraplano · cenital | Empieza abierto para ubicar, cierra cuando sube la emoción |
| `lente_mm` | 24–35 (abierto) · 50 (natural) · 85–120 (cerca, íntimo, insertos) | |
| `movimiento` | push-in · pull-out · dolly lateral · paneo · cámara en mano · grúa · órbita | **Ningún plano quieto**: un push-in lento cuenta |
| `accion` | lo que pasa en ese plano, en una línea | |
| `en_cuadro` | quiénes se ven | quien habla tiene que verse, de frente o de tres cuartos |

- Respeta la regla de los 180°: si en el plano 1 Ana está a la izquierda, sigue a la izquierda en todos.
- Si hay asientos fijos (auto, mesa, cine), pon `asientos_fijos: true`: nadie cambia de lugar.
- Cada línea apunta al plano donde se dice (`plano`).

Corre otra vez `python3 scripts/revisar_escenas.py mi-serie/ep01/escenas.json` hasta que diga **LISTO ✓**. Muéstrale una tabla corta por escena (plano · segundos · encuadre · movimiento · acción) y espera su OK. Cierra diciéndole que sigue la skill **block-in-blender**.
