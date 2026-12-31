# `tanda.py`: un solo archivo con toda la tanda

Parte de `scripts/plantilla_tanda.py`, que ya trae las funciones `v` (video) e `i` (imagen).

```python
T = {
'04-perrito-no-se-bana': dict(
    gancho=['Este perrito', 'no se *Baña'],        # una línea por elemento; * = palabra con mayúscula caligráfica
    familia='rareza', orden=6,
    ficha=dict(link='https://…', metrica='54,5 M de vistas · seguidores no medidos', copia='Presentarlo como lo que no es.'),
    caption='Tiene turbante y toalla, pero su tina está llena de joyas. ¿Dónde dejas tú el reloj?',
    frases=['Este perrito no se está bañando.', 'Tiene turbante, toalla y hasta su jabón.'],
    plan=dict(claves=['turbante', 'toalla'], tomas=[
        dict(a='0', p=[v('8908', 3.0)]),                       # arranca con la frase 0
        dict(a='1', p=[v('8908', 1.0, (120, 380, 800), .8)]),  # con la frase 1, recortada y más lenta
        dict(a='1:toalla', p=[i('img/8910.jpg', cubre=1)]),    # EN la palabra «toalla»
    ])),
}
```
Los id empiezan con dos cifras. Opcionales de cada video: `tutorial=True` (gancho hasta 9 palabras), `nombres=['Claude']` (conservan mayúscula en los textos), `antes='publicar primero el diseño'`.

## Campos de `plan`
- `tomas[].a`: cuándo entra. Número = segundos · `'2'` = frase 2 · `'2:reloj'` = en esa palabra · `'7+2.6'` = 2,6 s después.
- `tomas[].p`: 1, 2 o 3 paneles (completo, mitades, tercios). Otra división: `box=[(x, y, ancho, alto), …]`.
- En `v('8908', 1.0, (120, 380, 800), .8)`: toma, segundo, recorte (x, y, ancho; el alto sale solo) y velocidad. Sin recorte se usa el centro de la toma.
- En `i('img/foto.jpg', …)`: `cubre=1` llena el panel, `push=.2` acerca, `z=.8` achica, `bg=(r, g, b)` pone fondo.
- `tomas[].real=1`: suena el audio de la toma (el primer video de `p`). `.15` = bajito.
- `tomas[].et=[('el diseño', x, y, tamaño, 1)]`: etiqueta; el 1 final la pone oscura, para fondos claros.
- `tomas[].d`: duración de la ÚLTIMA toma (obligatoria si el video no termina con voz).
- `hook_hasta`: hasta cuándo se queda el gancho, mismo formato que `a` (por defecto, hasta la frase 1).
- `claves`: palabras resaltadas en los subtítulos.
- `dice=[(desde, hasta, '¡es para mi *celular!')]`: subtítulos del audio real; `*` resalta y `_` une palabras.
- `dice7`: igual que `dice`, contado desde que termina la voz.
- `hook_y` y `hook_alto`: dónde empieza el título y cuánto alto puede ocupar (por defecto, 130 y 360).
- `mus='tema.mp3'`: música de la carpeta `musica/`, que baja sola cuando hay voz. `vm=.2`: su volumen. Usa solo música con permiso; sin `mus`, el video va sin música.
- `sfx=[1.6]`: un golpe grave extra en ese segundo.

## Sin voz en off
`frases=[]`, todos los `a` en segundos, `d` en la última toma, `hook_hasta=3.0` y las frases reales en `dice`.

## Video hablado a cámara
Se trata como «sin voz en off»: una toma con `real=1` por cada tramo, y encima o entre medio, las tomas que muestran lo que se nombra. El sonido sale del PRIMER video de `p`, así que el hablado va primero:
```python
dict(a=0, p=[v('hablado', 3.2)], real=1),
dict(a=2.6, p=[v('hablado', 5.8), v('producto', 0)], real=1, d=3),   # ella arriba, el producto abajo
```
Los segundos salen de `hojas/hablado.txt`. Elige tramos que empiecen y terminen en una pausa.
