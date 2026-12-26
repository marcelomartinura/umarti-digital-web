#!/usr/bin/env python3
"""Genera el sitio estático de umartidigital.com.

Uso:  python3 _build/build.py
Edita el contenido en _build/pages/ y los datos en este archivo; nunca los
.html generados en la raíz (se sobrescriben en cada build).
"""
import re
import datetime
import html
import json
import pathlib

# ---------------------------------------------------------------------------
# Configuración
# ---------------------------------------------------------------------------
BASE = "https://www.umartidigital.com"
# True mientras el sitio vive en el subdominio provisorio: agrega "noindex"
# en todas las páginas. Cambiar a False el día del lanzamiento.
STAGING = False
EMAIL = "hola@umartidigital.com"
# Número en formato internacional sin "+" ni espacios, ej. "5214421234567".
WHATSAPP = "524425307129"
WHATSAPP_MSG = "Hola, quiero conversar sobre la consultoría de Umarti Digital."
# URL pública de la Comunidad del marketplace, ej. "https://dominio.com/comunidad".
COMUNIDAD_URL = ""
# ID de medición de Google Analytics 4 (G-XXXXXXX). Vacío = sin Analytics.
GA_ID = "G-MS7PXD6NQR"

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(__file__).resolve().parent
YEAR = datetime.date.today().year
VERSION = datetime.datetime.now().strftime("%Y%m%d%H%M")

e = html.escape

# ---------------------------------------------------------------------------
# Páginas
# ---------------------------------------------------------------------------
# file=None -> página en preparación.
PAGES = [
    dict(path="/", file="home.html", nav="",
         title="Consultoría de evolución digital para empresas: procesos, automatización e IA | Umarti Digital",
         og_title="Evolución digital para empresas | Umarti Digital",
         description="Consultoría de evolución digital para empresas: optimización de procesos, automatización con inteligencia artificial, integración tecnológica y partners especializados con un solo interlocutor."),
    dict(path="/servicios/", file="servicios.html", nav="servicios",
         title="Planes de consultoría: tecnología, nuevos negocios, procesos y evolución digital | Umarti Digital",
         description="Cuatro planes de consultoría para empresas de movilidad, inmobiliarias y otras industrias: Tecnología & Digital, Nuevos negocios, Diagnóstico y optimización de procesos y Evolución Digital integral, con una red de partners especializados.",
         h1="Servicios y planes", crumb="Servicios y planes",
         lead="Umarti Digital es la solución: estrategia, procesos y tecnología con un solo interlocutor, y partners especializados cuando hace falta."),
    dict(path="/servicios/evolucion-digital/", file="evolucion-digital.html", nav="servicios", parent="servicios",
         faq="EVOLUCION",
         title="Evolución Digital: plan integral de transformación digital | Umarti Digital",
         description="Evolución Digital, el plan integral de Umarti Digital: diagnóstico, procesos, tecnología, nuevos negocios, implementación y mejora continua para empresas de movilidad, inmobiliarias y otras industrias. A cotizar según alcance.",
         h1="Evolución Digital: plan integral de transformación digital",
         lead="Diseño e implemento procesos digitales que mejoran la eficiencia, ordenan la operación y hacen crecer el negocio, con una hoja de ruta clara de qué hacer primero.",
         crumb="Evolución Digital"),
    dict(path="/servicios/tecnologia-digital/", file="tecnologia-digital.html", nav="servicios", parent="servicios",
         title="Tecnología & Digital: sitio web, contenido, marketplaces, automatización y canal digital | Umarti Digital",
         description="Plan Tecnología & Digital de Umarti Digital: estrategia digital y web, contenido, gestión de marketplaces, implementación tecnológica y automatización, y gestión del canal digital para empresas de movilidad, inmobiliarias y otras industrias.",
         h1="Tecnología & Digital",
         lead="Sitio web, contenido, marketplaces, automatización y gestión del canal digital, para que lo digital genere oportunidades y la operación funcione con menos tareas manuales.",
         crumb="Tecnología & Digital"),
    dict(path="/servicios/nuevos-negocios/", file="nuevos-negocios.html", nav="servicios", parent="servicios",
         title="Nuevos negocios: lanzamiento de formatos, momentos WOW y experiencia phigital | Umarti Digital",
         description="Plan Nuevos negocios de Umarti Digital: creación y lanzamiento de nuevos formatos y unidades de negocio, momentos WOW en el journey del cliente y diseño de una experiencia phigital que une canales digitales y atención física.",
         h1="Nuevos negocios",
         lead="Nuevos formatos y unidades de negocio, momentos que sorprenden al cliente y una experiencia que une lo digital con lo presencial.",
         crumb="Nuevos negocios"),
    dict(path="/servicios/diagnostico-procesos/", file="diagnostico-procesos.html", nav="servicios", parent="servicios",
         title="Diagnóstico y optimización de procesos: mapeos, journeys y automatización | Umarti Digital",
         description="Plan Diagnóstico y optimización de procesos de Umarti Digital: mapa de customer journey, puntos de contacto, mapeo de datos y sistemas, flujos As Is y To Be, y automatización de procesos con IA.",
         h1="Diagnóstico y optimización de procesos",
         lead="Mapeo tus procesos, tus datos y tus sistemas, detecto dónde se pierde tiempo y dinero, y defino qué automatizar primero.",
         crumb="Diagnóstico y optimización de procesos"),
    dict(path="/industrias/", file="industrias.html", nav="industrias",
         title="Industrias: automotriz, movilidad, inmobiliarias, profesionales y empresas de servicios | Umarti Digital",
         description="Consultoría de evolución digital para automotriz, movilidad, inmobiliarias, profesionales y estudios, pymes, empresas de servicios y startups.",
         h1="Para quién trabajo",
         lead="Acompaño a empresas de distintos sectores donde vender y atender bien lo es todo.",
         crumb="Para quién"),
    dict(path="/industrias/automotriz/", file="automotriz.html", nav="industrias", hero_bg="/assets/img/hero-automotriz.webp", parent="industrias",
         title="Servicios de consultoría automotriz en México para agencias | Umarti Digital",
         description="Consultoría automotriz para agencias y concesionarios en México: proceso comercial, CRM, leads con IA y seminuevos. Empieza con un diagnóstico.",
         h1="Consultoría automotriz para concesionarios y grupos automotrices",
         lead="Servicios de consultoría automotriz para agencias de autos, concesionarios y grupos automotrices que quieren vender más, atender mejor y ganar eficiencia.",
         crumb="Automotriz"),
    dict(path="/industrias/movilidad/", file="movilidad.html", nav="industrias", parent="industrias",
         title="Consultoría para empresas de movilidad: camiones, maquinaria, motos, flotas y posventa | Umarti Digital",
         description="Consultoría de evolución digital para empresas de movilidad: distribuidores de camiones, maquinaria y motos, posventa, importadoras, flotas y transporte. Procesos, automatización con IA y canal digital.",
         h1="Consultoría para empresas de movilidad",
         lead="Camiones y flotillas, maquinaria, motos, posventa, transporte y movilidad eléctrica: procesos ordenados, atención más rápida y tecnología que trabaja para tu equipo.",
         crumb="Movilidad"),
    dict(path="/industrias/inmobiliarias/", file="inmobiliarias.html", nav="industrias", parent="industrias",
         title="Consultoría para inmobiliarias: captación, CRM, agentes de IA y canal digital | Umarti Digital",
         description="Consultoría de evolución digital para inmobiliarias, desarrolladoras y administradoras: captación y seguimiento de interesados, CRM inmobiliario, agentes de IA, sitio web y gestión del canal digital.",
         h1="Consultoría para inmobiliarias",
         lead="Más interesados calificados, seguimiento ordenado hasta la operación y una experiencia mejor para compradores, vendedores e inquilinos.",
         crumb="Inmobiliarias"),
    dict(path="/hub/", file="hub.html", nav="hub", form=True,
         title="Hub Evolución Digital: análisis y tendencias por industria | Umarti Digital",
         description="Análisis, guías y tendencias sobre la evolución digital de las empresas, organizados por industria y por tema" + (", con debate en la Comunidad Umarti." if COMUNIDAD_URL else "."),
         h1="Hub Evolución Digital",
         lead="Análisis, guías y lo que está pasando en otros países, organizados por industria y por tema." + (" Cada tema se debate después con colegas en la Comunidad Umarti." if COMUNIDAD_URL else "")),
    dict(path="/sobre-umarti/", file="sobre-umarti.html", nav="sobre",
         title="Sobre Umarti Digital: consultoría de evolución digital",
         description="Umarti Digital es la marca de consultoría de Marcelo: 20 años de experiencia en procesos digitales y transformación digital para empresas de distintas industrias, desde Querétaro, México y Ciudad de Buenos Aires, Argentina.",
         h1="Sobre Umarti",
         lead="Consultoría de evolución digital para empresas de distintas industrias, con experiencia real en la operación."),
    dict(path="/contacto/", file="contacto.html", nav="contacto", form=True,
         title="Contacto | Umarti Digital, Querétaro y Buenos Aires",
         description="Agenda una llamada de 20 minutos, escríbeme por WhatsApp o pide mi presentación comercial. Querétaro, México y Ciudad de Buenos Aires, Argentina.",
         h1="Conversemos", crumb="Contacto",
         lead="Cuéntame dónde está hoy tu operación. Sin compromiso."),
    dict(path="/ecosistema-digital/", file="ecosistema-digital.html", nav="servicios", parent="servicios", form=True,
         title="Umarti Ecosistema Digital: sitio web para profesionales y negocios | Umarti Digital",
         og_title="Umarti Ecosistema Digital: la estructura digital de tu negocio | Umarti Digital",
         description="Sitios web para profesionales y negocios: planes con agenda de turnos, WhatsApp y panel de seguimiento para profesionales, y un sitio web estándar en un solo pago para comercios y negocios.",
         head_logo="/assets/img/umarti-ecosistema-dark", eco_head=True,
         hero_img=("/assets/img/ecosistema/hero-ecosistema-sitios", 1100, 663, "Sitios hechos con Umarti Ecosistema Digital: una productora, un estudio contable y un consultorio dental de ejemplo"),
         hero_actions='<div class="landing-actions landing-actions--hero"><a class="btn" href="#presupuesto" data-demo-cta>Solicitar reunión de demo</a> '
                      '<a class="btn btn--ghost-light" href="/demo/" data-ver-demo>Solicitar ver la demo en línea</a></div>',
         h1="Cuenta con la estructura digital que soñaste",
         lead="Sitios web listos para tu actividad: planes para profesionales con agenda de turnos, WhatsApp y seguimiento, y un sitio web en un solo pago para comercios y negocios. Desde un consultorio hasta un lavadero de autos o una agencia.",
         crumb="Ecosistema Digital"),
    dict(path="/demo/", file="demo-acceso.html", nav="servicios", parent="ecosistema", form=True, noindex=True,
         title="Solicitar acceso a la demo en línea de Umarti Ecosistema Digital | Umarti Digital",
         description="Solicita tu acceso personal a la demo en línea de Umarti Ecosistema Digital: un consultorio dental de ejemplo, con sitio, agenda de turnos, panel y planes, que adaptamos a tu profesión.",
         head_logo="/assets/img/umarti-ecosistema-dark", eco_head=True,
         h1="Solicitar acceso a la demo en línea",
         lead="Recorre el sitio, la agenda de turnos y el panel de un consultorio de ejemplo. Déjanos tus datos y te enviamos tu acceso personal por correo.",
         crumb="Demo en línea"),
    dict(path="/ecosistema-digital/odontologia/", file="ecosistema-odontologia.html", nav="servicios", parent="ecosistema", form=True,
         title="Sitio web para odontólogos y clínicas dentales con turnos en línea | Umarti Digital",
         description="Sitio web prediseñado para consultorios y clínicas odontológicas: tratamientos, equipo, turnos en línea con recordatorios, botón de WhatsApp, panel de seguimiento de pacientes y herramientas.",
         head_logo="/assets/img/umarti-ecosistema-dark",
         hero_img=("/assets/img/ecosistema/hero-odontologia", 900, 675, "Consultorio odontológico con sillón dental"),
         h1="El ecosistema digital de tu clínica odontológica",
         lead="Un sitio pensado para odontología, con turnos en línea, botón de WhatsApp y seguimiento de pacientes. Míralo funcionando antes de decidir.",
         crumb="Odontología"),
    dict(path="/ecosistema-digital/estudios-contables/", file="ecosistema-contables.html", nav="servicios", parent="ecosistema", form=True,
         title="Sitio web para contadores y estudios contables | Umarti Digital",
         description="Sitio web prediseñado para contadores y estudios contables: servicios por área, agenda de consultas con recordatorios, botón de WhatsApp, calendario fiscal y panel de seguimiento de clientes.",
         head_logo="/assets/img/umarti-ecosistema-dark",
         h1="El ecosistema digital de tu estudio contable",
         lead="Un sitio pensado para contadores, con servicios por área, agenda de consultas y seguimiento de clientes. Míralo funcionando antes de decidir.",
         crumb="Estudios contables"),
    dict(path="/presencia-digital/automotriz/", file="presencia-digital-automotriz.html", nav="", parent="presencia", form=True, faq="PRESENCIA_AUTO",
         title="Presencia digital para agencias de autos: sitio web, redes, IA y marketplaces | Umarti Digital",
         description="Tu agencia en internet en pocos días: sitio web con inventario, redes sociales, atención con inteligencia artificial por WhatsApp y gestión de marketplaces de autos.",
         h1="Tu agencia en internet, lista en pocos días",
         lead="Sitio web con tu inventario, redes sociales, atención con inteligencia artificial y publicación en marketplaces. Todo armado y conectado para que recibas más consultas y no se te escape ninguna.",
         crumb="Agencias automotrices"),
    dict(path="/digitalizacion-optimizada/", file="digitalizacion-optimizada.html", nav="", form=True, faq="DIGITALIZACION",
         title="Digitalización optimizada para agencias: sitio web, contenido y marketplaces | Umarti Digital",
         description="Sitio web, contenido y marketplaces trabajando juntos para tu agencia: análisis y diseño del sitio con IA, notas editoriales y gestión de publicaciones en portales automotrices.",
         h1="Digitalización optimizada para agencias",
         lead="Tu sitio web, tu contenido y tus publicaciones en marketplaces, ordenados y conectados para que tu agencia gane visibilidad y reciba más consultas.",
         crumb="Digitalización optimizada"),
    dict(path="/diagnostico/", file="diagnostico.html", nav="",
         title="Por dónde empezar: diagnósticos y ofertas de entrada por tipo de empresa | Umarti Digital",
         description="Una oferta de entrada concreta para cada tipo de empresa: diagnóstico de procesos comerciales, de captación y seguimiento, de digitalización, web profesional y expansión comercial en Latinoamérica.",
         h1="Por dónde empezar",
         lead="Antes de un proyecto, un primer paso concreto, con alcance y entregable definidos. Elige el que corresponde a tu empresa.",
         crumb="Por dónde empezar"),
    dict(path="/diagnostico/procesos-comerciales/", file="diagnostico-procesos-comerciales.html", nav="", parent="diagnostico",
         form=True, faq="DIAG",
         title="Diagnóstico de procesos comerciales para concesionarias y grupos automotrices | Umarti Digital",
         description="Diagnóstico pago con alcance definido: reviso tu proceso comercial de la consulta a la entrega y te entrego un informe con hallazgos, el mapa del proceso y las oportunidades priorizadas.",
         h1="Diagnóstico de procesos comerciales",
         lead="Para concesionarias, grupos automotrices y empresas de movilidad que quieren saber dónde se pierden oportunidades y por dónde empezar a mejorar.",
         crumb="Procesos comerciales"),
    dict(path="/diagnostico/captacion-inmobiliaria/", file="diagnostico-captacion-inmobiliaria.html", nav="", parent="diagnostico",
         form=True, faq="DIAG",
         title="Diagnóstico de captación y seguimiento para inmobiliarias | Umarti Digital",
         description="Diagnóstico pago con alcance definido: reviso cómo llegan y se trabajan tus interesados y propiedades, y te entrego un informe con hallazgos, el mapa del proceso y las oportunidades priorizadas.",
         h1="Diagnóstico de captación y seguimiento",
         lead="Para inmobiliarias y desarrolladoras que reciben consultas por muchos canales y quieren convertir más interesados en visitas y operaciones.",
         crumb="Captación y seguimiento"),
    dict(path="/diagnostico/digitalizacion/", file="diagnostico-digitalizacion.html", nav="", parent="diagnostico",
         form=True, faq="DIAG",
         title="Diagnóstico de digitalización para pymes y empresas de servicios | Umarti Digital",
         description="Diagnóstico pago con alcance definido: reviso procesos, sistemas y canales de tu empresa y te entrego un informe con hallazgos, el mapa de procesos y las oportunidades priorizadas.",
         h1="Diagnóstico de digitalización",
         lead="Para pymes y empresas de servicios que quieren ordenar procesos, conectar sus herramientas y saber dónde la tecnología realmente suma.",
         crumb="Digitalización"),
    dict(path="/soluciones/", file="soluciones.html", nav="servicios", parent="servicios", form=True, faq="SOLUCIONES",
         title="Partners especializados: consultoría, automatización, IA, ERP y software a medida | Umarti Digital",
         description="Consultoría en procesos y automatización, integración tecnológica, diseño digital, agentes de IA, generación de demanda, ERP con IA y software a medida, integrados en un solo plan y con un solo interlocutor.",
         h1="Partners especializados para que tu empresa sea más eficiente",
         lead="Consultoría, automatización, inteligencia artificial, gestión y desarrollo a medida, integrados en un solo plan. Diagnostico qué necesitas y coordino a partners especializados para implementarlo.",
         crumb="Partners especializados"),
    dict(path="/expansion-latam/", file="expansion-latam.html", nav="", form=True,
         title="LATAM Market Expansion: expansión de startups y empresas tecnológicas en Latinoamérica | Umarti Digital",
         description="Acompaño a startups y empresas tecnológicas a ingresar y crecer en México y Latinoamérica: estrategia de entrada, desarrollo de negocios, alianzas, country manager externo y representación comercial.",
         h1="Expande tu negocio en Latinoamérica",
         lead="Acompaño a startups y empresas tecnológicas en su ingreso, desarrollo y expansión comercial en México y Latinoamérica, combinando estrategia de mercado, desarrollo de negocios, alianzas estratégicas y representación comercial local.",
         crumb="LATAM Market Expansion"),
    dict(path="/privacidad/", file="privacidad.html", nav="",
         title="Términos y aviso de privacidad | Umarti Digital",
         description="Condiciones de uso del sitio umartidigital.com y cómo se tratan los datos personales que compartes a través de él.",
         h1="Términos y aviso de privacidad",
         lead="Las reglas de uso del sitio y cómo cuido los datos que me compartes."),
]

