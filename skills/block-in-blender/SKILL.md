---
name: block-in-blender
description: Arma el block-in de tu episodio en Blender sin que tengas que saber usar Blender. Lee mi-serie/epNN/escenas.json y, por cada escena, construye el set a escala, a los personajes como figuras de bloques de su color, las cámaras de cada plano con su lente en mm y su movimiento, y entrega paneles, una hoja de contacto y un video previs 9:16 (el «mapa» que el modelo de video copia para el espacio y la cámara). Claude maneja Blender por código, en modo fondo. Úsala cuando digan «arma el block-in», «haz las cámaras de mi episodio», «el previs de mi escena», «comprueba Blender», «prueba Blender con un cubo», «acerca la cámara», «que Luis esté a la izquierda», «corrige el block-in», «renderiza los previs». NO escribe el guion (eso es guion-de-episodio) ni los prompts de video (eso es happy-wan-480p).
---

# Block-in en Blender

El block-in es la maqueta de cada escena: dónde está cada quien, dónde está la cámara y cómo se mueve.
No tiene que ser bonito: tiene que tener **el espacio y la trayectoria exactos**. Después, el modelo de video
copia ese espacio y esa cámara, y la apariencia la ponen las hojas de personaje.

La alumna **solo necesita tener Blender instalado**. Nunca le pidas que lo abra ni que toque nada en él:
tú lo manejas por código, en modo fondo. Háblale en español neutro, tuteando y sin palabras técnicas
(di «la cámara se acerca», no «push-in de 12 %»).

## Cómo trabajas con la alumna
- Cada paso de abajo es un paso de la guía. Haz **SOLO el paso que te pidió**, muéstrale el resultado
  (abre la imagen o el video) y **espera su OK** antes de seguir.
- Al cerrar cada paso con su OK, anota una línea en `mi-serie/avance.md`:
  `python3 <SKILL>/scripts/blockin.py anotar mi-serie "Paso 5A listo: paneles de ep01 aprobados"`
- **Antes de reemplazar algo, avísale.** Los scripts nunca borran: lo anterior se guarda solo en
  `epNN/blockin/_anteriores/<fecha-hora>/`. El plan de una escena no se rehace si ya existe (puede tener sus
  correcciones); solo con `--reemplazar` y después de preguntarle.
- Si algo falla, dile qué pasó en una frase y qué vas a hacer; no le pegues el error entero.

## Comandos
`<SKILL>` = la carpeta de esta skill (donde está este archivo). Corre todo desde la carpeta que contiene
`mi-serie/`. En Windows, si `python3` no existe, usa `py` o `python`.

| Para qué | Comando |
|---|---|
| Paso 0 · comprobar Blender | `python3 <SKILL>/scripts/blockin.py comprobar mi-serie` |
| 5A · borrador del plan | `python3 <SKILL>/scripts/blockin.py plan mi-serie/ep01` |
| 5A/5B · paneles + hoja de contacto | `python3 <SKILL>/scripts/blockin.py paneles mi-serie/ep01 [--escena esc01]` |
| 5C · previs finales + medición | `python3 <SKILL>/scripts/blockin.py previs mi-serie/ep01 [--escena esc01]` |
| volver a medir un previs | `python3 <SKILL>/scripts/blockin.py medir mi-serie/ep01` |
| anotar avance | `python3 <SKILL>/scripts/blockin.py anotar mi-serie "texto"` |

Opciones: `--res 480x854` (por defecto, 9:16), `--motor eevee` (más lindo y más lento; por defecto Workbench,
que es rápido). Solo usa Python estándar; Blender corre con `blender -b --factory-startup -P script.py`.

---

## Paso 0 · Comprobar Blender (un cubo de prueba)
1. Corre `comprobar`. El script busca Blender solo (Mac: `/Applications/Blender.app`; Windows:
   `C:\Program Files\Blender Foundation\Blender X.Y\blender.exe`; o `blender` en el PATH).
2. Si **no lo encuentra**, el script imprime los pasos para instalarlo según su sistema: pásaselos tal cual,
   en corto, y espera a que diga «ya lo instalé». Si lo instaló en otro lugar, corre con la variable
   `BLENDER=<ruta al ejecutable>`.
3. Si lo encuentra, renderiza un cubo rojo en `mi-serie/_prueba_blender/cubo_prueba.png`. **Abre la imagen
   y muéstrasela**: «Blender funciona: esto lo dibujó tu compu sin que abrieras nada».
4. El mismo comando revisa **ffmpeg** (arma los videos). Si falta, instálalo tú con lo que imprime el script
   (Mac: `brew install ffmpeg`; Windows: `winget install --id Gyan.FFmpeg -e` y reabrir la terminal).
5. Con su OK → `anotar mi-serie "Paso 0: Blender funciona (cubo de prueba)"`.

## Paso 5A · Armar set, personajes y cámaras de todas las escenas
1. `plan mi-serie/epNN` → crea `epNN/blockin/escNN_plan.json` por escena (un borrador: personajes en sus
   `posiciones`, piso y paredes, y los muebles que encontró por palabras clave, marcados «REVISA»).
