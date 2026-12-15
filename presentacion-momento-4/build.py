S=[]
def slide(sec,title,sub,body): S.append((sec,title,sub,body))
def cards(items,cols=3):
    return f'<div class="g c{cols}">'+''.join(f'<div class="card"><h4>{t}</h4><p>{b}</p></div>' for t,b in items)+'</div>'
def dark(t,b): return f'<div class="dark"><h4>{t}</h4><p>{b}</p></div>'
def tag(t): return f'<span class="tag">{t}</span>'
def table(head,rows):
    return '<table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'

slide("EL PROYECTO","DEL DESCARTE INDUSTRIAL AL DISEÑO","Un emprendimiento argentino que convierte residuos en accesorios de diseño",
 cards([("AMBIENTAL","Recuperar big bags plásticas de la actividad petrolera y extender su ciclo de vida."),
        ("SOCIAL","Talleres, cooperativas y unidades productivas en la cadena de transformación."),
        ("ECONÓMICO","Productos comercializables hechos con materiales recuperados.")],3)
 + dark("INNOVACIÓN","El residuo pasa a ser materia prima con posibilidades de diseño: la innovación está en reinterpretar el material y su función original (Schumpeter).")
 + '<p class="foot">Creado por Carla, Ornella y Mora Basilotta · Triple impacto a evaluar con información verificable.</p>')

slide("ETAPA 1 · INVESTIGACIÓN","¿QUÉ VALORA EL CONSUMIDOR?","Investigación exploratoria con la matriz de las 5C",
 '<div class="two"><div>'+cards([("PROBLEMA","No se sabe cuánto valoran los jóvenes adultos la modularidad y los materiales recuperados, ni cuánto pagarían."),
 ("PREGUNTA","¿Cómo inciden modularidad y sustentabilidad en la disposición a pagar?"),
 ("HIPÓTESIS (NO VALIDADA)","El origen recuperado diferencia, pero no compensa un precio percibido como excesivo.")],1)+'</div><div>'
 +table(["5C","Hallazgo clave"],[["Compañía","Big bags petroleras → marroquinería; diseño y durabilidad"],["Consumidor","Valora origen, durabilidad, estética y precio"],["Competidores","Directos: Bolsa Red, BIOTICO · Indirectos: Samsonite, JanSport"],["Colaboradores","Industrias, talleres y unidades productivas; INTI"],["Contexto","IPC 33,1 % interanual (oct. 2026) · CACE 2025: 25,1 M de compradores online"]])
 +'</div></div>')

slide("ETAPA 1 · INVESTIGACIÓN","DECISIÓN DE COMPRA Y OPORTUNIDAD","Necesidades, comportamiento de compra y oportunidad de negocio",
 '<div class="two"><div>'+cards([("DEL DESEO A LA DEMANDA","El deseo solo es demanda con intención y capacidad de compra: la conciencia ambiental no equivale a poder adquisitivo."),
 ("COMPORTAMIENTO","Compra compleja (hipótesis): alto involucramiento, diferencias perceptibles, uso prolongado."),
 ("DECISIÓN","Reconocimiento → búsqueda → evaluación → decisión → poscompra.")],1)+'</div><div>'
 +dark("OPORTUNIDAD","Explorar una línea de accesorios urbanos modulares con materiales recuperados: una mochila principal y módulos intercambiables. Es una propuesta, no un producto existente.")
 +cards([("PRÓXIMOS PASOS","Entrevistas · prueba de prototipo · relevamiento de precios · ingreso disponible y roles de compra.")],1)+'</div></div>')

slide("ETAPA 2 · SEGMENTACIÓN","¿A QUIÉN NOS DIRIGIMOS?","Segmentación combinada y estrategia de nicho",
 cards([("GEOGRÁFICA","Grandes centros urbanos de Argentina; acceso por canales digitales."),("DEMOGRÁFICA","25 a 40 años, económicamente activos, ingresos medios a medio-altos."),("PSICOGRÁFICA","Estilo urbano; afinidad con diseño, funcionalidad y consumo responsable."),("CONDUCTUAL","Buscan calidad, diseño, durabilidad y sustentabilidad; también comparan precio.")],4)
 +dark("MERCADO META","Adultos jóvenes urbanos de 25 a 40 años, económicamente activos, con capacidad adquisitiva media a media-alta, que valoran diseño, calidad, funcionalidad y durabilidad, con interés en el consumo responsable.")
 +'<p class="foot">Se pasó de «estudiantes» a adultos económicamente activos: el poder adquisitivo condiciona la demanda. Cobertura: nicho.</p>')