PARENTS = {
    "servicios": ("Servicios y planes", "/servicios/"),
    "industrias": ("Para quién", "/industrias/"),
    "hub": ("Hub", "/hub/"),
    "presencia": ("Automotriz", "/industrias/automotriz/"),
    "ecosistema": ("Ecosistema Digital", "/ecosistema-digital/"),
    "diagnostico": ("Por dónde empezar", "/diagnostico/"),
}

# Oferta de entrada por segmento.
OFERTAS = {
    "auto": dict(segmento="Automotriz y movilidad", nombre="Diagnóstico de procesos comerciales",
                 url="/diagnostico/procesos-comerciales/",
                 texto="Recorro tu proceso comercial de la consulta a la entrega y te entrego un informe con hallazgos, el mapa del proceso actual y las oportunidades priorizadas."),
    "inmo": dict(segmento="Inmobiliarias", nombre="Diagnóstico de captación y seguimiento",
                 url="/diagnostico/captacion-inmobiliaria/",
                 texto="Reviso cómo llegan y se trabajan tus interesados y propiedades, y te entrego un informe con hallazgos, el mapa del proceso y las oportunidades priorizadas."),
    "prof": dict(segmento="Profesionales y estudios", nombre="Ecosistema Digital",
                 url="/ecosistema-digital/",
                 texto="Tu sitio prediseñado por rubro, con dominio, agenda de turnos con recordatorios, botón de WhatsApp, panel de seguimiento y herramientas de tu rubro."),
    "pymes": dict(segmento="Pymes y empresas de servicios", nombre="Diagnóstico de digitalización",
                  url="/diagnostico/digitalizacion/",
                  texto="Reviso procesos, sistemas y canales de tu empresa y te entrego un informe con hallazgos, el mapa de tus procesos y las oportunidades priorizadas."),
    "tec": dict(segmento="Startups y empresas tecnológicas", nombre="Expansión comercial LATAM",
                url="/expansion-latam/",
                texto="Estrategia y acompañamiento para entrar y vender en México y Latinoamérica con presencia comercial local."),
}
OFERTA_POR_INDUSTRIA = {"automotriz": "auto", "inmobiliarias": "inmo", "profesionales": "prof", "empresas": "pymes"}

# Pregunta del cierre de cada nota según su tema, y servicio relacionado.
CTA_TEMA = {
    "Customer Journey y Ventas": "¿Cuántas oportunidades se pierden hoy entre la consulta y la venta?",
    "Tecnología e IA": "¿Dónde puede ayudarte la tecnología en tu operación?",
    "Gestión y Operaciones": "¿Qué procesos te están costando tiempo y margen?",
    "Marketing y Contenido": "¿Tus canales digitales generan ventas o solo visitas?",
}
SERVICIO_TEMA = {
    "Customer Journey y Ventas": ("/servicios/nuevos-negocios/", "Plan Nuevos negocios"),
    "Tecnología e IA": ("/servicios/tecnologia-digital/", "Plan Tecnología & Digital"),
    "Gestión y Operaciones": ("/servicios/diagnostico-procesos/", "Plan Diagnóstico y optimización de procesos"),
    "Marketing y Contenido": ("/servicios/tecnologia-digital/", "Plan Tecnología & Digital"),
}

# Páginas de servicio anteriores, unificadas en los planes (también redirigen 301 en .htaccess).
SERVICIOS_VIEJOS = {
    "/servicios/automatizacion-ia/": ("/servicios/tecnologia-digital/", "Plan Tecnología & Digital"),
    "/servicios/gestion-digital-ventas/": ("/servicios/tecnologia-digital/", "Plan Tecnología & Digital"),
    "/servicios/generacion-demanda-agente-ia/": ("/soluciones/", "Partners especializados"),
    "/servicios/desarrollo-nuevos-productos/": ("/servicios/nuevos-negocios/", "Plan Nuevos negocios"),
    "/servicios/software-factory-staffing/": ("/soluciones/", "Partners especializados"),
    "/servicios/evolucion-digital/": ("/servicios/evolucion-digital/", "Plan Evolución Digital"),
}


def ofertas_html():
    out = []
    for k, o in OFERTAS.items():
        out.append(f"""        <a class="offer" href="{o['url']}">
          <span class="offer__seg">{e(o['segmento'])}</span>
          <h2>{e(o['nombre'])}</h2>
          <p>{e(o['texto'])}</p>
          <span class="more">Ver la oferta</span>
        </a>""")
    return "\n".join(out)


def bio_autor(a):
    if a.get("industria", "automotriz") == "automotriz":
        return "Consultor con 20 años en la industria de la movilidad. Ayudo a empresas automotrices, de movilidad e inmobiliarias a ordenar procesos, automatizar con IA y vender mejor."
    return "Consultor en evolución digital. Ayudo a empresas a ordenar sus procesos, automatizar con inteligencia artificial e integrar su tecnología para vender y atender mejor."


def oferta_nota(a):
    k = a.get("oferta") or OFERTA_POR_INDUSTRIA.get(a.get("industria", "automotriz"), "auto")
    o = OFERTAS[k]
    titulo = a.get("cta_titulo") or CTA_TEMA.get(a["categoria"], "¿Por dónde empezar en tu empresa?")
    return f"""      <aside class="post-offer">
        <div>
          <p class="eyebrow">{e(o['segmento'])}</p>
          <h2>{e(titulo)}</h2>
          <p>{e(o['texto'])}</p>
        </div>
        <a href="{o['url']}" class="btn">{e(o['nombre'])}</a>
      </aside>
"""

# ---------------------------------------------------------------------------
# Datos
# ---------------------------------------------------------------------------
FAQ = [
    ("¿Qué sucede si ya tengo un equipo trabajando en iniciativas digitales?",
     "Mi objetivo es ayudar a identificar y llevar adelante iniciativas comerciales, digitales y tecnológicas que generen impacto en el negocio. Muchas veces trabajo junto a equipos internos que ya tienen la agenda completa, como apoyo en un proyecto puntual, con un diagnóstico independiente o con un análisis de su estrategia digital actual."),
    ("¿De qué manera puedes colaborar con mi empresa?",
     "Colaboro estratégicamente mapeando un proceso actual, diseñando un nuevo proceso, homologando procesos, diseñando una experiencia de cliente phygital (para que la experiencia física y la digital funcionen coordinadas) o una nueva unidad de negocio, o como brazo externo para acelerar una implementación. A su vez, trabajo con partners especializados en inteligencia artificial, automatización, desarrollo tecnológico y generación de demanda."),
    ("¿Necesito cambiar mis plataformas tecnológicas?",
     "No necesariamente. Parto de las herramientas que ya usas, como el CRM, el ERP o tu sistema de gestión, y propongo cambiarlas solo cuando el diagnóstico lo justifica. Muchas mejoras se logran ordenando procesos e integrando los sistemas que ya existen."),
    ("¿Qué procesos se pueden automatizar con inteligencia artificial?",
     "Los más habituales son la primera respuesta a consultas de WhatsApp, web y redes, la calificación y el seguimiento de prospectos, el agendamiento de citas, reuniones o visitas, el envío de cotizaciones, las encuestas de satisfacción y las campañas de recompra o reactivación. No todo conviene automatizarlo: el diagnóstico define dónde la automatización realmente genera valor."),
    ("¿Cómo se gestionan las iniciativas?",
     "Cada iniciativa parte de un diagnóstico y de un objetivo medible. Las priorizo según impacto y esfuerzo, las organizo en un plan de trabajo por etapas o sprints, y las sigo con tableros e indicadores compartidos con tu equipo. Así siempre se sabe qué se está haciendo, qué sigue y qué resultado está dando."),
    ("¿Con qué tipo de empresas trabajas?",
     "Con empresas de distintas industrias que quieren vender y atender mejor: pymes, empresas de servicios, profesionales y estudios, y compañías que necesitan ordenar sus procesos e integrar su tecnología, en Latinoamérica y España."),
    ("¿Cómo empezamos?",
     "Con una llamada de 20 minutos para entender tu operación, o pidiendo mi presentación comercial para ver los servicios y los proyectos en detalle. En ambos casos, sin compromiso."),
]

