# Anime por código · método Vendaval

Plantilla `por-codigo/vendaval.html` (motor) + `personaje.js` (tu personaje) + `lib.js`: 1080x1920, 24 cuadros por segundo, 176 cuadros. Necesita la skill `animacion-dibujada-f100k` (Chrome, Node y ffmpeg).

```
cd por-codigo
R=~/.claude/skills/animacion-dibujada-f100k/scripts/renderizar.mjs
node $R vendaval.html salida.mp4
node $R vendaval.html carpeta/x --cuadros 0,24,54,66,72,84,98,122,170
uv run --with numpy python sonido.py salida.mp4     # deja salida-con-sonido.mp4
```
Copia la carpeta a tu proyecto antes de cambiarla.

## Qué la hace funcionar
1. **Rostro con estructura, nunca un óvalo.** Sien, pómulo, ángulo de mandíbula y mentón son puntos separados (fila `cara` en `D`). Una cuña de sombra dura marca un solo lado.
2. **Armonía primero, asimetría después.** Se dibuja media cara y se refleja. Luego la cabeza se inclina, la raya cae a un lado y la mandíbula se corre.
3. **Ojos almendrados.** El iris toca los dos párpados, brillo chico arriba, delineado corto. Si se ve blanco arriba o abajo del iris, el ojo sale asustado: eso se guarda para el grito.
4. **Pelo por mechones.** `rizo()` dibuja cada uno, afinado en la punta. La ráfaga (`brisa`) viaja de la raíz a la punta con retraso. `peloAtras` rompe el contorno para que no parezca casco; un mechón suelto cruza la cara.
5. **Cuatro dibujos con los mismos puntos:** calma, pena, aprieta y grito. Se interpola entre ellos. La deformación (`WR`) va al final y crece con la emoción.
6. **En el clímax cambia la técnica entera,** no solo el color: línea limpia → línea gruesa sobre color plano → pincel seco a dos tintas → cintas de viento → silueta. Paletas en `PAL`, línea en `est()`.
7. **Dibujos sostenidos:** uno nuevo cada 3 cuadros en calma y cada 2 en el grito.

## Cambiar el personaje
El que viene es de muestra. Todo se cambia en `personaje.js`, sin tocar el motor:
- `PAL`: piel, pelo, ropa y adorno de cada escena. En la escena `rojo`, el pelo y la ropa tienen que contrastar con el fondo amarillo.
- `LARGO`: largo del pelo. `LUNARES`: lunares o pecas. `IRIS`: tamaño del iris.
- `RASGOS`: cara, ojos, cejas, nariz y labios. Cada fila tiene 4 dibujos con la misma cantidad de puntos; `!` marca una esquina. Lo que no pongas usa el rasgo del motor (`D`).
- `ADORNO`: cómo se dibuja, de dónde salen sus piezas en el grito y cómo rodean la luna.

Si parte de la foto de una persona, descríbela con rasgos (cejas, nariz, labios, mandíbula, pelo) y ajusta esas filas; compara lado a lado antes de sacar el video.
Para cambiar en qué cuadro entra cada escena: `window.draw`, en el motor.

## Sonido
`sonido.py` lo hace por código: viento, latidos que se aceleran, golpe en el grito, papel en los cortes y un fondo grave en la luna. Nada agudo y sin música ajena. Los cuadros de cada golpe están arriba del archivo: si mueves una escena, muévelos también.

## Revisar antes de entregar
- El paso de dientes apretados a grito (cuadros 68 a 75): ahí se rompe la cara.
- El cuello junto a la mandíbula en el grito: que no sobresalga.
- Los cuadros 73 a 78: las piezas del adorno salen de donde estaba el adorno.
- La silueta final: los brazos se abren y la falda del saco ondea; se leen sobre las franjas oscuras.
- La calma cada 6 cuadros: que el pelo cambie de forma, no solo de lugar.

## Regla
Personaje, escenas, paleta y nombre propios. De un anime se aprende el oficio; no se recrean sus escenas ni sus personajes.