slide("ETAPA 2 · POSICIONAMIENTO","POR QUÉ ELEGIR FRACKING DESIGN","Ventaja competitiva, propuesta de valor y posicionamiento",
 '<div class="two"><div>'+cards([("VENTAJA COMPETITIVA","No es «ser sustentable»: es transformar descartes con historia y procedencia identificables en productos de diseño, y hacer visible esa trazabilidad."),("PROPUESTA DE VALOR","Beneficios funcionales (transportar, proteger, organizar), simbólicos (identidad) y ambientales/sociales.")],1)+'</div><div>'
 +dark("POSICIONAMIENTO","Para adultos jóvenes urbanos económicamente activos que valoran el diseño y buscan consumir de manera más responsable, Fracking Design es una marca de accesorios de diseño sustentable que transforma descartes industriales en productos funcionales, durables y diferenciados.")
 +table(["Criterio","Estado"],[["Importante · distintiva · comunicable","Sólido"],["Exclusiva","Parcial"],["Superior · costeable · redituable","A validar"]])+'</div></div>')

slide("ETAPA 2 · DIAGNÓSTICO","DIFERENCIARSE PARA CRECER","Matrices del marketing y estrategias",
 cards([("FODA","<b>F</b> material recuperado, triple impacto · <b>D</b> precio, alcance · <b>O</b> circularidad, canales digitales · <b>A</b> sustitutos, contexto económico."),("BCG · ANSOFF","Mochilas y bolsos: <b>interrogante</b> (hipótesis). Crecimiento por <b>penetración de mercado</b>."),("FCB · PORTER","Alta implicación y predominio afectivo. Sustitutos con intensidad alta; compradores medio/alto.")],3)
 +dark("ESTRATEGIA","Especialista con diferenciación · crecimiento intensivo por penetración de mercado · sin competir principalmente por precio."))

slide("ETAPA 3 · MARKETING OPERATIVO","IDENTIDAD Y PRODUCTO","Una marca consciente, creativa, auténtica, urbana y cercana",
 '<div class="two"><div>'+cards([("MISIÓN","Transformar materiales industriales descartados en accesorios funcionales, durables y diferenciados."),("VALORES","Sustentabilidad · diseño · responsabilidad · calidad y durabilidad · transparencia.")],1)
 +'<div class="sw"><i style="background:#202522"></i><i style="background:#42664F"></i><i style="background:#8B928B"></i><i style="background:#F6F5F0;border:1px solid #bbb"></i></div><p class="cap">Paleta propuesta: negro carbón, verde petróleo, gris industrial y blanco roto</p></div><div>'
 +cards([("PRODUCTO","Calidad y durabilidad; el origen industrial es parte de la estética. Marca única Fracking Design."),("EMPAQUE Y ETIQUETA","Empaque simple y mínimo; etiqueta con QR de trazabilidad (propuesta)."),("LÍNEA","Relleno de línea con variantes cercanas, sujetas a validación.")],1)+'</div></div>')

slide("ETAPA 3 · MARKETING OPERATIVO","ESTRATEGIA DE PRECIOS","Precio neutro orientado al valor percibido",
 cards([("COSTOS","Definen el piso de precio y la sostenibilidad económica."),("COMPETENCIA","Permite contrastar con alternativas sustentables y convencionales."),("VALOR PERCIBIDO","Diseño, funcionalidad, durabilidad e identidad.")],3)
 +dark("DECISIÓN","Ni penetración por precio bajo (debilita el valor percibido) ni descreme (sin evidencia). Un precio relativamente alto es neutro si el consumidor lo percibe justo.")
 +'<p class="foot">Factores a considerar: costos, cliente, competencia, situación financiera, segmentación y reacción competitiva. Sin datos financieros no se fija un precio concreto.</p>')