PAGE_FAQ = {
    "DIAG": [
        ("¿Por qué el diagnóstico es pago?",
         "Porque es un trabajo real, con relevamiento y un entregable concreto. Tiene un precio cerrado y, si después avanzas con el proyecto, ese valor se descuenta."),
        ("¿Cuánto dura?",
         "Depende del tamaño de la empresa y del alcance acordado. Lo definimos en la conversación inicial, antes de empezar."),
        ("¿Qué recibo al final?",
         "Un informe con los hallazgos, el mapa de cómo funciona hoy el proceso y las oportunidades de mejora priorizadas, que recorremos juntos en una reunión de resultados."),
        ("¿Tengo que contratar algo más después?",
         "No. El informe es tuyo y puedes usarlo como quieras. Si decides avanzar conmigo, armamos una propuesta a partir de lo que encontramos."),
        ("¿Qué necesito para empezar?",
         "Una conversación inicial de 20 minutos y, después, acceso a las personas clave del equipo y a la información que ya usan."),
    ],
    "DEMANDA": [
        ("¿Qué hace exactamente el agente conversacional?",
         "Atiende a tus clientes por WhatsApp, web y redes las 24 horas: responde consultas, clasifica y precalifica oportunidades, envía información y propuestas, procesa solicitudes de venta y servicio y agenda citas. Cuando una conversación necesita a una persona, la deriva al equipo con todo el contexto."),
        ("¿Reemplaza a mi equipo comercial?",
         "No. Se ocupa de la primera respuesta y de las tareas repetitivas para que tu equipo dedique su tiempo a las oportunidades con más chances de cerrar."),
        ("¿Puedo contratar solo una de las dos partes?",
         "Sí. Puedes empezar por la generación de demanda o por el agente, aunque juntos rinden más: la campaña atrae y el agente atiende cada consulta al instante."),
        ("¿Se integra con mi CRM?",
         "Sí. Las conversaciones y los leads se registran en tu CRM para hacer seguimiento y medir qué campaña genera ventas."),
        ("¿Puedo ver una demo?",
         "Sí. Coordinamos una llamada breve, sin compromiso, en la que ves el agente funcionando y conversamos sobre tu caso."),
    ],
    "SOLUCIONES": [
        ("¿Tengo que contratar todas las soluciones?",
         "No. La mayoría de las empresas empieza por una o dos piezas, las que resuelven el problema más urgente, y suma otras cuando tiene sentido."),
        ("¿Quién implementa cada solución?",
         "Cada solución la implementa un partner especializado en esa área. Yo hago el diagnóstico, diseño el plan, coordino la implementación y me ocupo de que todo quede integrado."),
        ("¿Sirve para empresas que no son del sector automotriz?",
         "Sí. Mi origen es la industria automotriz, pero el método y las soluciones se aplican a inmobiliarias, estudios profesionales, pymes y empresas de servicios."),
        ("¿Puedo sumar herramientas que ya uso?",
         "Sí. Parte del trabajo es aprovechar lo que ya funciona y conectarlo con lo nuevo, en lugar de reemplazar todo."),
        ("¿Cuánto cuesta?",
         "Depende de las piezas que elijas y del tamaño de tu empresa. Después del diagnóstico te paso una propuesta clara, por etapas."),
    ],
    "PROFESIONALES": [
        ("¿Tengo que contratar las tres líneas?",
         "No. Puedes empezar por la que más necesitas, por ejemplo el sitio web y Google, o la agenda con recordatorios, y sumar las otras cuando quieras."),
        ("¿Cuánto tarda en estar listo?",
         "La presencia digital queda lista en pocos días desde que me pasas tus datos. La agenda de turnos y el botón de WhatsApp se configuran en paralelo."),
        ("¿El botón de WhatsApp responde solo?",
         "No. Abre una conversación contigo con un mensaje predefinido según lo que busca la persona (sacar turno, conocer aranceles, ubicación), para que respondas más rápido. Las respuestas siempre las das tú."),
        ("¿Qué pasa con la información de mis pacientes o clientes?",
         "Se trata con confidencialidad y queda en cuentas a tu nombre. Solo se usa para gestionar turnos y consultas."),
        ("¿Cuánto cuesta?",
         "Depende de las líneas que elijas. Después de conversar 20 minutos te paso una propuesta clara, con un valor mensual para el mantenimiento y las mejoras."),
        ("¿Necesito saber de tecnología?",
         "No. Me ocupo de toda la parte técnica y te explico lo necesario con palabras simples."),
    ],
    "DIGITALIZACION": [
        ("¿En qué se diferencia de la presencia digital?",
         "La presencia digital es un punto de partida simple para quien recién empieza en internet. La digitalización optimizada es para agencias que ya tienen sitio, redes y publicaciones, y necesitan ordenarlos con estrategia, contenido y análisis de resultados."),
        ("¿Tengo que rehacer mi sitio web?",
         "No necesariamente. Primero analizo el sitio actual y te digo qué conviene mejorar y qué conviene rehacer."),
        ("¿En qué marketplaces se publica?",
         "En los portales automotrices, marketplaces generalistas, portales de seminuevos y de motos, y marketplaces de redes sociales que más consultas generan para lo que vendes. Los elegimos juntos."),
        ("¿Quién hace el contenido?",
         "Lo planifico y lo produzco con tu equipo: tú aportas el conocimiento de tu agencia y yo lo convierto en contenido, notas y publicaciones."),
        ("¿Cómo se miden los resultados?",
         "Con reportes periódicos de visitas, consultas y conversiones por canal y por portal, para ajustar la estrategia con datos."),
    ],
    "PRESENCIA": [
        ("¿Necesito saber de computación o de internet?",
         "No. Me ocupo de toda la parte técnica y te explico lo necesario con palabras simples. Tú solo me pasas tu logo, algunas fotos y los datos de tu negocio."),
        ("¿Cuánto tarda en estar listo?",
         "Un sitio web simple queda listo en pocos días desde que me pasas el material. Al conversar te doy una fecha concreta según lo que necesites."),
        ("¿Cuánto cuesta?",
         "Depende de lo que tu negocio necesite. Después de una conversación de 20 minutos te paso un presupuesto cerrado, sin costos ocultos."),
        ("¿Qué es un dominio y lo necesito?",
         "Es tu dirección en internet, por ejemplo minegocio.com. Te ayudo a elegirlo y a registrarlo a tu nombre."),
        ("¿Voy a poder hacer cambios después?",
         "Sí. Te enseño a actualizar lo básico y, si prefieres, me ocupo yo de los cambios."),
        ("Ya tengo un sitio web, ¿sirve igual?",
         "Sí. Reviso lo que tienes y te digo qué conviene mejorar o rehacer para que te encuentren y te escriban."),
    ],
    "PRESENCIA_AUTO": [
        ("¿Cuánto tarda en estar listo?",
         "Un sitio web con tu inventario queda listo en pocos días desde que me pasas el material. Al conversar te doy una fecha concreta."),
        ("¿Cómo se carga el inventario?",
         "Con las fotos y los datos de cada unidad. Si ya los tienes en un sistema o en una planilla, los aprovechamos para no cargar todo dos veces."),
        ("¿En qué marketplaces se publica?",
         "En los portales de autos y marketplaces que más consultas generan en tu zona. Los elegimos juntos según lo que vendes."),
        ("¿El asistente con inteligencia artificial reemplaza a mis vendedores?",
         "No. Responde al instante las preguntas de siempre, agenda pruebas de manejo y le pasa a tus vendedores los clientes listos para comprar."),
        ("¿Cuánto cuesta?",
         "Depende del tamaño de tu agencia y de lo que necesites. Después de una conversación de 20 minutos te paso un presupuesto cerrado, sin costos ocultos."),
        ("¿Necesito saber de tecnología?",
         "No. Me ocupo de toda la parte técnica y te explico lo necesario con palabras simples."),
    ],
    "AUTOMOTRIZ": [
        ("¿Qué hace un consultor automotriz?",
         "Analiza cómo vende y cómo atiende hoy una agencia o un grupo automotriz, desde el primer contacto del cliente hasta la posventa, y define qué cambiar en procesos, tecnología y equipo para vender más y ser más eficiente. Después acompaña la implementación hasta que los cambios funcionan en el día a día."),
        ("¿Trabajas con agencias de una sola marca o solo con grupos grandes?",
         "Con los dos. Trabajo con agencias y concesionarios de una o varias sucursales, con grupos automotrices multimarca y con unidades de seminuevos y posventa. El método se adapta al tamaño y a la madurez digital de cada operación."),
        ("¿Necesito cambiar mi CRM o mi DMS?",
         "No necesariamente. Parto de las herramientas que ya usas y propongo cambiarlas solo cuando el diagnóstico lo justifica. Muchas mejoras se logran ordenando procesos e integrando los sistemas existentes."),
        ("¿En qué países trabajas?",
         "Trabajo desde Ciudad de Buenos Aires y Querétaro con concesionarios de México, Argentina y el resto de Latinoamérica, y también con empresas de España. Los proyectos pueden ser presenciales, remotos o combinados."),
        ("¿Cuánto tiempo lleva ver resultados?",
         "Depende del proyecto, pero trabajo con etapas cortas y entregables concretos. Mejoras como el tiempo de respuesta a los leads suelen verse en las primeras semanas; la homologación de procesos en un grupo lleva más tiempo y se implementa por etapas."),
    ],
    "VENTAS": [
        ("¿Qué incluye la gestión digital de ventas?",
         "Incluye el diseño del proceso comercial digital, la configuración y adopción del CRM, la conexión de canales como sitio web, redes, marketplaces, email y WhatsApp, la automatización del seguimiento y los tableros con las métricas del embudo."),
        ("¿Tengo que contratar un CRM nuevo?",
         "No necesariamente. Muchas veces el CRM ya existe pero el equipo no lo usa bien. Empiezo por ordenar el proceso y mejorar la adopción, y solo propongo cambiar de herramienta cuando la actual no permite trabajar como se necesita."),
        ("¿Esto reemplaza a mi agencia de marketing?",
         "No. Me enfoco en lo que pasa con los leads después de que llegan: atención, seguimiento, conversión y medición. Trabajo junto a tu agencia de marketing para que las campañas se conecten con el proceso comercial y se midan hasta la venta."),
        ("¿Qué métricas conviene medir?",
         "Las más importantes son el tiempo de primera respuesta, la conversión por etapa del embudo y por asesor, el costo por lead y por venta, y el retorno de cada canal y campaña."),
    ],
    "PRODUCTOS": [
        ("¿Qué es un MVP?",
         "Un MVP, o producto mínimo viable, es una primera versión de un producto o servicio con lo justo para probarlo con clientes reales. Permite validar la idea y aprender rápido antes de invertir en la versión completa."),
        ("¿Pueden ayudarme a lanzar una unidad de seminuevos?",
         "Sí. Es uno de los proyectos que más conozco: diseño del formato, procesos de toma, inspección y reacondicionamiento, experiencia del cliente, canales digitales y estrategia comercial."),
        ("¿Qué metodologías usas para gestionar los proyectos?",
         "Trabajo por etapas cortas, con metas alcanzables, entregas frecuentes, OKRs y tableros de seguimiento compartidos con tu equipo. Cuando el proyecto lo pide, uso herramientas de metodologías ágiles."),
        ("¿Trabajas junto al equipo interno?",
         "Sí. Puedo liderar el proyecto completo o sumarme como apoyo a un equipo interno que ya tiene la agenda completa, aportando método, gestión y experiencia en la industria."),
    ],
    "SOFTWARE": [
        ("¿Qué diferencia hay entre Software Factory y Staffing?",
         "En la modalidad Software Factory, un equipo completo desarrolla una solución con alcance, plazos y entregables definidos. En Staffing, se suman perfiles tecnológicos a tu equipo para trabajar con tu metodología y tus prioridades."),
        ("¿Quién desarrolla el software?",
         "Trabajo con partners especializados en desarrollo de software y talento tecnológico. Yo defino el alcance contigo, elijo el partner y los perfiles adecuados y coordino la ejecución, para que tu equipo trate con una sola persona."),
        ("¿Conviene desarrollar a medida o comprar una plataforma?",
         "Depende del caso. Antes de desarrollar, evalúo si existe una plataforma que resuelva la necesidad. Recomiendo el desarrollo a medida cuando el proceso es propio del negocio, cuando hay que integrar sistemas o cuando ninguna opción del mercado se adapta."),
        ("¿Por cuánto tiempo puedo contratar perfiles?",
         "Por proyecto o de forma continua. La duración y la dedicación se definen según la necesidad de tu equipo."),
    ],
    "IA": [
        ("¿Qué diferencia hay entre un agente conversacional con IA y un chatbot?",
         "Un chatbot tradicional sigue un menú de opciones fijas. Un agente con inteligencia artificial entiende el contexto de la conversación, interpreta lo que la persona necesita, responde en lenguaje natural y además ejecuta acciones: registra el lead en el CRM, agenda una cita, envía una cotización o deriva a un asesor."),
        ("¿El agente reemplaza al vendedor o al asesor de servicio?",
         "No. Se ocupa de la primera respuesta, las preguntas repetitivas, la calificación y el seguimiento, y entrega al asesor un prospecto ya calificado y con el contexto de la conversación. Tu equipo dedica su tiempo a cerrar ventas y atender mejor."),
        ("¿En qué canales funciona?",
         "En WhatsApp, el sitio web, redes sociales como Instagram y Facebook, email y plataformas internas. Lo habitual es empezar por el canal donde hoy se pierden más consultas, que en la mayoría de las agencias es WhatsApp."),
        ("¿Se integra con mi CRM, DMS o ERP?",
         "Sí. El agente puede conectarse con CRM, ERP, DMS, calendarios, bases de datos y plataformas de marketing para registrar información y ejecutar acciones sin carga manual. En el diagnóstico defino qué integraciones generan más valor."),
        ("¿Es difícil de usar para mi equipo?",
         "No. La interfaz es intuitiva y no requiere conocimientos técnicos. Acompaño la puesta en marcha y capacito al equipo para que pueda revisar conversaciones, ajustar respuestas y medir resultados."),
        ("¿Qué plataforma de inteligencia artificial usas?",
         "No dependo de una única herramienta. Selecciono la plataforma más adecuada para cada empresa junto a especialistas tecnológicos, según los canales, el volumen de conversaciones y los sistemas que ya usa."),
    ],
    "EVOLUCION": [
        ("¿Qué es un plan de transformación digital para una concesionaria?",
         "Es una hoja de ruta que define qué procesos digitalizar, qué automatizar, qué sistemas integrar y en qué orden, a partir de un diagnóstico de cómo trabaja hoy la agencia o el grupo. Cada etapa tiene entregables e indicadores para medir el avance."),
        ("¿Por dónde conviene empezar?",
         "Por el diagnóstico. Relevo los procesos actuales, las herramientas y los resultados, y detecto dónde se pierden más ventas o más tiempo. Con eso priorizo las iniciativas de mayor impacto y menor esfuerzo."),
        ("¿Hay que cambiar todos los sistemas?",
         "No. Parto de lo que ya funciona y propongo cambios solo cuando el diagnóstico lo justifica. Muchas mejoras salen de ordenar procesos e integrar los sistemas existentes."),
        ("¿Sirve para un grupo con varias sucursales y marcas?",
         "Sí. Uno de los objetivos más frecuentes es homologar un solo proceso comercial y de posventa en todas las sucursales, con datos comparables entre marcas y puntos de venta."),
    ],
}


# Artículos publicados en el Hub. El cuerpo vive en _build/articulos/<slug>.html.
# "fecha" es la de publicación original (ISO). "old" es la URL del sitio viejo (para la 301).

def img_v(nombre):
    """Huella del archivo de imagen del Hub, para que la CDN sirva la versión nueva cuando cambia."""
    import hashlib
    f = ROOT / "assets" / "img" / "hub" / f"{nombre}.jpg"
    return hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.exists() else "1"

