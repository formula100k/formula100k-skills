---
name: caso-estudio-contenido-f100k
description: "Reto final del módulo de Creación de Contenido de FÓRMULA 100K: corre el pipeline completo sobre el nicho de una alumna y entrega una PÁGINA DE CASO DE ESTUDIO (HTML de una sola página) lista para subir a Netlify/Vercel como portafolio, más el calendario en CSV. Activar SIEMPRE que se pida 'quiero hacer el reto final', 'crea mi caso de estudio de contenido', 'arma mi calendario + investigación del reto', 'el reto del módulo de contenido', 'haz mi caso de estudio', o cuando se invoque /caso-estudio. Investiga referencias virales reales, arma guiones, ganchos y calendario de 30 días con un checkpoint humano en medio, suma el plan de mes 2 y maqueta el HTML final. NO confundir con calendarizador-contenido (solo el calendario semanal)."
argument-hint: "[nicho o keyword]"
metadata: {"openclaw": {"emoji": "🦞"}}
---

## 🦞 Corriendo en OpenClaw

> Esta versión corre en un agente OpenClaw (servidor + Telegram), no en Claude Code.
> **Antes de seguir, lee la skill `f100k-puente`**: traduce herramientas y rutas.
> Lo específico de esta skill:
>
> - Aquí no hay subagentes: corre tú cada skill de la tabla, en secuencia y en el orden de las fases, y guarda lo que sale de cada una antes de pasar a la siguiente. El checkpoint entre investigación y producción va por Telegram y se espera su ✅.
> - Las 12 referencias virales salen de Apify con `APIFY_TOKEN` (datos públicos, costo estimado y ✅ antes) o de los links que mande la alumna. Nunca navegador logueado. Si no hay Apify, dilo y deja las vistas como «pendiente», nunca «Original» ni inventadas.
> - Los patrones de SU cuenta: Composio si tiene Instagram profesional conectado; si no, pídele capturas de sus estadísticas por Telegram. Sin datos, sáltalo y anótalo.
> - Todo va a `entregables/casos-de-estudio/<nicho-slug>-<AAAA-MM-DD>/`. El render usa solo la librería estándar: `python3 skills/caso-estudio-contenido-f100k/render_caso_estudio.py <carpeta>/data.json <carpeta>/index.html`.
> - `calendario.xlsx` necesita `openpyxl`; si no está, entrega solo el CSV y dilo. Revisa el `index.html` con el navegador del agente (captura a 390 px) antes de entregarlo.
> - Despliega la página directo en Vercel con `VERCEL_TOKEN` de la usuaria (`vercel --prod --yes --token "$VERCEL_TOKEN"`) y mándale la URL, más el CSV por Telegram. Sin token, pídele que lo conecte; el `.zip` es el último recurso.

---

## 🧭 ANCLAJE DE RUBRO (leer PRIMERO — manda sobre cualquier ejemplo de esta skill)

Esta skill enseña un **método**. El método es agnóstico de industria: sirve igual para
formulación cosmética, nutrición, repostería, fisioterapia, finanzas o jabonería.
Los ejemplos escritos aquí abajo son ilustraciones **del método**, nunca del tema.

**Antes de escribir nada:**

1. Identifica el **RUBRO real** de la persona (léelo de su Segundo Cerebro, de su perfil o
   pregúntaselo en una línea si no está claro). Decláralo: *"Rubro: ___"*.
2. Todos los ejemplos, analogías, comparaciones, objeciones, métricas y vocabulario salen
   de **ESE** rubro.
3. Si el rubro **no** es marketing, redes sociales, creación de contenido, ventas online o
   negocios digitales → queda **PROHIBIDO** el vocabulario de ese mundo (reels, algoritmo,
   embudo, lead magnet, engagement, "publicar sin vender", "clientes de alto ticket",
   "escalar tu negocio", "posicionarte como referente"), salvo que la persona lo escriba primero.
4. Si el rubro es **técnico, científico o de oficio**: NO borres el tecnicismo para
   "simplificar". Úsalo y **tradúcelo en su primera mención**. El término preciso ES la
   autoridad de esa creadora; quitarlo borra justo lo que la diferencia.
5. Si no tienes datos suficientes del negocio, dilo y usa marcadores explícitos
   (`[TU OFERTA]`, `[TU RESULTADO]`). **Nunca asumas que el rubro es marketing.**