slide("ETAPA 4 · PLAN DE MARKETING","ESTRATEGIA DE DISTRIBUCIÓN","Accesibilidad sin perder identidad de marca",
 '<div class="flow"><b>Fracking Design</b><i>→</i><b>Tienda online propia</b><i>→</i><b class="g">Consumidor</b></div>'
 +'<div class="flow"><b>Fracking Design</b><i>→</i><b>Comercio minorista seleccionado</b><i>→</i><b class="g">Consumidor</b></div>'
 +cards([("CANAL","Directo e indirecto corto (un solo intermediario)."),("SISTEMA","Multicanal coordinado; cooperación comercial, no integración vertical."),("COBERTURA","Selectiva: afinidad, ubicación, exhibición y logística.")],3))

slide("ETAPA 4 · PLAN DE MARKETING","COMUNICACIÓN INTEGRADA","Un mismo mensaje en todos los puntos de contacto",
 dark("MENSAJE RECTOR","«Fracking Design transforma descartes industriales en productos de diseño funcionales, durables y con identidad.»")
 +cards([("PULL · PRIORITARIO","Contenidos, publicidad digital segmentada e información accesible para el consumidor final."),("PUSH · COMPLEMENTARIO","Fichas técnicas, material de exhibición y capacitación breve para minoristas."),("INTEGRACIÓN","Mismo logotipo, paleta, tono y datos en redes, tienda, etiquetas, empaque y puntos de venta.")],3))

slide("ETAPA 4 · PLAN DE MARKETING","IMPLEMENTAR, MEDIR Y AJUSTAR","Plan de acción, recursos y control",
 table(["Fase","Acción principal","Indicadores"],[["1 · Inicial","Fichas de producto, catálogo, contenidos y atención digital","Consultas, visitas, conversión"],["2 · Prueba","Exhibición en comercios seleccionados y contenidos de campaña","Ventas por canal, respuesta del público"],["3 · Desarrollo","Ajustar y ampliar los canales que demuestren resultados","Rotación, rentabilidad, satisfacción"]])
 +cards([("PRESUPUESTO","Contenidos, fotografía, publicidad digital, POP, embalaje, logística y gestión; con cotizaciones, separando costos fijos, variables y por canal."),("CONTROL","Seguimento mensual de alcance, conversión, ventas, margen por canal y satisfacción; revisión estratégica trimestral.")],2))

slide("CIERRE","CONCLUSIONES","Lo construido y lo que falta validar",
 '<div class="two"><div>'+dark("OPORTUNIDAD","Diferenciarse transformando descartes en accesorios de diseño; el origen sustentable debe sumar funcionalidad, calidad, durabilidad, estética y una relación razonable precio-valor.")
 +cards([("ESTRATEGIA","Adultos jóvenes urbanos, económicamente activos. Especialista con diferenciación, penetración de mercado, precios neutros, distribución multicanal y comunicación integrada.")],1)+'</div><div>'
 +cards([("PENDIENTE DE VALIDACIÓN","Aceptación de la modularidad y disposición a pagar · precios reales de la competencia · ventas y margen por línea · trazabilidad por QR · metas y presupuesto.")],1)
 +dark("EN SÍNTESIS","Lograr que el público valore tanto la recuperación de materiales como el diseño y la utilidad concreta de los productos.")+'</div></div>')
S[-3]=(S[-3][0],S[-3][1],S[-3][2],S[-3][3].replace('Seguimento','Seguimiento'))

