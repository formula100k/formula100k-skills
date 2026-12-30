---
name: edicion-reality-horizontal-f100k
description: "Edita tu video HORIZONTAL 16:9 hablado con look de reality de cine: tú a color con luz de película, cada palabra en un papelito recortado, una tele vieja, el cuadro que se congela y cae como foto impresa sobre una mesa, tu nombre gigante con el video adentro de las letras, un marco que señala un detalle de una foto real y una palabra que estalla en papel picado. Corta pausas, escucha las palabras, pone sonido y entrega el MP4. Gasta 0 créditos: todo corre en tu computadora. Activar con «reality horizontal», «edita mi video como un reality», «el de los papelitos y la tele», «horizontal a color con papelitos», o cuando pasen una toma horizontal hablada y pidan ese look. NO usar para el horizontal en blanco y negro con palabras gigantes (edicion-conversacion-horizontal-f100k) ni para videos verticales."
argument-hint: "[tu video horizontal y, si tienes, fotos de lo que nombras]"
---

# Edición reality horizontal

Parece que una cámara te sigue en tu vida: tú a color en un lugar real, y cada cosa que nombras aparece como algo que se puede tocar (un papelito, una foto impresa, una tele).

Háblale a la persona simple, en español neutro y tuteando. Ella no toca archivos ni ve código: tú haces todo y le muestras imágenes.

## Qué pedirle (todo junto, en un solo mensaje)
1. **El video**: horizontal, hablado, de 15 a 90 segundos.
2. **Fotos reales** de lo que nombra: su producto, el lugar, sus clientas, ella trabajando. De 3 a 8. Sin fotos también sale, pero pierde la mitad de la gracia.
3. **Su color** de marca y su nombre o el de su negocio. Si existe `mi-marca/marca.md` o `MI-MARCA/marca.md`, léelo y no preguntes.
4. **Música** (opcional): un archivo que ella pueda usar. Sin música también se puede armar.

Si todavía no grabó, pásale esto: celular acostado, plano de pecho, aire arriba y a los lados, y **de 3 a 6 lugares o momentos** (la calle, el sillón, una llamada, el espejo). Eso es lo que da el look de reality; con una sola toma se compensa con acercamientos, pero se nota menos. Que sume una toma muda (caminando o pensando) y un remate gracioso al final. Varias tomas se unen en orden con ffmpeg antes de empezar.

## Los pasos
Crea una carpeta para el video (por ejemplo `~/Documents/EDICION/2026-05-10_mi-tema`) y trabaja siempre ahí, nunca dentro de la skill. `$H` = la ruta completa de `scripts/hacer.py` de esta skill. En Windows usa `python` si `python3` no existe.

1. **Revisar la compu:** `python3 $H revisar`. Si falta algo, te dice cómo instalarlo.
2. **Preparar:** `python3 $H preparar video.mov`. Corta las pausas, saca los cuadros, escucha cada palabra y busca la cara. La primera vez baja ~1,6 GB de modelos. Deja `palabras.json` y un `plan.json` vacío.
3. **Leer lo que dice, entero.** El comando imprime cada palabra con su número. Busca frases dichas dos veces, arranques en falso y muletillas. Se quitan por número: `python3 $H preparar video.mov --quitar 12-18,40` (del 12 al 18, y el 40). Después de quitar, los números cambian: usa siempre la última lista que imprimió. Si cortó una pausa que debía quedarse, usa `--sin-corte`; si dejó pausas, `--min 0.2`. Si el video no está en español, agrega `--idioma en` (o el que sea). Cada `preparar` tarda unos minutos. Los nombres propios que escuchó mal se corrigen en el texto de las escenas, no en `palabras.json`.
4. **Fotos:** cópialas a `fotos/`. Ábrelas todas y mira qué dicen: lo que se ve tiene que ser lo que se nombra. Para dejar un objeto sin fondo: `python3 $H foto fotos/libro.jpg` → `fotos/r_libro.png`. Mira que no le falte un pedazo: con objetos muy oscuros o varios juntos suele fallar. Si falla, busca otra foto con el fondo liso, o usa la foto entera (en JPG).
5. **Escribir `plan.json`** con las reglas de abajo y los campos de `references/PLAN.md`. Pon el color de la persona en `colores.acento`. Abre `_g/f/00030.jpg` y corrige `cara` con el punto exacto de la nariz: el cálculo automático es aproximado.
6. **Mirar antes de armar:** `python3 $H hoja "0.1,0.8,1.3,2" "3,4,5,6"` deja `hoja.jpg` en segundos. Cada grupo entre comillas es una fila de 4 momentos, y cada hoja reemplaza a la anterior. Ábrela, corrige y repite hasta que esté bien. Muéstrasela a la persona y espera su OK.
7. **Recorte fino**, solo si hay una palabra detrás de la cabeza (`detras`): `python3 $H recorte`. Tarda unos 6 s por cuadro con una tarjeta gráfica buena y solo hace los cuadros que lo necesitan; avísale cuánto va a tardar. En una compu sin tarjeta gráfica usa `recorte --rapido`: tarda pocos minutos, pero una mano que se mueve sobre la palabra queda transparente: elige una frase con las manos quietas.
8. **Armar:** `python3 $H armar final.mp4 --musica cancion.mp3` (sin música, quita `--musica cancion.mp3`). Dibuja, pone los efectos, mide el volumen y deja la hoja completa. Un retoque solo redibuja la escena que cambió.
9. **Revisar tú primero** la hoja completa y después entregar la ruta del video. Pídele que lo escuche una vez entero: tú no lo oyes, y una sílaba cortada o una repetición solo se nota así.

