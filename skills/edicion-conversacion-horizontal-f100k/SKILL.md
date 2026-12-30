---
name: edicion-conversacion-horizontal-f100k
description: Edita un video HORIZONTAL 16:9 hablado, grabado como si estuvieras conversando, con estilo editorial — tú en blanco y negro con luz dura, la palabra clave gigante que cruza por DETRÁS de tu cabeza letra por letra, cortes a lienzos de color plano con una foto real recortada, una foto a rayas de dos tintas detrás de ti y un cierre en tres columnas. Se hace en tu computadora y gasta 0 créditos. Usar SIEMPRE que digan «edición conversación», «edición conversación horizontal», «edita esta conversación», «edita mi video con la plantilla «Conversación horizontal»», «el horizontal en blanco y negro con la letra detrás», o pasen una toma horizontal hablada y pidan ese look. NO usar para videos verticales con notitas (edicion-notitas-f100k), YouTube con papel cuadriculado (youtube-notitas-f100k) ni para escribir el guion.
---

# Edición conversación horizontal

**La lógica en una línea:** tu cara sostiene la conversación; la palabra que importa se vuelve gigante detrás de ti; y lo que se puede VER sale en un lienzo de color. Todo entra cuando la voz lo dice.

**Voz con la usuaria:** tutea, español neutro, sin tecnicismos. Ella no tiene que leer comandos: los corres tú.

## Antes de empezar: dilo claro
- **Qué necesitas de ella:** la ruta de su video horizontal, su color de acento (si tiene marca) y fotos reales de lo que nombra. Una canción es opcional.
- **Cuánto demora:** el recorte fino de la persona es lento. En una Mac con chip M5 Max, 28 segundos de video tardaron unos 45 minutos; en una computadora más sencilla puede tardar bastante más. Avísale y propón un video de menos de 40 segundos para la primera vez.
- **Qué se descarga la primera vez:** los modelos de recorte y de transcripción, varios GB en total. Pide que tenga 10 GB libres.
- **Dónde está probada:** Mac con chip Apple. En Windows y en Mac Intel todavía no: si está en una de esas, dilo y prueba primero con 5 segundos.
- Hace falta `ffmpeg` y `uv`. Si falta alguno: Mac `brew install ffmpeg uv` · Windows `winget install -e --id Gyan.FFmpeg` y `winget install -e --id astral-sh.uv`. Pide su «sí» antes de instalar.

En Windows, antes de cualquier script: `PYTHONUTF8=1`. En los comandos de abajo, `S` es la carpeta `scripts` de esta skill.

## Cómo se graba (si todavía no grabó)
Cámara horizontal y fija a la altura de los ojos, plano de pecho, cabeza al centro y aire a los dos lados. Una sola luz dura desde un costado. Pared lisa. Mira un poco fuera de cámara, como contándoselo a alguien. Ropa lisa.

## Reglas del estilo
1. **16:9 (1920×1080).** Nunca se recorta a vertical. Sin subtítulos corridos: las palabras grandes y chicas SON el subtítulo.
2. **Tres colores y nada más:** acento, tinta y hueso (`plan.json → colores`). Todo lo fotográfico va en blanco y negro. El acento es el color de la marca de la usuaria; si no tiene, amarillo `#F2D36B`. Tiene que leerse bien sobre casi negro y con letra casi negra encima.
3. **Tres letras con oficio:** palo seco cursiva o normal chica = conectores · palo seco negrita o serif de alto contraste gigante = la palabra clave (se alternan) · Montserrat en barra = rótulos y datos. Vienen en `scripts/fuentes/`.
4. **Un bloque = 3 a 7 palabras:** chica arriba a la izquierda → gigante → chica abajo a la derecha. Se borra de golpe y entra el siguiente, cada 1 a 2 s.
5. **La gigante cruza detrás de la cabeza solo si se entiende tapada:** 8 letras o más (`cruz`), o dos palabras, una a cada lado (`par`). Las cortas van al lado libre (`lado`). En lienzos, el objeto no puede tapar una letra que cambie la palabra.
6. **Letra por letra,** con la voz. Nada rebota, tiembla ni gira.
7. **La foto entra corriendo y frena,** y se queda quieta.
8. **Ritmo:** cambia de escena cada 1,5 a 3 s; más o menos la mitad es cara y la otra mitad lienzos o fotos.
9. **Lo que se nombra se ve de verdad:** primero fotos de la usuaria; después, fotos de uso libre (Openverse, filtro de uso comercial). Anota autor, licencia y enlace en `fotos/CREDITOS.json`; las CC BY se nombran en el texto de la publicación. Nada de objetos dibujados.
10. **Arranque:** dos destellos de silueta blanca (`destello: true`) y la frase ya en movimiento. La primera frase se entiende sola.
11. **El recorte de la persona es sagrado:** nunca se entrega con el borrador (`mascara.py`).