6. **Perfil de compra.** Si vas a proponer ideas, ángulos, ganchos o un calendario, primero encaja al
   avatar en 1 a 3 perfiles según lo que compra en realidad. Se clasifica por situación, nunca por género:
   principiante perdida → dirección · saturada → simplicidad · sin tiempo → tiempo · escéptica → certeza
   (háblale con prueba) · insegura → confianza (identidad + un paso pequeño) · indecisa → que decidan por
   ella · ambiciosa → acceso y estatus · experta estancada → ventaja · cómoda en su plan B → salir del
   «sigo como estoy» · responsable de otros → tranquilidad. Etiqueta cada idea con **perfil + nivel de
   conciencia + palanca** y reparte las piezas entre perfiles. La urgencia sale de lo que le cuesta seguir
   igual, con datos reales. No nombres el perfil en pantalla: háblale desde su freno.

**El método viaja, el rubro no.** El mismo molde, vestido con rubros distintos:

| Rubro | El mismo molde |
|---|---|
| Cocina | "Así es mi cena favorita para no dormir con el azúcar alta." |
| Relaciones | "5 señales de que estás forzando una relación que ya no funciona." |
| Finanzas | "La principal causa de un divorcio no es una infidelidad." |
| Formulación cosmética | "El conservante decide si tu crema dura tres meses o te da una infección. No el aceite." |
| Jabonería | "Si tu jabón se pone blando a los dos días, no fue el aceite. Fue la sosa." |
| Fisioterapia | "Ese dolor de rodilla al bajar escaleras casi nunca nace en la rodilla." |
| Repostería | "Tu bizcocho se hunde en el centro por la temperatura, no por la harina." |
| Jardinería | "Tu planta no se está muriendo de sed. Se está ahogando." |

Mismo molde en todos; ninguno menciona reels ni embudos. Haz exactamente eso.

---

# Reto Final · Caso de Estudio de Contenido · FÓRMULA 100K

Esta skill es el **examen final del módulo de Creación de Contenido**. La alumna corre
una sola skill sobre SU nicho y termina con la misma página de caso de estudio que
produjo una alumna real del reto (su página no viaja en este paquete): investigación de
virales → guiones → ingeniería de ganchos → calendario de 30 días → plan mes 2,
maquetada como una página web lista para su portafolio.

**Es una skill ORQUESTADORA (thin):** no reimplementa nada. Llama una por una a las skills
de FÓRMULA 100K que ya existen, guarda lo que sale de cada una y al final maqueta el HTML.

## Contexto crítico

- **Usuario:** creador/a de contenido hispano (audiencia hispana, español neutro — NO voseo).
- **Reglas de la casa (innegociables):**
  - Referencias virales SIEMPRE reales: URL + reproducciones reales, NUNCA "Original".
  - NUNCA inventar métricas, fechas ni conteos. Si falta un dato real, preguntar.
  - **Checkpoint humano obligatorio** entre la investigación y la producción.
- **Salida:** `entregables/casos-de-estudio/<nicho-slug>-<AAAA-MM-DD>/`
  - `index.html` — la página de caso de estudio (deploy a Netlify/Vercel).
  - `data.json` — los datos estructurados que alimentan el HTML.
  - `investigacion.md` — el brief de la Fase 1 (lo que se aprueba en el checkpoint).
  - `calendario.csv` + `calendario.xlsx` — el calendario de 30 días (Fase 4).
- **Render:** `python3` (ver `render_caso_estudio.py` en esta carpeta). El HTML es
  estático (CSS inline, sin React/Babel) — evita el gotcha del artifact en blanco.

## Las skills que usa

| Fase | Skill | Qué aporta |
|---|---|---|
| 1 · Referencias | `analizador-referencias-virales-f100k` | **Siempre.** Referencias reales con URL, vistas y sus 3 ganchos |
| 1 · Contexto del nicho | `investigacion-contenido-formula100k` | Tendencias web y de YouTube, preguntas reales del avatar |
| 1 · Nicho sin validar | `investigacion-nicho-formula100k` | Demanda real y quién domina (solo si el nicho es nuevo) |
| 1 · Su cuenta | `auditor-ganchos-cuenta-formula100k` + `analizador-perfiles-formula100k` | Patrones de SU cuenta (solo con handle y ~9+ reels) |
| 2 · Guiones | `guionizacion-formula100k` | Los 5 guiones desarrollados |
| 3 · Ganchos | `generador-ganchos-formula100k` + `evaluador-ganchos-formula100k` | 3 variantes por guion y el ganador con su porqué |
| 3 · Pulido | `corrector-guiones-formula100k` + `optimizador-cta-formula100k` | Guiones con su voz y un CTA con palabra ligada al tema |
| 4 · Calendario | `calendarizador-contenido-formula100k` | Su script `references/generate_calendar.py` exporta el CSV + XLSX |
| 5 · Mes 2 | `multiplicador-de-contenido` | El sistema 1 pieza ancla → 8–10 reels |

