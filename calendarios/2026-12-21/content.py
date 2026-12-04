# -*- coding: utf-8 -*-
# Calendario The Pool: 21-dic-2026 a 1-ene-2027 (Navidad y cierre de la promo de diciembre).
# Lun carrusel, Mié reel, Vie carrusel. Promo vigente (Google Ads): 10% en oficina privada contratada
# en diciembre o 10% en plan anual, válida al 31 de diciembre. Precios + IVA, sujeto a disponibilidad.
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "generador", "fotos") + "/"

TAGS = "#ThePoolMX #CoworkingCDMX #OficinasCDMX #OficinaDeBarrio"
CTA_URL = "AGENDA TU RECORRIDO · THEPOOL.MX"

POSTS = [
# ---------------- SEMANA 1 ----------------
dict(id="01", fecha="2026-12-21", dia="Lun", tipo="carrusel", pilar="Promo Navidad",
 slides=[
  dict(t="cover", img="Pol_of13_cap3_0.jpg", eyebrow="PROMO NAVIDEÑA", title="TU OFICINA\nCON 10%\nMENOS.", sub="Se acaba el 31 de diciembre"),
  dict(t="list", eyebrow="ASÍ FUNCIONA", title="Dos formas\nde ahorrar", items=["Contratas tu oficina privada en diciembre: 10% de descuento.","O te vas al plan anual: 10% de descuento.","En enero llegas y ya trabajas."], note="Precios + IVA. Sujeto a disponibilidad."),
  dict(t="photo", img="Pol_of3_cap4_2.jpg", kicker="POLANCO · OFICINA 3", title="Para 4 personas", body="Amueblada, con internet y recepción."),
  dict(t="photo", img="Int_of207_cap11_0_sinplastico.jpg", kicker="INTERLOMAS · OFICINA 207", title="Hasta 11 personas", body="Para el equipo que ya no cabe en casa."),
  dict(t="photo", img="Bos_of24_cap3_1.jpg", kicker="BOSQUES · OFICINA 24", title="Para 3 personas", body="Con verde por la ventana."),
  dict(t="cta", title="SE ACABA\nEL 31 DE\nDICIEMBRE", body="Agenda tu recorrido esta semana o escríbenos por DM."),
 ],
 ig="""Regalo de fin de año para tu equipo 🎁

Si contratas tu oficina privada en diciembre tienes 10% de descuento. Si prefieres el plan anual, también 10%.

Oficinas amuebladas en Polanco, Interlomas, Bosques y San Rafael. Firmas ahora y en enero llegas a trabajar.

Se acaba el 31 de diciembre. Mándanos DM y te decimos qué hay disponible.

Precios + IVA. Sujeto a disponibilidad.

""" + TAGS + " #Navidad",
 li="""Promo navideña en The Pool: 10% de descuento al contratar tu oficina privada en diciembre, o 10% en el plan anual.

Oficinas amuebladas y listas para operar en enero, en Polanco, Interlomas, Bosques de las Lomas y San Rafael.

Válido al 31 de diciembre. Precios + IVA, sujeto a disponibilidad.
thepool.mx

#OficinasPrivadas #CDMX #Coworking"""),

dict(id="02", fecha="2026-12-23", dia="Mié", tipo="reel", pilar="Promo Navidad",
 voz=[
  ("Querido Santa: este año mi equipo se portó bien.", ["Pol_of19_cap8_0.jpg"]),
  ("Solo te pedimos una oficina que no sea el comedor.", ["Pol_of13_cap3_1.jpg"]),
  ("Con internet que no se caiga y una sala para las juntas importantes.", ["Int_of211_cap12_3_sinplastico.jpg","Pol_of8_cap9_0.jpg"]),
  ("Santa no contestó. Pero en The Pool, si contratas en diciembre, tienes 10% de descuento.", ["Bos_of9_cap6_2.jpg"]),
  ("Agenda tu recorrido antes del 31.", ["END"]),
 ],
 hook="QUERIDO SANTA: QUEREMOS OFICINA",
 ig="""Santa no nos contestó, así que lo resolvimos nosotros 🎅

Si contratas tu oficina privada en diciembre tienes 10% de descuento (o 10% en el plan anual). Amueblada, con internet y sala de juntas.

Válido hasta el 31 de diciembre. Agenda tu recorrido en thepool.mx

Precios + IVA. Sujeto a disponibilidad.

""" + TAGS + " #Navidad",
 li="""La carta a Santa de muchos equipos este año: una oficina que no sea el comedor.

En The Pool, si contratas tu oficina privada en diciembre tienes 10% de descuento, o 10% en el plan anual. Oficinas amuebladas, internet y salas de juntas, listas para enero.

Válido al 31 de diciembre. Precios + IVA, sujeto a disponibilidad. thepool.mx

#OficinasPrivadas #CDMX"""),

dict(id="03", fecha="2026-12-25", dia="Vie", tipo="carrusel", pilar="Navidad · Comunidad",
 slides=[
  dict(t="cover", img="Bos_portada.jpg", eyebrow="25 DE DICIEMBRE", title="FELIZ\nNAVIDAD,\nPOOLERS.", sub="Desliza"),
  dict(t="list", eyebrow="GRACIAS", title="Este año\nfue de ustedes", items=["Por llenar las oficinas de ideas.","Por los cafés de las 9 con gente de otras industrias.","Por hacer de cinco sedes una sola comunidad."]),
  dict(t="cta", title="DESCANSEN\nBONITO.", body="Nos vemos en enero. Y si quieres empezar el año con oficina, el 10% sigue hasta el 31."),
 ],
 ig="""Feliz Navidad, poolers 🎄

Gracias por llenar las oficinas de ideas, por los cafés de las 9 y por hacer de cinco sedes una sola comunidad.

Hoy toca descansar. Nos vemos en enero.

""" + TAGS + " #FelizNavidad",
 li="""Feliz Navidad de parte de todo el equipo de The Pool.

Gracias a las empresas y personas que este año hicieron comunidad en nuestras cinco sedes. Que estos días sean de descanso.

#FelizNavidad #Comunidad"""),

# ---------------- SEMANA 2 ----------------
dict(id="04", fecha="2026-12-28", dia="Lun", tipo="carrusel", pilar="Promo Navidad · Últimos días",
 slides=[
  dict(t="cover", img="Int_of211_cap12_1_sinplastico.jpg", eyebrow="CHECKLIST 2027", title="LO QUE TU\nEQUIPO NECESITA\nEN ENERO.", sub="Desliza"),
  dict(t="list", eyebrow="CHECKLIST", title="Para arrancar\nel año", items=["Un lugar fijo para el equipo","Internet que aguante las videollamadas","Sala para recibir clientes","Una dirección que suene bien"]),
  dict(t="photo", img="Pol_of9_cap5_1.jpg", kicker="POLANCO · OFICINA 9", title="Para 5 personas", body="Muebles, internet y recepción incluidos."),
  dict(t="photo", img="Int_of211_cap12_0_sinplastico.jpg", kicker="INTERLOMAS · OFICINA 211", title="Para 12 personas", body="Con su propio espacio de juntas."),
  dict(t="photo", img="SRa_portada.jpg", crop=0.3, kicker="SAN RAFAEL · NUEVA SEDE", title="De 4 a 73 personas", body="Oficinas listas para usar y terraza de 245 metros."),
  dict(t="list", eyebrow="ÚLTIMOS DÍAS", title="10% hasta\nel 31", items=["Oficina privada contratada en diciembre: 10% menos.","Plan anual: 10% menos."], note="Precios + IVA. Sujeto a disponibilidad."),
  dict(t="cta", title="TACHA TODO\nDE UNA VEZ.", body="Agenda tu recorrido antes del 31 o escríbenos por DM."),
 ],
 ig="""Checklist para enero ✅

☐ Un lugar fijo para el equipo
☐ Internet que aguante las videollamadas
☐ Sala para recibir clientes
☐ Una dirección que suene bien

Con una oficina en The Pool tachas todo de una vez. Y si contratas antes del 31 de diciembre, tienes 10% de descuento (o 10% en plan anual).

Escríbenos por DM o agenda tu recorrido en thepool.mx

Precios + IVA. Sujeto a disponibilidad.

""" + TAGS,
 li="""Antes de que arranque enero: ¿tu equipo ya tiene dónde trabajar?

Oficinas privadas amuebladas en Polanco, Interlomas, Bosques de las Lomas y San Rafael, para equipos de 3 a 73 personas, con internet, recepción y salas de juntas.

Contratando antes del 31 de diciembre tienes 10% de descuento en tu oficina o en el plan anual. Precios + IVA, sujeto a disponibilidad.
thepool.mx

#OficinasPrivadas #CDMX #Coworking"""),

dict(id="05", fecha="2026-12-30", dia="Mié", tipo="reel", pilar="Promo Navidad · Último aviso",
 voz=[
  ("Último aviso del año.", ["Pol_portada.jpg"]),
  ("Mañana, 31 de diciembre, se acaba el 10% de descuento en The Pool.", ["Int_portada.jpg"]),
  ("Aplica en oficina privada o en el plan anual.", ["Pol_of19_cap8_3.jpg","Bos_of24_cap3_0.jpg"]),
  ("Polanco, Interlomas, Bosques y San Rafael.", ["Bos_portada.jpg","SRa_portada.jpg"]),
  ("Escríbenos hoy y empiezas enero con oficina.", ["END"]),
 ],
 hook="EL 10% SE ACABA MAÑANA",
 ig="""Último aviso del año ⏳

Mañana 31 de diciembre se acaba el 10% de descuento en oficina privada o en plan anual.

Polanco, Interlomas, Bosques y San Rafael. Escríbenos hoy por DM y empiezas enero con oficina.

Precios + IVA. Sujeto a disponibilidad.

""" + TAGS,
 li="""Último día mañana: el 31 de diciembre termina el 10% de descuento en oficinas privadas y en el plan anual de The Pool.

Polanco, Interlomas, Bosques de las Lomas y San Rafael. Precios + IVA, sujeto a disponibilidad.
thepool.mx

#OficinasPrivadas #CDMX"""),

dict(id="06", fecha="2027-01-01", dia="Vie", tipo="carrusel", pilar="Año nuevo · Comunidad",
 slides=[
  dict(t="cover", img="Pol_of5_cap8_0.jpg", eyebrow="2027", title="FELIZ\nAÑO NUEVO.", sub="Desliza"),
  dict(t="list", eyebrow="PARA ESTE AÑO", title="Lo que le\ndeseamos a\ntu equipo", items=["Menos tráfico, más tiempo.","Juntas que terminen a tiempo.","Clientes nuevos, de esos que llegan por el vecino de escritorio."]),
  dict(t="cta", title="VEN A\nCONOCERNOS.", body="Cinco sedes en CDMX y Edo. Mex. Agenda tu recorrido de enero."),
 ],
 ig="""Feliz 2027 🥂

Le deseamos a tu equipo menos tráfico, juntas que terminen a tiempo y clientes nuevos (de esos que llegan por el vecino de escritorio).

Si este año toca oficina nueva, ven a conocernos. Agenda tu recorrido en thepool.mx

""" + TAGS,
 li="""Feliz año nuevo de parte de The Pool.

Que este 2027 traiga menos tráfico, juntas más cortas y mejores clientes. Si tu equipo busca oficina este año, tenemos cinco sedes en CDMX y Edo. Mex.

Agenda un recorrido: thepool.mx

#Coworking #OficinasPrivadas #CDMX"""),
]
