# Mediciones · 26-dic-2026
Un cuadro por segundo, llevado a los mismos píxeles que los clips verticales de prueba (480×854). Mediana. «repetido» = % de cuadros casi idénticos al anterior.

| Material | plano | textura | tinta | claridad línea | negro | luz | croma | repetido |
|---|---|---|---|---|---|---|---|---|
| Baki Hanma (3 clips) | 56,7 | 26,9 | 0,9 | 34,5 | 11,2 | 40,0 | 14,2 | 32,3 |
| JoJo parte 4 | 47,1 | 21,2 | 4,2 | 35,5 | 3,9 | 65,1 | 20,8 | 34,1 |
| JoJo parte 5 | 42,2 | 22,4 | 5,7 | 31,0 | 12,3 | 38,0 | 15,7 | 12,4 |
| Devilman Crybaby (2) | 72,8 | 14,6 | 0,5 | 21,3 | 47,7 | 11,8 | 12,7 | 23,3 |
| Haikyu!! (2) | 59,4 | 20,6 | 2,1 | 42,4 | 1,0 | 54,1 | 14,2 | 32,6 |
| Dragon Maid S (2) | 54,6 | 17,2 | 4,3 | 43,5 | 0,9 | 66,7 | 26,3 | 34,7 |
| Ping Pong | 68,7 | 12,2 | 2,9 | 50,6 | 0,0 | 75,7 | 17,4 | 51,0 |
| Cowboy Bebop | 48,7 | 22,2 | 4,2 | 29,4 | 13,0 | 30,2 | 10,6 | 14,8 |
| Kaguya | 39,4 | 31,5 | 5,1 | 42,0 | 0,2 | 66,7 | 8,8 | 38,2 |
| **Video con IA, 1.er intento tipo Baki** | 21,7 | 40,6 | 5,3 | 19,6 | 21,6 | 23,5 | 17,9 | **0,0** |
| **Video con IA, 1.er intento tipo JoJo** | 25,6 | 41,1 | 4,8 | 30,2 | 3,3 | 40,4 | 24,5 | **0,0** |

Acabado sobre 14 s del 1.er intento tipo Baki: plano 24→37, textura 35→25, tinta 6,0→5,3, repetido 0→14. Tipo JoJo: plano 25→37, textura 39→28, repetido 0→44.

**Límites.** Los rangos de la compuerta salen de estos mismos clips, así que los reales pasan por construcción; falta probarla con otros episodios. Son tráilers y clips de YouTube: hay compresión, logos y rótulos. JoJo, Haikyu y Dragon Maid son de 1 a 2 clips por fila; Ping Pong, Bebop y Kaguya, de uno solo.

## Cuadros generados con las recetas · 27-dic-2026
Nano Banana 3, 1k, sin foto adjunta. Una imagen por estilo (la última versión de cada receta).

| Estilo | plano | textura | tinta | Compuerta |
|---|---|---|---|---|
| combate | 60,1 | 13,2 | 5,3 | **no pasa: tinta** (límite 3) |
| pose | 72,2 | 3,9 | 5,0 | pasa |
| silueta | 94,0 | 0,7 | 0,7 | pasa |
| deporte | 66,3 | 9,1 | 4,7 | pasa |
| tierno | 75,7 | 8,3 | 3,5 | pasa |
| linea-viva | 86,0 | 2,8 | 3,6 | pasa |
| cel90 | 77,4 | 6,1 | 2,4 | pasa |
| pincel | 68,0 | 15,0 | 4,8 | pasa |

- `combate` se lee del estilo, pero dibuja más líneas que los cuadros reales medidos (0,4 a 2,5). Con cara joven y primerísimo plano dio 3,1; con cara mayor y arrugas, 6,4 y luego 5,3.
- La primera versión de `tierno`, `linea-viva` y `cel90` no pasó: plano medio, muchos objetos o fondo con pincelada.
- En una imagen quieta la compuerta solo revisa plano, textura y tinta; negro, luz y cuadros sostenidos se revisan en video.
- Es una sola imagen por receta: puede variar con otro personaje u otro modelo.

## Segunda ronda · 27-dic-2026
Recetas reescritas mirando los cuadros reales. Una imagen por receta.

| Receta | plano | textura | tinta | Compuerta |
|---|---|---|---|---|
| combate `CUADRO` | 49,3 | 28,5 | 2,9 | pasa (la anterior daba 5,3 de tinta y no pasaba) |
| pose `CUADRO` | 76,1 | 6,6 | 1,6 | pasa |
| silueta `CUADRO` | 76,6 | 3,7 | 4,8 | **no pasa: tinta** (límite 3) |
| pincel `CUADRO` | 7,9 | 55,8 | 12,2 | **no pasa: plano, textura y tinta** |

`CUADRO_SOMBRA` (silueta) y `CUADRO_SUAVE` (pincel) son las recetas de la primera ronda: sus medidas están en la tabla de arriba. La fila `combate` de esa tabla es de la receta anterior, ya reemplazada, y la de `pose` también.

## Lo que dicen las fuentes
- JoJo: un esquema de color base y «special scene coloring» en los picos de emoción; cara oscurecida con solo los ojos iluminados; humo hecho a mano. https://jojo-portal.com/special/production-note/en/02/
- JoJo: cambios de paleta fuertes en la parte 4, menos en la 5. https://blog.sakugabooru.com/2021/08/29/road-to-stone-ocean-jojos-bizarre-adventure-directorial-retrospective/
- Science SARU: claves de animadores tradicionales e intermedios generados por software. https://blog.adobe.com/en/publish/2020/05/21/how-science-saru-animation-studio-is-redefining-the-japanese-animation-industry
- Luz de cel: el color cambia del centro del foco hacia afuera; un desenfoque simple se ve mal, conviene sumar varios. https://animationobsessive.substack.com/p/dangerous-light
- De Baki, Haikyu y Dragon Maid no se encontró fuente que explique trazo o sombra: esas fichas salen de mirar los cuadros.

Clips (YouTube): Baki Dltn2v74GAs, FnfhkcktkFA, Bw5ip70R8xQ · JoJo NLZP_z2PxCw, 2Nqgca3eNSg · Devilman Q6QyH7q2Kis, UTJfwG1oqpc · Haikyu 5V4SQVBpnnU, 5fc8D25C6C4 · Dragon Maid TrZgQEF8vco, SpfoCsN4zqk · Ping Pong XgPGtZH0EjQ · Bebop 1w5-lxyNY9o · Akira nA8KmHC2Z-g (solo mirado) · Kaguya PZK2y9NAaNo.