## Reglas del estilo
1. **Horizontal y a color.** Sombras frías, piel cálida, esquinas oscuras y grano fino: el motor lo pone solo.
2. **Tres colores:** papel, tinta y UN acento. El acento marca la palabra clave, el nombre y el llamado.
3. **Papelitos de 1 a 3 palabras** que aparecen cuando la voz las dice y se quedan quietos. La palabra clave va sin papel y más grande (`~palabra`) o en papel de acento (`!palabra`). Sobre ropa clara usa `!`: la otra no se lee.
4. **Van al pie, en renglón centrado;** o sueltos a los lados de la cabeza cuando es un saludo o una pregunta. Nunca sobre la cara. Si la mano gesticula abajo, sube el pie o ponlo al costado.
5. **Gigante detrás de la cabeza solo con 8 letras o más.** Una corta como «gratis» queda tapada y no se lee: va entera al lado libre.
6. **Cada recurso, una o dos veces:** 1 nombre gigante, 1 estallido, 1 mesa, 2 teles como mucho. Su fuerza es la sorpresa.
7. **Cambia de escena cada 1 a 3 segundos.** Más de la mitad del tiempo se ve a la persona.
8. **El primer cuadro ya tiene algo:** la persona a color con papelitos a los lados. Sin título aparte.
9. **Nada tiembla ni rebota, sin neón y sin sonidos agudos.**
10. **No inventes nada:** ni cifras ni palabras que no dijo. Lo único que puede ir sin que lo diga es su nombre o el de su negocio, como cierre.

## Qué escena va con cada cosa
| Lo que dice | Escena |
|---|---|
| Conversa, opina, conecta | `camara` con pie |
| Una cifra o el nombre de alguien conocido | `tele` |
| «Fui a…», «ese día…», algo que pasó | `mesa` con sus fotos |
| Un objeto o un producto | `tarjeta` con su recorte |
| Un lugar o un detalle que se puede señalar | `foto` con `marco` |
| Su nombre o el de su negocio (o de cierre, si no lo dice) | `nombre` |
| La palabra que resume todo | `explota` |

## Revisión final
¿Se lee cada palabra? · ¿Alguna queda sobre la cara? · ¿El marco cae justo sobre lo que se nombra? · ¿La cara se ve completa en `nombre`? · ¿El pelo y las manos están enteros donde hay una palabra detrás? · ¿Ninguna escena pasa de 4 segundos?

Si usas fotos de internet, que sean de licencia libre, anota al autor en `CREDITOS.json` y dile a la persona a quién nombrar en el texto de la publicación.

## Límites
Probada en Mac con chip Apple. En Windows debería funcionar (no usa nada propio de Mac), pero todavía no se probó: si falla, dile el error tal cual. Solo hace video horizontal.