ARTICULOS = [
    dict(slug="voz-del-cliente-gestion-empresarial",
         titulo="La empresa que escucha mejor a sus clientes también aprende a gestionar mejor",
         seo_title="Voz del cliente: cómo usar lo que dicen tus clientes para gestionar mejor | Umarti Digital",
         descripcion="Voz del cliente en la gestión empresarial: qué enseñan los reclamos y las preguntas frecuentes, cuatro claves para escuchar mejor y cómo empezar sin grandes sistemas.",
         intro="Muchas empresas tienen encuestas de satisfacción, formularios de opinión y canales de atención.",
         resumen="El cliente muestra problemas que la empresa no ve desde adentro. Cuatro claves para convertir lo que dice en decisiones y acciones concretas.",
         categoria="Customer Journey y Ventas",
         industria="empresas",
         fecha="2026-12-26",
         imagen="voz-del-cliente-gestion-empresarial",
         imagen_alt="Asesora de atención con auriculares conversando con un cliente en una oficina",
         old="",
         comunidad="autos",
         oferta="pymes",
         relacionados=[("/hub/experiencia-cliente-despues-de-la-venta/", "La experiencia del cliente no termina cuando se cierra una venta"),
                       ("/hub/indicadores-gestion-empresarial/", "Indicadores de gestión: medir más no significa gestionar mejor"),
                       ("/hub/procesos-empresariales-conectados/", "El costo invisible de los procesos mal conectados")]),
    dict(slug="transformacion-empresarial-2027-factor-humano",
         titulo="2027: el desafío de las empresas será transformar más sin perder el factor humano",
         seo_title="Transformación empresarial en 2027: tecnología sin perder el factor humano | Umarti Digital",
         descripcion="Transformación empresarial en 2027: por qué incorporar tecnología e IA no alcanza, las cuatro dimensiones a equilibrar y cómo medir un cambio que cuida a las personas.",
         intro="Cada año aparecen nuevas tecnologías, herramientas y posibilidades para hacer las cosas de manera diferente.",
         resumen="Incorporar una herramienta es sencillo; que las personas la aprovechen, no. Tecnología con propósito, procesos, personas y liderazgo para 2027.",
         categoria="Tecnología e IA",
         industria="empresas",
         fecha="2026-12-26",
         imagen="transformacion-empresarial-2027-factor-humano",
         imagen_alt="Equipo de trabajo sonriendo frente a una computadora durante una reunión en la oficina",
         old="",
         comunidad="autos",
         oferta="pymes",
         relacionados=[("/servicios/evolucion-digital/", "Evolución Digital"),
                       ("/hub/procesos-empresariales-conectados/", "El costo invisible de los procesos mal conectados"),
                       ("/hub/toma-decisiones-empresariales-incertidumbre/", "Decidir con información incompleta")]),
    dict(slug="experiencia-cliente-despues-de-la-venta",
         titulo="La experiencia del cliente no termina cuando se cierra una venta",
         seo_title="Experiencia del cliente después de la venta: cómo mejorarla | Umarti Digital",
         descripcion="Experiencia del cliente después de la venta: qué falla entre ventas y operaciones, los cuatro momentos que conviene cuidar y cómo diseñar la continuidad.",
         intro="En muchas empresas, el momento de la venta concentra gran parte de la atención comercial.",
         resumen="Después del sí empieza otra etapa. Transición, cumplimiento, acompañamiento y continuidad: los cuatro momentos que sostienen la relación con el cliente.",
         categoria="Customer Journey y Ventas",
         industria="automotriz",
         fecha="2026-12-14",
         imagen="experiencia-cliente-despues-de-la-venta",
         imagen_alt="Asesor entregando la llave de un auto nuevo a una clienta en el showroom de una concesionaria",
         old="",
         comunidad="autos",
         relacionados=[("/hub/experiencia-cliente-posventa/", "La experiencia del cliente en posventa"),
                       ("/hub/seminuevos-experiencia-cliente/", "La nueva experiencia del cliente en seminuevos"),
                       ("/hub/entrega-emotiva/", "La entrega emotiva")]),
    dict(slug="toma-decisiones-empresariales-incertidumbre",
         titulo="Decidir con información incompleta: cómo gestionar la incertidumbre empresarial",
         seo_title="Toma de decisiones empresariales: cómo gestionar la incertidumbre | Umarti Digital",
         descripcion="Toma de decisiones empresariales con información incompleta: cuatro preguntas antes de decidir, dos extremos a evitar y un método práctico por etapas.",
         intro="En la gestión empresarial solemos buscar información antes de tomar decisiones.",
         resumen="Esperar a tener todas las respuestas también es una decisión. Cuatro preguntas y un método por etapas para decidir con la mejor información disponible.",
         categoria="Gestión y Operaciones",
         industria="empresas",
         fecha="2026-12-14",
         imagen="toma-decisiones-empresariales-incertidumbre",
         imagen_alt="Directivo pensativo frente a su computadora analizando una decisión en una oficina",
         old="",
         comunidad="autos",
         oferta="pymes",
         relacionados=[("/hub/indicadores-gestion-empresarial/", "Indicadores de gestión: medir más no significa gestionar mejor"),
                       ("/servicios/evolucion-digital/", "Evolución Digital"),
                       ("/servicios/nuevos-negocios/", "Nuevos negocios")]),
    dict(slug="indicadores-gestion-empresarial",
         titulo="Indicadores de gestión: medir más no significa gestionar mejor",
         seo_title="Indicadores de gestión empresarial: cómo elegir los que importan | Umarti Digital",
         descripcion="Indicadores de gestión empresarial: qué hace valioso a un indicador, los cuatro tipos que conviene medir y cómo relacionarlos para tomar mejores decisiones.",
         intro="Los indicadores son una herramienta fundamental para conocer el desempeño de una organización.",
         resumen="Tener muchos datos no garantiza mejores decisiones. Cuatro tipos de indicadores y cómo relacionarlos para gestionar con objetivos claros.",
         categoria="Gestión y Operaciones",
         industria="empresas",
         fecha="2026-12-08",
         imagen="indicadores-gestion-empresarial",
         imagen_alt="Laptop con un tablero de indicadores sobre un escritorio de oficina",
         old="",
         comunidad="autos",
         oferta="pymes",
         relacionados=[("/servicios/evolucion-digital/", "Evolución Digital"),
                       ("/hub/tiempo-primera-respuesta/", "Tiempo de primera respuesta"),
                       ("/hub/procesos-empresariales-conectados/", "El costo invisible de los procesos mal conectados")]),
    dict(slug="procesos-empresariales-conectados",
         titulo="El costo invisible de los procesos mal conectados",
         seo_title="Cómo mejorar los procesos empresariales y evitar tareas duplicadas | Umarti Digital",
         descripcion="Procesos empresariales mal conectados: señales frecuentes, el costo que no aparece en los reportes y cuatro pasos para integrar áreas, información y sistemas.",
         intro="La eficiencia de una organización no depende exclusivamente del rendimiento individual de sus áreas.",
         resumen="Información duplicada, tareas manuales y demoras: cómo detectar los puntos de desconexión entre áreas y diseñar un modelo operativo más integrado.",
         categoria="Gestión y Operaciones",
         industria="empresas",
         fecha="2026-12-08",
         imagen="procesos-empresariales-conectados",
         imagen_alt="Engranajes de madera conectados con íconos de clientes, ventas, operaciones, logística y crecimiento",
         old="",
         comunidad="autos",
         oferta="pymes",
         relacionados=[("/servicios/diagnostico-procesos/", "Diagnóstico y optimización de procesos"),
                       ("/hub/as-is-to-be-procesos-comerciales/", "AS IS y TO BE en procesos comerciales"),
                       ("/hub/experiencia-del-colaborador/", "Una transformación también se mide en cómo se siente trabajar en una empresa")]),
    dict(slug="cliente-demasiadas-opciones",
         titulo="Cuando el cliente tiene demasiadas opciones",
         seo_title="Experiencia del cliente: ayudar a decidir entre opciones | Umarti Digital",
         descripcion="Más opciones no siempre facilitan la decisión de compra. Cuatro aspectos para ayudar al cliente a comparar y elegir sin presión en una concesionaria.",
         intro="La cantidad de alternativas disponibles no siempre facilita una decisión.",
         resumen="Ayudar a decidir también es parte de la experiencia del cliente: cuatro aspectos para ordenar, explicar y comparar opciones sin presión.",
         categoria="Customer Journey y Ventas",
         industria="automotriz",
         fecha="2026-11-30",
         imagen="cliente-demasiadas-opciones",
         imagen_alt="Cliente revisando opciones en una tablet junto a una asesora comercial en el showroom de una concesionaria de autos",
         old="",
         comunidad="autos",
         relacionados=[("/hub/confianza-cliente-antes-de-la-venta/", "La confianza del cliente empieza antes de la venta"),
                       ("/hub/digitalizar-proceso-venta-automotriz/", "¿Cómo digitalizar un proceso de venta automotriz?")]),
    dict(slug="experiencia-del-colaborador",
         titulo="Una transformación también se mide en cómo se siente trabajar en una empresa",
         seo_title="Experiencia del colaborador y transformación de la empresa | Umarti Digital",
         descripcion="La experiencia del colaborador también es transformación. Cinco dimensiones a revisar: roles, información, coordinación, participación y aprendizaje.",
         intro="La evolución de una organización no depende solamente de la incorporación de nuevas tecnologías o del rediseño de sus procesos.",
         resumen="La experiencia del colaborador también forma parte de la transformación: cinco dimensiones para diseñar cambios que funcionen para el negocio y para las personas.",
         categoria="Gestión y Operaciones",
         industria="empresas",
         fecha="2026-11-30",
         imagen="experiencia-del-colaborador",
         imagen_alt="Equipo de cuatro personas conversando y sonriendo alrededor de una laptop en una oficina",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/hub/personas-transformacion-digital/", "La transformación también se nota en cómo trabaja la gente"),
                       ("/hub/futuro-del-trabajo-se-disena/", "El futuro del trabajo también se diseña")]),
    dict(slug="confianza-cliente-antes-de-la-venta",
         titulo="La confianza del cliente empieza antes de la venta",
         seo_title="Experiencia del cliente: la confianza empieza antes de la venta | Umarti Digital",
         descripcion="La decisión de compra empieza mucho antes de la propuesta. Qué señales generan confianza a lo largo del recorrido del cliente y por qué requiere coordinar personas, procesos y canales.",
         intro="En mi experiencia, muchas veces pensamos que la decisión de compra se define cuando el cliente recibe una propuesta o se sienta frente a un vendedor.",
         resumen="Las señales que generan confianza antes, durante y después de la decisión, y por qué la confianza también se diseña.",
         categoria="Customer Journey y Ventas",
         industria="empresas",
         fecha="2026-11-23",
         imagen="confianza-cliente-antes-de-la-venta",
         imagen_alt="Pareja sonriendo y mirando un vehículo en una agencia",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/hub/personas-transformacion-digital/", "La transformación también se nota en cómo trabaja la gente")]),
    dict(slug="futuro-del-trabajo-se-disena",
         titulo="El futuro del trabajo también se diseña",
         seo_title="El futuro del trabajo también se diseña: personas, roles y tecnología | Umarti Digital",
         descripcion="El futuro del trabajo no depende solo de la tecnología. Qué necesita una organización preparada para el cambio: roles claros, información accesible, aprendizaje y tiempo para el trabajo de mayor valor.",
         intro="Cuando hablamos del futuro del trabajo, muchas veces la conversación se concentra en la tecnología, la inteligencia artificial y los puestos que podrían cambiar.",
         resumen="Qué condiciones necesitan las personas para aportar valor y qué necesita una organización preparada para el cambio.",
         categoria="Gestión y Operaciones",
         industria="empresas",
         fecha="2026-11-23",
         imagen="futuro-del-trabajo-se-disena",
         imagen_alt="Equipo de cuatro personas revisando juntas información en una laptop",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/hub/personas-transformacion-digital/", "La transformación también se nota en cómo trabaja la gente")]),
    dict(slug="personas-transformacion-digital",
         titulo="La transformación también se nota en cómo trabaja la gente",
         seo_title="Transformación digital y personas: simplificar el trabajo del equipo | Umarti Digital",
         descripcion="Una transformación bien pensada mejora la experiencia del cliente y la de quienes hacen posible el servicio. Señales de que el trabajo es más difícil de lo necesario y por qué empezar por el proceso, no por la herramienta.",
         intro="Cuando una empresa decide transformarse, muchas veces la conversación empieza por una herramienta: un nuevo sistema, una plataforma, un CRM o una automatización.",
         resumen="Por qué más herramientas no siempre significa menos problemas, las señales de que el trabajo es más difícil de lo necesario y cómo empezar por el proceso.",
         categoria="Gestión y Operaciones",
         industria="empresas",
         fecha="2026-11-17",
         imagen="personas-transformacion-digital",
         imagen_alt="Equipo de trabajo conversando alrededor de una mesa de reuniones con laptops y documentos",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/soluciones/", "Partners especializados")]),
    dict(slug="movilidad-electrica-preparacion",
         titulo="Movilidad eléctrica: ¿están preparadas las empresas automotrices para el cambio?",
         seo_title="Movilidad eléctrica: cómo preparar a una concesionaria para el cambio | Umarti Digital",
         descripcion="La movilidad eléctrica cambia cómo se vende, cómo se atiende y cómo se construye la relación con el cliente. Los nuevos desafíos para concesionarias y empresas de movilidad, y cómo empezar a prepararse.",
         intro="La movilidad eléctrica está transformando la industria automotriz. Pero el cambio no consiste solamente en incorporar nuevos vehículos al catálogo.",
         resumen="Los nuevos desafíos comerciales, de posventa y de experiencia que trae la movilidad eléctrica, y cómo empezar a prepararse.",
         categoria="Customer Journey y Ventas",
         fecha="2026-11-09",
         imagen="movilidad-electrica-preparacion",
         imagen_alt="Vehículo eléctrico cargando en una estación de carga mientras un asesor revisa información en una tablet",
         old="",
         comunidad="autos",
         relacionados=[("/hub/movilidad-en-transicion/", "La movilidad en transición"),
                       ("/servicios/evolucion-digital/", "Método Evolución Digital")]),
    dict(slug="ia-anticipar-demanda",
         titulo="Inteligencia artificial: ¿puede ayudar a una concesionaria a anticiparse a la demanda?",
         seo_title="Inteligencia artificial para anticipar la demanda en concesionarias | Umarti Digital",
         descripcion="Cómo la inteligencia artificial puede ayudar a una concesionaria a pasar de mirar lo que ocurrió a anticipar la demanda: qué aporta, qué señales ya existen en la agencia y por qué la información confiable va primero.",
         intro="Tradicionalmente, muchas decisiones comerciales en una concesionaria se toman mirando lo que ocurrió: cuánto se vendió, qué modelos tuvieron mayor demanda y qué resultados obtuvo cada sucursal.",
         resumen="Qué puede aportar la IA a la planificación comercial, qué señales ya tiene una concesionaria y por qué la información confiable va primero.",
         categoria="Tecnología e IA",
         fecha="2026-11-09",
         imagen="ia-anticipar-demanda",
         imagen_alt="Gerente comercial observando en una pantalla proyecciones de demanda y tendencias de ventas, en un showroom de autos",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/automatizacion-ia/", "Automatización e IA"),
                       ("/hub/rentabilidad-comercial/", "Vender más no siempre significa ganar más")]),
    dict(slug="rentabilidad-comercial",
         titulo="Vender más no siempre significa ganar más: el desafío de la rentabilidad comercial",
         seo_title="Rentabilidad comercial en concesionarias: vender más no siempre es ganar más | Umarti Digital",
         descripcion="Descuentos, financiación, bonificaciones y costos comerciales pueden cambiar el resultado de una venta. Qué mirar más allá del volumen y qué indicadores ayudan a gestionar la rentabilidad comercial de una concesionaria.",
         intro="En la industria automotriz, muchas veces el éxito comercial se mide por la cantidad de vehículos vendidos. Pero el volumen, por sí solo, no cuenta toda la historia.",
         resumen="Qué hay entre el precio de lista y lo que realmente queda, qué mirar más allá del volumen y qué indicadores cambian la conversación comercial.",
         categoria="Gestión y Operaciones",
         fecha="2026-11-09",
         imagen="rentabilidad-comercial",
         imagen_alt="Gerente comercial analizando indicadores de ventas y margen en un monitor, con autos exhibidos en el showroom",
         old="",
         comunidad="autos",
         relacionados=[("/hub/inventario-decisiones-comerciales/", "El inventario también vende"),
                       ("/servicios/evolucion-digital/", "Método Evolución Digital")]),
    dict(slug="datos-flotas-decisiones",
         titulo="Las flotas generan datos todos los días. ¿Las empresas están aprovechándolos?",
         seo_title="Gestión de flotas con datos: KPIs y decisiones para reducir costos | Umarti Digital",
         descripcion="Cómo convertir los datos que ya genera una flota (GPS, taller, combustible) en decisiones: qué permite la información integrada, qué KPIs dan visibilidad real y por qué gestionar información es gestionar rentabilidad.",
         intro="Cada vehículo de una flota genera información constantemente: kilómetros recorridos, consumo, tiempos de utilización, recorridos, detenciones y necesidades de mantenimiento. Sin embargo, muchas empresas siguen tomando decisiones sobre sus flotas con información fragmentada o registros manuales.",
         resumen="Qué permite integrar los datos de una flota, qué KPIs dan visibilidad real y por qué gestionar información es gestionar rentabilidad.",
         categoria="Gestión y Operaciones",
         fecha="2026-11-02",
         imagen="datos-flotas-decisiones",
         imagen_alt="Responsable de flota revisando recorridos e indicadores en una tablet frente a una fila de camionetas de reparto",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/automatizacion-ia/", "Automatización e IA"),
                       ("/hub/inventario-decisiones-comerciales/", "El inventario también vende")]),
    dict(slug="experiencia-cliente-posventa",
         titulo="La venta termina, pero la experiencia del cliente continúa",
         seo_title="Experiencia del cliente en la posventa automotriz: la venta termina, la relación continúa | Umarti Digital",
         descripcion="Por qué la posventa es donde se construye gran parte de la confianza con el cliente, dónde se pierde, qué señales conviene medir y cómo convertirla en un motor comercial para la concesionaria.",
         intro="Una empresa automotriz puede invertir mucho tiempo y dinero en atraer clientes, generar oportunidades y concretar ventas. Pero hay una pregunta que muchas veces queda en segundo plano: ¿qué sucede después de entregar el vehículo?",
         resumen="Dónde se pierde la confianza después de la venta, qué señales medir en la posventa y cómo convertirla en un motor comercial.",
         categoria="Customer Journey y Ventas",
         fecha="2026-11-02",
         imagen="experiencia-cliente-posventa",
         imagen_alt="Asesor de servicio explicando a un cliente el estado de su vehículo con una tablet en el taller",
         old="",
         comunidad="autos",
         relacionados=[("/hub/entrega-emotiva/", "La entrega emotiva"),
                       ("/servicios/evolucion-digital/", "Método Evolución Digital")]),
    dict(slug="inventario-decisiones-comerciales",
         titulo="El inventario también vende: cómo convertir el stock en decisiones comerciales",
         seo_title="Gestión de inventario en concesionarias: cómo convertir el stock en decisiones comerciales | Umarti Digital",
         descripcion="Cómo pasar de gestionar el stock de forma reactiva a usar el inventario como fuente de información: las preguntas clave, las señales que conviene mirar y cómo conectar DMS, CRM y sitio para decidir a tiempo.",
         intro="El inventario de una concesionaria no debería ser solamente una lista de vehículos disponibles. Debería ser una herramienta para tomar decisiones comerciales.",
         resumen="Las preguntas clave, las señales que conviene mirar y cómo conectar la información para que el stock ayude a vender.",
         categoria="Gestión y Operaciones",
         fecha="2026-11-02",
         imagen="inventario-decisiones-comerciales",
         imagen_alt="Gerente analizando indicadores de inventario en una laptop, con autos exhibidos en el showroom de fondo",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/hub/diagnostico-procesos-agencia-automotriz/", "Diagnóstico de procesos en una agencia automotriz")]),
    dict(slug="as-is-to-be-procesos-comerciales",
         titulo="AS IS y TO BE: cómo mejorar los procesos comerciales de una concesionaria",
         seo_title="Qué es AS IS y TO BE: ejemplo en procesos comerciales | Umarti Digital",
         descripcion="Qué es el AS IS y el TO BE, con un ejemplo real: el seguimiento de oportunidades en una concesionaria. Cómo hacer el análisis en 4 pasos y vender más.",
         intro="¿Sabes realmente cómo funciona hoy tu proceso comercial? ¿Y cómo debería funcionar para vender más y perder menos oportunidades?",
         resumen="Qué son el AS IS y el TO BE, un ejemplo con el seguimiento de oportunidades y cómo hacer el análisis en cuatro pasos.",
         categoria="Gestión y Operaciones",
         fecha="2026-10-17",
         imagen="as-is-to-be-procesos-comerciales",
         imagen_alt="Equipo comercial revisando indicadores y un embudo de ventas en una tablet y una laptop",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/hub/diagnostico-procesos-agencia-automotriz/", "Diagnóstico de procesos en una agencia automotriz")]),
    dict(slug="radar-venta-autos-online",
         titulo="Radar: cómo se venden autos online en otros mercados y qué se puede aplicar",
         seo_title="Venta de autos online: qué hacen Estados Unidos, China y Brasil y qué se puede aplicar | Umarti Digital",
         descripcion="Tres casos de venta de autos online en Estados Unidos, China y Brasil, y qué pueden aplicar las agencias y grupos automotrices de la región sin grandes inversiones.",
         intro="La venta de autos por internet ya no es una promesa, pero tampoco funciona igual en todos lados. Miré tres mercados que están marcando el camino, Estados Unidos, China y Brasil, para entender qué funcionó, qué no y qué se puede aplicar en la región sin el presupuesto de una gran marca.",
         resumen="Qué están haciendo Estados Unidos, China y Brasil con la venta de autos online, y qué se puede aplicar en la región sin grandes inversiones.",
         categoria="Marketing y Contenido",
         fecha="2026-10-17",
         imagen="radar-venta-autos-online",
         imagen_alt="Mapa con tres puntos conectados: Estados Unidos, China y Brasil",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/gestion-digital-ventas/", "Gestión digital de ventas"),
                       ("/hub/tiempo-primera-respuesta/", "Tiempo de primera respuesta")]),
    dict(slug="tiempo-primera-respuesta",
         titulo="Tiempo de primera respuesta: el indicador que más ventas hace perder",
         seo_title="Tiempo de primera respuesta en concesionarios: el indicador que más ventas hace perder | Umarti Digital",
         descripcion="Por qué las agencias responden tarde las consultas digitales, cuánto cuesta y cómo medirlo, y cómo mejorar el tiempo de primera respuesta sin sumar carga al equipo comercial.",
         intro="Una consulta por WhatsApp, por el sitio web o por un portal es una oportunidad de venta con fecha de vencimiento. Cada hora que pasa sin respuesta, el cliente sigue buscando y otra agencia puede responder primero. El tiempo de primera respuesta es uno de los indicadores más simples de medir y uno de los que más ventas hace perder.",
         resumen="Por qué las agencias responden tarde, cuánto cuesta, qué medir y cómo mejorar la primera respuesta sin sumar carga al equipo.",
         categoria="Customer Journey y Ventas",
         fecha="2026-10-10",
         imagen="tiempo-primera-respuesta",
         imagen_alt="Asesor preocupado frente a la computadora mientras se acumulan consultas de clientes sin responder en el celular",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/gestion-digital-ventas/", "Gestión digital de ventas"),
                       ("/hub/agentes-ia-whatsapp-concesionarios/", "Agentes de IA en WhatsApp para concesionarios")]),
    dict(slug="agentes-ia-whatsapp-concesionarios",
         titulo="Agentes de IA en WhatsApp para concesionarios: qué pueden hacer y qué no",
         seo_title="Agentes de IA en WhatsApp para concesionarios: qué pueden hacer y qué no | Umarti Digital",
         descripcion="Qué puede hacer un agente de inteligencia artificial en WhatsApp en un concesionario (ventas, financiamiento y posventa), cuáles son sus límites y cómo empezar a implementarlo.",
         intro="La inteligencia artificial puede transformar la operación de una agencia automotriz en ventas, atención al cliente y posventa. WhatsApp, el canal donde ya conversan tus clientes, es el mejor lugar para empezar. Pero un agente de IA no hace magia: hay cosas que resuelve muy bien y otras que conviene dejar en manos de tu equipo.",
         resumen="Qué resuelve un agente de IA en WhatsApp en ventas, financiamiento y posventa, qué no debería hacer y cómo empezar con un caso concreto.",
         categoria="Tecnología e IA",
         fecha="2026-10-10",
         imagen="agentes-ia-whatsapp-concesionarios",
         imagen_alt="Asistente virtual junto a un celular con una conversación de WhatsApp sobre un vehículo, en un showroom",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/automatizacion-ia/", "Automatización e IA"),
                       ("/hub/diagnostico-procesos-agencia-automotriz/", "Diagnóstico de procesos en una agencia automotriz")]),
    dict(slug="diagnostico-procesos-agencia-automotriz",
         titulo="Diagnóstico de procesos en una agencia automotriz: por dónde empezar",
         seo_title="Diagnóstico de procesos en una agencia automotriz: por dónde empezar | Umarti Digital",
         descripcion="Cómo hacer un diagnóstico de procesos en un concesionario: trazar el flujo actual con tiempos, roles, objetivos y tareas, siempre pensando en la experiencia del cliente. Cinco pasos para empezar.",
         intro="Cuando una agencia quiere vender más o atender mejor, la tentación es empezar por la tecnología: un CRM nuevo, un chatbot, otra plataforma. Pero el primer paso es otro: entender cómo funciona hoy el proceso. Y entenderlo desde el lugar correcto, que es la experiencia del cliente.",
         resumen="Trazar el proceso actual con tiempos, roles, objetivos y tareas, sin perder de vista lo que vive el cliente. Cinco pasos para empezar el diagnóstico de tu agencia.",
         categoria="Gestión y Operaciones",
         fecha="2026-10-10",
         imagen="diagnostico-procesos-agencia-automotriz",
         imagen_alt="Mano con un bolígrafo revisando un diagrama de flujo de procesos sobre un escritorio",
         old="",
         comunidad="autos",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/hub/digitalizar-proceso-venta-automotriz/", "Cómo digitalizar un proceso de venta automotriz")]),
    dict(slug="colaboradores-motivados",
         titulo="Colaboradores motivados: el motor silencioso de las empresas que crecen",
         seo_title="Colaboradores motivados: el motor de las empresas que crecen | Umarti Digital",
         descripcion="Por qué los equipos motivados son un diferencial competitivo en la industria automotriz y otros sectores, qué los desmotiva y cómo procesos, tecnología y automatización ayudan a potenciarlos.",
         intro="En un contexto de transformación constante, la competitividad de las empresas ya no depende solo de la tecnología que implementan, los productos que comercializan o los canales que utilizan. Cada vez es más evidente que el verdadero diferencial está en las personas que hacen funcionar la organización día a día. En industrias exigentes como la automotriz, y extensivo a sectores como retail, inmobiliario, educación o servicios, desarrollar colaboradores motivados dejó de ser un concepto aspiracional para convertirse en una necesidad estratégica.",
         resumen="Por qué el verdadero diferencial está en las personas y cómo procesos, tecnología y automatización ayudan a que los equipos crezcan junto con el negocio.",
         categoria="Gestión y Operaciones",
         fecha="2026-10-05",
         imagen="colaboradores-motivados",
         imagen_alt="Equipo de técnicos de un taller automotriz con el pulgar arriba",
         old="/colaboradores-motivados-el-motor-silencioso-de-las-empresas-que-crecen-copy",
         comunidad="",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/servicios/automatizacion-ia/", "Automatización e IA")]),
    dict(slug="movilidad-en-transicion",
         titulo="La movilidad en transición: los retos digitales que marcarán el futuro del sector automotriz",
         seo_title="Retos digitales del sector automotriz: la movilidad en transición | Umarti Digital",
         descripcion="Cómo cambió el cliente automotriz, por qué el desafío de concesionarias y distribuidores no es digitalizar sino ordenar e integrar, y qué separa a los actores más innovadores del sector.",
         intro="La industria automotriz vive uno de los momentos más transformadores de su historia. El comportamiento del consumidor, la digitalización acelerada, la presión competitiva y los nuevos modelos de movilidad están modificando las reglas del juego para concesionarias, talleres, marcas y distribuidores.",
         resumen="El cliente ya decide en entornos digitales. Por qué el desafío del sector no es digitalizar, sino ordenar e integrar marketing, automatización y experiencia.",
         categoria="Customer Journey y Ventas",
         fecha="2026-10-05",
         imagen="movilidad-en-transicion",
         imagen_alt="Ciudad moderna con autos circulando entre edificios y espacios verdes",
         old="/la-movilidad-en-transicion-los-retos-digitales-que-marcaran-el-futuro-del-sector-automotriz",
         comunidad="autos",
         relacionados=[("/industrias/automotriz/", "Consultoría automotriz"),
                       ("/servicios/automatizacion-ia/", "Automatización e IA")]),
    dict(slug="ia-experiencia",
         titulo="Inteligencia artificial: automatizar no es suficiente, la diferencia está en la experiencia",
         seo_title="Inteligencia artificial en ventas: automatizar no alcanza, la clave es la experiencia | Umarti Digital",
         descripcion="Cómo usar la inteligencia artificial para vender más sin perder cercanía: por qué fallan muchas implementaciones de IA y cómo convertir tu sitio web en un canal activo de ventas.",
         intro="La inteligencia artificial dejó de ser una promesa para convertirse en una herramienta concreta de negocio. Hoy, las empresas que están logrando escalar no son necesariamente las que más invierten, sino las que mejor integran la tecnología en sus procesos comerciales.",
         resumen="La IA permite hacer más con menos, pero la venta la cierra la experiencia. Por qué fallan muchas implementaciones y cómo diseñar mejores interacciones.",
         categoria="Tecnología e IA",
         fecha="2026-10-05",
         imagen="ia-experiencia",
         imagen_alt="Asesora de atención al cliente con auriculares junto a un asistente de inteligencia artificial",
         old="/inteligencia-artificial-automatizar-no-es-suficiente-la-diferencia-esta-en-la-experiencia",
         comunidad="autos",
         relacionados=[("/servicios/automatizacion-ia/", "Agentes conversacionales con IA"),
                       ("/servicios/gestion-digital-ventas/", "Gestión digital de ventas")]),
    dict(slug="experiencia-del-cliente",
         titulo="Estrategias para potenciar la experiencia del cliente",
         seo_title="5 estrategias para mejorar la experiencia del cliente | Umarti Digital",
         descripcion="Cinco estrategias para mejorar la experiencia del cliente: el cliente en el centro de la operación, personalización, omnicanalidad, escucha activa y cultura organizacional.",
         intro="En un mercado saturado y altamente volátil, el valor real de una marca ya no reside únicamente en su oferta comercial, sino en la calidad de las interacciones que construye con su audiencia. Hoy, la ventaja competitiva se define por la capacidad de las organizaciones para anticiparse a las necesidades del consumidor y diseñar trayectorias de compra memorables. Para prosperar, las empresas deben evolucionar de un modelo transaccional a uno relacional, transformando cada punto de contacto en una oportunidad para superar expectativas y consolidar una lealtad genuina.",
         resumen="Cinco estrategias para pasar de un modelo transaccional a uno relacional: el cliente en el centro, personalización, omnicanalidad, escucha activa y cultura.",
         categoria="Customer Journey y Ventas",
         fecha="2026-10-05",
         imagen="experiencia-del-cliente",
         imagen_alt="Persona usando un celular con íconos de canales digitales a su alrededor",
         old="/estrategias-para-potenciar-la-experiencia-del-usuario-copy",
         comunidad="autos",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/servicios/automatizacion-ia/", "Automatización e IA")]),    dict(slug="procesos-digitales-seguros",
         titulo="¿Estamos listos para diseñar procesos digitales seguros y transparentes?",
         seo_title="Procesos digitales seguros y transparentes en la industria automotriz | Umarti Digital",
         descripcion="La transformación digital en Latinoamérica avanza, pero de forma desigual. Cómo diseñar procesos digitales seguros, trazables y transparentes, y automatizar sin perder control.",
         intro="La transformación digital en Latinoamérica ya no es una promesa futura: es una realidad en marcha. En la industria automotriz, y también en sectores como retail, inmobiliario, educación o servicios, cada vez más etapas del negocio ocurren en entornos digitales. Ventas, posventa, atención, financiamiento, seguimiento y fidelización dependen hoy de procesos tecnológicos. La pregunta ya no es si debemos digitalizar, sino si estamos preparados para hacerlo de forma segura, transparente y confiable.",
         resumen="La pregunta ya no es si digitalizar, sino cómo hacerlo de forma segura y confiable: confianza, trazabilidad y automatización con criterio.",
         categoria="Gestión y Operaciones",
         fecha="2026-10-05",
         imagen="procesos-digitales-seguros",
         imagen_alt="Manos sosteniendo una tableta con el diseño de un auto e íconos de seguridad digital",
         old="/estamos-listos-para-disenar-procesos-digitales-seguros-y-transparentes-copy",
         comunidad="autos",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/industrias/automotriz/", "Consultoría automotriz")]),    dict(slug="entrega-emotiva",
         titulo="La entrega emotiva: cómo construir una experiencia verdaderamente diferenciada en la industria automotriz",
         seo_title="Entrega emotiva de vehículos: cómo diseñar una experiencia memorable | Umarti Digital",
         descripcion="Cómo convertir la entrega de un vehículo en una experiencia memorable: por qué pesa tanto, qué la vuelve un trámite y cómo diseñarla antes, durante y después para fidelizar al cliente.",
         intro="En la industria automotriz, pocas instancias tienen tanto peso simbólico como el momento de la entrega. No se trata solo de entregar un vehículo: se entrega una decisión importante, una ilusión, un logro personal o profesional. Sin embargo, en muchos casos, este instante clave queda reducido a un trámite operativo. La entrega emotiva propone exactamente lo contrario: transformar ese momento en una experiencia memorable, coherente con todo el journey del cliente.",
         resumen="La entrega es el momento que el cliente más recuerda. Cómo diseñarla antes, durante y después para que deje de ser un trámite y genere clientes fieles.",
         categoria="Customer Journey y Ventas",
         fecha="2026-10-05",
         imagen="entrega-emotiva",
         imagen_alt="Asesor entregando las llaves de un auto nuevo con moño rojo a una pareja",
         old="/la-entrega-emotiva-como-construir-una-experiencia-verdaderamente-diferenciada-en-la-industria-automotriz-copy",
         comunidad="autos",
         relacionados=[("/industrias/automotriz/", "Consultoría automotriz"),
                       ("/hub/experiencia-del-cliente/", "5 estrategias para la experiencia del cliente")]),    dict(slug="automatizacion-procesos-automotriz",
         titulo="Automatización de procesos en la industria automotriz utilizando la tecnología",
         seo_title="Automatización de procesos en la industria automotriz: 7 pasos con IA | Umarti Digital",
         descripcion="Siete pasos para automatizar procesos en concesionarias con inteligencia artificial: digitalización, leads, perfilamiento del cliente, valoración de usados, inventario, firmas digitales y posventa.",
         intro="En un mercado automotriz cada vez más competitivo, la eficiencia en los procesos de compra y venta ya no es una ventaja: es una necesidad. La automatización, potenciada por la inteligencia artificial (IA), está transformando la manera en que las empresas gestionan sus operaciones, reducen costos y mejoran la experiencia del cliente. Pero, ¿cómo dar el primer paso hacia un flujo de trabajo más inteligente y automatizado?",
         resumen="Siete pasos para automatizar una concesionaria con IA: de digitalizar procesos y calificar leads a valorar usados, gestionar inventario y fidelizar en posventa.",
         categoria="Tecnología e IA",
         fecha="2026-10-05",
         imagen="automatizacion-procesos-automotriz",
         imagen_alt="Ilustración de inteligencia artificial con gráficos y mensajes digitales",
         old="/automatizacion-de-procesos-en-la-industria-automotriz-utilizando-la-tecnologia-copy",
         comunidad="autos",
         relacionados=[("/servicios/automatizacion-ia/", "Automatización e IA"),
                       ("/industrias/automotriz/", "Consultoría automotriz")]),    dict(slug="sitio-web-canal-de-ventas",
         titulo="El sitio web como canal de ventas: de presencia digital a motor de crecimiento",
         seo_title="El sitio web como canal de ventas: de presencia digital a crecimiento | Umarti Digital",
         descripcion="Por qué tu sitio web debe funcionar como un canal de ventas y no solo como presencia online: trazabilidad comercial, captación de leads, automatización y la estrategia digital que lo rodea.",
         intro="Actualmente tener un sitio web ya no es simplemente “tener presencia online”. Es, en muchos casos, uno de los principales canales de venta de una empresa. Así como un local físico requiere inversión, estrategia y operación, un sitio web también debe ser pensado como un espacio activo: donde ocurren interacciones, decisiones y conversiones.",
         resumen="Tu sitio web puede ser mucho más que presencia online: un canal de ventas con trazabilidad, captación de leads y automatización, dentro de una estrategia digital.",
         categoria="Marketing y Contenido",
         fecha="2026-10-05",
         imagen="sitio-web-canal-de-ventas",
         imagen_alt="Ilustración de un sitio web con embudo de ventas, megáfono y gráficos de crecimiento",
         old="/el-sitio-web-como-canal-de-ventas-de-presencia-digital-a-motor-de-crecimiento",
         comunidad="autos",
         relacionados=[("/servicios/gestion-digital-ventas/", "Gestión digital de ventas"),
                       ("/hub/ia-experiencia/", "IA: la diferencia está en la experiencia")]),    dict(slug="digitalizar-proceso-venta-automotriz",
         titulo="¿Cómo digitalizar un proceso de venta automotriz?",
         seo_title="Cómo digitalizar el proceso de venta de una agencia automotriz en 5 etapas | Umarti Digital",
         descripcion="Las cinco etapas para digitalizar el proceso de venta de una agencia automotriz: objetivos y KPIs, iniciativas, proceso ideal (To Be), implementación y reportes, y las ventajas de hacerlo.",
         intro="En un mundo donde la digitalización se ha convertido en un factor clave para la competitividad, las agencias automotrices enfrentan el desafío de optimizar sus procesos de venta para mejorar la experiencia del cliente y maximizar su eficiencia operativa. A continuación, describo las cinco etapas esenciales para digitalizar con éxito el proceso de venta en una agencia automotriz.",
         resumen="Las cinco etapas para digitalizar la venta en una agencia: objetivos y KPIs, iniciativas, proceso ideal, implementación y medición.",
         categoria="Customer Journey y Ventas",
         fecha="2026-10-05",
         imagen="digitalizar-proceso-venta-automotriz",
         imagen_alt="Ilustración de un tablero digital con íconos de procesos y una lupa",
         old="/como-digitalizar-un-proceso-de-venta-automotriz",
         comunidad="autos",
         relacionados=[("/servicios/evolucion-digital/", "Método Evolución Digital"),
                       ("/hub/automatizacion-procesos-automotriz/", "Automatización de procesos en la industria automotriz")]),    dict(slug="seminuevos-experiencia-cliente",
         titulo="La nueva experiencia del cliente en seminuevos",
         seo_title="La nueva experiencia del cliente en autos seminuevos | Umarti Digital",
         descripcion="Cómo está cambiando la compra y venta de autos seminuevos: asesoramiento personalizado, transparencia, procesos digitales, agencias más amigables y tecnología al servicio de una experiencia híbrida.",
         intro="El panorama de la compra y venta de autos seminuevos ha evolucionado significativamente en los últimos años, impulsado por la necesidad de los clientes de contar con experiencias basadas en procesos ágiles, seguros y transparentes, poniendo siempre al cliente en el centro.",
         resumen="Asesoramiento personalizado, transparencia, procesos digitales, mejores espacios y tecnología: los cinco componentes de la nueva experiencia en seminuevos.",
         categoria="Customer Journey y Ventas",
         fecha="2026-10-05",
         imagen="seminuevos-experiencia-cliente",
         imagen_alt="Fila de autos seminuevos exhibidos en una agencia",
         old="/la-nueva-experiencia-al-cliente-en-seminuevos",
         comunidad="autos",
         relacionados=[("/industrias/automotriz/", "Consultoría automotriz"),
                       ("/hub/experiencia-del-cliente/", "5 estrategias para la experiencia del cliente")]),    dict(slug="agencia-seminuevos",
         titulo="¿Qué es y cómo funciona una agencia especializada en seminuevos?",
         seo_title="Qué es y cómo funciona una agencia de autos seminuevos | Umarti Digital",
         descripcion="Qué es una agencia especializada en seminuevos, cómo funciona para compradores y vendedores, y sus ventajas: calidad certificada, variedad, transparencia, asesoramiento, espacios modernos y tecnología.",
         intro="En una industria automotriz cada vez más dinámica y competitiva, las agencias especializadas en seminuevos han emergido como actores clave que brindan una solución eficaz tanto para compradores como para vendedores. Pero, ¿qué es exactamente una agencia especializada en seminuevos y por qué es relevante en la actualidad?",
         resumen="Cómo funciona una agencia de seminuevos para quien compra y para quien vende, y las seis ventajas que la diferencian.",
         categoria="Customer Journey y Ventas",
         fecha="2026-10-05",
         imagen="agencia-seminuevos",
         imagen_alt="Detalle de un auto seminuevo rojo en exhibición",
         old="/que-es-y-como-funciona-una-agencia-especializada-de-seminuevos",
         comunidad="autos",
         relacionados=[("/hub/seminuevos-experiencia-cliente/", "La nueva experiencia del cliente en seminuevos"),
                       ("/servicios/desarrollo-nuevos-productos/", "Desarrollo de nuevos productos")]),    dict(slug="crecer-ventas",
         titulo="¿Cómo hago crecer mis ventas?",
         seo_title="Cómo hacer crecer tus ventas: 8 estrategias comerciales | Umarti Digital",
         descripcion="Ocho estrategias para hacer crecer las ventas de tu empresa: plan de negocio, propuesta de valor, proyectos ágiles, comunicación digital y tradicional, equipos, tecnología, seguimiento y medición.",
         intro="Hacer crecer las ventas es algo que buscamos todos los que gestionamos una operación comercial. En esta nota encontrarás 8 estrategias que te ayudarán a tener una operación más sólida y organizada para obtener mejores resultados.",
         resumen="Ocho estrategias para una operación comercial más sólida: del plan de negocio y la propuesta de valor a la tecnología, el seguimiento y la medición.",
         categoria="Customer Journey y Ventas",
         fecha="2026-10-06",
         imagen="crecer-ventas",
         imagen_alt="Gráfico de barras ascendente numerado del 1 al 8 con una flecha de crecimiento",
         old="/como-hago-crecer-mis-ventas",
         comunidad="autos",
         relacionados=[("/servicios/gestion-digital-ventas/", "Gestión digital de ventas"),
                       ("/hub/digitalizar-proceso-venta-automotriz/", "Cómo digitalizar un proceso de venta automotriz")]),    dict(slug="estrategias-comunicacion-digital",
         titulo="¿Cómo diseñar estrategias de comunicación digital?",
         seo_title="Estrategia de comunicación digital: qué es y cómo diseñarla paso a paso | Umarti Digital",
         descripcion="Qué es una estrategia de comunicación digital y cómo diseñarla: objetivos, público, canales, contenidos y métricas, con un ejemplo aplicado paso a paso.",
         intro="Las estrategias digitales son todas aquellas acciones que implementa tu empresa para tener presencia y conseguir resultados comerciales a través de medios digitales.",
         resumen="Nueve estrategias de comunicación digital: SEO, campañas, redes, marketplaces, email marketing, sitio web, analítica, innovación y remarketing.",
         categoria="Marketing y Contenido",
         fecha="2026-10-06",
         modificada="2026-11-30",
         imagen="estrategias-comunicacion-digital",
         imagen_alt="Ilustración 3D de un espacio de trabajo digital con computadoras y estanterías",
         old="/como-disenar-estrategias-de-comunicacion-digital",
         comunidad="autos",
         relacionados=[("/hub/crecer-ventas/", "Cómo hacer crecer tus ventas"),
                       ("/servicios/gestion-digital-ventas/", "Gestión digital de ventas")]),
]

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]


