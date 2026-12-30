# -*- coding: utf-8 -*-
# Calendario The Pool: 4 a 29 de enero de 2027. Lun carrusel, Mié reel, Vie carrusel.
# Objetivo: crecer en LinkedIn; los carruseles en documento son los que más clics traen.
# Sin promoción: el 10% de diciembre venció el 31-dic. Precios "desde" tomados de oficinas
# disponibles en OperIA el 28-dic-2026 (+ IVA, sujeto a disponibilidad).
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "generador", "fotos") + "/"

TAGS = "#ThePoolMX #CoworkingCDMX #OficinasCDMX #OficinaDeBarrio"
CTA_URL = "AGENDA TU RECORRIDO · THEPOOL.MX"
NOTA = "Precios + IVA al mes. Sujeto a disponibilidad."

POSTS = [
# ---------------- SEMANA 1 ----------------
dict(id="01", fecha="2027-01-04", dia="Lun", tipo="carrusel", pilar="Opciones · Precios",
 slides=[
  dict(t="cover", img="Pol_of3_cap4_1.jpg", eyebrow="PRECIOS 2027", title="¿CUÁNTO\nCUESTA UNA\nOFICINA?", sub="Desliza y busca tu tamaño"),
  dict(t="price", img="Ins_of2_cap2_0.jpg", eyebrow="2 PERSONAS · DESDE", price="$9,000", unit="+ IVA / MES", body="En Insurgentes Sur, Bosques e Interlomas."),
  dict(t="price", img="SRa_portada.jpg", eyebrow="4 PERSONAS · DESDE", price="$14,000", unit="+ IVA / MES", body="En San Rafael, cerca de Reforma."),
  dict(t="price", img="Bos_of9_cap6_1.jpg", eyebrow="6 PERSONAS · DESDE", price="$24,000", unit="+ IVA / MES", body="En Bosques de las Lomas."),
  dict(t="list", eyebrow="EN TODAS LAS SEDES", title="Lo que ya\nviene incluido", items=["Muebles", "Internet", "Impresora", "Cafetería"], note=NOTA),
  dict(t="cta", title="¿CUÁNTOS\nSON?", body="Dinos cuántas personas y qué zona. Te mandamos lo que hay disponible."),
 ],
 ig="""La pregunta que más nos hacen: ¿cuánto cuesta una oficina?

2 personas: desde $9,000 al mes
4 personas: desde $14,000 al mes
6 personas: desde $24,000 al mes

Ya viene con muebles, internet, impresora y cafetería.

Mándanos DM con cuántos son y en qué zona, y te decimos qué hay.

Precios + IVA. Sujeto a disponibilidad.

""" + TAGS,
 li="""¿Cuánto cuesta una oficina privada en CDMX? Estos son nuestros precios de entrada:

2 personas: desde $9,000 al mes (Insurgentes Sur, Bosques, Interlomas)
4 personas: desde $14,000 al mes (San Rafael)
6 personas: desde $24,000 al mes (Bosques)

Incluyen muebles, internet, impresora y cafetería.

¿Cuántos son en tu equipo este año?

Precios + IVA, sujeto a disponibilidad. thepool.mx

#OficinasPrivadas #CDMX #Coworking"""),

dict(id="02", fecha="2027-01-06", dia="Mié", tipo="reel", pilar="Sedes · Todas",
 voz=[
  ("Enero otra vez. Y otra vez el tráfico.", ["Pol_of10_cap3_0.jpg"]),
  ("¿Y si este año la oficina te quedara cerca?", ["Ins_of55_cap4_0.jpg"]),
  ("Estamos en Insurgentes Sur, en San Rafael y en Polanco.", ["Ins_portada.jpg", "SRa_portada.jpg", "Pol_portada.jpg"]),
  ("También en Bosques y en Interlomas.", ["Bos_portada.jpg", "Int_portada.jpg"]),
  ("Elige la que te quede más cerca y ven a conocerla.", ["END"]),
 ],
 musica="fondo-01.mp3", hook="ESTE AÑO, LA OFICINA CERCA",
 ig="""Propósito realista: pasar menos tiempo en el coche.

Tenemos 5 sedes: Insurgentes Sur, San Rafael, Polanco, Bosques e Interlomas.

¿Cuál te queda más cerca? Cuéntanos y agenda tu recorrido en thepool.mx

""" + TAGS,
 li="""Elegir oficina también es elegir cuánto tiempo pasa tu equipo en el tráfico.

The Pool tiene 5 sedes: Insurgentes Sur, San Rafael, Polanco, Bosques de las Lomas e Interlomas.

¿Desde qué zona se mueve la mayoría de tu equipo?

thepool.mx

#OficinasCDMX #Coworking"""),

dict(id="03", fecha="2027-01-08", dia="Vie", tipo="carrusel", pilar="Sedes · Insurgentes Sur",
 slides=[
  dict(t="cover", img="Ins_portada.jpg", eyebrow="INSURGENTES SUR", title="TU OFICINA\nFRENTE A\nGALERÍAS.", sub="Desliza"),
  dict(t="list", eyebrow="CÓMO LLEGAS", title="Metro,\nMetrobús\no coche", items=["Metro Insurgentes Sur", "Metrobús Félix Cuevas", "Estacionamiento en el edificio", "El Parque Hundido, cerca para salir a caminar"], note="Av. Insurgentes Sur 1391, Centro Armand"),
  dict(t="photo", img="Ins_of2_cap2_0.jpg", kicker="INSURGENTES SUR · OFICINA 2", title="Para 2 personas", body="$9,000 al mes + IVA. Sujeto a disponibilidad."),
  dict(t="photo", img="Ins_of55_cap4_0.jpg", kicker="INSURGENTES SUR · OFICINA 55", title="Para 4 personas", body="$17,200 al mes + IVA. Sujeto a disponibilidad."),
  dict(t="photo", img="Ins_of51_cap6_0.jpg", kicker="INSURGENTES SUR · OFICINA 51", title="Para 6 personas", body="$25,800 al mes + IVA. Sujeto a disponibilidad."),
  dict(t="list", eyebrow="EN LA SEDE", title="Lo que\ntienes a\nla mano", items=["Café incluido", "Cabinas para tus llamadas", "Luz natural", "Tu perro es bienvenido"]),
  dict(t="cta", title="VEN A\nCONOCERLA", body="Agenda tu recorrido y te enseñamos las oficinas disponibles."),
 ],
 ig="""Si vives o te mueves por Del Valle, Nápoles o Mixcoac, esta te queda cerca 📍

The Pool Insurgentes está en Centro Armand, frente a Galerías Insurgentes. Llegas en Metro, en Metrobús o en coche.

Oficinas para 2 personas desde $9,000 y para 4 desde $17,200 al mes. Sí, puedes traer a tu perro.

Agenda tu recorrido en thepool.mx

Precios + IVA. Sujeto a disponibilidad.

""" + TAGS + " #DelValle",
 li="""The Pool Insurgentes está en Centro Armand, Av. Insurgentes Sur 1391, frente a Galerías Insurgentes.

Cómo se llega:
Metro Insurgentes Sur
Metrobús Félix Cuevas
Estacionamiento en el edificio

Oficinas privadas para 2 personas desde $9,000 al mes y para 4 desde $17,200. También tenemos de 6 y de 8.

Si tu equipo se mueve por el sur, ven a conocerla: thepool.mx

Precios + IVA, sujeto a disponibilidad.

#InsurgentesSur #OficinasPrivadas #CDMX"""),

# ---------------- SEMANA 2 ----------------
dict(id="04", fecha="2027-01-11", dia="Lun", tipo="carrusel", pilar="Opciones · Guía",
 slides=[
  dict(t="cover", img="Pol_of7_cap12_0.jpg", eyebrow="GUÍA RÁPIDA", title="5 PREGUNTAS\nANTES DE\nRENTAR.", sub="Guárdala para tu próximo recorrido"),
  dict(t="list", eyebrow="PREGUNTA 1 Y 2", title="El costo\nreal", items=["¿Qué incluye la renta y qué se paga aparte?", "¿Los muebles y el internet ya están o los pones tú?"]),
  dict(t="list", eyebrow="PREGUNTA 3 Y 4", title="El día\na día", items=["¿Cuánto tarda en llegar cada persona del equipo?", "¿Dónde vas a recibir a tus clientes?"]),
  dict(t="list", eyebrow="PREGUNTA 5", title="Lo que\nviene", items=["Si en 6 meses son más, ¿te puedes cambiar a una más grande?"]),
  dict(t="list", eyebrow="NUESTRAS RESPUESTAS", title="Así es en\nThe Pool", items=["Muebles, internet, impresora y cafetería ya van incluidos", "5 sedes, para elegir la más cercana a tu equipo", "Recepción y salas para tus clientes", "Oficinas de 1 a 29 personas"], note="Sujeto a disponibilidad."),
  dict(t="cta", title="AGENDA TU\nRECORRIDO", body="Conoce las oficinas y resolvemos todas tus dudas ahí mismo."),
 ],
 ig="""Antes de firmar una oficina, pregunta esto 👇

1. ¿Qué incluye la renta y qué se paga aparte?
2. ¿Los muebles y el internet ya están?
3. ¿Cuánto tarda en llegar cada persona del equipo?
4. ¿Dónde vas a recibir a tus clientes?
5. Si crecen, ¿se pueden cambiar a una más grande?

En la última parte te contamos cómo es en The Pool. Agenda tu recorrido y resolvemos tus dudas: thepool.mx

""" + TAGS,
 li="""5 preguntas antes de rentar una oficina, sea con nosotros o con quien sea:

1. ¿Qué incluye la renta y qué se paga aparte?
2. ¿Los muebles y el internet ya están o los pones tú?
3. ¿Cuánto tarda en llegar cada persona del equipo?
4. ¿Dónde vas a recibir a tus clientes?
5. Si en 6 meses son más, ¿te puedes cambiar a una más grande?

En el documento te contamos cómo es en The Pool. ¿Qué otra pregunta agregarías?

#Oficinas #Pymes #CDMX"""),

dict(id="05", fecha="2027-01-13", dia="Mié", tipo="carrusel", pilar="Sedes · Polanco",
 slides=[
  dict(t="cover", img="Pol_of19_cap8_1.jpg", eyebrow="8 PERSONAS", title="¿SON 8 Y\nYA NO\nCABEN?", sub="Desliza y conoce la oficina 19"),
  dict(t="photo", img="Pol_of19_cap8_0.jpg", kicker="POLANCO · OFICINA 19", title="Ventanal a la calle", body="Con escritorios, sillas e internet."),
  dict(t="price", img="Pol_of19_cap8_4.jpg", eyebrow="OFICINA 19 · 8 PERSONAS", price="$36,000", unit="+ IVA / MES", body="Sujeto a disponibilidad."),
  dict(t="photo", img="Pol_of8_cap9_1.jpg", kicker="POLANCO · OFICINA 8", title="¿Son 9?", body="$45,000 al mes + IVA. Sujeto a disponibilidad."),
  dict(t="photo", img="Pol_of7_cap12_0.jpg", kicker="POLANCO · OFICINA 7", title="¿Son 12?", body="$56,000 al mes + IVA. Sujeto a disponibilidad."),
  dict(t="photo", img="Pol_portada.jpg", kicker="POLANCO · ÁREA COMÚN", title="Tu oficina incluye áreas comunes", body="Cafetería, mesas para trabajar y recepción para tus visitas."),
  dict(t="cta", title="VEN A VER\nTU OFICINA", body="Goldsmith 40, Polanco, junto al Parque Lincoln. Agenda tu recorrido."),
 ],
 ig="""Oficina 19, Polanco. Para 8 personas, con ventanal y ya amueblada.

Está en Goldsmith 40, junto al Parque Lincoln. Puedes traer a tu perro.

$36,000 al mes + IVA. Sujeto a disponibilidad. Agenda tu recorrido en thepool.mx

""" + TAGS + " #Polanco",
 li="""Oficina privada para 8 personas en Polanco: amueblada, con internet y ventanal.

Goldsmith 40, junto al Parque Lincoln. $36,000 al mes + IVA, sujeto a disponibilidad.

Para verla: thepool.mx

#Polanco #OficinasPrivadas"""),

dict(id="06", fecha="2027-01-15", dia="Vie", tipo="carrusel", pilar="Sedes · San Rafael",
 slides=[
  dict(t="cover", img="SRa_portada.jpg", eyebrow="SAN RAFAEL", title="A 7 MINUTOS\nDE REFORMA,\nCAMINANDO.", sub="Desliza"),
  dict(t="list", eyebrow="A PIE DESDE LA SEDE", title="Todo queda\ncerca", items=["Insurgentes Centro: 3 minutos", "Metrobús Reforma: 5 minutos", "Paseo de la Reforma: 7 minutos", "Monumento a la Revolución: 10 minutos"], note="Maestro Antonio Caso 76. Tiempos aproximados."),
  dict(t="list", eyebrow="OFICINAS PRIVADAS", title="De 4 a 29\npersonas", items=["4 personas: desde $14,000", "5 personas: desde $17,500", "10 personas: desde $36,000", "Equipos de 18 a 29: pregúntanos"], note=NOTA),
  dict(t="cta", title="VEN A VER\nSAN RAFAEL", body="Hay estacionamiento en el edificio. Agenda tu recorrido esta semana."),
 ],
 ig="""San Rafael: a 7 minutos caminando de Reforma y a 10 del Monumento a la Revolución.

Oficinas desde $14,000 al mes para 4 personas, y espacio para equipos de hasta 29.

Maestro Antonio Caso 76. Agenda tu recorrido en thepool.mx

Precios + IVA. Sujeto a disponibilidad.

""" + TAGS + " #SanRafael",
 li="""Para equipos que necesitan estar cerca de Reforma: The Pool San Rafael está a unos 7 minutos caminando.

Oficinas privadas:
4 personas: desde $14,000 al mes
5 personas: desde $17,500 al mes
10 personas: desde $36,000 al mes
Equipos más grandes: hasta 29 personas

Maestro Antonio Caso 76, con estacionamiento en el edificio. thepool.mx

Precios + IVA, sujeto a disponibilidad.

#SanRafael #Reforma #OficinasPrivadas"""),

# ---------------- SEMANA 3 ----------------
dict(id="07", fecha="2027-01-18", dia="Lun", tipo="carrusel", pilar="Opciones · Comparativo",
 slides=[
  dict(t="cover", img="Bos_of9_cap6_0.jpg", eyebrow="COMPARATIVO", title="RENTAR VACÍO\nO LLEGAR\nA TRABAJAR.", sub="Desliza"),
  dict(t="list", eyebrow="LOCAL VACÍO", title="Te toca\na ti", items=["Comprar escritorios y sillas", "Contratar el internet", "Resolver la impresora y el café"]),
  dict(t="list", eyebrow="THE POOL", title="Ya está\npuesto", items=["Escritorios y sillas", "Internet", "Impresora y cafetería"]),
  dict(t="photo", img="Pol_of9_cap5_0.jpg", kicker="POLANCO · OFICINA 9", title="Para 5 personas", body="$20,000 al mes + IVA. Sujeto a disponibilidad."),
  dict(t="cta", title="LLEGA CON\nTU LAPTOP", body="Agenda tu recorrido y ve cuál le queda a tu equipo."),
 ],
 ig="""Abrir oficina en un local vacío trae tarea: muebles, internet, impresora, café.

En The Pool eso ya está. Llegas con tu laptop.

Desliza para ver la diferencia y agenda tu recorrido en thepool.mx

""" + TAGS,
 li="""Cuando comparas rentas, compara también lo que falta por pagar.

En un local vacío te toca comprar escritorios y sillas, contratar internet y resolver impresora y café. En una oficina privada de The Pool eso ya está incluido.

¿Qué fue lo más tardado la última vez que abriste oficina?

thepool.mx

#Pymes #OficinasPrivadas #CDMX"""),

dict(id="08", fecha="2027-01-20", dia="Mié", tipo="reel", pilar="Sedes · Interlomas",
 voz=[
  ("Vives en Interlomas y tu oficina está del otro lado de la ciudad.", ["Int_of207_cap11_1.jpg"]),
  ("Esta es la oficina 207, para 11 personas.", ["Int_of207_cap11_0_sinplastico.jpg"]),
  ("Tiene luz natural y vista a la ciudad.", ["Int_of207_cap11_1.jpg"]),
  ("En la sede te esperan la cocina y el café.", ["Int_portada.jpg"]),
  ("Agenda tu recorrido y ven a verla.", ["END"]),
 ],
 musica="fondo-01.mp3", hook="TU EQUIPO DE 11, EN INTERLOMAS",
 ig="""Oficina 207, Interlomas. Para 11 personas, con luz natural y vista a la ciudad.

Hay estacionamiento en el edificio y Paseo Interlomas queda a unos minutos.

$45,100 al mes + IVA. Sujeto a disponibilidad. Agenda tu recorrido en thepool.mx

""" + TAGS + " #Interlomas",
 li="""Oficina privada para 11 personas en Interlomas, con luz natural y vista a la ciudad.

Amueblada, con internet y estacionamiento en el edificio. $45,100 al mes + IVA, sujeto a disponibilidad.

Para equipos que viven en la zona y hoy cruzan la ciudad para trabajar. thepool.mx

#Interlomas #OficinasPrivadas"""),

dict(id="09", fecha="2027-01-22", dia="Vie", tipo="carrusel", pilar="Opciones · Coworking",
 slides=[
  dict(t="cover", img="Pol_portada.jpg", eyebrow="COWORKING", title="NO NECESITAS\nOFICINA TODOS\nLOS DÍAS.", sub="3 formas de venir"),
  dict(t="price", img="SRa_portada.jpg", eyebrow="1 DÍA · DAY PASS", price="$450", unit="+ IVA", body="Para el día en que en tu casa no se puede."),
  dict(t="price", img="Int_portada.jpg", eyebrow="10 DÍAS · LITE PASS", price="$2,000", unit="+ IVA", body="10 accesos. Sale en $200 el día."),
  dict(t="price", img="Bos_portada.jpg", eyebrow="CADA MES · NACIONAL", price="$3,900", unit="+ IVA / MES", body="Acceso a todas las sedes y 8 horas de sala de juntas."),
  dict(t="cta", title="EMPIEZA\nCON UN DÍA", body="Escríbenos por DM y dinos qué sede te queda mejor."),
 ],
 ig="""Hay quien necesita oficina todos los días y hay quien la necesita los martes.

Day Pass: $450 por un día
Lite Pass: $2,000 por 10 accesos
Nacional: $3,900 al mes, con acceso a todas las sedes

¿Cuántos días a la semana vendrías?

Precios + IVA.

""" + TAGS,
 li="""No todos los equipos necesitan oficina de lunes a viernes. Para trabajo híbrido hay 3 opciones:

Day Pass: $450 por un día
Lite Pass: $2,000 por 10 accesos
Nacional: $3,900 al mes, acceso a todas las sedes y 8 horas de sala de juntas

¿Cuántos días a la semana se ven en persona en tu equipo?

Precios + IVA. thepool.mx

#TrabajoHíbrido #Coworking #CDMX"""),

# ---------------- SEMANA 4 ----------------
dict(id="10", fecha="2027-01-25", dia="Lun", tipo="carrusel", pilar="Opciones · Domicilio fiscal",
 slides=[
  dict(t="cover", img="Pol_of10_cap3_0.jpg", eyebrow="SIN RENTAR OFICINA", title="DOMICILIO\nFISCAL PARA\nTU EMPRESA.", sub="Para no usar la dirección de tu casa"),
  dict(t="list", eyebrow="DOMICILIO FISCAL", title="Te sirve si", items=["Trabajas desde casa y no quieres dar esa dirección", "Acabas de abrir tu empresa", "Tu equipo es remoto"]),
  dict(t="list", eyebrow="ANTES DE CAMBIAR TU DOMICILIO FISCAL", title="Pregunta\nesto", items=["A tu contador: qué trámite te toca", "A nosotros: en qué sede hay lugar", "Y si también quieres oficina o sala de juntas"]),
  dict(t="cta", title="TU DOMICILIO\nFISCAL EN\nTHE POOL", body="Escríbenos y te mandamos costo y requisitos."),
 ],
 ig="""Domicilio fiscal para tu empresa.

Si trabajas desde casa, tu dirección no tiene por qué estar en todas tus facturas.

En The Pool puedes tener tu domicilio fiscal, y si un día necesitas oficina o sala de juntas, ya sabes dónde.

Mándanos DM y te pasamos costo y requisitos.

""" + TAGS + " #DomicilioFiscal",
 li="""Domicilio fiscal para tu empresa, sin usar la dirección de tu casa.

Con el domicilio fiscal en The Pool, tu negocio tiene una dirección propia aunque el equipo trabaje remoto. Antes de cambiarlo, revisa con tu contador qué trámite te corresponde.

Escríbenos y te mandamos costo y requisitos: thepool.mx

#DomicilioFiscal #Emprendedores #Pymes"""),

dict(id="11", fecha="2027-01-27", dia="Mié", tipo="reel", pilar="Comunidad",
 voz=[
  ("Tener oficina propia no es encerrarte.", ["Ins_of55_cap4_0.jpg"]),
  ("Cierras la puerta cuando necesitas concentrarte.", ["Pol_of9_cap5_2.jpg"]),
  ("Y sales por un café, a tomar aire o a platicar con el de al lado.", ["Ins_portada.jpg", "Bos_portada.jpg", "Pol_portada.jpg"]),
  ("Así se trabaja en The Pool.", ["SRa_portada.jpg"]),
  ("Ven a conocer tu sede.", ["END"]),
 ],
 musica="fondo-01.mp3", hook="TU OFICINA, PERO CON VECINOS",
 ig="""Tu puerta cerrada cuando hay que concentrarse. El café y la plática cuando ya terminaste.

¿Tú eres de puerta cerrada o de área común?

""" + TAGS,
 li="""Una oficina privada dentro de una comunidad te da las dos cosas: puerta cerrada para concentrarte y gente con quien platicar al salir por el café.

¿Tu equipo trabaja mejor en silencio o con movimiento alrededor?

#Coworking #Comunidad #CDMX"""),

dict(id="12", fecha="2027-01-29", dia="Vie", tipo="carrusel", pilar="Sedes · Bosques",
 slides=[
  dict(t="cover", img="Bos_portada.jpg", eyebrow="BOSQUES", title="JUNTO A\nARCOS BOSQUES,\nCON JARDÍN.", sub="Desliza y conoce 2 oficinas"),
  dict(t="photo", img="Bos_of24_cap3_2.jpg", kicker="BOSQUES · OFICINA 24", title="Para 3 personas", body="$13,500 al mes + IVA. Con ventana a los árboles."),
  dict(t="photo", img="Bos_of9_cap6_1.jpg", kicker="BOSQUES · OFICINA 9", title="Para 6 personas", body="$24,000 al mes + IVA. Amueblada."),
  dict(t="list", eyebrow="EN LA SEDE", title="Lo que\ntienes a\nla mano", items=["Jardín para comer o tomar una llamada", "Recepción para tus visitas", "Arcos Bosques a unos minutos", "Tu perro es bienvenido"], note="Bosque de Alisos 29. Sujeto a disponibilidad."),
  dict(t="cta", title="VEN A VER\nBOSQUES", body="Agenda tu recorrido y sal un rato al jardín."),
 ],
 ig="""Una oficina en Bosques donde puedes salir al jardín entre junta y junta 🌿

Oficina 24, para 3 personas: $13,500 al mes
Oficina 9, para 6 personas: $24,000 al mes

Bosque de Alisos 29, junto a Arcos Bosques. Puedes traer a tu perro.

Precios + IVA. Sujeto a disponibilidad. thepool.mx

""" + TAGS + " #BosquesDeLasLomas",
 li="""2 oficinas privadas disponibles en Bosques de las Lomas:

Oficina 24, para 3 personas: $13,500 al mes
Oficina 9, para 6 personas: $24,000 al mes

Amuebladas, con internet, recepción y jardín. Bosque de Alisos 29, junto a Arcos Bosques.

Precios + IVA, sujeto a disponibilidad. Para verlas: thepool.mx

#BosquesDeLasLomas #OficinasPrivadas #CDMX"""),
]
