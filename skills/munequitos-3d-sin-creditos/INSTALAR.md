# Instalación desde cero

Tiempo: unos 10 minutos la primera vez (la mayor parte es descarga). Se hace UNA sola vez.

## Lo que necesitas
- Claude Code (viene con los planes de pago de Claude).
- Una Mac con chip Apple (M1 o más nueva). En Windows no está probado.
- Node 18 o más nuevo y ffmpeg. Si no los tienes, Claude te los instala (paso 2).
- Unos 600 MB libres.

## 1. Pon la skill en su lugar
La carpeta `munequitos-3d-sin-creditos` va dentro de `~/.claude/skills/`. Después cierra Claude Code y ábrelo otra vez.

## 2. Revisa Node y ffmpeg
En la Terminal:
```bash
node -v      # tiene que decir v18 o más
ffmpeg -version
```
Si falta alguno, con Homebrew: `brew install node ffmpeg`.

## 3. Copia el proyecto base a tu carpeta de trabajo
```bash
cp -R ~/.claude/skills/munequitos-3d-sin-creditos/proyecto-base ~/munequitos-3d
cd ~/munequitos-3d
npm install
```
No actualices nada aunque npm lo sugiera: las versiones van fijas a propósito.

## 4. Renderiza el ejemplo (la prueba de que todo funciona)
```bash
cd ~/munequitos-3d
node scripts/stills.mjs Ejemplo out/foto_ 0,150,280 0.5
bash scripts/clip.sh Ejemplo 0 89 out/prueba_3s.mp4 0.5
open out/prueba_3s.mp4
```
- La primera vez Remotion baja su navegador (unos 85 MB): es normal y pasa una sola vez.
- Tienes que ver un estacionamiento de los años 50, un señor de sombrero y un puesto de hamburguesas con tinta negra y fondo desenfocado.
- Si sale todo blanco o solo el cielo: borra `node_modules` y `package-lock.json` y repite `npm install` sin actualizar nada.

Para el ejemplo completo (9,5 s a 1080x1920): `bash scripts/clip.sh Ejemplo 0 284 out/ejemplo.mp4 1`.

## 5. Tu primer video
En Claude Code, abierto en `~/munequitos-3d`, pídele:
> Usa la skill munequitos-3d-sin-creditos y hazme un short de [tu historia].