# Temas del Hub. "comunidad" es la categoría equivalente en la Comunidad Umarti.
HUB = [
    ("Customer Journey y Ventas", "¿Cómo compra hoy un cliente de 0 km?",
     "Del primer clic a la firma del contrato: dónde se informa, dónde compara y qué lo termina de convencer.", "autos"),
    ("Customer Journey y Ventas", "Funnel de venta: ¿dónde se caen más los leads?",
     "Las etapas donde más consultas se pierden en una concesionaria y cómo atacarlas.", "autos"),
    ("Tecnología e IA", "Agentes conversacionales: ¿reemplazan o potencian al vendedor?",
     "Qué funciona y qué no al usar IA para atender y calificar leads.", "autos"),
    ("Marketing y Contenido", "¿Vale más invertir en redes sociales o en portales?",
     "Dónde conviene poner el presupuesto de marketing según el tipo de agencia.", "autos"),
    ("Gestión y Operaciones", "Los indicadores que sí o sí deberías mirar cada semana",
     "Tiempo de respuesta, conversión por vendedor, rotación de stock: qué mirar y por qué.", "autos"),
    ("Radar internacional", "Qué están haciendo las concesionarias en España y Argentina",
     "Formatos, canales y tecnologías que ya funcionan en otros mercados de habla hispana.", "autos"),
]