css="""@page{size:420mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
:root{--c:#202522;--g:#42664F;--s:#8B928B;--b:#F6F5F0;--t:#E1E8E0}
body{font-family:Arial,'Liberation Sans',sans-serif;color:var(--c);background:var(--b)}
.pg{width:420mm;height:297mm;position:relative;background:var(--b);padding:20mm 26mm 18mm 36mm;page-break-after:always;overflow:hidden}
.pg:before{content:"";position:absolute;left:0;top:0;bottom:0;width:9mm;background:var(--g)}
.hd{display:flex;justify-content:space-between;font-size:14pt;font-weight:700;color:var(--g);letter-spacing:.5pt}
h1{font-size:46pt;margin:9mm 0 2mm;letter-spacing:-.3pt}.sub{font-size:22pt;color:var(--g);margin-bottom:11mm}
.card{background:var(--t);border-radius:8mm;padding:7.5mm 9mm;box-shadow:0 1.5mm 3mm rgba(32,37,34,.18);margin-bottom:6mm}
.card h4,.dark h4{font-size:15pt;letter-spacing:.6pt;color:var(--g);margin-bottom:2.5mm}
.card p,.dark p{font-size:21.5pt;line-height:1.36}.dark p{font-size:23.5pt}
.dark{background:var(--g);color:#fff;border-radius:8mm;padding:8mm 10mm;margin-bottom:6mm;box-shadow:0 1.5mm 3mm rgba(32,37,34,.25)}.dark h4{color:#cfe0d3}
.g{display:grid;gap:0 6mm}.c1{grid-template-columns:1fr}.c3{grid-template-columns:repeat(3,1fr)}.c4{grid-template-columns:repeat(4,1fr)}.c2{grid-template-columns:1fr 1fr}
.two{display:grid;grid-template-columns:1fr 1fr;gap:0 9mm}
table{width:100%;border-collapse:collapse;margin-bottom:6mm}th{background:var(--g);color:#fff;text-align:left;padding:3.5mm 5mm;font-size:16pt}
td{padding:3.6mm 5mm;background:#fff;border-bottom:.4mm solid #cfd3cd;font-size:18.5pt;line-height:1.28}
.foot{font-size:17pt;color:var(--g);font-weight:700;margin-top:4mm}
.ft{position:absolute;left:36mm;right:26mm;bottom:10mm;display:flex;justify-content:space-between;font-size:13pt;color:var(--s)}
.flow{display:flex;align-items:center;gap:5mm;margin-bottom:7mm}.flow b{background:var(--t);border-radius:7mm;padding:8mm 11mm;font-size:24pt;box-shadow:0 1.5mm 3mm rgba(32,37,34,.15)}.flow b.g{background:var(--g);color:#fff}.flow i{font-size:38pt;color:var(--g);font-style:normal}
.sw{display:flex;gap:5mm;margin:2mm 0 3mm}.sw i{width:38mm;height:24mm;border-radius:3mm;display:block}.cap{font-size:16pt;color:#555}
.cover .big{position:absolute;left:36mm;right:26mm;top:62mm}.cover .e{font-size:20pt;letter-spacing:3pt;font-weight:700;color:var(--g)}
.cover h1{font-size:100pt;line-height:1;margin:8mm 0 6mm}.cover .l{font-size:32pt;color:var(--g);margin-bottom:14mm}
.cover .box{background:var(--t);border-radius:9mm;padding:12mm 16mm;box-shadow:0 2mm 4mm rgba(32,37,34,.18);width:300mm}.cover .box p{font-size:27pt;line-height:1.6}
"""
n=len(S)+1
o=[f'<!doctype html><html lang="es"><meta charset="utf-8"><title>Momento 4 — Fracking Design</title><style>{css}</style><body>']
o.append(f'<div class="pg cover"><div class="hd"><span>FRACKING DESIGN &nbsp;/&nbsp; PROYECTO INTEGRADOR</span><span>01 / {n:02d}</span></div><div class="big"><div class="e">MOMENTO 4 · PROYECTO INTEGRADOR</div><h1>FRACKING<br>DESIGN</h1><div class="l">Del descarte industrial al diseño: investigación y plan de marketing</div><div class="box"><p><b>Santiago Martinez Salgado Cotrone</b> · Diseño Industrial · Legajo 0141531<br>Martín Picaroni · Comercialización I · 2026 – 2do Cuatrimestre</p></div></div></div>')
for i,(sec,t,sub,b) in enumerate(S,start=2):
    o.append(f'<div class="pg"><div class="hd"><span>FRACKING DESIGN &nbsp;/&nbsp; {sec}</span><span>{i:02d} / {n:02d}</span></div><h1>{t}</h1><div class="sub">{sub}</div>{b}<div class="ft"><span>Comercialización I · Universidad de Palermo</span><span>Proyecto Integrador · Momento 4</span></div></div>')
o.append('</body>')
open('presentacion.html','w',encoding='utf-8').write('\n'.join(o))
