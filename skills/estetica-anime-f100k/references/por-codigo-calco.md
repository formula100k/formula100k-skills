# Anime por código · método Calco

Para planos con **cuerpo, manos y escorzo**: un humano 3D pone la anatomía y el código dibuja encima. Plantilla `por-codigo/calco.html`: 1920x1080, 24 cuadros por segundo, 52 cuadros, muda. Necesita la skill `animacion-dibujada-f100k` (Chrome, Node y ffmpeg).

```
cd por-codigo
node ~/.claude/skills/animacion-dibujada-f100k/scripts/renderizar.mjs calco.html salida.mp4
```
Copia la carpeta `por-codigo` a tu proyecto antes de cambiarla.

## Dos niveles
**A. Usar la pose incluida (sin Blender).** `calca/ejemplo` ya trae 17 dibujos: puños, golpe y mano que viene a cámara. Se cambia lo que está al inicio de `calco.html`: `LUZ`, `SOMBRA`, `LINEA`, `RASGOS`, `LUNARES` y `FONDO`. Las cejas, los ojos y la boca están en `rasgosCara`.

**B. Una pose nueva (con Blender).** `calco/molde.py` posa el cuerpo, simula la camiseta y guarda zonas, profundidad y luz. Está probado SOLO con un humano de Human Generator (add-on de pago, no incluido) en Blender 5.2. Con otro modelo hay que adaptar los nombres de huesos (`HG_Rig`, `HG_Body`) y los grupos `mask_*`: es trabajo, avísalo antes de empezar.
```
Blender -b TU_HUMANO.blend -P calco/molde.py -- /tmp/molde 0,9      # prueba con 2 poses; sin números hace todas
uv run --with OpenEXR --with numpy --with opencv-python-headless --with scikit-image python calco/trazar.py /tmp/molde calca/mi-pose
```
La carpeta de salida ES el nombre del molde: cambia `MOLDE` y la ruta de `lineas.js` en el html. La pose está en `pose(k)`, el ritmo en `K` y la cámara en `camara(k)`.

## Qué lo hace funcionar
1. **Tiembla la línea, el color llena exacto.** Cada borde se calcula una vez y lo usan el relleno y la tinta. El temblor es un campo del plano: mueve los dos juntos.
2. **La cara se dibuja SOBRE la cabeza 3D,** con una rejilla pegada a su superficie. Un dibujo plano pegado encima se ve sin volumen.
3. **Se exagera una sola cosa.** La mano crece por la lente; cabeza, cuello y torso guardan su proporción. Con una lente demasiado abierta se deforma todo.
4. **Sombra a dos tonos,** de una luz real, con borde limpio.
5. **Pliegues de una tela simulada,** pasados a trazos de pluma con puntas finas. Manchas grandes se ven a suciedad.
6. **Halo sin aros:** degradado continuo y pinceladas sueltas que toman su color de otro punto del degradado.
7. **Una paleta por plano** y fondo casi vacío. Dibujos sostenidos 2 o 3 cuadros.

## Revisar antes de entregar
Prueba de fugas: pinta solo color y solo tinta, y marca donde dos colores se tocan sin línea.
```
node calco/fugas.mjs calco.html /tmp/fugas 0,6,14,20,34,50
uv run --with opencv-python-headless --with numpy python calco/fugas.py /tmp/fugas
```
Todos los cuadros deben terminar en `[]`. Si no, abre el `_fugas.png`: lo rojo es lo que falta cerrar. La prueba no dice si el dibujo gusta: mira también la mano, la boca y la mandíbula a tamaño real.

**Por mejorar:** el pelo se mueve poco y termina en puntas rígidas. Falta sonido.

## Regla
Personaje, poses y paleta propios. De un anime se aprende el oficio; no se recrean sus escenas ni sus personajes.