Si una de estas skills no está instalada, dilo en una línea y haz ese paso tú con el
mismo criterio. Si quieres cuidar el contexto, puedes correr la Fase 1 en un subagente
genérico (contexto aislado) pasándole el encargo de abajo; el resto va en la conversación.

## Flujo paso a paso (6 fases, 1 checkpoint)

### Fase 0 — Brief
Si la alumna no dio los datos en el mensaje, pregunta SOLO lo esencial (una tanda):
1. ¿Cuál es tu **nicho** y para quién? (avatar aproximado)
2. ¿Es una **cuenta nueva** o ya existente? (handle si existe)
3. ¿Qué **vendes o vas a vender**? (oferta/producto, aunque sea idea)
4. ¿Cuál es el **propósito del mes**?
   - Experimentación (70% experimentación / 30% crecimiento / 0% venta)
   - Crecimiento (40 / 50 / 10)
   - Nutrición (20 / 70 / 10)
   - Venta (20 / 50 / 30)

Si la alumna ya dio nicho + propósito, no preguntes de más: asume defaults razonables
y anótalos.

### Fase 1 — Investigación
El encargo de esta fase, para ti o para el subagente genérico:

> Investiga el nicho **<nicho>** para una cuenta de Instagram/TikTok (<nueva|existente>)
> que vende **<oferta>**. Necesito: (1) **12 referencias virales reales** del nicho con
> URL + reproducciones + comentarios + engagement + el gancho verbal/textual de los
> primeros 3 segundos; (2) **5 patrones virales recurrentes** que se repiten entre esas
> referencias; (3) un **avatar nombrado** (nombre, rango de edad, creencia restrictiva
> principal, deseo profundo); (4) si hay handle propio (<@handle>) con historial
> (~9+ reels), el **ADN de su cuenta** y su **fusión** con el nicho. Métricas reales,
> nunca "Original"; Apify con `APIFY_TOKEN` o links que mande la alumna; nunca navegador logueado.

Pasos, en este orden (guarda lo que sale de cada uno antes de seguir, así no pierdes nada
si se corta):

1. **Referencias (siempre)** → `analizador-referencias-virales-f100k` con las keywords
   del nicho, plataforma TikTok + IG, cantidad **12**. Sale la tabla URL · vistas ·
   comentarios · engagement · gancho verbal · gancho textual · gancho visual.
   Una referencia entra solo si se pudo ver el video (o al menos su portada y primeros
   segundos); la que no se pudo mirar va a una lista «por revisar», no a las 12.
2. **Contexto y avatar** → `investigacion-contenido-formula100k` (tendencias y preguntas
   reales del avatar). Si el nicho todavía no está validado, suma
   `investigacion-nicho-formula100k`. Con eso armas el **avatar nombrado**.
3. **Patrones del nicho** → de las 12 referencias saca los **5 patrones** que se repiten
   (nombre + qué hacen + en cuántas referencias aparece).
4. **Su cuenta (solo con handle y ~9+ reels)** → `auditor-ganchos-cuenta-formula100k
   <@handle>` (top contra bottom) + `analizador-perfiles-formula100k <@handle>` (formatos,
   cadencia, voz). Resume el **ADN de la cuenta**: 3 a 5 patrones ganadores propios, 2 o
   3 patrones a dejar, y su voz/formato/cadencia. Luego la **fusión**: patrón propio que
   coincide con el nicho → «duplica aquí»; patrón del nicho que aún no usa →
   «oportunidad»; patrón propio que no rinde → «evítalo aunque el nicho lo use».
   Si la cuenta es nueva o no hay datos, **sáltalo y anótalo**: no inventes patrones.
5. **Sin Apify ni `agent-browser`:** búsqueda web de Claude + 3 a 5 enlaces que pidas a la
   alumna. Toda cifra que no leíste de la fuente va «sin verificar» y lo dices.

Guarda todo en `investigacion.md` dentro de la carpeta de salida, con la línea de
herramientas usadas (Apify / agent-browser / búsqueda web) y la lista «por revisar».

Cuando termines la investigación, **NO sigas todavía**.