# ---------------------------------------------------------------------------
# Componentes
# ---------------------------------------------------------------------------
def wa_link():
    from urllib.parse import quote
    return f"https://wa.me/{WHATSAPP}?text={quote(WHATSAPP_MSG)}"



def analytics_tag():
    """GA4 solo en el dominio de producción, más los eventos clic_correo y generate_lead.
    WhatsApp no se mide acá: ya se mide desde Analytics."""
    if not GA_ID:
        return ""
    return """<script>
(function () {
  var host = location.hostname;
  if (host !== 'umartidigital.com' && host !== 'www.umartidigital.com') {
    // Sitio temporal u otro dominio: no indexar y no medir.
    var m = document.createElement('meta');
    m.name = 'robots'; m.content = 'noindex, nofollow';
    document.head.appendChild(m);
    return;
  }
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=__GA__';
  document.head.appendChild(s);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag('js', new Date());

  // Envío exitoso de un formulario: contact.php vuelve con ?enviado=1&lead=1&lo=<origen>&li=<interes>&lp=<ruta>.
  // Se limpian esos parámetros de la URL antes del config, para que no queden en la page_view.
  var q = new URLSearchParams(location.search), lead = null;
  if (q.get('enviado') === '1' && q.get('lead') === '1') {
    lead = {
      origen: q.get('lo') || '',
      interes: q.get('li') || '',
      page_location: location.origin + (q.get('lp') || location.pathname)
    };
    ['lead', 'lo', 'li', 'lp'].forEach(function (k) { q.delete(k); });
    var rest = q.toString();
    history.replaceState(null, '', location.pathname + (rest ? '?' + rest : '') + location.hash);
  }
  gtag('config', '__GA__');
  if (lead) gtag('event', 'generate_lead', lead);

  // Clics en enlaces de correo, actuales y futuros (un solo listener delegado).
  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href^="mailto:"]') : null;
    if (!a) return;
    var zona = a.closest('footer') ? 'pie' : a.closest('header') ? 'encabezado' : '';
    if (!zona) {
      var sec = a.closest('section, aside, article');
      var h = sec ? sec.querySelector('h1, h2, h3') : null;
      zona = (sec && sec.id) || (h ? h.textContent.trim() : '') || location.pathname;
    }
    var texto = (a.textContent || '').trim().slice(0, 60);
    gtag('event', 'clic_correo', {
      link_url: a.getAttribute('href').split('?')[0],
      ubicacion: (zona + (texto ? ' | ' + texto : '')).slice(0, 100)
    });
  }, true);
})();
</script>
""".replace("__GA__", GA_ID)