2. **Tú completas cada plan** leyendo `lugar`, `set`, `luz`, la `accion` de cada plano y las `lineas` del
   json (formato completo en `referencias/plan.md`):
   - **Set:** coloca cada pieza donde dice la descripción («frutas a la izquierda» = x negativa; «al fondo»
     = y grande). Medidas reales en metros. Quita los «REVISA» que sobran.
   - **Colores:** los chillones (`color_blockin`) son SOLO de personajes y de props que tienen hoja de
     referencia (`"ref": true`). Todo lo demás va en su color real y mate (madera, gris piedra, blanco refri).
   - **Siluetas literales:** si es una roca, `"tipo": "roca"` (malla facetada), nunca una esfera lisa. Si
     un prop no existe en la lista, arma una `caja` o un `cilindro` con su forma y medidas reales.
   - **Trayectorias** (`trayectorias`): solo dónde empieza y dónde termina cada desplazamiento y en qué
     segundos. El personaje se desliza pegado al piso. **Nunca un ciclo de caminata**: el modelo de video lo
     copia tieso. La actuación (caminar, gesticular, expresiones) la escribe el prompt, no el block-in.
   - **Poses clave** (`poses`): de 1 a 3 por escena, solo las que cambian el espacio (saluda, señala,
     celular, maneja…).
   - **Personaje subido a algo** (dentro de un carrito, sobre una mesa): `"z"` con la altura en metros.
   - **Extras** (gente de fondo sin hoja): `"extra": true`, color gris mate; el script exige que queden a
     2,5 m o más del lente.
   - **Asientos fijos** (`asientos_fijos: true` en auto, mesa, cine): los personajes no cambian de lugar entre
     planos; el script ignora cualquier trayectoria y lo avisa. En auto, el primero de la lista maneja.
   - **Tres capas** en cada plano que se pueda: una pieza del set cerca del lente, a un lado y sin tapar caras
     (planta, marco, lámpara), el personaje, y algo al fondo. La composición de su estética está en
     `mi-serie/ficha_visual.json`.
   - **Insertos:** pon `"foco": [x, y, z]` en el objeto o la mano que se muestra. Sin `foco`, la cámara apunta al
     pecho del personaje y el inserto no cuenta nada.
   - **Lo importante** (`importantes`): el nombre del objeto que nunca puede quedar tapado.
3. `paneles mi-serie/epNN` → por escena: `escNN.blend`, `paneles/escNN_001.png…` (4 cuadros por plano con
   su rótulo) y **`contacto_escNN.jpg`** (una fila por plano). El script resuelve solo cada cámara:
   lente en mm del json = `cam.lens`, distancia y altura según el encuadre, la regla de 180°, y prueba
   ángulos hasta que no haya problemas.
4. **Revisa tú antes de mostrar** (lee cada `contacto_escNN.jpg` como imagen) y mira el informe del comando:
   - `PROBLEMAS DE CÁMARA: 0`. Si sale ✗ (alguien tapa a otro, la cámara dentro de alguien o de una pared,
     un extra a menos de 2,5 m, quien habla está de perfil o de espaldas, una cabeza fuera de cuadro, alguien
     metido dentro de un mueble), corrige el plan y vuelve a correr `paneles` hasta que dé 0.
   - En la hoja: cada plano encuadra a quien dice `en_cuadro`, la cámara se ve moverse de un cuadro a otro,
     nadie a oscuras, el objeto importante visible, el set se parece a la descripción.
5. Muéstrale las hojas de contacto, una por escena, con 1 línea por plano en palabras simples («Plano 1:
   vemos a Maya y a Cubo de la cintura para arriba y la cámara se les acerca»). Pregúntale qué cambia.
6. Con su OK → `anotar mi-serie "Paso 5A: block-in de epNN armado (N escenas)"`.

## Paso 5B · Revisar con la alumna y corregir en palabras simples
Ella habla normal; tú lo traduces al plan (`escNN_plan.json`) y vuelves a correr
`paneles mi-serie/epNN --escena escNN` **solo de la escena que cambió**. Tabla completa en
`referencias/plan.md`; las más comunes:

| Ella dice | Tú cambias en el plano (`ajuste`) o en la escena |
|---|---|
| «acerca la cámara» / «más cerca» | `"distancia": 0.8` (0,7 = mucho más cerca) |
| «aléjala» / «que se vea todo» | `"distancia": 1.3`, o `encuadre` → `general` |
| «más desde arriba» / «desde abajo» | `"altura": 0.4` / `"altura": -0.4` (metros) |
| «que se le vea más la cara» | `"giro": 20` o `-20` (prueba el que la ponga de frente) |
| «que Luis esté a la izquierda» | intercambia las `pos` de los personajes en `personajes`; si es en un solo plano, `"giro"` hasta que el informe diga «LUIS izquierda» |
| «que la cámara no se mueva tanto» | `"intensidad": 0.6` (nunca baja del mínimo: ningún plano queda quieto) |
| «que se mueva más» | `"intensidad": 1.6` o cambia `"movimiento"` |
| «que Ana camine hasta la puerta» | una entrada en `trayectorias` con el punto final y los segundos |
| «que la mesa esté más atrás» | la `pos` de esa pieza en `set` |