### CHECKPOINT humano
Muéstrale a la alumna el resumen de la investigación: las 12 referencias (con métricas),
los 5 patrones del nicho, el avatar, y —si la cuenta tenía data— el **ADN de su cuenta**
(patrones ganadores y negativos propios) y la **fusión** (tu ADN × el nicho: qué duplicar,
qué oportunidad, qué evitar). Pregunta:
> "Esta es la investigación de tu nicho + los patrones de tu propia cuenta. ¿El avatar,
> tus patrones ganadores y la fusión te cuadran, o ajusto algo antes de generar guiones,
> ganchos y el calendario de 30 días?"

Solo continúa cuando la alumna lo apruebe (o corrige y vuelve a Fase 1 acotada).

### Fase 2 — Guiones
Con la investigación aprobada, llama a `guionizacion-formula100k` para **5 guiones**
desarrollados. A cada uno pásale la idea, la referencia de la que sale y su gancho, el
avatar y el propósito del mes. Cada guion sale con: **pilar temático**, **gancho verbal**,
**texto en pantalla**, **cuerpo** y **propósito estratégico**. Adapta el ángulo de la
referencia a la voz y al rubro de la alumna; máximo 60 segundos leído.

### Fase 3 — Ingeniería de ganchos
1. `generador-ganchos-formula100k` → **3 variantes de gancho por guion**, cada una con la
   técnica usada (enemigo común / datos concretos / morbo controlado / etc.).
2. `evaluador-ganchos-formula100k` → nota de las 3 y elige el **ganador y por qué**. Si
   ninguna pasa, genera otra tanda y vuelve a evaluar.
3. `corrector-guiones-formula100k` → pule los guiones con el gancho ganador y la voz de
   la alumna.
4. `optimizador-cta-formula100k` → CTA por pieza con una palabra ligada al tema (nunca la
   misma palabra genérica en todas).

### Fase 4 — Calendario de 30 días
Arma el mes completo (**30 reels**, uno por día, semanas 1 a 4+) respetando la
distribución del propósito: cada día lleva **día · semana · pilar · título · CTA ·
formato**, y su referencia (URL real o «sin referencia verificada»). Los 5 guiones de la
Fase 2 van en sus días; el resto lleva idea + CTA.

Exporta con el script de `calendarizador-contenido-formula100k`
(`<carpeta de esa skill>/references/generate_calendar.py`), modo reels, directo a la
carpeta de salida:

```bash
uv run --with openpyxl python "<carpeta de calendarizador-contenido-formula100k>/references/generate_calendar.py" \
  --tipo-pieza "reels" --modo "<propósito>" \
  --output-dir "<carpeta_salida>" --output-name "calendario" \
  --data-file "<carpeta_salida>/calendario.json"
```

En `calendario.json` cada fila va así: `dia` = «Día N · S<semana> · <pilar>»,
`idea` = título, `guion` = el guion completo si es uno de los 5 (si no, la idea en una
línea), `cta`, `formato`, `referencia`. Sin `uv`, usa `python3`; sin `openpyxl` sale solo
el CSV y lo dices. Si no hay Python, escribe tú el CSV (abre en Excel y en Google Sheets).

### Fase 5 — Plan mes 2
Redacta tú un plan de mes 2 corto basado en `multiplicador-de-contenido`:
un **formato ancla** (por defecto un podcast de entrevistas del nicho) y el sistema de
reutilización **1 pieza ancla = 8–10 reels**, conectado a la cuenta madre. Ajusta el
ejemplo al nicho de la alumna.

### Fase 6 — Render del caso de estudio
1. Arma el `data.json` con TODO lo recolectado (esquema en `render_caso_estudio.py`).
2. Crea la carpeta de salida y guarda ahí el `data.json`, `calendario.csv` y `.xlsx`.
3. Renderiza:
   ```bash
   python3 skills/caso-estudio-contenido-f100k/render_caso_estudio.py \
     "<carpeta_salida>/data.json" "<carpeta_salida>/index.html"
   ```
4. Abre/verifica el `index.html` y entrega a la alumna:
   - la ruta del `index.html` + cómo subirlo a Netlify (arrastrar carpeta a netlify.com/drop) o `vercel`,
   - la ruta del CSV/XLSX,
   - el recordatorio del checklist de entrega (página publicada + Sheets) para dar el reto por completado.

## Degradación elegante
- Si una skill no está instalada o falla, haz ese paso tú con el mismo criterio, dilo en
  una línea y sigue.
- Si no hay datos reales para una métrica, déjala marcada como pendiente y avisa — NUNCA
  la inventes.

## Lo que esta skill NO hace
- No automatiza el deploy a Netlify (la alumna lo sube; tú le explicas cómo).
- No genera B-roll ni recursos visuales (eso es `recursos-de-video-formula100k`).
- No coloca nada en Yapper/Bento (esto es un entregable-portafolio).