## Moldes de `plan.json`
| Escena (`tipo`) | Qué es |
|---|---|
| `camara` | Tu cara en blanco y negro, pared gris a la izquierda y negro a la derecha (`luz_corte` = dónde cambia) |
| `lienzo` | Color plano (`fondo`: acento, hueso o tinta) + palabra + `fotos` recortadas. `abre: true` = al salir todo se separa |
| `solo` | Tú recortada sobre hueso, corrida a la izquierda (`dx`) |
| `insercion` | Foto a rayas de dos tintas que entra por la derecha detrás de ti (`f`, `x`, `corre`) |
| `numero` | Número gigante (`n`, `fondo`) para listas de pasos, ~0,6 s |
| `columnas` | Tres fotos a rayas que suben una por una: cierre |

Bloques de texto (`molde`): `cruz`, `par`, `lado` (`izq` o `der`; `claro: true` sobre hueso), `barras`, `libre`. Partes: `a` = chica de arriba, `g` = gigante, `h` = segunda gigante de `par`, `z` = chica de abajo. Letras (`e`): `grot`, `grot_b`, `grot_i`, `serif`, `serif_l`, `mont`. Cada texto lleva `w` = índice de su primera palabra en `palabras.json`; un rótulo que no se dice lleva `rotulo: true`. El plan completo de muestra está en `ejemplo/`: copia su forma, nunca sus textos.

## Flujo
Trabaja en una carpeta nueva por video, con `fotos/` y `_g/f/` adentro. No toques el video original.

1. **Escucha y corta.** Transcribe la toma: `uv run --python 3.12 --with faster-whisper python3 S/palabras.py TOMA palabras_toma.json`. Lee el texto entero y anota los tramos que sobran: repeticiones (queda el último intento completo), arranques en falso y muletillas. Muéstrale a la usuaria qué vas a quitar. Después:
   `uv run --with numpy python3 S/corte_aire.py TOMA base_corte.mov --quitar a-b,a-b --min 0.26`
   Transcribe otra vez el corte a `palabras.json` y compara: no puede faltar una sílaba ni quedar una frase repetida. La transcripción a veces no ve repeticiones: pídele que escuche el corte antes de seguir.
2. **Cuadros:** `ffmpeg -i base_corte.mov -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30" -q:v 2 _g/f/%05d.jpg`. Si la cabeza no ocupa del 10 % al 60 % del alto, ajusta el recorte.
3. **Recorte de borrador** (solo para planear): `uv run --python 3.12 --with onnxruntime --with pillow --with numpy python3 S/mascara.py`
4. **Fotos recortadas:** `uv run --python 3.12 --with onnxruntime --with pillow --with numpy python3 S/recortar_foto.py fotos/a.jpg fotos/b.jpg` → `fotos/r_a.png`, `fotos/r_b.png`. Míralas: si el borde salió mal, cambia la foto.
5. **Plan:** escribe `plan.json` (`dur` = duración del corte). Revisa con una hoja:
   `uv run --with pillow --with numpy python3 S/editar.py plan.json hoja.jpg --en 0.1,0.8,1.5,2.2`
   Un momento por cada bloque de texto. Corrige hasta que todo se lea y **enséñale la hoja a la usuaria: no sigas sin su OK**, porque el paso que viene es el lento.
6. **Recorte final,** en segundo plano:
   `uv run --python 3.12 --with torch --with torchvision --with pillow --with onnx --with onnx2torch --with onnxslim python3 S/recorte_final.py plan.json`
   Si se corta, se repite el mismo comando y sigue donde quedó. Después, siempre, el rescate de manos rápidas:
   `uv run --python 3.12 --with onnxruntime --with pillow --with numpy --with scipy python3 S/rescate_manos.py base_corte.mov.edl.json`
   Y `uv run --with pillow --with numpy python3 S/parpadeo.py`, que dice en qué segundos salta más el borde: mira esos cuadros uno por uno.
7. **Render y sonido:**
   `uv run --with pillow --with numpy python3 S/editar.py plan.json mudo.mp4`
   `python3 S/mezcla.py plan.json mudo.mp4 base_corte.mov MUSICA - final.mp4` (`-` en MUSICA = sin música; el otro `-` usa el golpe grave incluido).
8. **Si cambia el corte:** repite 2 y 3, transcribe a `palabras_nuevas.json`, pasa los tiempos con `python3 S/recolocar.py plan.json palabras.json palabras_nuevas.json DURACION plan.json`, borra `_g/mf` y `_g/mz` y repite 6 y 7.

## Antes de entregar: míralo de verdad
Saca una hoja de 2 cuadros por segundo del video final y revísala entera. No se entrega si falla algo:
- Falta pelo, la mano se ve transparente, queda una franja de pared o el borde parpadea.
- Una palabra no se entiende por lo que la tapa, o se sale del cuadro.
- Un texto entra antes o después de la voz, o dice algo distinto.
- Hay una foto que no muestra lo que se nombra.
- La duración del video y la del audio no coinciden.

Entrega la ruta de `final.mp4`, los créditos de las fotos que lo piden y, en una línea, qué revisaste.