def whatsapp_button():
    if WHATSAPP:
        return (f'<a class="btn btn--wa" href="{wa_link()}" target="_blank" rel="noopener">'
                'Escribir por WhatsApp</a>')
    return '<span class="btn btn--wa btn--off" aria-disabled="true">WhatsApp (número pendiente)</span>'


def whatsapp_footer():
    if WHATSAPP:
        return f'<a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp</a>'
    return ""


def faq_html(items=None):
    return "\n".join(
        f"        <details>\n          <summary>{e(q)}</summary>\n          <p>{e(a)}</p>\n        </details>"
        for q, a in (items or FAQ))


def fecha_larga(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def minutos_lectura(html_text):
    import re
    palabras = len(re.sub(r"<[^>]+>", " ", html_text).split())
    return max(1, round(palabras / 200))


def articulo_body(a):
    return (SRC / "articulos" / f"{a['slug']}.html").read_text(encoding="utf-8")


def articulos_ordenados():
    return sorted(ARTICULOS, key=lambda a: a["fecha"], reverse=True)


# Industria de cada nota del Hub (campo opcional "industria"; por defecto, automotriz).
HUB_INDUSTRIAS = [("automotriz", "Automotriz y movilidad"), ("empresas", "Empresas y negocios"),
                  ("profesionales", "Profesionales"), ("inmobiliarias", "Inmobiliarias")]
HUB_TEMAS = ["Customer Journey y Ventas", "Tecnología e IA", "Marketing y Contenido", "Gestión y Operaciones"]


def industria_de(a):
    return a.get("industria", "automotriz")


def hub_filters():
    usadas = {industria_de(a) for a in ARTICULOS}
    temas = {a["categoria"] for a in ARTICULOS}
    ind = "".join(f'<button type="button" class="chip" data-f="ind" data-v="{k}">{e(v)}</button>'
                  for k, v in HUB_INDUSTRIAS if k in usadas)
    tem = "".join(f'<button type="button" class="chip" data-f="tema" data-v="{e(t)}">{e(t)}</button>'
                  for t in HUB_TEMAS if t in temas)
    return f"""      <div class="hub-filters" aria-label="Industria">
        <span class="hub-filters__label">Industria</span>
        <button type="button" class="chip chip--on" data-f="ind" data-v="">Todas</button>{ind}
      </div>
      <div class="hub-filters" aria-label="Tema">
        <span class="hub-filters__label">Tema</span>
        <button type="button" class="chip chip--on" data-f="tema" data-v="">Todos</button>{tem}
      </div>
      <p class="hub-empty" hidden>Todavía no hay notas con esta combinación. Prueba con otra industria o tema.</p>"""


def hub_home():
    generales = [a for a in articulos_ordenados() if industria_de(a) != "automotriz"]
    if generales:
        return '      <div class="topics">\n' + hub_cards(3, generales) + '\n      </div>'
    return ""


def debate_link(comunidad):
    if COMUNIDAD_URL:
        url = COMUNIDAD_URL.rstrip("/") + (f"/{comunidad}" if comunidad else "")
        return (f'<a class="topic__debate" href="{url}" target="_blank" rel="noopener">'
                "Sumarme al debate en la Comunidad</a>")
    return '<span class="topic__debate topic__debate--off">Debate en la Comunidad Umarti</span>'


def debate_boton(comunidad):
    if COMUNIDAD_URL:
        url = COMUNIDAD_URL.rstrip("/") + (f"/{comunidad}" if comunidad else "")
        return f'<a class="btn btn--ghost" href="{url}" target="_blank" rel="noopener">Sumarme al debate</a>'
    return '<span class="btn btn--off" aria-disabled="true">Comunidad (próximamente)</span>'


def hub_cards(n=None, lista=None):
    out = []
    for a in (lista if lista is not None else articulos_ordenados()):
        mins = minutos_lectura(articulo_body(a))
        ind = dict(HUB_INDUSTRIAS).get(industria_de(a), "")
        out.append(f"""        <article class="topic topic--post" data-ind="{industria_de(a)}" data-tema="{e(a['categoria'])}">
          <a class="topic__img" href="/hub/{a['slug']}/" tabindex="-1" aria-hidden="true">
            <picture><source srcset="/assets/img/hub/{a['imagen']}.webp?v={img_v(a['imagen'])}" type="image/webp"><img src="/assets/img/hub/{a['imagen']}.jpg?v={img_v(a['imagen'])}" alt="" width="1600" height="368" loading="lazy"></picture>
          </a>
          <p class="topic__cat">{e(ind)} · {e(a['categoria'])}</p>
          <h3><a href="/hub/{a['slug']}/">{e(a['titulo'])}</a></h3>
          <p>{e(a['resumen'])}</p>
          <div class="topic__foot">
            <span class="badge badge--on">{mins} min de lectura</span>
            <a class="topic__debate" href="/hub/{a['slug']}/">Leer nota</a>
          </div>
        </article>""")
    for cat, title, summary, comunidad in []:  # temas "Próximamente" retirados
        out.append(f"""        <article class="topic">
          <p class="topic__cat">{e(cat)}</p>
          <h3>{e(title)}</h3>
          <p>{e(summary)}</p>
          <div class="topic__foot">
            <span class="badge">Próximamente</span>
            {debate_link(comunidad)}
          </div>
        </article>""")
    return "\n".join(out[:n] if n else out)


def crumbs(page):
    items = [("Inicio", "/")]
    if page.get("parent"):
        name, url = PARENTS[page["parent"]]
        items.append((name, url))
    items.append((page.get("crumb", page["h1"]), page["path"]))
    return items


def head_logo(page):
    src = page.get("head_logo")
    if not src:
        return ""
    if "ecosistema" in src:
        import hashlib
        v = hashlib.md5((ROOT / src.lstrip("/")).with_suffix(".png").read_bytes()).hexdigest()[:8]
        return (f'      <picture class="page-head__logo page-head__logo--eco"><source srcset="{src}.webp?v={v}" type="image/webp">'
                f'<img src="{src}.png?v={v}" alt="Umarti Digital Ecosistema Digital" width="900" height="191"></picture>\n')
    return (f'      <picture class="page-head__logo"><source srcset="{src}.webp" type="image/webp">'
            f'<img src="{src}.png" alt="Umarti Digital Profesionales" width="300" height="102"></picture>\n')


def page_header(page):
    parts = []
    items = crumbs(page)
    for i, (name, url) in enumerate(items):
        last = i == len(items) - 1
        if last or url is None:
            attr = ' aria-current="page"' if last else ""
            parts.append(f"<span{attr}>{e(name)}</span>")
        else:
            parts.append(f'<a href="{url}">{e(name)}</a>')
    trail = ' <span class="crumbs__sep" aria-hidden="true">/</span> '.join(parts)
    bg = page.get("hero_bg")
    cls = ' page-head--img' if bg else ''
    if page.get("head_logo", "").endswith("ecosistema-dark") or page.get("eco_head"):
        cls += ' page-head--eco'
    style = f' style="--hero-bg:url({bg})"' if bg else ''
    fig = page.get("hero_img")
    if fig:
        import hashlib
        src, w, h, alt = fig
        v = hashlib.md5((ROOT / src.lstrip("/")).with_suffix(".jpg").read_bytes()).hexdigest()[:8]
        cls += ' page-head--split'
        return f"""  <section class="page-head{cls}"{style}>
    <div class="wrap page-head__split">
      <div>
      <nav class="crumbs" aria-label="Ruta">{trail}</nav>
{head_logo(page)}      <h1>{e(page["h1"])}</h1>
      <p class="page-head__lead">{e(page["lead"])}</p>{page.get("hero_actions", "")}
      </div>
      <picture class="page-head__fig"><source srcset="{src}.webp?v={v}" type="image/webp"><img src="{src}.jpg?v={v}" alt="{e(alt)}" width="{w}" height="{h}" fetchpriority="high"></picture>
    </div>
  </section>"""
    return f"""  <section class="page-head{cls}"{style}>
    <div class="wrap">
      <nav class="crumbs" aria-label="Ruta">{trail}</nav>
{head_logo(page)}      <h1>{e(page["h1"])}</h1>
      <p class="page-head__lead">{e(page["lead"])}</p>
    </div>
  </section>"""


def cta_band(oferta=None):
    wa = ""
    if WHATSAPP:
        wa = f'<a class="link" href="{wa_link()}" target="_blank" rel="noopener">o escríbeme por WhatsApp</a>'
    if oferta:
        o = OFERTAS[oferta]
        titulo, texto, url, label = f"Empieza por el {o['nombre'][0].lower() + o['nombre'][1:]}" if o['nombre'].startswith("Diagnóstico") else o['nombre'], o['texto'], o['url'], "Ver la oferta"
    else:
        titulo, texto, url, label = "¿Por dónde empezar?", "Un primer paso concreto, con alcance y entregable definidos, según tu tipo de empresa.", "/diagnostico/", "Ver por dónde empezar"
    return f"""  <section class="cta-band">
    <div class="wrap cta-band__inner">
      <div>
        <h2>{e(titulo)}</h2>
        <p>{e(texto)}</p>
      </div>
      <div class="cta-band__actions">
        <a href="{url}" class="btn">{e(label)}</a>
        {wa}
      </div>
    </div>
  </section>"""


def placeholder(page):
    return f"""{page_header(page)}

  <section class="section section--tight">
    <div class="wrap">
      <div class="wip">
        <p class="eyebrow eyebrow--dark">En preparación</p>
        <p>Estoy escribiendo esta página. Mientras tanto, puedes ver <a href="/servicios/">todos los servicios</a> o <a href="/contacto/">agendar una llamada</a>.</p>
      </div>
    </div>
  </section>

{cta_band()}"""


# ---------------------------------------------------------------------------
# Datos estructurados
# ---------------------------------------------------------------------------
def org_ld():
    data = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": f"{BASE}/#organizacion",
        "name": "Umarti Digital",
        "url": f"{BASE}/",
        "logo": f"{BASE}/assets/img/umarti-logo.png",
        "image": f"{BASE}/assets/img/umarti-logo.png",
        "email": EMAIL,
        "description": "Consultoría de evolución digital para empresas: optimización de procesos, automatización con IA, integración tecnológica, generación de demanda y partners especializados.",
        "areaServed": ["MX", "AR", "Latinoamérica", "ES"],
        "knowsAbout": ["Consultoría automotriz", "Bienes raíces", "Transformación digital", "Automatización de procesos",
                       "Agentes conversacionales con IA", "CRM para concesionarios", "Generación de leads"],
        "address": [
            {"@type": "PostalAddress", "addressLocality": "Querétaro", "addressRegion": "Querétaro", "addressCountry": "MX"},
            {"@type": "PostalAddress", "addressLocality": "Ciudad de Buenos Aires", "addressCountry": "AR"},
        ],
        "founder": {"@type": "Person", "name": "Marcelo"},
        "sameAs": [
            "https://www.linkedin.com/company/umarti-digital/",
            "https://www.facebook.com/umartidigital/",
            "https://www.instagram.com/umartidigital/",
        ],
    }
    if WHATSAPP:
        data["telephone"] = f"+{WHATSAPP}"
    return data


