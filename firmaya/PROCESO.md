# FirmaYa: calendario → aprobación → ajustes → programación

Subcarpeta independiente del sistema de The Pool. Misma mecánica, otra marca y otras cuentas.
El cliente (Luis, FirmaYa) aprueba o pide cambios **sin cuenta de GitHub**; todo se guarda en Supabase.

## Piezas

| Qué | Dónde |
|---|---|
| Página de revisión | https://gustavomkt.github.io/thepool-contenido/firmaya/?cal=<CAL>&k=<TOKEN> |
| Calendarios | `firmaya/calendarios/calendarios.json` y `firmaya/calendarios/<CAL>/calendar.json` |
| Media | `firmaya/calendarios/<CAL>/media/<id>/` (`01.jpg`…; reels: `portada.jpg` + `reel.mp4` cuando se descarguen) |
| Origen de las piezas | Holo (app.tryholo.ai, workspace FirmaYa). Hoy las imágenes son capturas de los borradores de Holo. |
| Estados y comentarios | Supabase `gxifhvpkymxeuewrcsnx`, tablas `posts`, `feedback`, `review_tokens`. IDs `firmaya-<AAAA-MM>/<nn>` |

Campos extra de `calendar.json` frente a The Pool: `hora`, `formato`, `redes` (IG · FB · LinkedIn · TikTok · YouTube) y `nota` (punto a validar con el cliente).

## Marca
Azul #2463EB, tinta #0F1729, naranja #FF5B2E solo en CTA, fondo cielo #EAF1FF. Plus Jakarta Sans 800 + Inter.
Tono: colega cercano y serio, tutea, sin jerga. NOM-151 es respaldo, no titular. No inventar funciones:
lo marcado en `nota` se confirma con Luis antes de publicar.

## Ciclo de revisión
1. Pendientes: `select f.*, p.status from feedback f join posts p on p.id=f.post_id where f.post_id like 'firmaya-%' and not f.atendido order by f.created_at;`
2. **Cambios**: `status='en_ajuste'` → ajustar la pieza en Holo (o el copy en `calendar.json`) → reemplazar media → `version+1` en `calendar.json` y en `posts` → `status='pendiente'` → `feedback.atendido=true, respuesta='<1 línea>'` → commit + push.
3. **Aprobados**: programar en Holo o Meta Business Suite (FB "FirmaYa" id 61597539861168, IG @firmayamx), LinkedIn, TikTok y YouTube según `redes`, a la `hora` de la pieza (America/Mexico_City). Fecha pasada → siguiente día hábil. Luego `status='programado'`, `programado_en={"ig":…,"fb":…}`.
4. Avisar a Gustavo con un resumen corto.

**Autorización:** a diferencia de The Pool, Gustavo **no** ha autorizado programar FirmaYa sin confirmación.
Hasta que lo diga por escrito, el paso 3 se prepara pero se pide su visto bueno antes de programar.
Las redes aún no están conectadas a Holo.

## Nuevo mes
Crear `firmaya/calendarios/firmaya-<AAAA-MM>/` con `calendar.json` y media, agregarlo a `calendarios.json`,
insertar filas en `posts` y un token en `review_tokens`.
