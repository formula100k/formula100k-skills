---
name: multiplicador-de-tomas-f100k
description: Convierte UNA grabación (tomas sueltas, una reacción, un video hablado, fotos y capturas) en varios videos verticales distintos y ya editados, cada uno con su ángulo, su gancho, su guion y su caption. Usar SIEMPRE que digan «multiplica estas tomas», «multiplica mi grabación», «saca la mayor cantidad de videos de estas tomas», «tengo varias tomas, ¿cuántos videos salen?», «un día de grabación, varios videos» o pasen una carpeta de clips pidiendo varios videos. NO usar si solo hay un guion o una idea sin nada grabado (multiplicador-de-contenido) ni para editar un solo video.
argument-hint: [carpeta con las tomas]
---

# Multiplicador de tomas

**Entra:** una carpeta con lo que la persona grabó. **Sale:** varios videos verticales con orden de publicación y captions.

**La idea:** no se multiplica cambiando el título, se multiplica cambiando **la pregunta que responde cada video**. Las tomas de un mismo producto sirven para «mira su reacción», «esto se rompió y así lo arreglé» y «¿cuál elegirías?». Son tres videos porque hay tres motivos para verlos.

Háblale de tú, en español neutro y sin tecnicismos: los comandos los corres tú. `$S` es la carpeta `scripts` de esta skill y `$W` la carpeta de trabajo, que creas junto a sus tomas.

## Qué necesita
- **ffmpeg** y **uv**. Compruébalo con `ffmpeg -version` y `uv --version`. Si falta alguno, dile qué vas a instalar y para qué, y pide su permiso. Mac: `brew install ffmpeg uv`. Windows: `winget install Gyan.FFmpeg astral-sh.uv`.
- La primera vez se descarga un modelo de unos 500 MB que escucha los videos en su computadora. No se sube nada ni gasta créditos.
- Probada en Mac con chip Apple. En Windows todavía no: si algo falla ahí, dilo con el error exacto.

Los scripts con dependencias se corren así (abajo, `RUN`):
```bash
uv run -q --python 3.12 --with pillow --with numpy --with faster-whisper python "$S/<script>.py" …
```

## Paso 0 · Conocer el negocio
Averigua qué vende, a quién y qué quiere que haga quien vea los videos. Si tiene su Manual o su estrategia guardados (por ejemplo, en Yapper), léelos; si no, pregúntalo en una sola vez. Todo el vocabulario sale de SU rubro.

## Paso 1 · Inventario: mirar todo
```bash
RUN inventario.py "<carpeta de tomas>" "$W"
```
Deja `base/` (tomas en vertical), `hojas/<ID>.jpg` (cuadros con su segundo escrito) y `hojas/<ID>.txt` (lo que se dice). Los originales no se tocan.

**Abre TODAS las hojas.** Ningún plan se escribe sin haber visto la toma. Anota qué se ve, de qué segundo a qué segundo, si hay cara y dónde queda, y las frases reales que valen. Lo transcrito puede traer errores: no lo cites sin contrastarlo.

**Pide el material que no es video:** bocetos, capturas, el pedido que originó la historia, la versión que salió mal, fotos. Suele dar varios videos más.

## Paso 2 · Mapa de ángulos
Lee `references/mapa-de-angulos.md` y cruza tomas con familias. Muéstrale esta tabla y **espera su OK**:

| # | Familia | Qué pregunta responde | Tomas y segundos | Referencia | Gancho |
|---|---|---|---|---|---|

- **La cantidad la deciden las tomas.** Si salen 4 buenos, son 4. Di cuáles descartaste y qué toma faltó: esa lista es lo próximo que se graba.
- **Referencia:** un video real que ya funcionó con ese ángulo (link y vistas). Si no la buscaste o no pudiste medirla, escribe «sin medir». Nunca inventes una cifra ni un link.
- **Solo pasó lo que pasó.** No inventes reacciones, resultados ni testimonios.
- Si sale otra persona, pregunta si dio permiso para aparecer.

## Paso 3 · Ganchos y guiones
Copia `scripts/plantilla_tanda.py` como `$W/tanda.py` y llénala (campos en `references/formato-tanda.md`).

**Gancho:** qué cosa es + lo raro de ella, en 5 palabras o menos (hasta 9 en tutorial). Va completo desde el primer cuadro. No cuentes el final:

| Etiqueta | Con lo raro |
|---|---|
| Este perrito cuida tus joyas | Este perrito no se baña |
| 5 regalos para mamá | Este perro es una maceta |
| Un tazón con tu animal | Este tazón era un panda |

**La imagen del primer cuadro hace algo que dice lo mismo que el título.** Una toma quieta no abre un video.

**Guion:** la frase 1 dice lo mismo que la pantalla; después, de 3 a 6 frases cortas y una pregunta concreta al cierre. Léelo en voz alta: si no suena a ella, reescríbelo.

```bash
RUN revisar_tanda.py "$W"
```
Frena si dos videos abren con la misma toma o comparten más de la mitad. **No sigas con ❌.** Explícale los 👀.

## Paso 4 · La voz
```bash
RUN guiones.py "$W"
```
Ella graba cada guion de corrido con el celular, **un audio por video**, y lo guarda en `$W/voz/` con el nombre del video (`01-nombre.m4a`; también sirve mp3 o wav). Si usa un clon de su voz, el audio entra igual. Los videos con reacción o sonido real van sin voz (`frases=[]`).

## Paso 5 · Editar
Haz **uno primero**, míralo y muéstraselo. Con su OK, los demás:
```bash
RUN motor.py "$W" <id>
```
Abre `finales/<id>.hoja.jpg` (primer cuadro, uno por toma y el último) y revisa:
- El título no tapa una cara ni el producto. Si lo hace, cambia el recorte o `hook_y`.
- Nadie sale con la cabeza cortada y se ve lo que se nombra.
- Los subtítulos dicen lo que se oye y ninguna toma dura más de 4 segundos sin motivo.

Para corregir uno se cambia su plan y se repite solo ese.

## Paso 6 · Entregar
```bash
RUN revisar_tanda.py "$W"
RUN textos.py "$W"
```
La segunda revisión mide con los tiempos reales. Entrega una tabla con orden, video, gancho y duración, la ruta de `finales/` y `TEXTOS-PARA-PUBLICAR.md`. No van dos seguidos de la misma familia ni se publican todos el mismo día. Cierra con qué grabar la próxima vez. **No publiques nada por ella.**

## Paso 7 · Aprender
Cuando publique, pídele las vistas y anótalas por familia en `$W/RESULTADOS.md`. La próxima grabación empieza por las familias que ganaron.
