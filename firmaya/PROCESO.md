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
| Estados y comentarios | Supabase `gxifhvpkymxeuewrcsnx`, tablas **propias** `fy_posts`, `fy_feedback`, `fy_review_tokens` y rpc `fy_enviar_feedback` (separadas de The Pool para que su tarea no las toque). IDs `firmaya-<AAAA-MM>/<nn>` |

Campos extra de `calendar.json` frente a The Pool: `hora`, `formato`, `redes` (IG · FB · LinkedIn · TikTok · YouTube) y `nota` (punto a validar con el cliente).

## Marca
Azul #2463EB, tinta #0F1729, naranja #FF5B2E solo en CTA, fondo cielo #EAF1FF. Plus Jakarta Sans 800 + Inter.
Tono: colega cercano y serio, tutea, sin jerga. NOM-151 es respaldo, no titular. No inventar funciones:
lo marcado en `nota` se confirma con Luis antes de publicar.

## Ciclo de revisión (tarea programada "FirmaYa · revisar feedback y programar", 9:43, 14:43 y 19:43 CDMX)
1. Pendientes: `select f.*, p.status, p.fecha, p.tipo from fy_feedback f join fy_posts p on p.id=f.post_id where not f.atendido order by f.created_at;` y `select * from fy_posts where status='aprobado';`. Si no hay nada, terminar sin avisar.
2. **Aprender:** por cada comentario (cambios o aprobación con comentario) decidir si deja una regla reutilizable; si sí, agregarla a `firmaya/APRENDIZAJES.md` y actualizar el Brand DNA de Holo con esa regla.
3. **Cambios**: `status='en_ajuste'` → ajustar la pieza en Holo (regenerar imagen/video o editar copy) → bajar la nueva imagen a `media/<id>/01.jpg` (reels: actualizar `video_url`) y el copy en `calendar.json` → `version+1` en `calendar.json` y en `fy_posts` → commit + push → `status='pendiente'` → `fy_feedback.atendido=true, respuesta='<qué cambió, 1 línea>'`. Si el comentario es ambiguo, no adivinar: responder pidiendo aclaración y avisar a Gustavo.
4. **Aprobados**: programar según `redes` a la `hora` de la pieza (America/Mexico_City); fecha pasada → siguiente día a la misma hora.
   - Preferido: desde Holo (Socials → la pieza → Schedule), si la red ya está conectada en Holo.
   - Si no: Meta Business Suite de la página FirmaYa (FB id 61597539861168 + IG @firmayamx) desde el Chrome de Gustavo; LinkedIn/TikTok/YouTube solo si ya existen y están conectados. Red sin cuenta o sin conexión → no se programa y se avisa.
   - Al terminar: `status='programado'`, `programado_en={"ig":"…","fb":"…"}`, feedback atendido. `programado` solo cuando estén todas las redes disponibles.
5. Avisar a Gustavo con un resumen corto (qué se ajustó, qué se programó, qué falta).

## Calendario nuevo (tarea programada "FirmaYa · calendario del mes", día 1, 8:37 CDMX)
1. Leer `APRENDIZAJES.md`, la guía de marca y el calendario anterior (qué se aprobó y qué no).
2. Actualizar el Brand DNA de Holo con los aprendizajes y pedirle a Holo el calendario del mes (misma mezcla: posts IG/FB, historias, LinkedIn, 3 reels de 10 s), del día 3 al fin de mes.
3. Revisar cada borrador (logo, marca, afirmaciones sin confirmar). Bajar imágenes y URLs de video.
4. Crear `firmaya/calendarios/firmaya-<AAAA-MM>/` con `calendar.json` y media, agregarlo a `calendarios.json`, insertar filas en `fy_posts` y un token nuevo en `fy_review_tokens`. Commit + push.
5. Mandar a Gustavo el link `https://gustavomkt.github.io/thepool-contenido/firmaya/?cal=firmaya-<AAAA-MM>&k=<TOKEN>` para que lo reenvíe a Luis.

**Autorización (Gustavo, 7-dic-2026):** lo que el cliente apruebe en la página de FirmaYa se programa sin pedirle confirmación. Solo aplica a piezas FirmaYa en estado `aprobado` y solo en las cuentas de FirmaYa. Nunca publicar "ahora": siempre programado.
