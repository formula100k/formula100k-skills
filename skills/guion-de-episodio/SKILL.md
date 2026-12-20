---
name: guion-de-episodio
description: Tercera skill de «Mi primera serie». Escribe el guion de un episodio con la biblia aprobada, lo pasa a escenas de máx. 45 s y 110 palabras (las parte en 2 si se pasa), y desglosa cada escena en 3 planos con encuadre, lente y movimiento, todo en mi-serie/epNN/guion.md (para leer) y mi-serie/epNN/escenas.json (lo que leen block-in-blender, happy-wan-480p y montaje-de-mi-serie). Activar con «escribe el episodio 1», «guion de mi serie», «mide el ritmo de mi guion», «desglosa en planos», «parte esta escena». NO genera imágenes ni video.
---

# Guion de episodio

El guion no solo dice qué pasa: también decide si el video se va a entender. Si una escena trae demasiadas palabras, el modelo de video acelera el final y nadie entiende nada. Por eso aquí se mide.

## Reglas de siempre
- Español neutro, de tú. Una pregunta por mensaje.
- Haz SOLO el paso que te pidieron. Muestra el resultado, pide el OK y detente.
- Lee `mi-serie/biblia.md` (tiene que estar aprobada) y `mi-serie/REFS_OFICIALES.txt`. Solo escribes con personajes y lugares que ya tienen hoja o foto; si hace falta uno nuevo, dile que primero lo haga con hojas-de-personaje.
- Antes de reemplazar un archivo, avisa. Al cerrar cada paso, una línea en `mi-serie/avance.md`.
- La carpeta del episodio es `mi-serie/ep01/` (o el número que toque).

## Cómo se escribe una escena que funciona en video
- **Una escena = un clip de máximo 45 s y máximo 110 palabras de diálogo.** Más corto es mejor: 20 a 35 s con 50 a 80 palabras.
- **Los personajes hablan MIENTRAS hacen algo** (cocinan, manejan, buscan algo, se pelean por un objeto). Nunca «se detiene y habla a cámara»: el modelo deja al personaje tieso.
- Réplicas cortas (de 4 a 15 palabras). Mejor muchas réplicas cortas que un monólogo.
- Cada escena termina con 1 o 2 segundos de reacción sin diálogo.
- Acciones que se ven: lo que se piensa no se filma. «Está nerviosa» → «se truena los dedos y no mira a Luis».
- Objetos con nombre concreto y sin marca: «una laptop negra mate sin logo», no «su Mac».
- Siglas como se escriben normalmente («3D», no «tres D»): el modelo las pronuncia bien.
- El primer segundo engancha: la primera escena arranca con conflicto o con algo raro, no con un saludo.

## Paso 3A · El guion
Pregúntale de qué trata el episodio (si no lo sabe, propón 3 ideas de una línea con los personajes de la biblia y que elija). Escribe `mi-serie/ep01/guion.md` así:
```
# Episodio 1 · Título
## esc01 · Lugar · día/noche · personajes
Acción en presente, corta.
ANA (molesta, mientras abre el refri): ¿Otra vez te comiste mi pastel?
LUIS (con la boca llena, escondiendo el plato): ¿Cuál pastel?
(Reacción: Ana lo mira fijo. Luis traga.)
```
Muéstraselo y espera su OK. Corrige lo que diga.

## Paso 3B · Medir el ritmo
1. Pasa el guion aprobado a `mi-serie/ep01/escenas.json` con el formato de `assets/escenas.ejemplo.json`: arriba `serie`, `episodio`, `estilo`, `look` y `personajes` (altura, un color de block-in distinto y chillón para cada uno, y la voz en inglés, todo de la biblia); por escena `id`, `lugar`, `set` (qué hay y dónde, en metros), `luz`, `duracion`, `asientos_fijos`, `personajes`, `posiciones` y `lineas` (quién, tono, texto, plano). Los planos van provisionales (3 iguales) hasta el 3C.
2. Corre:
   ```bash
   python3 scripts/revisar_escenas.py mi-serie/ep01/escenas.json --partir --tiempos
   ```
   - `--partir` corta en 2 cualquier escena de más de 110 palabras, por la réplica más cercana a la mitad (quedan esc01a y esc01b).
   - `--tiempos` pone cuándo empieza y termina cada réplica a ~2,5 palabras por segundo, con aire entre réplicas.
3. Dile en simple qué cambió («la escena 2 era muy larga y la partí en dos de 30 s»), cuánto dura el episodio en total y espera su OK.

## Paso 3C · Desglose en planos
Por cada escena, **3 planos con corte seco** que cubren la escena de 0 a su duración, sin huecos. Para cada plano decide, con la emoción de ese momento:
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

Corre otra vez `python3 scripts/revisar_escenas.py mi-serie/ep01/escenas.json` hasta que diga **LISTO ✓**. Muéstrale una tabla corta por escena (plano · encuadre · movimiento · acción) y espera su OK. Cierra diciéndole que sigue la skill **block-in-blender**.
