#!/usr/bin/env python3
"""Builds sepietta.github.io. No dependencies beyond Python 3.

    python3 build.py

Writes five pages in English at the repository root and five in Spanish
under es/. All text lives in this file. Every string that differs between
languages is written as t("English", "Español"), so the two versions sit
next to each other and cannot drift apart.

To add a publication, add an entry to PUBLICATIONS. To add a talk, add a
line to TALKS. Then run the script and commit the result.
"""
import hashlib, os, struct

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://sepietta.github.io/"
EMAIL = "pperez7040@gmail.com"
GITHUB = "https://github.com/Sepietta"
LINKEDIN = "https://www.linkedin.com/in/pedroantonioperezferrer/"
SCHOLAR = "https://scholar.google.com/citations?user=sy2dCVAAAAAJ"
NAME = "Pedro Antonio Pérez-Ferrer"

PAGES = {  # key: (English file, Spanish file)
    "home": ("index.html", "es/index.html"),
    "research": ("research.html", "es/investigacion.html"),
    "pubs": ("publications.html", "es/publicaciones.html"),
    "teaching": ("teaching.html", "es/docencia.html"),
    "cv": ("cv.html", "es/cv.html"),
}

L = "en"  # current language while a page is being rendered


def t(en, es):
    return en if L == "en" else es


def up():
    """Prefix that leads from the current page back to the repository root."""
    return "" if L == "en" else "../"


