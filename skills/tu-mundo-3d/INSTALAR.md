# Instalación (una sola vez, unos 10 minutos según tu internet)

Guía para Claude: hazlo tú paso a paso y cuéntale en una línea qué vas haciendo. Pide permiso antes de instalar un programa.

Probado en Mac con chip Apple. El código ya busca los programas en Windows, pero **todavía no se ha probado ahí**: si la persona tiene Windows, díselo antes de empezar.

1. **Programas gratis:**
   - Blender 4.2 o más nuevo: https://www.blender.org/download/
   - Node, versión LTS: https://nodejs.org
   - Google Chrome: https://www.google.com/chrome/
2. **Copia `proyecto-base/`** de esta skill a `~/tu-mundo-3d`. Si esa carpeta ya existe, no la pises: ahí vive su mundo.
3. **Dentro de `~/tu-mundo-3d`** corre `npm install`. Trae las librerías y ffmpeg. No actualices las versiones de `package.json`.
4. **Revisa:** `node mundo.mjs revisar`. Todo tiene que salir con ✓.
5. **Prueba con un ejemplo:** `node mundo.mjs clip --rapido --mundo coneja-panadera`. Si sale `videos/coneja-panadera-primer-clip-prueba.mp4`, todo funciona. Muéstraselo y sigue con el paso 1 de `SKILL.md`.

## Si algo falla
- **No encuentra Blender o Chrome:** si están en otra carpeta, pon la ruta delante. En Mac: `BLENDER="/ruta/a/Blender" node mundo.mjs revisar` (también sirven `CHROME` y `FFMPEG`).
- **«Tu navegador no está usando la tarjeta gráfica»:** va a salir, pero lento. Usa `--rapido` para probar.
- **npm no pudo bajar ffmpeg:** vuelve a correr `npm install` con otra conexión. En Mac con Homebrew también sirve `brew install ffmpeg`.