- Cambia solo lo que pidió. Después de cada corrección revisa otra vez `PROBLEMAS DE CÁMARA: 0` y la hoja,
  y muéstrale la hoja nueva.
- Si un cambio rompe una regla (cruzar la línea de 180°, poner a alguien de espaldas cuando habla),
  explícale en una frase por qué y propón la alternativa.
- Con su OK → `anotar mi-serie "Paso 5B: correcciones de block-in aprobadas"`.

## Paso 5C · Previs finales y medición de movimiento
1. `previs mi-serie/epNN` → por escena: **`escNN_previs.mp4`** (la duración exacta de la escena, 24 fps,
   480x854, sin ningún texto encima, cortes secos entre planos) y `contacto_previs_escNN.jpg`.
2. El comando mide el movimiento de cada plano en el mp4 final: **CONGELADO** (nada se mueve) o **SALTO**
   (un brinco raro dentro del plano) cuentan como falla, igual que la duración distinta de la escena o un
   problema de cámara. Debe terminar en `RESULTADO: ✓ todo en orden`. Si no, corrige y vuelve a correr
   **antes de mostrarle nada**.
3. Revisa `contacto_previs_escNN.jpg` como imagen y muéstrale los mp4 (ábrelos).
4. Cuéntale qué sigue: el previs entra como video de referencia al modelo de video (skill `happy-wan-480p`)
   y `escNN_camaras.json` trae el lente en mm, la altura y el lado de pantalla de cada personaje por plano
   para escribir el prompt (el prompt dice el MISMO mm que el previs).
5. Con su OK → `anotar mi-serie "Paso 5C: previs de epNN listos y medidos"`.

---

## Reglas del método (vienen de rechazos reales; no se negocian)
1. **Una escena = un previs** de la duración de la escena, con sus planos (mínimo 3 cada 10 segundos) y cortes secos.
2. **Ningún plano quieto:** la cámara recorre al menos el 12 % de la distancia al sujeto (el script lo
   impone) y las cabezas tienen un poco de vida (movimiento suave, nunca temblor).
3. **El previs pone SOLO espacio, cámara, trayectorias y 1–3 poses clave.** Nada de ciclos de caminata ni
   de actuación: eso va en el prompt.
4. **Personajes = figuras de bloques a escala real** (`altura_m`), cada uno de su `color_blockin`, con nariz y
   ojos que marcan hacia dónde mira. Escala real y trayectorias con peso, pegadas al piso.
5. **Colores chillones solo en personajes y props con referencia**; lo secundario en su color real mate.
   **Siluetas literales** (roca facetada, no esfera).
6. **Regla de 180°**, extras a ≥ 2,5 m del lente, la cámara nunca dentro de un personaje ni de una pared,
   nadie de espaldas ni de perfil cuando habla, el objeto importante nunca tapado, nadie a oscuras
   (Workbench ilumina todo parejo).
7. **Asientos fijos** cuando `asientos_fijos` es true: nadie cambia de lugar entre planos.
8. **Vertical 9:16** (480x854), render rápido (Workbench), 24 fps. **Lente en mm del json = `cam.lens`**
   (sensor de 36 mm en el lado largo).
9. **Antes de mostrar:** hoja de contacto revisada por ti + `PROBLEMAS DE CÁMARA: 0`; en 5C además
   `RESULTADO: ✓`. Si falla, se corrige y se vuelve a renderizar; nunca se muestra con fallas.

## Qué deja en `mi-serie/epNN/blockin/`
`escNN_plan.json` (lo que se corrige) · `escNN.blend` (por si alguien quiere abrirlo) · `paneles/` ·
`contacto_escNN.jpg` · `escNN_previs.mp4` · `contacto_previs_escNN.jpg` · `escNN_camaras.json` (lente,
altura, distancia, recorrido y lado de pantalla por plano) · `escNN_resuelto.json` y `log_escNN.txt`
(internos) · `_anteriores/` (versiones guardadas).

## Si algo sale mal
- **«NO ENCONTRÉ BLENDER»** → instalarlo (el mensaje trae los pasos) o apuntar `BLENDER=<ruta>`.
- **«FALTA FFMPEG»** → instálalo con el comando que imprime el script y reabre la terminal en Windows.
- **Blender abre pero no renderiza** (`log_escNN.txt`) → suele ser el controlador de video: que lo
  actualice; como plan B prueba `--motor eevee` o baja `--res 360x640`.
- **Tarda mucho** → baja `--res 360x640` para revisar; el final va en 480x854.
- **Un mueble raro en el set** → no existe en la lista: arma `caja`/`cilindro` con su forma y medidas reales.
