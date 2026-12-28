# Motor: qué hay y cómo se usa

Lienzo 1080×1920, 24 cuadros por segundo. Todo vive en `escenas.js` del corto, que termina siempre con `arranca();`.
El ejemplo de la plantilla usa casi todo lo de esta página: cópialo y cámbialo.

## Tiempo
- `at(i,'palabra')` segundo en que se dice esa palabra en la frase `i` (desde 0). Con tildes. `at(i,'el',1)` = la segunda vez.
- `ini(i)`, `fin(i)` inicio y fin de la frase. `F(segundos)` = cuadro.

## Personajes
```js
const ELENCO={ a:{lado:'der', piel, ropa, pant, pelo, cpelo, pest:1, labio:'#…', sub:'#…'}, b:{lado:'izq', …} };
```
- `lado`: `'izq'` o `'der'` en el sofá; sin lado solo sale donde lo dibujes. `sub` = color de su subtítulo.
- `pelo`: `corto largo mono fleco rizos abuela perdido cavernicola platon copa` (o sin pelo). `barba`: `villano tupida larga`.
- `lentes:1` `arrugas:1` `pest:1` `labio` `ceja` `iris` `zap` `delantal:'#…'` `traje:1`+`corbata` `manga:0–1` `gordo:1.1`
- Peinado propio: `PELOS.nuevo=function(){forma('x,y x,y …',this.c||'#…',7)}` antes de `arranca()`. La cara mide unos 170 de ancho; la frente está en y≈-100 y la barbilla en y≈122.

**Parecido a una persona real:** solo con su permiso. Pide 1 foto y elige 3 rasgos que la distingan (peinado, lentes, prenda). El resto es caricatura.

`K(quién, segundo, brazoAdelante, brazoAtrás, cara, extras)` cambia la pose en seco:
- brazo de adelante: `rep abierta dedo hombros pecho alto sien mic cel senAbajo` · de atrás: `rep hombros cad alto pecho ruta`
- cara: `b` boca callada (`normal sonrisa mueca RISA O GRITO`), `mx my` mirada (−1 a 1; `mx` positivo = hacia la otra persona), `lid` párpado (0 abierto, .4 aburrida), `ci cd` cejas (−.8 enojo a 1.4 sorpresa), `ang` cabeza ladeada
- extras: `cosa(f)` dibuja algo pegado al cuerpo; `tapa:.9, dentro(){…}` abre la cabeza y muestra lo que hay adentro
- La boca se mueve sola con la voz. Quien escucha también necesita poses: reacciona en la palabra que le duele.

## Dibujar
- `pareja(f,{cerdo:{…}, a:{…}})` sofá con las dos personas · `actor('a',X,Y,S,f)` una persona de pie · `gente(X,Y,S,{…})` extras
- `en(X,Y,escala,giro,()=>…)` coloca · `grupo(px,py,dx,dy,escala,giro,()=>…)` mueve un conjunto
- `forma('x,y x,y! …',color,grosor)` figura cerrada (`!` = esquina) · `linea('…',grosor,{col})` · `elip(cx,cy,rx,ry)` puntos de una elipse · `letra(texto,X,Y,tamaño,color,{borde,bw})`
- Objetos listos en 0,0: `tele celu micro fogata taxi periodico radio libro lapizRojo nube columna edificio`, y `cerdo(X,Y,S,{casco,brazos:'arriba|pecho|selfi|cruz',b,mx,my,tapa})` · `rupestre(X,Y,S,avance,{cerdo,lanza})`
- **Planeta lleno de gente:** `en(540,960,1,0,()=>mundoVivo(n,k,f,()=>pareja(f)))`, con `n` 0 (ciudades y banderas), 1 (pueblos y tradiciones) o 2 (templos y creencias). La pareja va sentada encima y el planeta gira. Úsalo sobre el fondo `espacio`. Monumentos sueltos: `MON.eiffel()`, `MON.pagoda()`, `MON.molino(f)`…
- **Multitudes:** `en(X,Y,.6,0,()=>vecino(i,f,{cara:{b:'O'}}))` da cinco personas distintas (`i` de 0 a 4) · `vecinoSentado(X,Y,escala,i,f)` (piernas colgando: ponle algo debajo) · `maleta()`. Nunca muñequitos iguales ni siluetas.
- Entradas: `pop(k)` golpe corto, `sale(k,n)` frena, `pasa(k,n)` suave; `k` = cuadros desde que empezó. `globo(cx,cy,rx,ry,[colaX,colaY],k,()=>…)`
- Foto o captura real: `const IMG=new Image();IMG.src='foto.png';(window.IMAGENES??=[]).push(IMG.decode())` en un `<script>` antes de `motor/escena.js`, y luego `x.drawImage(IMG,X,Y,ancho,alto)`.

## Planos
`plano(segundo, con('fondo',zoom,centroX,centroY,(f,k)=>…))`
- Fondos: `espacio cueva pared noche humo grecia taller teles alba mente dentro sala`. Uno propio: `FONDO.miTienda=()=>{lleno('#…');…}` con `relleno()` y `plu()`.
- Encuadres del sofá que funcionan: general `1,540,900` · persona izquierda `1.6,330,930` · persona derecha `1.6,760,930`.
- Deja libre la franja de y 1470 a 1590 (subtítulos) y no pongas nada importante debajo de 1600 (botones de la app).

## Sonido
- `suena(segundo,'pop|golpe|swish|papel|burbuja',volumen)` y `clima(segundo,'calma|misterio|esperanza|tension|juego|silencio')`.
- Se fabrican en la computadora: sin licencias y sin agudos. La música baja sola cuando alguien habla. Un silencio justo antes del giro vale más que un efecto.

## Texto
`titulo([['LÍNEA 1','#…'],['LÍNEA 2','#…']],hastaSegundo)` · subtítulos automáticos · `window.SIN_SUBS=segundo` los apaga para el cierre · `window.COLA=1.2` segundos extra al final.
