# Motor: qué hay y cómo se usa

Lienzo 1080×1920, 24 cuadros por segundo. Todo vive en `escenas.js` del corto, que termina siempre con `arranca();`.
El ejemplo de la plantilla usa casi todo lo de esta página: cópialo y cámbialo.

## Tiempo
- `at(i,'palabra')` segundo en que se dice esa palabra en la frase `i` (desde 0). Con tildes. `at(i,'el',1)` = la segunda vez.
- `ini(i)`, `fin(i)` inicio y fin de la frase. `F(segundos)` = cuadro.

## Personajes
```js
const ELENCO={ a:{lado:'der', piel, ropa, pant, pelo, cpelo, pest:1, labio:'#…'}, b:{lado:'izq', …} };
```
- `lado`: `'izq'` o `'der'` en el sofá; sin lado solo sale donde lo dibujes. `sub` = color de su subtítulo (opcional: a la derecha sale oscuro y a la izquierda terracota; elige siempre un tono oscuro).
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
- Fondos: `espacio cueva pared noche humo grecia taller teles alba mente dentro sala lab cocina plaza`. Uno propio: `FONDO.miTienda=()=>{…}` con `relleno(puntos)` (tinte plano) y `plu(puntos,14)` (plumón). No lleva colores: toma solo los de su mundo.
- Encuadres del sofá que funcionan: general `1,540,900` · persona izquierda `1.6,330,930` · persona derecha `1.6,760,930`.
- Deja libre la franja de y 1470 a 1590 (subtítulos) y no pongas nada importante debajo de 1600 (botones de la app).

## Sonido
- `suena(segundo,'pop|golpe|swish|papel|burbuja',volumen)` y `clima(segundo,'calma|misterio|esperanza|tension|juego|silencio')`.
- **Tema con ritmo (lo normal en curiosidades y humor):** `ritmo-suave` abre · `ritmo` cuenta el caso · `ritmo-tenso` cuando aparece lo grande · `ritmo-duda` la objeción · `ritmo-alegre` el consejo y el cierre. Es la misma melodía en cinco ánimos: cada tramo arranca a tiempo donde lo pones y corta en seco.
- **Silencio en los remates:** `clima(ini(5)-.05,'silencio')` en la réplica graciosa y vuelve `ritmo` con la frase siguiente. Dos a cuatro por video.
- Los demás climas son ambientes lentos: úsalos en historias reflexivas, uno o dos por video. Nunca una fila de ambientes distintos en menos de un minuto.
- Se fabrican en la computadora: sin licencias y sin agudos. La música baja sola cuando alguien habla. Un silencio justo antes del giro vale más que un efecto.

## Estilo: plumón sobre papel
Los fondos y el sofá van en un solo tono sobre papel con textura; las personas y los objetos, a color encima, sin textura. Título y subtítulos se trazan con ese mismo plumón.
- Colores de un mundo: `TONO.miTienda={p:'papel claro',l:'plumón medio',t:'tinte suave',o:'plumón oscuro del título'}`, los cuatro de la misma familia. Listos: `ARCILLA MIEL LILA AGUA ROSA AZUL` (`TONO.miTienda=MIEL`). Usa los de SU marca si los tiene; no copies los de una referencia.
- Si cambias de mundo, cambia de familia de color: así se nota el salto.
- Dentro de un fondo no dibujes con `forma()` ni `linea()`: llevan tinta negra y se confunden con los personajes.
- Las letras sueltas van oscuras, con `{borde:MUNDO.p,bw:20}`. Nada de contorno negro ni amarillo.

## Texto
`titulo([['LÍNEA 1'],['conector',null,.6],['LÍNEA 2']],hastaSegundo)`: se dibuja detrás de los personajes, en la franja de y 150 a 600; deja ahí solo fondo. El tercer dato achica esa línea · subtítulos automáticos · `window.SIN_SUBS=segundo` los apaga para el cierre · `window.COLA=1.2` segundos extra al final.