def breadcrumb_ld(page):
    items = [(n, u) for n, u in crumbs(page) if u]
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{BASE}{u}"}
            for i, (n, u) in enumerate(items)
        ],
    }


def faq_ld(items=None):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in (items or FAQ)
        ],
    }


def service_ld(page):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": page.get("crumb", page["h1"]),
        "description": page["description"],
        "url": f"{BASE}{page['path']}",
        "serviceType": page.get("crumb", page["h1"]),
        "provider": {"@id": f"{BASE}/#organizacion"},
        "areaServed": ["MX", "AR", "Latinoamérica", "ES"],
        "audience": {"@type": "BusinessAudience", "audienceType": "Empresas automotrices, de movilidad e inmobiliarias"},
    }


def ld_tags(blocks):
    return "".join(
        '<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False) + "</script>\n"
        for b in blocks)


FORM_SCRIPT = """<script>
  (function () {
    var q = new URLSearchParams(location.search);
    var ok = document.getElementById('form-ok'), err = document.getElementById('form-error');
    var demo = q.get('form') === 'demo';
    if (ok && !demo && q.get('enviado') === '1') ok.hidden = false;
    if (err && !demo && q.get('enviado') === '0') err.hidden = false;
    var gate = document.querySelector('.eco-gate');
    if (gate) {
      if ((demo && q.get('enviado') === '1') || /(^|;\\s*)eco_demo=1/.test(document.cookie)) {
        gate.querySelector('.eco-gate__abierto').hidden = false;
        gate.querySelector('.eco-gate__cerrado').hidden = true;
        var img = document.querySelector('[data-demo-link]');
        if (img) { img.href = gate.getAttribute('data-demo'); img.target = '_blank'; img.rel = 'noopener'; }
      } else if (demo && q.get('enviado') === '0') {
        document.getElementById('demo-error').hidden = false;
      }
    }
    var interes = document.getElementById('interes');
    if (interes && q.get('interes')) interes.value = q.get('interes');
  })();
</script>"""


def articulo_page(a):
    return dict(path=f"/hub/{a['slug']}/", file=None, nav="hub", parent="hub",
                title=a["seo_title"], og_title=a["titulo"], description=a["descripcion"],
                h1=a["titulo"], lead="", crumb=a["titulo"], articulo=a)


def articulo_html(a):
    aside_debate = ("""      <aside class="post-debate">
        <div>
          <p class="eyebrow eyebrow--dark">Comunidad Umarti</p>
          <h2>¿Cómo lo ves en tu empresa?</h2>
          <p>Este tema también se debate con colegas de la industria en la Comunidad Umarti.</p>
        </div>
        """ + debate_boton(a['comunidad']) + """
      </aside>
""") if COMUNIDAD_URL else ""
    body = articulo_body(a)
    mins = minutos_lectura(body)
    rels = [SERVICIOS_VIEJOS.get(u, (u, t)) for u, t in a["relacionados"]]
    serv = SERVICIO_TEMA.get(a["categoria"])
    if serv and not any(u.startswith("/servicios/") for u, _ in rels):
        rels.insert(0, serv)
    vistos = set()
    rels = [r for r in rels if not (r[0] in vistos or vistos.add(r[0]))]
    rel = "\n".join(f'        <a href="{u}">{e(t)}</a>' for u, t in rels)
    page = articulo_page(a)
    trail = crumbs(page)
    links = ' <span class="crumbs__sep" aria-hidden="true">/</span> '.join(
        f'<a href="{u}">{e(n)}</a>' for n, u in trail[:-1])
    return f"""  <article class="post">
    <header class="post-head">
      <div class="wrap wrap--post">
        <nav class="crumbs" aria-label="Ruta">{links}</nav>
        <p class="eyebrow">{e(a['categoria'])}</p>
        <h1>{e(a['titulo'])}</h1>
        <p class="post-head__meta">Por <a href="/sobre-umarti/">Marcelo</a> · <time datetime="{a['fecha']}">{fecha_larga(a['fecha'])}</time> · {mins} min de lectura</p>
      </div>
    </header>
    <figure class="post-cover">
      <picture><source srcset="/assets/img/hub/{a['imagen']}.webp?v={img_v(a['imagen'])}" type="image/webp"><img src="/assets/img/hub/{a['imagen']}.jpg?v={img_v(a['imagen'])}" alt="{e(a['imagen_alt'])}" width="1600" height="368" fetchpriority="high"></picture>
    </figure>
    <div class="wrap wrap--post">
      <div class="post-body">
        <p class="post-intro">{e(a['intro'])}</p>
{body}
      </div>

{oferta_nota(a)}
{aside_debate}
      <div class="post-author">
        <picture><source srcset="/assets/img/marcelo.webp" type="image/webp"><img src="/assets/img/marcelo.jpg" alt="" width="72" height="72"></picture>
        <div>
          <p class="post-author__name">Marcelo</p>
          <p>{bio_autor(a)}</p>
        </div>
      </div>

      <nav class="related post-related" aria-label="Relacionado">
        <p class="related__title">Relacionado</p>
{rel}
        <a href="/hub/">Más notas del Hub</a>
      </nav>
    </div>
  </article>
"""


def articulo_ld(a):
    d = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": a["titulo"],
        "description": a["descripcion"],
        "image": f"{BASE}/assets/img/hub/{a['imagen']}.jpg",
        "datePublished": a["fecha"],
        "dateModified": a.get("modificada", a["fecha"]),
        "inLanguage": "es",
        "articleSection": a["categoria"],
        "mainEntityOfPage": f"{BASE}/hub/{a['slug']}/",
        "author": {"@type": "Person", "name": "Marcelo", "url": f"{BASE}/sobre-umarti/"},
        "publisher": {"@id": f"{BASE}/#organizacion", "@type": "Organization", "name": "Umarti Digital",
                      "logo": {"@type": "ImageObject", "url": f"{BASE}/assets/img/umarti-logo.png"}},
    }
    return d


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------
def render(page, layout, content=None):
    if content is not None:
        pass
    elif page["file"]:
        content = (SRC / "pages" / page["file"]).read_text(encoding="utf-8")
    else:
        content = placeholder(page)

    content = (content
               .replace("{{page_header}}", page_header(page) if page["path"] != "/" else "")
               .replace("{{cta_band}}", cta_band())
               .replace("{{cta_band:auto}}", cta_band("auto"))
           .replace("{{cta_band:inmo}}", cta_band("inmo"))
               .replace("{{ofertas_html}}", ofertas_html())
               .replace("{{faq_html}}", faq_html(PAGE_FAQ.get(page.get("faq"))))
               .replace("{{hub_cards_3}}", hub_cards(3))
               .replace("{{hub_cards_all}}", hub_cards())
               .replace("{{hub_filters}}", hub_filters())
               .replace("{{hub_home}}", hub_home())
               .replace("{{whatsapp_button}}", whatsapp_button())
               .replace("{{email}}", EMAIL))
    # Bloques marcados como Comunidad: se muestran solo cuando hay COMUNIDAD_URL
    content = re.sub(r"<!--comunidad-->(.*?)<!--/comunidad-->", (lambda m: m.group(1)) if COMUNIDAD_URL else "", content, flags=re.S)

    ld = []
    if page.get("articulo"):
        ld.append(articulo_ld(page["articulo"]))
    if page["path"] in ("/", "/contacto/", "/sobre-umarti/"):
        ld.append(org_ld())
    if page["path"] == "/":
        ld.append(faq_ld())
    else:
        ld.append(breadcrumb_ld(page))
    if page.get("parent") == "servicios":
        ld.append(service_ld(page))
    if page.get("faq"):
        ld.append(faq_ld(PAGE_FAQ[page["faq"]]))

    nav = page.get("nav", "")
    cur = ' aria-current="page"'
    out = (layout
           .replace("{{title}}", e(page["title"]))
           .replace("{{og_type}}", "article" if page.get("articulo") else "website")
           .replace("{{og_title}}", e(page.get("og_title", page["title"])))
           .replace("{{description}}", e(page["description"]))
           .replace("{{analytics}}", analytics_tag())
           .replace("{{robots}}", '<meta name="robots" content="noindex, nofollow">\n' if (STAGING or page.get("noindex")) else "")
           .replace("{{url}}", f"{BASE}{page['path']}")
           .replace("{{base}}", BASE)
           .replace("{{version}}", VERSION)
           .replace("{{jsonld}}", ld_tags(ld))
           .replace("{{body_class}}", "page-home" if page["path"] == "/" else ("page-post" if page.get("articulo") else "page-inner"))
           .replace("{{cur_servicios}}", cur if nav == "servicios" else "")
           .replace("{{cur_industrias}}", cur if nav == "industrias" else "")
           .replace("{{cur_hub}}", cur if nav == "hub" else "")
           .replace("{{cur_sobre}}", cur if nav == "sobre" else "")
           .replace("{{email}}", EMAIL)
           .replace("{{whatsapp_footer}}", whatsapp_footer())
           .replace("{{year}}", str(YEAR))
           .replace("{{scripts}}", FORM_SCRIPT if page.get("form") else "")
           .replace("{{content}}", content))
    for viejo, (nuevo, _) in SERVICIOS_VIEJOS.items():
        if viejo != nuevo:
            out = out.replace(f'href="{viejo}"', f'href="{nuevo}"')
    assert "{{" not in out, f"Marcador sin reemplazar en {page['path']}"
    return out


def main():
    layout = (SRC / "layout.html").read_text(encoding="utf-8")
    for page in PAGES:
        target = ROOT / page["path"].strip("/") / "index.html" if page["path"] != "/" else ROOT / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(page, layout), encoding="utf-8")

    for a in ARTICULOS:
        page = articulo_page(a)
        target = ROOT / "hub" / a["slug"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(page, layout, articulo_html(a)), encoding="utf-8")

    # Redirecciones de las notas del sitio viejo (bloque generado dentro de .htaccess)
    ht = ROOT / ".htaccess"
    txt = ht.read_text(encoding="utf-8")
    ini, fin = "# >>> notas del sitio anterior (generado)", "# <<< notas del sitio anterior"
    bloque = ini + "\n" + "".join(
        f"RewriteRule ^{re.escape(a['old'].strip('/'))}/?$ https://www.umartidigital.com/hub/{a['slug']}/ [R=301,L]\n"
        for a in ARTICULOS if a.get("old")) + fin
    if ini in txt:
        txt = txt[:txt.index(ini)] + bloque + txt[txt.index(fin) + len(fin):]
    else:
        txt = txt.replace("# No exponer archivos", bloque + "\n\n# No exponer archivos", 1)
    ht.write_text(txt, encoding="utf-8")

    # 404
    p404 = dict(path="/404/", nav="", file=None, noindex=True, h1="No encontramos esta página",
                lead="Puede que la dirección haya cambiado con el nuevo sitio.",
                title="Página no encontrada | Umarti Digital", description="Página no encontrada.")
    body = page_header(p404) + """
  <section class="section section--tight"><div class="wrap"><p class="landing-actions"><a class="btn" href="/">Ir al inicio</a> <a class="btn btn--ghost" href="/hub/">Ver el Hub</a> <a class="btn btn--ghost" href="/contacto/">Contacto</a></p></div></section>"""
    (ROOT / "404.html").write_text(render(p404, layout, body), encoding="utf-8")

    today = datetime.date.today().isoformat()
    entradas = [(p["path"], today) for p in PAGES if not p.get("noindex")] + [(f"/hub/{a['slug']}/", a.get("modificada", a["fecha"])) for a in ARTICULOS]
    urls = "\n".join(f"  <url>\n    <loc>{BASE}{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>"
                     for u, d in entradas)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n",
        encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    print(f"OK: {len(PAGES)} páginas + {len(ARTICULOS)} notas + 404, sitemap y robots. STAGING={STAGING}")


if __name__ == "__main__":
    main()