def asset_version(name):
    """Short fingerprint of a file in assets/, added to its link so browsers
    fetch the new file as soon as it changes instead of using a cached copy."""
    with open(os.path.join(ROOT, "assets", name), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


def copy_mail(cls, label=None):
    """A button that copies the address. It is not a mail link, so it never opens a mail program."""
    done = t("Copied", "Copiado")
    hint = t("Copy the email address", "Copiar la dirección de correo")
    return (f'<button class="{cls} copy-mail" type="button" data-copy="{EMAIL}" data-done="{done}" '
            f'title="{hint}">{label or EMAIL}</button>')


def href(key, lang=None):
    lang = lang or L
    target = PAGES[key][0 if lang == "en" else 1]
    if L == "en":
        return target
    return "../" + target if lang == "en" else target[3:]


def jpeg_size(path):
    with open(path, "rb") as f:
        f.read(2)
        while True:
            marker, = struct.unpack(">H", f.read(2))
            size, = struct.unpack(">H", f.read(2))
            if 0xFFC0 <= marker <= 0xFFCF and marker not in (0xFFC4, 0xFFC8, 0xFFCC):
                f.read(1)
                h, w = struct.unpack(">HH", f.read(4))
                return w, h
            f.read(size - 2)


def img(name, alt, eager=False):
    w, h = jpeg_size(os.path.join(ROOT, "assets", "img", name))
    load = "" if eager else ' loading="lazy" decoding="async"'
    return f'<img src="{up()}assets/img/{name}" width="{w}" height="{h}" alt="{alt}"{load}>'


def figure(name, alt, caption, cls="photo"):
    return f'<figure class="{cls}">{img(name, alt)}<figcaption>{caption}</figcaption></figure>'


# --------------------------------------------------------------------------
# Data shared by several pages
# --------------------------------------------------------------------------

ME = '<span class="me">Pérez-Ferrer PA</span>'

PUBLICATIONS = [
    dict(year="2026",
         authors=f"{ME}, Nishiguchi MK.",
         title="You talking to me? Quorum sensing in symbiotic microbes and their response to environmental variation.",
         where="<em>Microorganisms</em> 14(9):1876.",
         doi="10.3390/microorganisms14091876"),
    dict(year="2025",
         authors=f"{ME}, Ashraf M, Rodrigues M, Troncoso J, Nishiguchi MK.",
         title="Genetic variation in the Atlantic bobtail squid–<em>Vibrio</em> symbiosis from the Galician Rías.",
         where="<em>Molecular Ecology</em> 34(1):e17596.",
         doi="10.1111/mec.17596"),
    dict(year="2024",
         authors=f"{ME}.",
         title="Microbial Biogeography.",
         where="Academic Press.",
         doi=""),
    dict(year="2023",
         authors=f"Baden T, Briseño J, Coffing G, Cohen-Bodénès S, … {ME}, et al.",
         title="Cephalopod-omics: emerging fields and technologies in cephalopod biology.",
         where="<em>Integrative and Comparative Biology</em> 63(6):1226–1239.",
         doi="10.1093/icb/icad087"),
    dict(year="2022",
         authors='Rodrigues AMS, Lami R, Escoubeyrou K, Intertaglia L, Mazurek C, Doberva M, <span class="me">Pérez-Ferrer P</span>, Stien D.',
         title="Straightforward N-acyl homoserine lactone discovery and annotation by LC–MS/MS-based molecular networking.",
         where="<em>Journal of Proteome Research</em> 21(3):635–642.",
         doi="10.1021/acs.jproteome.1c00849"),
    dict(year="2022",
         authors='Reina JC, <span class="me">Pérez P</span>, Llamas I.',
         title="Quorum-quenching strains isolated from the microbiota of sea anemones and holothurians attenuate <em>Vibrio coralliilyticus</em> virulence factors and reduce mortality in <em>Artemia salina</em>.",
         where="<em>Microorganisms</em> 10(3):631.",
         doi="10.3390/microorganisms10030631"),
]

IN_REVIEW = [
    dict(authors=f"{ME}, Chillón-Pino D, Visitación J, Nishiguchi MK.",
         title="<em>Aliivibrio valkyriae</em> sp. nov. and <em>Aliivibrio boletzkyi</em> sp. nov., two new symbiotic species found in the light organ of <em>Sepiola atlantica</em>.",
         where="<em>International Journal of Systematic and Evolutionary Microbiology</em>."),
]

# (year, meeting, place, kind, award) with kind "talk" or "poster".
# meeting and place may be an (English, Spanish) pair.
TALKS = [
    ("2025", "Molecular Investigation of Microbe-Host Interaction XXXVII", "Madison, WI", "poster", ""),
    ("2024", "Inclusive Excellence Symposium", "Merced, CA", "poster", ""),
    ("2024", "DOE JGI Annual Genomics of Energy and Environment Meeting", "Walnut Creek, CA", "poster", ""),
    ("2024", "Quantitative and Systems Biology Retreat", "Merced, CA", "poster", "Best Communication Award"),
    ("2024", "CalTeach Summer Research Institute", "Berkeley, CA", "poster", ""),
    ("2023", "Quantitative and Systems Biology Retreat", "Merced, CA", "poster", ""),
    ("2023", "Squid-Vibrio Meeting", "Merced, CA", "talk", ""),
    ("2023", "Yosemite Symbiosis Workshop", "Wawona, CA", "talk", ""),
    ("2023", "Society for Integrative and Comparative Biology", "Austin, TX", "talk", ""),
    ("2022", "Yosemite Symbiosis Workshop", "Wawona, CA", "poster", ""),
    ("2022", "Cephalopod International Advisory Council", "Sesimbra, Portugal", "poster", ""),
    ("2019", ("National Meeting of the Spanish Society for Microbiology", "Congreso Nacional de la Sociedad Española de Microbiología"), ("Málaga, Spain", "Málaga"), "poster", ""),
]


def ref_item(p, year=None):
    doi = ""
    if p.get("doi"):
        doi = f' <span class="doi"><a href="https://doi.org/{p["doi"]}">doi.org/{p["doi"]}</a></span>'
    return (f'<li><span class="yr">{year or p["year"]}</span><p>{p["authors"]} '
            f'<span class="title">{p["title"]}</span> <span class="where">{p["where"]}</span>{doi}</p></li>')


def review_item(p):
    return ref_item(p, year=t("In review", "En revisión")).replace('class="yr"', 'class="yr" style="font-size:.9rem"')


# --------------------------------------------------------------------------
# Page shell
# --------------------------------------------------------------------------

def shell(key, title, description, body):
    nav = [("research", t("Research", "Investigación")),
           ("pubs", t("Publications", "Publicaciones")),
           ("teaching", t("Teaching", "Docencia")),
           ("cv", "CV")]
    current = ' aria-current="page"'
    links = "".join(
        f'<a href="{href(k)}"{current if k == key else ""}>{label}</a>' for k, label in nav)
    other = "es" if L == "en" else "en"
    other_label = "Español" if L == "en" else "English"
    en_url, es_url = BASE + PAGES[key][0].replace("index.html", ""), BASE + PAGES[key][1].replace("index.html", "")
    canonical = en_url if L == "en" else es_url
    return f"""<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="es" href="{es_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}assets/img/share.jpg">
<meta property="og:locale" content="{t('en_US', 'es_ES')}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up()}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{up()}assets/fonts/besley-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up()}assets/style.css?v={asset_version('style.css')}">
</head>
<body>
<a class="skip" href="#main">{t('Skip to content', 'Saltar al contenido')}</a>
<header class="site-head"><div class="wrap">
<a class="site-name" href="{href('home')}">{NAME}</a>
<nav class="site-nav" aria-label="{t('Main', 'Principal')}">{links}<a class="lang" href="{href(key, other)}" lang="{other}" hreflang="{other}">{other_label}</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-foot"><div class="wrap">
<div><div class="who">{NAME}, Ph.D.</div>{copy_mail('mail linklike')}</div>
<ul><li><a href="{GITHUB}">GitHub</a></li><li><a href="{SCHOLAR}">Google Scholar</a></li><li><a href="{LINKEDIN}">LinkedIn</a></li></ul>
<p class="fine">© 2026 {NAME}. {t('Figures from published articles are credited in their captions.', 'Las figuras de artículos publicados llevan su referencia en el pie.')}</p>
</div></footer>
<script src="{up()}assets/site.js?v={asset_version('site.js')}" defer></script>
</body>
</html>
"""


def band(heading, body, ident=""):
    i = f' id="{ident}"' if ident else ""
    return f'<section class="band"{i}><div class="wrap"><h2>{heading}</h2><div class="body">{body}</div></div></section>\n'


# --------------------------------------------------------------------------
# Home
# --------------------------------------------------------------------------

def home():
    hero = f"""<section class="hero"><div class="wrap">
<div>
<h1>{t('I study how closely related bacteria share one organ of a squid.',
       'Estudio cómo bacterias muy cercanas comparten un mismo órgano de un calamar.')}</h1>
<p class="lede">{t(
 'The light organ of <em>Sepiola</em> bobtail squids is colonized by several species of bioluminescent <em>Aliivibrio</em> at the same time. I collect the animals by diving, sequence the genomes of their bacteria, and measure the chemical signals those bacteria use to coordinate with each other.',
 'El órgano luminoso de las sepiolas (<em>Sepiola</em>) está colonizado por varias especies de <em>Aliivibrio</em> bioluminiscentes a la vez. Recojo los animales buceando, secuencio los genomas de sus bacterias y mido las señales químicas con las que esas bacterias se coordinan.')}</p>
<p class="status">{t(
 'I defended my Ph.D. in Quantitative and Systems Biology at the University of California, Merced, on December 4, 2026. I am looking for postdoctoral and scientist positions in the San Francisco Bay Area.',
 'Defendí mi tesis doctoral en Quantitative and Systems Biology en la University of California, Merced, el 4 de diciembre de 2026. Busco un puesto posdoctoral o de científico en la Bahía de San Francisco.')}</p>
<div class="actions">{copy_mail('btn', t('Copy email', 'Copiar correo'))}<span class="mail-text">{EMAIL}</span><a href="{href('cv')}">CV</a><a href="{GITHUB}">GitHub</a><a href="{SCHOLAR}">Google Scholar</a><a href="{LINKEDIN}">LinkedIn</a></div>
</div>
<figure class="porthole">
<div class="lens"><video autoplay muted loop playsinline preload="metadata" poster="{up()}assets/img/sepiola-poster.jpg" width="480" height="480" aria-label="{t('A bobtail squid swimming in a collection container, seen from above', 'Una sepiola nadando en un recipiente de muestreo, vista desde arriba')}"><source src="{up()}assets/video/sepiola.mp4" type="video/mp4"></video></div>
<figcaption>{t('A bobtail squid after a collection dive. Ría de Vigo, June 2021.',
               'Una sepiola después de una inmersión de muestreo. Ría de Vigo, junio de 2021.')}</figcaption>
</figure>
</div></section>
"""

    research = band(t("Research", "Investigación"), f"""<div class="split">
<div>
<ul class="lines">
<li><h3>{t('Field collection and population genetics', 'Muestreo y genética de poblaciones')}</h3>
<p>{t('I collected the squids by diving in the Ría de Vigo and in the Mediterranean. My population-genetic study of the squid and its symbionts in the Galician Rías was published in <em>Molecular Ecology</em> in 2025.',
      'Recogí las sepiolas buceando en la Ría de Vigo y en el Mediterráneo. Mi estudio de genética de poblaciones de la sepiola y sus simbiontes en las Rías Gallegas se publicó en <em>Molecular Ecology</em> en 2025.')}</p></li>
<li><h3>{t('Fourteen genomes and two new species', 'Catorce genomas y dos especies nuevas')}</h3>
<p>{t('I sequenced, assembled, and annotated fourteen bacterial genomes and wrote the Nextflow workflow behind the description of <em>Aliivibrio valkyriae</em> sp. nov. and <em>Aliivibrio boletzkyi</em> sp. nov. The manuscript is in review.',
      'Secuencié, ensamblé y anoté catorce genomas bacterianos y escribí el workflow de Nextflow que sustenta la descripción de <em>Aliivibrio valkyriae</em> sp. nov. y <em>Aliivibrio boletzkyi</em> sp. nov. El manuscrito está en revisión.')}</p></li>
<li><h3>{t('Quorum-sensing chemistry', 'Química del quorum sensing')}</h3>
<p>{t('I quantified acyl-homoserine lactones in 36 strains over 24 hours by HPLC-MS/MS to compare the signals produced by species that share one organ.',
      'Cuantifiqué acil-homoserina lactonas en 36 cepas a lo largo de 24 horas por HPLC-MS/MS para comparar las señales que producen especies que comparten un mismo órgano.')}</p></li>
</ul>
<p class="more"><a href="{href('research')}">{t('Read more about the research', 'Más sobre la investigación')}</a></p>
</div>
{figure('plate-round.jpg',
        t('A Petri dish with bacterial colonies held up against a window, with the sea behind it', 'Una placa de Petri con colonias bacterianas sostenida frente a una ventana, con el mar al fondo'),
        t('A <em>Vibrio</em> dilution plate with the sea behind the laboratory window. July 2021.',
          'Una placa de dilución de <em>Vibrio</em> con el mar tras la ventana del laboratorio. Julio de 2021.'),
        'round')}
</div>""")

    pubs = band(t("Publications", "Publicaciones"),
                '<ul class="refs">' + review_item(IN_REVIEW[0]) + ref_item(PUBLICATIONS[0]) + ref_item(PUBLICATIONS[1]) + '</ul>'
                + f'<p class="more"><a href="{href("pubs")}">{t("Complete list of publications", "Lista completa de publicaciones")}</a></p>')

    teaching = band(t("Teaching and outreach", "Docencia y divulgación"), f"""<div class="split wide-media">
<div>
<p>{t('I was a teaching assistant at UC Merced for five years. For five semesters I ran BIO 120L, the upper-division General Microbiology laboratory, as a research group in which each student isolated a soil bacterium and identified it by sequencing its 16S rRNA gene.',
      'Fui profesor ayudante (TA) en UC Merced durante cinco años. Durante cinco semestres llevé BIO 120L, el laboratorio de Microbiología General de nivel avanzado, como un grupo de investigación en el que cada estudiante aislaba una bacteria del suelo y la identificaba secuenciando su gen 16S rRNA.')}</p>
<p>{t('I have supervised seven undergraduates in independent projects and mentored five student teams in the NIH U-RISE program. In 2024 I presented my poster at the Inclusive Excellence Symposium in Spanish to families from the Central Valley.',
      'He supervisado a siete estudiantes de grado en proyectos independientes y he sido mentor de cinco equipos de estudiantes en el programa NIH U-RISE. En 2024 presenté mi póster del Inclusive Excellence Symposium en español a familias del Valle Central.')}</p>
<p class="more"><a href="{href('teaching')}">{t('More about teaching and outreach', 'Más sobre docencia y divulgación')}</a></p>
</div>
{figure('dissection.jpg',
        t('Pedro and a colleague guide children through a squid dissection at an outreach table', 'Pedro y una compañera guían a unos niños en la disección de un calamar en una mesa de divulgación'),
        t('Squid dissection at Science Day, CSU Stanislaus. March 2023.', 'Disección de calamar en el Science Day de CSU Stanislaus. Marzo de 2023.'))}
</div>""")

    about_en = ('<p>I grew up in rural Andalusia, in southern Spain, in a family that worked the olive harvest. All of my education, from preschool through the Ph.D., was in public schools and public universities.</p>'
                '<p>I studied biology at the Universidad de Málaga and microbiology at the Universidad de Granada. In 2019 I joined a Sorbonne Université and CNRS laboratory in Banyuls-sur-Mer, on the French Mediterranean coast. There I met Michele Nishiguchi, who offered me a place in her laboratory, and in 2021 I started my Ph.D. at UC Merced, in California&rsquo;s Central Valley.</p>')
    about_es = ('<p>Soy de una zona rural de Andalucía. Mi familia trabajaba en la cosecha de la aceituna. Toda mi formación, desde infantil hasta el doctorado, ha sido en centros públicos.</p>'
                '<p>Estudié Biología en la Universidad de Málaga y un máster de Microbiología en la Universidad de Granada. En 2019 hice una estancia en un laboratorio de Sorbonne Université y el CNRS en Banyuls-sur-Mer, en la costa mediterránea francesa. Allí conocí a Michele Nishiguchi, que me ofreció hacer el doctorado en su laboratorio, y en 2021 empecé en UC Merced, en el Valle Central de California.</p>')
    lands = [("land-olives.jpg", t("Olive groves in Andalusia", "Olivar en Andalucía"), t("Olive groves. Andalusia, Spain.", "Olivar. Andalucía.")),
             ("land-vines.jpg", t("Vineyards above the Mediterranean on the Côte Vermeille", "Viñedos sobre el Mediterráneo en la Côte Vermeille"), t("Vineyards. Côte Vermeille, France.", "Viñedos. Côte Vermeille, Francia.")),
             ("land-almonds.jpg", t("Almond orchards in bloom in the Central Valley", "Almendros en flor en el Valle Central"), t("Almond orchards. Central Valley, California.", "Almendros. Valle Central, California."))]
    trio = '<div class="trio">' + "".join(figure(n, a, c, "") for n, a, c in lands) + '</div>'
    about = band(t("Where I come from", "De dónde vengo"), f"""<div class="split media-first">
{figure('portrait.jpg', t('Pedro Antonio Pérez-Ferrer in a laboratory at UC Merced', 'Pedro Antonio Pérez-Ferrer en un laboratorio de UC Merced'),
        t('In the laboratory at UC Merced.', 'En el laboratorio, en UC Merced.'))}
<div>{t(about_en, about_es)}</div>
</div>
{trio}""", "about")

    order = [research, pubs, teaching, about] if L == "en" else [about, teaching, research, pubs]
    return shell("home",
                 t(f"{NAME}, Ph.D. | Squid and bacteria symbiosis, genomics, quorum sensing",
                   f"{NAME}, Ph.D. | Simbiosis entre calamares y bacterias, genómica, quorum sensing"),
                 t("Microbiologist. I study how closely related bioluminescent bacteria colonize the same organ of Sepiola squids, with field collection, genomics, analytical chemistry, and protein biochemistry.",
                   "Microbiólogo. Estudio cómo bacterias bioluminiscentes muy cercanas colonizan el mismo órgano de las sepiolas, con muestreo de campo, genómica, química analítica y bioquímica de proteínas."),
                 hero + "".join(order))


# --------------------------------------------------------------------------
# Research
# --------------------------------------------------------------------------

def research():
    head = f"""<section class="page-head"><div class="wrap">
<h1>{t('Research', 'Investigación')}</h1>
<p class="lead">{t(
 'In the Hawaiian bobtail squid <em>Euprymna scolopes</em>, the light organ is colonized by a single bacterial species. In <em>Sepiola</em>, several closely related <em>Aliivibrio</em> species colonize it together.',
 'En la sepiola hawaiana <em>Euprymna scolopes</em>, el órgano luminoso está colonizado por una sola especie bacteriana. En <em>Sepiola</em> lo colonizan juntas varias especies de <em>Aliivibrio</em> muy cercanas entre sí.')}</p>
<p class="lead">{t(
 'My doctoral work addresses the genomic and molecular basis of that shared colonization. I did it in the laboratory of Michele K. Nishiguchi at UC Merced, with Michael Thompson as co-advisor.',
 'Mi tesis doctoral aborda la base genómica y molecular de esa colonización compartida. La hice en el laboratorio de Michele K. Nishiguchi en UC Merced, con Michael Thompson como codirector.')}</p>
</div></section>
"""
    s1 = band(t("Collecting the animals", "La recogida de los animales"), f"""<div class="split wide-media">
<div>
<p>{t('I collected the squids myself by diving. In Galicia I dove by day at Praia de Areamilla, in the Ría de Vigo, and dug the animals out of the sediment. In the Mediterranean I dove at night, when they are active. I am a CMAS two-star diver.',
      'Recogí yo mismo las sepiolas buceando. En Galicia buceé de día en la Praia de Areamilla, en la Ría de Vigo, y desenterré los animales del sedimento. En el Mediterráneo buceé de noche, cuando están activos. Soy buceador CMAS dos estrellas.')}</p>
<p>{t('I dissected the light organs on site and isolated and cultured the symbionts from the tissue. Specimens I collected were sequenced by the Wellcome Sanger Institute for the Aquatic Symbiosis Genomics project, and I am named as collector on the <em>Sepiola atlantica</em> reference genome (GCA_963556195.1).',
      'Disequé los órganos luminosos en el propio lugar de muestreo y aislé y cultivé los simbiontes a partir del tejido. El Wellcome Sanger Institute secuenció ejemplares que recogí yo para el proyecto Aquatic Symbiosis Genomics, y figuro como recolector en el genoma de referencia de <em>Sepiola atlantica</em> (GCA_963556195.1).')}</p>
{figure('bench.jpg',
        t('A laboratory bench facing the sea, with seawater containers, flasks, and stacks of Petri dishes', 'Una mesa de laboratorio frente al mar, con recipientes de agua de mar, matraces y pilas de placas de Petri'),
        t('The bench during the 2021 sampling in Galicia, with the first plates.', 'La mesa de trabajo durante el muestreo de 2021 en Galicia, con las primeras placas.'))}
</div>
{figure('diving.jpg',
        t('Pedro in a wetsuit on a boat, checking a regulator hose with another diver', 'Pedro con traje de neopreno en una barca, revisando un regulador con otro buceador'),
        t('Checking a regulator before a dive.', 'Revisando un regulador antes de una inmersión.'))}
</div>""")

    s2 = band(t("Population genetics in the Galician Rías", "Genética de poblaciones en las Rías Gallegas"), f"""
<p>{t('With host and symbiont samples from the Galician Rías, on the northwest coast of Spain, I analyzed the genetic structure of <em>Sepiola atlantica</em> and of its <em>Vibrio</em> symbionts with haplotype networks and AMOVA.',
      'Con muestras de hospedador y simbionte de las Rías Gallegas analicé la estructura genética de <em>Sepiola atlantica</em> y de sus simbiontes <em>Vibrio</em> mediante redes de haplotipos y AMOVA.')}</p>
<p>{t('The squid populations showed little genetic variation among rías. The symbiont populations showed genetic structure, which points to the hydrology of the rías as the factor that shapes the distribution of the bacteria.',
      'Las poblaciones de sepiola mostraron poca variación genética entre rías. Las poblaciones de simbiontes sí mostraron estructura genética, lo que apunta a la hidrología de las rías como el factor que determina la distribución de las bacterias.')}
<a href="https://doi.org/10.1111/mec.17596">{t('Read the article in <em>Molecular Ecology</em>', 'Leer el artículo en <em>Molecular Ecology</em>')}</a>.</p>
{figure('fig-rias-map.jpg',
        t('Map of the northwest coast of the Iberian Peninsula with five sampling sites marked: Ferrol, Corcubión, Arousa, Aldán, and Vigo', 'Mapa de la costa noroeste de la península ibérica con cinco puntos de muestreo: Ferrol, Corcubión, Arousa, Aldán y Vigo'),
        t('Sampling locations in the five Galician Rías. Figure 1 of Pérez-Ferrer et al. (2025), <em>Molecular Ecology</em> 34:e17596, reproduced unmodified under its CC BY-NC-ND license.',
          'Puntos de muestreo en las cinco Rías Gallegas. Figura 1 de Pérez-Ferrer et al. (2025), <em>Molecular Ecology</em> 34:e17596, reproducida sin modificar bajo su licencia CC BY-NC-ND.'),
        'paper')}""")

    s3 = band(t("Fourteen genomes and two new species", "Catorce genomas y dos especies nuevas"), f"""<div class="split">
<div>
<p>{t('I sequenced, assembled, and annotated fourteen bacterial genomes. Six are reference-quality assemblies built from PacBio HiFi reads with Flye. The other eight are hybrid assemblies from Oxford Nanopore and Illumina data.',
      'Secuencié, ensamblé y anoté catorce genomas bacterianos. Seis son ensamblajes de calidad de referencia hechos con lecturas PacBio HiFi y Flye. Los otros ocho son ensamblajes híbridos de datos de Oxford Nanopore e Illumina.')}</p>
<p>{t('I wrote the complete Nextflow workflow, from raw reads to annotation and phylogenomic placement, that supports the description of two new species isolated from the light organ of <em>Sepiola atlantica</em>. They are <em>Aliivibrio valkyriae</em> sp. nov., with type strain SAT138<sup>T</sup>, and <em>Aliivibrio boletzkyi</em> sp. nov., with type strain SAT108<sup>T</sup>. The manuscript is in review at the <em>International Journal of Systematic and Evolutionary Microbiology</em>.',
      'Escribí el workflow completo de Nextflow, de las lecturas crudas a la anotación y la ubicación filogenómica, que sustenta la descripción de dos especies nuevas aisladas del órgano luminoso de <em>Sepiola atlantica</em>. Son <em>Aliivibrio valkyriae</em> sp. nov., con cepa tipo SAT138<sup>T</sup>, y <em>Aliivibrio boletzkyi</em> sp. nov., con cepa tipo SAT108<sup>T</sup>. El manuscrito está en revisión en el <em>International Journal of Systematic and Evolutionary Microbiology</em>.')}</p>
<p>{t('For comparative genomics and pangenomics I use anvi&rsquo;o, with KEGG and KOfam for pathways and antiSMASH for biosynthetic gene clusters. By scanning all six reading frames with HMM profiles (HMMER, Pfam), I found that Bakta and Prokka both missed the start of a quorum-sensing synthase gene by 264 bp.',
      'Para la genómica comparada y la pangenómica uso anvi&rsquo;o, con KEGG y KOfam para las rutas y antiSMASH para los clusters biosintéticos. Al escanear los seis marcos de lectura con perfiles HMM (HMMER, Pfam) vi que Bakta y Prokka fallaban ambos el inicio de un gen de sintasa de quorum sensing por 264 pb.')}</p>
</div>
{figure('plate.jpg',
        t('A gloved hand holds a Petri dish labeled Vibrio 9 against a window, with the sea behind', 'Una mano enguantada sostiene una placa de Petri rotulada Vibrio 9 frente a una ventana, con el mar al fondo'),
        t('A <em>Vibrio</em> dilution plate. July 2021.', 'Una placa de dilución de <em>Vibrio</em>. Julio de 2021.'))}
</div>""")

    s4 = band(t("Quorum-sensing signals", "Señales de quorum sensing"), f"""
<p>{t('Quorum sensing is the mechanism by which bacteria coordinate gene expression with their population density through signal molecules. In this system the signals are acyl-homoserine lactones (AHLs).',
      'El quorum sensing es el mecanismo por el que las bacterias coordinan la expresión génica con su densidad de población mediante moléculas señal. En este sistema las señales son acil-homoserina lactonas (AHL).')}</p>
<p>{t('I quantified AHLs in 36 strains over 24 hours by HPLC-MS/MS. I study the <em>ainS</em>/<em>ainR</em> locus to understand how species that share one organ produce chemically distinct signals.',
      'Cuantifiqué AHL en 36 cepas a lo largo de 24 horas por HPLC-MS/MS. Estudio el locus <em>ainS</em>/<em>ainR</em> para entender cómo especies que comparten un mismo órgano producen señales químicamente distintas.')}</p>
<p>{t('A review of how the environment modulates quorum sensing in symbiotic bacteria, written with Michele Nishiguchi, was published in <em>Microorganisms</em> in 2026.',
      'En 2026 se publicó en <em>Microorganisms</em> una revisión, escrita con Michele Nishiguchi, sobre cómo el ambiente modula el quorum sensing en bacterias simbiontes.')}
<a href="https://doi.org/10.3390/microorganisms14091876">{t('Read the review', 'Leer la revisión')}</a>.</p>
{figure('fig-qs-lifecycle.jpg',
        t('Diagram of a bacterial cell producing, releasing, and detecting four kinds of quorum-sensing signals, and of the environmental factors that reduce the signal outside the cell', 'Esquema de una célula bacteriana que produce, libera y detecta cuatro tipos de señales de quorum sensing, y de los factores ambientales que reducen la señal fuera de la célula'),
        t('Life cycle of quorum-sensing signals from production to detection, and the environmental factors that reduce the extracellular signal pool. Figure 1 of Pérez-Ferrer and Nishiguchi (2026), <em>Microorganisms</em> 14:1876, CC BY.',
          'Ciclo de las señales de quorum sensing desde su producción hasta su detección, y factores ambientales que reducen la señal extracelular. Figura 1 de Pérez-Ferrer y Nishiguchi (2026), <em>Microorganisms</em> 14:1876, CC BY.'),
        'paper')}""")

    s5 = band(t("LuxR regulators", "Reguladores LuxR"), f"""
<p>{t('LuxR-type regulators are the transcription factors that detect AHLs and activate the response. The ones I work with are hard to express. I purify them by refolding from inclusion bodies and ÄKTA FPLC, and characterize them by EMSA and BLI.',
      'Los reguladores de tipo LuxR son los factores de transcripción que detectan las AHL y activan la respuesta. Los que yo estudio son difíciles de expresar. Los purifico mediante replegamiento a partir de cuerpos de inclusión y ÄKTA FPLC, y los caracterizo por EMSA y BLI.')}</p>
<p>{t('I learned protein biochemistry during the Ph.D., with no previous training in it.',
      'Aprendí bioquímica de proteínas durante el doctorado, sin formación previa en ese campo.')}</p>
{figure('fig-luxr-receptors.jpg',
        t('Diagram of acyl-homoserine lactone signals crossing the bacterial envelope and binding cytosolic receptors such as LuxR, SdiA, TraR, RhlR, LasR, and VqmA, with the response each one activates', 'Esquema de señales de acil-homoserina lactona que atraviesan la envoltura bacteriana y se unen a receptores citosólicos como LuxR, SdiA, TraR, RhlR, LasR y VqmA, con la respuesta que activa cada uno'),
        t('Cytosolic LuxR-type and related quorum-sensing receptors in Gram-negative bacteria, with their signals and the responses they activate. Figure 2 of Pérez-Ferrer and Nishiguchi (2026), <em>Microorganisms</em> 14:1876, CC BY.',
          'Receptores citosólicos de quorum sensing de tipo LuxR y afines en bacterias gramnegativas, con sus señales y las respuestas que activan. Figura 2 de Pérez-Ferrer y Nishiguchi (2026), <em>Microorganisms</em> 14:1876, CC BY.'),
        'paper')}""")

    s6 = band(t("Fungal mitochondrial genomes at the DOE Joint Genome Institute", "Genomas mitocondriales de hongos en el DOE Joint Genome Institute"), f"""
<p>{t('In the summer of 2024 I was an intern in the Fungal and Algal Program of the DOE Joint Genome Institute, at Berkeley Lab. The annotation of about 600 fungal mitochondrial genomes had failed.',
      'En el verano de 2024 hice unas prácticas en el Fungal and Algal Program del DOE Joint Genome Institute, en Berkeley Lab. La anotación de unos 600 genomas mitocondriales de hongos había fallado.')}</p>
<p>{t('I found the cause. The genomes are circular, and gene prediction broke at the point where each circle is cut in the FASTA file. With Python and Bash on NERSC I recovered the annotation of 47% of them.',
      'Encontré la causa. Los genomas son circulares y la predicción génica se rompía en el punto donde se corta el círculo en el archivo FASTA. Con Python y Bash en NERSC recuperé la anotación del 47 % de ellos.')}</p>""")

    s7 = band(t("Earlier work", "Trabajo anterior"), f"""<ul class="refs">
<li><span class="yr">2019</span><p><span class="title">Sorbonne Université / CNRS, Banyuls-sur-Mer.</span> {t(
 'New AHLs in the <em>Roseobacter</em> clade, found by LC-MS/MS with MZmine and GNPS molecular networking.',
 'Nuevas AHL en el clado <em>Roseobacter</em>, encontradas por LC-MS/MS con MZmine y redes moleculares de GNPS.')}
 <a href="https://doi.org/10.1021/acs.jproteome.1c00849">Rodrigues et al. (2022)</a>.</p></li>
<li><span class="yr">2018–19</span><p><span class="title">Universidad de Granada.</span> {t(
 'Quorum-quenching bacteria that reduced virulence factors in <em>Pseudomonas aeruginosa</em> PAO1 and <em>Vibrio coralliilyticus</em>.',
 'Bacterias con actividad quorum quenching que reducían factores de virulencia en <em>Pseudomonas aeruginosa</em> PAO1 y <em>Vibrio coralliilyticus</em>.')}
 <a href="https://doi.org/10.3390/microorganisms10030631">Reina et al. (2022)</a>.</p></li>
<li><span class="yr">2016–18</span><p><span class="title">Universidad de Málaga.</span> {t(
 'Description of new <em>Photobacterium</em> species.', 'Descripción de especies nuevas de <em>Photobacterium</em>.')}</p></li>
</ul>""")

    s8 = band(t("Tools", "Herramientas"), f"""<p>{t(
 'Python, R, Bash, Nextflow, Git, conda, and SLURM on HPC systems (the Pinnacles cluster at UC Merced and NERSC).',
 'Python, R, Bash, Nextflow, Git, conda y SLURM en sistemas de HPC (el cluster Pinnacles de UC Merced y NERSC).')}</p>""")

    return shell("research",
                 t(f"Research | {NAME}", f"Investigación | {NAME}"),
                 t("Genomic and molecular basis of how closely related Aliivibrio species colonize the light organ of Sepiola squids. Field collection, fourteen genomes, two new species, quorum-sensing chemistry.",
                   "Base genómica y molecular de cómo especies de Aliivibrio muy cercanas colonizan el órgano luminoso de las sepiolas. Muestreo, catorce genomas, dos especies nuevas y química del quorum sensing."),
                 head + s1 + s2 + s3 + s4 + s5 + s6 + s7 + s8)


# --------------------------------------------------------------------------
# Publications
# --------------------------------------------------------------------------

def pubs():
    head = f"""<section class="page-head"><div class="wrap">
<h1>{t('Publications', 'Publicaciones')}</h1>
<p class="lead">{t('This is the complete list. My name appears as Pérez-Ferrer PA, Pérez-Ferrer P, or Pérez P, depending on the article.',
                   'Esta es la lista completa. Mi nombre aparece como Pérez-Ferrer PA, Pérez-Ferrer P o Pérez P según el artículo.')}</p>
</div></section>
"""
    published = band(t("Published", "Publicadas"), '<ul class="refs">' + "".join(ref_item(p) for p in PUBLICATIONS) + '</ul>')
    review = band(t("In review", "En revisión"), '<ul class="refs">' + "".join(
        ref_item(p, year="2026") for p in IN_REVIEW) + '</ul>'
        + f'<p class="note" style="margin-top:1rem">{t("Submitted and under peer review. The two species names are not yet validly published.", "Enviado y en revisión por pares. Los dos nombres de especie aún no están publicados de forma válida.")}</p>')
    profiles = band(t("Profiles", "Perfiles"), f'<p><a href="{SCHOLAR}">Google Scholar</a></p>')
    return shell("pubs",
                 t(f"Publications | {NAME}", f"Publicaciones | {NAME}"),
                 t("Complete list of publications of Pedro Antonio Pérez-Ferrer, with DOIs.",
                   "Lista completa de publicaciones de Pedro Antonio Pérez-Ferrer, con DOI."),
                 head + published + review + profiles)


# --------------------------------------------------------------------------
# Teaching
# --------------------------------------------------------------------------

def teaching():
    head = f"""<section class="page-head"><div class="wrap">
<h1>{t('Teaching and outreach', 'Docencia y divulgación')}</h1>
<p class="lead">{t('I care about teaching, especially with first-generation students and students from disadvantaged backgrounds.',
                   'La docencia me importa mucho, sobre todo con estudiantes de primera generación y de entornos desfavorecidos.')}</p>
</div></section>
"""
    s1 = band(t("Teaching at UC Merced", "Docencia en UC Merced"), f"""<div class="split wide-media">
<div>
<p>{t('From 2021 to 2025 I was a teaching assistant at UC Merced. For five semesters I taught BIO 120L, the upper-division General Microbiology laboratory, and ran it as a research group within the Small World Initiative. Each student isolated a bacterium from soil and identified it by sequencing its 16S rRNA gene.',
      'De 2021 a 2025 fui profesor ayudante (TA) en UC Merced. Durante cinco semestres impartí BIO 120L, el laboratorio de Microbiología General de nivel avanzado, y lo llevé como un grupo de investigación dentro del Small World Initiative. Cada estudiante aislaba su propia bacteria del suelo y la identificaba secuenciando su gen 16S rRNA.')}</p>
<p>{t('As senior teaching assistant I trained the new teaching assistants every year. I also taught Introductory Biology, Introduction to Molecular Biology, and Contemporary Biology. In 2026 UC Merced recognized this work with its Outstanding Teaching Award.',
      'Como TA sénior formaba a los TA nuevos cada año. También impartí Introductory Biology, Introduction to Molecular Biology y Contemporary Biology. En 2026 UC Merced reconoció este trabajo con su Outstanding Teaching Award.')}</p>
</div>
{figure('classroom.jpg',
        t('Pedro, wearing a mask, in an empty classroom with a laptop set up on the lectern', 'Pedro, con mascarilla, en un aula vacía con el portátil preparado en la mesa'),
        t('Before class, fall 2021.', 'Antes de clase, otoño de 2021.'))}
</div>""")

    s2 = band(t("Mentoring", "Mentoría"), f"""
<p>{t('I have supervised seven undergraduates in independent research projects.',
      'He supervisado a siete estudiantes de grado en proyectos de investigación independientes.')}</p>
<p>{t('In 2026 I was Data Mentor of the NIH U-RISE program at UC Merced. I guided five computational projects at the same time, with students who had no programming experience, from raw sequencing data to a conference presentation.',
      'En 2026 fui Data Mentor del programa NIH U-RISE en UC Merced. Llevé cinco proyectos computacionales a la vez, con estudiantes sin experiencia en programación, desde los datos de secuenciación crudos hasta una presentación en un congreso.')}</p>""")

    outreach = [
        t('Inclusive Excellence Symposium, UC Merced, 2024. I presented my poster in Spanish to families from the Central Valley.',
          'Inclusive Excellence Symposium, UC Merced, 2024. Presenté mi póster en español a familias del Valle Central.'),
        t('Science Day at CSU Stanislaus.', 'Science Day en CSU Stanislaus.'),
        t('Bobcat Day at UC Merced.', 'Bobcat Day en UC Merced.'),
        t('Research Week at UC Merced, teaching basic microbiology to first-year students.',
          'Research Week en UC Merced, enseñando microbiología básica a estudiantes de primer año.'),
        t('Volunteer at PEARC26, Minneapolis, 2026.', 'Voluntario en PEARC26, Minneapolis, 2026.'),
        t('Environmental volunteer with Aula del Mar, Málaga, 2014–2018. Habitat restoration and coastal cleanups.',
          'Voluntariado ambiental con Aula del Mar, Málaga, 2014–2018. Restauración de hábitats y limpieza de costas.'),
    ]
    s3 = band(t("Outreach", "Divulgación"), f"""<div class="split wide-media">
<ul class="plain">{''.join(f'<li>{o}</li>' for o in outreach)}</ul>
{figure('dissection.jpg',
        t('Pedro and a colleague guide children through a squid dissection at an outreach table', 'Pedro y una compañera guían a unos niños en la disección de un calamar en una mesa de divulgación'),
        t('Squid dissection at Science Day, CSU Stanislaus. March 2023.', 'Disección de calamar en el Science Day de CSU Stanislaus. Marzo de 2023.'))}
</div>""")
    return shell("teaching",
                 t(f"Teaching and outreach | {NAME}", f"Docencia y divulgación | {NAME}"),
                 t("Five years as a teaching assistant at UC Merced, seven undergraduates supervised, five NIH U-RISE teams mentored, and outreach in English and Spanish.",
                   "Cinco años como profesor ayudante en UC Merced, siete estudiantes de grado supervisados, cinco equipos del programa NIH U-RISE y divulgación en inglés y en español."),
                 head + s1 + s2 + s3)


# --------------------------------------------------------------------------
# CV
# --------------------------------------------------------------------------

def rows(items):
    return '<ul class="refs">' + "".join(
        f'<li><span class="yr">{y}</span><p>{text}</p></li>' for y, text in items) + '</ul>'


def bullets(items):
    return '<ul class="plain">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def job(title, where, dates, items, about=""):
    a = f'<p class="about">{about}</p>' if about else ""
    return (f'<div class="job"><h3>{title}</h3><p class="meta">{where}. {dates}.</p>{a}{bullets(items)}</div>')


def cv():
    pdf = up() + "assets/" + t("PedroPerezFerrer_CV.pdf", "PedroPerezFerrer_CV_es.pdf")
    head = f"""<section class="page-head"><div class="wrap">
<h1>Curriculum vitae</h1>
<p class="lead">{NAME}, Ph.D.</p>
<p class="contact">Merced, CA. {copy_mail('linklike')}. <a href="{GITHUB}">github.com/Sepietta</a></p>
<p class="cv-actions"><a class="btn" href="{pdf}">{t('Download PDF', 'Descargar PDF')}</a>
<button class="print-btn" type="button" data-print>{t('Print', 'Imprimir')}</button></p>
</div></section>
"""
    summary = band(t("Summary", "Resumen"), "<p>" + t(
        'Microbiologist and bioinformatician. I assemble and annotate bacterial genomes from long reads, compare them by pangenomics and phylogenomics, and write reproducible workflows in Python, R, Bash, and Nextflow on HPC clusters. I also do the field and wet-lab work that produces the data, from collecting hosts by diving and culturing fastidious marine bacteria to protein purification and HPLC-MS/MS.',
        'Microbiólogo y bioinformático. Ensamblo y anoto genomas bacterianos a partir de lecturas largas, los comparo mediante pangenómica y filogenómica, y escribo workflows reproducibles en Python, R, Bash y Nextflow en clusters de HPC. También hago el trabajo de campo y de laboratorio que produce los datos, desde la recogida de hospedadores buceando y el cultivo de bacterias marinas exigentes hasta la purificación de proteínas y la HPLC-MS/MS.')
        + "</p><p>" + t(
        'Six publications and one manuscript in review, two new bacterial species described from genomes I assembled, and seven undergraduate researchers supervised. Ph.D. in Quantitative and Systems Biology, defended on December 4, 2026.',
        'Seis publicaciones y un manuscrito en revisión, dos especies bacterianas nuevas descritas a partir de genomas que ensamblé yo y siete estudiantes de grado supervisados. Doctor en Quantitative and Systems Biology, con la tesis defendida el 4 de diciembre de 2026.')
        + "</p>")

    edu = band(t("Education", "Formación"), rows([
        ("2026", t('<span class="title">Ph.D., Quantitative and Systems Biology.</span> University of California, Merced. Dissertation defended on December 4, 2026. Advisor Michele K. Nishiguchi, co-advisor Michael Thompson.',
                   '<span class="title">Ph.D., Quantitative and Systems Biology.</span> University of California, Merced. Tesis defendida el 4 de diciembre de 2026. Directora Michele K. Nishiguchi, codirector Michael Thompson.')),
        ("2024", '<span class="title">M.Sc., Quantitative and Systems Biology.</span> University of California, Merced.'),
        ("2019", t('<span class="title">M.Sc., Research and Advances in Microbiology.</span> Universidad de Granada, Spain.',
                   '<span class="title">M.Sc., Research and Advances in Microbiology.</span> Universidad de Granada.')),
        ("2018", t('<span class="title">B.Sc., Biology.</span> Universidad de Málaga, Spain.',
                   '<span class="title">B.Sc., Biology.</span> Universidad de Málaga.')),
        ("2025", '<span class="title">IBM AI Developer Professional Certificate.</span> IBM.'),
        ("2019–20", t('<span class="title">Professional Technician in Clinical Analysis and Microbiology.</span> Universidad Miguel de Cervantes, Spain.',
                      '<span class="title">Técnico profesional en Análisis Clínicos y Microbiología.</span> Universidad Miguel de Cervantes.')),
    ]))

    phd = job(
        t("Ph.D. Researcher", "Investigador predoctoral"),
        t("Nishiguchi Laboratory, University of California, Merced", "Laboratorio Nishiguchi, University of California, Merced"),
        t("January 2021 to December 2026", "De enero de 2021 a diciembre de 2026"),
        [
            t('Sequenced, assembled with Flye, and annotated with Bakta fourteen bacterial genomes, six to reference quality from PacBio HiFi long reads and eight from hybrid Oxford Nanopore and Illumina data.',
              'Secuencié, ensamblé con Flye y anoté con Bakta catorce genomas bacterianos, seis con calidad de referencia a partir de lecturas largas PacBio HiFi y ocho a partir de datos híbridos de Oxford Nanopore e Illumina.'),
            t('Wrote the complete Nextflow workflow, from raw reads to annotation and phylogenomic placement, behind the description of two new <em>Aliivibrio</em> species (manuscript in review).',
              'Escribí el workflow completo de Nextflow, de las lecturas crudas a la anotación y la ubicación filogenómica, que sustenta la descripción de dos especies nuevas de <em>Aliivibrio</em> (manuscrito en revisión).'),
            t('Isolated and cultured the symbionts directly from dissected host tissue and characterized them biochemically and phenotypically for the species description.',
              'Aislé y cultivé los simbiontes directamente del tejido diseccionado del hospedador y los caractericé bioquímica y fenotípicamente para la descripción de las especies.'),
            t('Ran pangenome, gene presence-absence, and KEGG and KOfam pathway-completeness analyses in anvi&rsquo;o, and mined the genomes for biosynthetic gene clusters with antiSMASH, to resolve what differs between strains that share the same host niche.',
              'Hice análisis de pangenoma, de presencia y ausencia de genes y de completitud de rutas con KEGG y KOfam en anvi&rsquo;o, y busqué clusters biosintéticos con antiSMASH, para resolver en qué difieren cepas que comparten el mismo nicho en el hospedador.'),
            t('Delimited genes independently of automated annotation by six-frame profile HMM scanning with HMMER against Pfam, which showed that Bakta and Prokka had both missed the start of a quorum-sensing synthase gene by 264 bp.',
              'Delimité genes con independencia de la anotación automática escaneando los seis marcos de lectura con perfiles HMM (HMMER, Pfam), lo que mostró que Bakta y Prokka fallaban ambos el inicio de un gen de sintasa de quorum sensing por 264 pb.'),
            t('Quantified acyl-homoserine lactone signals across 36 strains in 24-hour time courses by targeted HPLC-MS/MS against external calibration curves, and linked genotype to phenotype with host colonization and bioluminescence assays.',
              'Cuantifiqué señales de acil-homoserina lactona en 36 cepas en cursos temporales de 24 horas por HPLC-MS/MS dirigida con curvas de calibración externas, y relacioné genotipo y fenotipo con ensayos de colonización del hospedador y de bioluminiscencia.'),
            t('Completed the first population-genetic study of the association across the Atlantic and Mediterranean, analyzing host and symbiont structure together, published in <em>Molecular Ecology</em>.',
              'Completé el primer estudio de genética de poblaciones de la asociación entre el Atlántico y el Mediterráneo, con análisis conjunto de la estructura del hospedador y del simbionte, publicado en <em>Molecular Ecology</em>.'),
            t('Built expression and purification systems for LuxR-family transcriptional regulators, including inclusion-body refolding and multi-step ÄKTA FPLC purification, and measured DNA binding by EMSA and biolayer interferometry.',
              'Puse a punto sistemas de expresión y purificación de reguladores transcripcionales de la familia LuxR, con replegamiento a partir de cuerpos de inclusión y purificación en varios pasos por ÄKTA FPLC, y medí la unión a ADN por EMSA e interferometría de biocapa.'),
            t('Coordinated international collaborations on genomic analysis (University College London) and small-molecule characterization (Sorbonne Université).',
              'Coordiné colaboraciones internacionales de análisis genómico (University College London) y de caracterización de moléculas pequeñas (Sorbonne Université).'),
        ],
        about=t('Genomic and molecular basis of how closely related bacterial species colonize the same animal host organ, using the symbiosis between <em>Sepiola</em> squids and bioluminescent <em>Aliivibrio</em> bacteria.',
                'Base genómica y molecular de cómo especies bacterianas muy cercanas colonizan el mismo órgano de un animal, con la simbiosis entre calamares <em>Sepiola</em> y bacterias bioluminiscentes <em>Aliivibrio</em> como modelo.'))

    jgi = job(
        t("Bioinformatics Research Intern", "Prácticas de investigación en bioinformática"),
        "Fungal and Algal Program, DOE Joint Genome Institute, Lawrence Berkeley National Laboratory",
        t("May to August 2024", "De mayo a agosto de 2024"),
        [
            t('Worked on about 600 fungal mitochondrial genomes that had failed the JGI annotation pipeline and traced a systematic cause, in which circular genomes broke gene prediction at the point where the circle was split in the FASTA file.',
              'Trabajé con unos 600 genomas mitocondriales de hongos cuya anotación había fallado en el pipeline del JGI y encontré una causa sistemática. Los genomas circulares rompían la predicción génica en el punto donde se cortaba el círculo en el archivo FASTA.'),
            t('Wrote Python and Bash workflows on NERSC to process these genomes and recovered annotations for 47% of them.',
              'Escribí workflows en Python y Bash en NERSC para procesar esos genomas y recuperé la anotación del 47 % de ellos.'),
        ])

    banyuls = job(
        t("Research Intern", "Estancia de investigación"),
        t("Sorbonne Université / CNRS, LBBM, Banyuls-sur-Mer, France", "Sorbonne Université / CNRS, LBBM, Banyuls-sur-Mer, Francia"),
        t("August to December 2019", "De agosto a diciembre de 2019"),
        [t('Identified novel acyl-homoserine lactone signaling molecules in the <em>Roseobacter</em> clade by processing LC-MS/MS data with MZmine and GNPS molecular networking. Co-authored the resulting publication.',
           'Identifiqué nuevas acil-homoserina lactonas en el clado <em>Roseobacter</em> procesando datos de LC-MS/MS con MZmine y redes moleculares de GNPS. Soy coautor de la publicación resultante.')])

    granada = job(
        t("Graduate Researcher", "Investigador de máster"),
        t("Microbial Exopolysaccharide Group, Universidad de Granada, Spain", "Grupo de Exopolisacáridos Microbianos, Universidad de Granada"),
        "2018–2019",
        [t('Screened marine invertebrate microbiomes for quorum-quenching bacteria with biosensor assays, and showed that the isolates reduced virulence-factor production in <em>Pseudomonas aeruginosa</em> PAO1 and <em>Vibrio coralliilyticus</em> and lowered mortality in <em>Artemia salina</em> infection assays. Co-authored the resulting publication.',
           'Busqué bacterias con actividad quorum quenching en microbiomas de invertebrados marinos mediante ensayos con biosensores, y mostré que los aislados reducían la producción de factores de virulencia en <em>Pseudomonas aeruginosa</em> PAO1 y <em>Vibrio coralliilyticus</em> y la mortalidad en ensayos de infección con <em>Artemia salina</em>. Soy coautor de la publicación resultante.')])

    malaga = job(
        t("Undergraduate Researcher", "Investigador de grado"),
        t("Microbiology Department, Universidad de Málaga, Spain", "Departamento de Microbiología, Universidad de Málaga"),
        t("November 2016 to July 2018", "De noviembre de 2016 a julio de 2018"),
        [t('Contributed to the description of new <em>Photobacterium</em> species using antibiogram, resistotype, and plasmidotype analyses, API identification, and MALDI-TOF protein profiling, and characterized the <em>lux</em> operon by PCR.',
           'Contribuí a la descripción de especies nuevas de <em>Photobacterium</em> con análisis de antibiograma, resistotipo y plasmidotipo, identificación con API y perfiles proteicos por MALDI-TOF, y caractericé el operón <em>lux</em> por PCR.')])

    exp = band(t("Research experience", "Experiencia investigadora"), phd + jgi + banyuls + granada + malaga)

    field = band(t("Field sampling", "Muestreo de campo"), bullets([
        t('Designed and ran field sampling across a geographic range in Spain and Portugal, collecting host specimens from multiple populations for population-genetic and comparative genomic analysis, with on-site dissection and isolation from host tissue.',
          'Diseñé y llevé a cabo el muestreo de campo en varias zonas de España y Portugal, con recogida de hospedadores de múltiples poblaciones para análisis de genética de poblaciones y genómica comparada, y con disección y aislamiento a partir del tejido en el propio lugar.'),
        t('Named collector on the <em>Sepiola atlantica</em> reference genome (GCA_963556195.1), sequenced by the Wellcome Sanger Institute for the Aquatic Symbiosis Genomics project.',
          'Figuro como recolector en el genoma de referencia de <em>Sepiola atlantica</em> (GCA_963556195.1), secuenciado por el Wellcome Sanger Institute para el proyecto Aquatic Symbiosis Genomics.'),
        t('Handled collecting permits and institutional agreements with Spanish partner institutions (Universidade de Vigo, ECIMAT marine station). CMAS two-star diver.',
          'Gestioné permisos de muestreo y acuerdos institucionales con centros españoles (Universidade de Vigo, estación marina ECIMAT). Buceador CMAS dos estrellas.'),
    ]))

    def skill(label, text):
        return f'<span class="title">{label}.</span> {text}'

    skills = band(t("Technical skills", "Competencias técnicas"), bullets([
        skill(t("Programming and HPC", "Programación y HPC"),
              t('Python, R, Bash, Nextflow, Git, UNIX and Linux, SLURM, NERSC and campus HPC clusters, reproducible workflow design and documentation.',
                'Python, R, Bash, Nextflow, Git, UNIX y Linux, SLURM, NERSC y clusters de HPC universitarios, diseño y documentación de workflows reproducibles.')),
        skill(t("Genome assembly and annotation", "Ensamblaje y anotación de genomas"),
              t('Flye (PacBio HiFi, Oxford Nanopore, hybrid with Illumina), Bakta and Prokka, assembly and annotation quality control, gene boundary curation, GFF curation at scale.',
                'Flye (PacBio HiFi, Oxford Nanopore, híbrido con Illumina), Bakta y Prokka, control de calidad de ensamblajes y anotaciones, revisión de límites génicos, curación de GFF a gran escala.')),
        skill(t("Comparative and functional genomics", "Genómica comparada y funcional"),
              t('anvi&rsquo;o pangenomics, gene presence-absence analysis, phylogenomics, KEGG and KOfam pathway annotation and module completeness, antiSMASH, DIAMOND homology search against curated reference sets, NCBI and UniProt resources.',
                'Pangenómica con anvi&rsquo;o, análisis de presencia y ausencia de genes, filogenómica, anotación de rutas y completitud de módulos con KEGG y KOfam, antiSMASH, búsqueda de homología con DIAMOND frente a conjuntos de referencia curados, recursos de NCBI y UniProt.')),
        skill(t("Profile HMM analysis", "Análisis con perfiles HMM"),
              t('HMMER 3.4 (hmmsearch, hmmscan, hmmalign, hmmfetch, hmmpress) against Pfam 38.2 at curated gathering thresholds, with six-frame scanning for annotation-independent gene delimitation and protein-family census.',
                'HMMER 3.4 (hmmsearch, hmmscan, hmmalign, hmmfetch, hmmpress) frente a Pfam 38.2 con los umbrales de gathering curados, con escaneo de los seis marcos de lectura para delimitar genes sin depender del anotador y censar familias de proteínas.')),
        skill(t("Data, statistics, and visualization", "Datos, estadística y visualización"),
              t('R (tidyverse, ggplot2, vegan, DESeq2), multivariate statistics (PCA, PCoA, clustering, AMOVA), haplotype networks, time-course analysis, anvi&rsquo;o interactive displays and SQLite-based anvi&rsquo;o databases, including their migration across schema versions.',
                'R (tidyverse, ggplot2, vegan, DESeq2), estadística multivariante (PCA, PCoA, clustering, AMOVA), redes de haplotipos, análisis de cursos temporales, visualizaciones interactivas de anvi&rsquo;o y bases de datos de anvi&rsquo;o en SQLite, incluida su migración entre versiones de esquema.')),
        skill(t("Metagenomics (familiarity)", "Metagenómica (familiaridad)"),
              t('Reanalysis of a published metagenome-assembled genome collection, including bin verification by differential coverage and targeted screening of gene families.',
                'Reanálisis de una colección publicada de genomas ensamblados a partir de metagenomas, con verificación de bins por cobertura diferencial y cribado dirigido de familias génicas.')),
        skill(t("Mass spectrometry", "Espectrometría de masas"),
              t('Targeted HPLC-MS/MS quantification against external calibration curves, MZmine processing, GNPS molecular networking.',
                'Cuantificación dirigida por HPLC-MS/MS con curvas de calibración externas, procesado con MZmine, redes moleculares de GNPS.')),
        skill(t("Cultivation and microbial physiology", "Cultivo y fisiología microbiana"),
              t('Isolation and cultivation of fastidious marine bacteria from host tissue, aerobic and anaerobic culture, growth kinetics, biochemical and phenotypic characterization for formal species description, colonization and bioluminescence assays, microplate assays (96 and 384 wells), BSL-2 aseptic technique.',
                'Aislamiento y cultivo de bacterias marinas exigentes a partir de tejido del hospedador, cultivo aerobio y anaerobio, cinéticas de crecimiento, caracterización bioquímica y fenotípica para la descripción formal de especies, ensayos de colonización y de bioluminiscencia, ensayos en microplaca (96 y 384 pocillos), técnica aséptica en BSL-2.')),
        skill(t("Flow cytometry", "Citometría de flujo"),
              t('Bio-Rad ZE5 Cell Analyzer and Cytek Aurora spectral cytometer.',
                'Bio-Rad ZE5 Cell Analyzer y citómetro espectral Cytek Aurora.')),
        skill(t("Molecular biology and protein biochemistry", "Biología molecular y bioquímica de proteínas"),
              t('High-molecular-weight DNA extraction, sequencing library preparation, molecular cloning, PCR and qPCR, recombinant protein expression, inclusion-body refolding, ÄKTA FPLC purification, EMSA, biolayer interferometry.',
                'Extracción de ADN de alto peso molecular, preparación de librerías de secuenciación, clonaje molecular, PCR y qPCR, expresión de proteínas recombinantes, replegamiento a partir de cuerpos de inclusión, purificación por ÄKTA FPLC, EMSA, interferometría de biocapa.')),
        skill(t("Languages", "Idiomas"),
              t('Spanish (native), English (fluent), French (basic).', 'Español (nativo), inglés (fluido), francés (básico).')),
    ]))

    publ = band(t("Publications", "Publicaciones"),
                '<ul class="refs">' + "".join(ref_item(p) for p in PUBLICATIONS) + "".join(review_item(p) for p in IN_REVIEW) + '</ul>')

    teach = band(t("Mentoring, teaching, and outreach", "Mentoría, docencia y divulgación"), bullets([
        t('<span class="title">Data Mentor, NIH U-RISE Program, UC Merced (2026).</span> Directed five concurrent computational research projects and trained undergraduate researchers in the command line, reproducible workflows, and data analysis, from raw sequencing data to a conference presentation.',
          '<span class="title">Data Mentor, programa NIH U-RISE, UC Merced (2026).</span> Dirigí cinco proyectos de investigación computacional a la vez y formé a estudiantes de grado en línea de comandos, workflows reproducibles y análisis de datos, desde los datos de secuenciación crudos hasta una presentación en un congreso.'),
        t('<span class="title">Research supervisor (2021–2026).</span> Supervised seven undergraduate researchers in independent bench and bioinformatics projects.',
          '<span class="title">Supervisor de investigación (2021–2026).</span> Supervisé a siete estudiantes de grado en proyectos independientes de laboratorio y de bioinformática.'),
        t('<span class="title">Teaching assistant, UC Merced (2021–2025).</span> Five semesters of BIO 120L, General Microbiology Laboratory (upper division), built around the Small World Initiative, and senior TA responsible for training new teaching assistants each year. Also Introductory Biology, Introduction to Molecular Biology, and Contemporary Biology.',
          '<span class="title">Profesor ayudante (TA), UC Merced (2021–2025).</span> Cinco semestres de BIO 120L, laboratorio de Microbiología General de nivel avanzado, organizado en torno al Small World Initiative, y TA sénior responsable de formar a los TA nuevos cada año. También Introductory Biology, Introduction to Molecular Biology y Contemporary Biology.'),
        t('<span class="title">Outreach.</span> Research presented in English and Spanish to general and school audiences at Science Day (CSU Stanislaus), Bobcat Day, and Research Week (UC Merced). Poster presented in Spanish to families from the Central Valley at the Inclusive Excellence Symposium (2024).',
          '<span class="title">Divulgación.</span> Presentaciones de mi investigación en inglés y en español ante público general y escolar en el Science Day (CSU Stanislaus), el Bobcat Day y la Research Week (UC Merced). Póster presentado en español a familias del Valle Central en el Inclusive Excellence Symposium (2024).'),
        t('<span class="title">Volunteer.</span> PEARC26 (Practice and Experience in Advanced Research Computing), Minneapolis (2026). Aula del Mar, Málaga (2014–2018), habitat restoration and coastal cleanups.',
          '<span class="title">Voluntariado.</span> PEARC26 (Practice and Experience in Advanced Research Computing), Minneapolis (2026). Aula del Mar, Málaga (2014–2018), restauración de hábitats y limpieza de costas.'),
    ]))

    awards = band(t("Fellowships and awards", "Becas y premios"), bullets([
        t('Outstanding Teaching Award, UC Merced (2026).', 'Outstanding Teaching Award, UC Merced (2026).'),
        t('Nominated for the Miller Research Fellowship, UC Berkeley (2027–2030 term).', 'Nominado a la Miller Research Fellowship, UC Berkeley (periodo 2027–2030).'),
        t('Graduate Dean&rsquo;s Dissertation Fellowship, UC Merced (fall 2026).', 'Graduate Dean&rsquo;s Dissertation Fellowship, UC Merced (otoño de 2026).'),
        'Dr. Earl H. Myers and Ethel M. Myers Oceanographic and Marine Biology Trust Fellowship.',
        'NIH U-RISE Data Mentor Grant.',
        'ERASMUS+ European Programme Grant.',
        'I Research and Transference Fellowship, Universidad de Málaga.',
        'Best Communication Award, Quantitative and Systems Biology Retreat, UC Merced (2024).',
    ]))

    kind = {"talk": t("Talk", "Charla"), "poster": t("Poster", "Póster")}
    talk_rows = []
    for y, meeting, place, k, extra in TALKS:
        if isinstance(meeting, tuple):
            meeting = t(*meeting)
        if isinstance(place, tuple):
            place = t(*place)
        line = f'<span class="title">{meeting}.</span> ' + (f"{place}. " if place else "") + kind[k] + "." + (f" {extra}." if extra else "")
        talk_rows.append((y, line))
    talks = band(t("Presentations", "Presentaciones"),
                 figure('defense.jpg',
                        t('Pedro at a lectern presenting bioluminescence curves to a seated audience', 'Pedro en un atril presentando curvas de bioluminiscencia ante el público'),
                        t('Dissertation defense at UC Merced. December 4, 2026.', 'Defensa de la tesis en UC Merced. 4 de diciembre de 2026.'),
                        'photo no-print cv-photo')
                 + rows(talk_rows))

    return shell("cv",
                 t(f"CV | {NAME}", f"CV | {NAME}"),
                 t("Curriculum vitae of Pedro Antonio Pérez-Ferrer, Ph.D. Education, research experience, field sampling, technical skills, publications, mentoring, fellowships, and presentations.",
                   "Curriculum vitae de Pedro Antonio Pérez-Ferrer, Ph.D. Formación, experiencia investigadora, muestreo de campo, competencias técnicas, publicaciones, mentoría, becas y presentaciones."),
                 head + summary + edu + exp + field + skills + publ + teach + awards + talks)


# --------------------------------------------------------------------------

BUILDERS = {"home": home, "research": research, "pubs": pubs, "teaching": teaching, "cv": cv}


def main():
    global L
    os.makedirs(os.path.join(ROOT, "es"), exist_ok=True)
    for lang in ("en", "es"):
        L = lang
        for key, fn in BUILDERS.items():
            path = os.path.join(ROOT, PAGES[key][0 if lang == "en" else 1])
            with open(path, "w", encoding="utf-8") as f:
                f.write(fn())
            print("wrote", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    main()
