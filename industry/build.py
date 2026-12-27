#!/usr/bin/env python3
"""Builds the industry edition of sepietta.github.io. No dependencies beyond Python 3.

    python3 build.py

Writes four pages in English at the repository root and four in Spanish
under es/. All text lives in this file. Every string that differs between
languages is written as t("English", "Español"), so the two versions sit
next to each other and cannot drift apart.

To add a publication, add an entry to PUBLICATIONS. To add a talk, add a
line to TALKS. Then run the script and commit the result.
"""
import hashlib, os, struct

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://sepietta.github.io/industry/"
EMAIL = "pperez7040@gmail.com"
GITHUB = "https://github.com/Sepietta"
LINKEDIN = "https://www.linkedin.com/in/pedroantonioperezferrer/"
SCHOLAR = "https://scholar.google.com/citations?user=sy2dCVAAAAAJ"
NAME = "Pedro Antonio Pérez-Ferrer"

PAGES = {  # key: (English file, Spanish file)
    "home": ("index.html", "es/index.html"),
    "work": ("work.html", "es/trabajo.html"),
    "cv": ("cv.html", "es/cv.html"),
    "pubs": ("publications.html", "es/publicaciones.html"),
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
    nav = [("work", t("Work", "Trabajo")),
           ("cv", "CV"),
           ("pubs", t("Publications", "Publicaciones"))]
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
<link rel="preload" href="{up()}assets/fonts/barlow-condensed-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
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

def spec(pairs):
    return '<dl class="spec">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in pairs) + "</dl>"


# (anchor, title, result) for the ledger on the home page and the cases on the work page
def cases():
    return [
        dict(id="jgi",
             title=t("Pipeline failure at the DOE Joint Genome Institute", "Fallo de un pipeline en el DOE Joint Genome Institute"),
             meta=t("Fungal and Algal Program, Lawrence Berkeley National Laboratory. May to August 2024.",
                    "Fungal and Algal Program, Lawrence Berkeley National Laboratory. De mayo a agosto de 2024."),
             short=t("Annotations recovered for <b>47%</b> of about 600 failed genomes", "Anotación recuperada en el <b>47 %</b> de unos 600 genomas fallidos"),
             problem=t("About 600 fungal mitochondrial genomes had failed the annotation pipeline.",
                       "Unos 600 genomas mitocondriales de hongos habían fallado en el pipeline de anotación."),
             did=t("I traced the failures to a systematic cause. The genomes are circular, and gene prediction broke at the point where each circle was split in the FASTA file. I wrote Python and Bash workflows on NERSC to process the genomes.",
                   "Encontré una causa sistemática. Los genomas son circulares y la predicción génica se rompía en el punto donde se cortaba cada círculo en el archivo FASTA. Escribí workflows en Python y Bash en NERSC para procesar los genomas."),
             result=t("Annotations recovered for 47% of the genomes, within a four-month internship and on organisms outside my own field.",
                      "Anotación recuperada en el 47 % de los genomas, en unas prácticas de cuatro meses y con organismos ajenos a mi campo."),
             tools="Python, Bash, GFF, NERSC"),
        dict(id="workflow",
             title=t("Genome workflow for the description of two new species", "Workflow genómico para describir dos especies nuevas"),
             meta=t("University of California, Merced. 2021 to 2026.", "University of California, Merced. De 2021 a 2026."),
             short=t("<b>14</b> genomes and a complete Nextflow workflow", "<b>14</b> genomas y un workflow completo de Nextflow"),
             problem=t("The description of two new bacterial species needed complete genomes and an analysis that runs end to end and can be repeated.",
                       "La descripción de dos especies bacterianas nuevas necesitaba genomas completos y un análisis que se ejecutara de principio a fin y se pudiera repetir."),
             did=t("I sequenced fourteen strains, assembled the genomes with Flye, and annotated them with Bakta. I wrote the complete Nextflow workflow, from raw reads to annotation and phylogenomic placement, and ran it on HPC under SLURM.",
                   "Secuencié catorce cepas, ensamblé los genomas con Flye y los anoté con Bakta. Escribí el workflow completo de Nextflow, de las lecturas crudas a la anotación y la ubicación filogenómica, y lo ejecuté en HPC con SLURM."),
             result=t("Fourteen genomes, six of reference quality from PacBio HiFi reads and eight hybrid assemblies from Oxford Nanopore and Illumina data. Two new <em>Aliivibrio</em> species described in a manuscript in review.",
                      "Catorce genomas, seis de calidad de referencia con lecturas PacBio HiFi y ocho ensamblajes híbridos de Oxford Nanopore e Illumina. Dos especies nuevas de <em>Aliivibrio</em> descritas en un manuscrito en revisión."),
             tools="Nextflow, Flye, Bakta, anvi&rsquo;o, KEGG, KOfam, antiSMASH, SLURM"),
        dict(id="hmm",
             title=t("Annotation check with profile HMMs", "Control de la anotación con perfiles HMM"),
             meta=t("University of California, Merced.", "University of California, Merced."),
             short=t("A <b>264</b> bp error found in the output of two standard annotators", "Un error de <b>264</b> pb en la salida de dos anotadores estándar"),
             problem=t("I needed gene boundaries that did not depend on the automated annotator.",
                       "Necesitaba límites génicos que no dependieran del anotador automático."),
             did=t("I scanned all six reading frames with profile HMMs, using HMMER against Pfam at the curated gathering thresholds.",
                   "Escaneé los seis marcos de lectura con perfiles HMM, con HMMER frente a Pfam y los umbrales de gathering curados."),
             result=t("Bakta and Prokka had both missed the start of a quorum-sensing synthase gene by 264 bp.",
                      "Bakta y Prokka fallaban ambos el inicio de un gen de sintasa de quorum sensing por 264 pb."),
             tools="HMMER 3.4, Pfam 38.2, Bakta, Prokka"),
        dict(id="ms",
             title=t("Signal quantification by HPLC-MS/MS", "Cuantificación de señales por HPLC-MS/MS"),
             meta=t("University of California, Merced.", "University of California, Merced."),
             short=t("<b>36</b> strains measured over 24-hour time courses", "<b>36</b> cepas medidas en cursos temporales de 24 horas"),
             problem=t("Comparing the chemical signals of closely related bacteria required amounts measured over time in many strains.",
                       "Comparar las señales químicas de bacterias muy cercanas exigía cantidades medidas a lo largo del tiempo en muchas cepas."),
             did=t("I quantified acyl-homoserine lactones in 36 strains over 24-hour time courses by targeted HPLC-MS/MS against external calibration curves, and analyzed and plotted the time courses in R.",
                   "Cuantifiqué acil-homoserina lactonas en 36 cepas en cursos temporales de 24 horas por HPLC-MS/MS dirigida con curvas de calibración externas, y analicé y representé los cursos temporales en R."),
             result=t("Signal production measured in 36 strains across 24 hours, used with host colonization and bioluminescence assays to link genotype to phenotype.",
                      "Producción de señal medida en 36 cepas a lo largo de 24 horas, usada junto con ensayos de colonización del hospedador y de bioluminiscencia para relacionar genotipo y fenotipo."),
             tools="HPLC-MS/MS, MZmine, R"),
        dict(id="protein",
             title=t("Purification of hard-to-express regulators", "Purificación de reguladores difíciles de expresar"),
             meta=t("University of California, Merced.", "University of California, Merced."),
             short=t("Refolding from inclusion bodies, ÄKTA FPLC, EMSA, BLI", "Replegamiento desde cuerpos de inclusión, ÄKTA FPLC, EMSA, BLI"),
             problem=t("LuxR-family transcriptional regulators are hard to express, and I had no previous training in protein biochemistry.",
                       "Los reguladores transcripcionales de la familia LuxR son difíciles de expresar, y yo no tenía formación previa en bioquímica de proteínas."),
             did=t("I built expression and purification systems for them, with refolding from inclusion bodies and multi-step ÄKTA FPLC purification.",
                   "Puse a punto sistemas de expresión y purificación, con replegamiento a partir de cuerpos de inclusión y purificación en varios pasos por ÄKTA FPLC."),
             result=t("DNA binding of the purified regulators measured by EMSA and biolayer interferometry.",
                      "Unión a ADN de los reguladores purificados medida por EMSA e interferometría de biocapa."),
             tools="ÄKTA FPLC, EMSA, BLI"),
        dict(id="field",
             title=t("Field sampling in Spain and Portugal", "Muestreo de campo en España y Portugal"),
             meta=t("Universidade de Vigo and ECIMAT marine station, among other sites.", "Universidade de Vigo y estación marina ECIMAT, entre otros lugares."),
             short=t("Permits, diving, and on-site culture across several populations", "Permisos, buceo y cultivo in situ en varias poblaciones"),
             problem=t("The project needed live host animals from several populations, and they had to be collected by diving.",
                       "El proyecto necesitaba animales hospedadores vivos de varias poblaciones, y había que recogerlos buceando."),
             did=t("I designed and ran the sampling, handled collecting permits and institutional agreements with Spanish partner institutions, and dissected the animals and cultured their bacteria on site. I am a CMAS two-star diver.",
                   "Diseñé y llevé a cabo el muestreo, gestioné los permisos de recogida y los acuerdos con los centros españoles, y disequé los animales y cultivé sus bacterias en el propio lugar. Soy buceador CMAS dos estrellas."),
             result=t("Host specimens from multiple populations for population-genetic and comparative genomic analysis. I am named as collector on the <em>Sepiola atlantica</em> reference genome (GCA_963556195.1), sequenced by the Wellcome Sanger Institute.",
                      "Ejemplares de múltiples poblaciones para análisis de genética de poblaciones y genómica comparada. Figuro como recolector en el genoma de referencia de <em>Sepiola atlantica</em> (GCA_963556195.1), secuenciado por el Wellcome Sanger Institute."),
             tools="",
             photo=("bench.jpg",
                    t("A laboratory bench facing the sea, with seawater containers, flasks, and stacks of Petri dishes", "Una mesa de laboratorio frente al mar, con recipientes de agua de mar, matraces y pilas de placas de Petri"),
                    t("The bench during the 2021 sampling in Galicia.", "La mesa de trabajo durante el muestreo de 2021 en Galicia."))),
        dict(id="screen",
             title=t("Screening for quorum-quenching bacteria", "Cribado de bacterias con actividad quorum quenching"),
             meta=t("Universidad de Granada, Spain. 2018 to 2019.", "Universidad de Granada. De 2018 a 2019."),
             short=t("Isolates that reduced virulence factors in <em>Pseudomonas aeruginosa</em> PAO1", "Aislados que reducían factores de virulencia en <em>Pseudomonas aeruginosa</em> PAO1"),
             problem=t("Interfering with bacterial signaling is one strategy to reduce virulence in pathogens.",
                       "Interferir en la señalización bacteriana es una estrategia para reducir la virulencia de los patógenos."),
             did=t("I screened marine invertebrate microbiomes for quorum-quenching bacteria with biosensor assays.",
                   "Busqué bacterias con actividad quorum quenching en microbiomas de invertebrados marinos mediante ensayos con biosensores."),
             result=t("Isolates that reduced virulence-factor production in <em>Pseudomonas aeruginosa</em> PAO1 and <em>Vibrio coralliilyticus</em> and lowered mortality in <em>Artemia salina</em> infection assays. Published in <em>Microorganisms</em> in 2022.",
                      "Aislados que reducían la producción de factores de virulencia en <em>Pseudomonas aeruginosa</em> PAO1 y <em>Vibrio coralliilyticus</em> y la mortalidad en ensayos de infección con <em>Artemia salina</em>. Publicado en <em>Microorganisms</em> en 2022."),
             tools=t("Biosensor assays, BSL-2 microbiology", "Ensayos con biosensores, microbiología BSL-2")),
    ]


def home():
    hero = f"""<section class="hero"><div class="wrap">
<div>
<h1>{t('I build reproducible genome analysis workflows and do the lab work that produces the data.',
       'Construyo workflows reproducibles de análisis genómico y hago el trabajo de laboratorio que produce los datos.')}</h1>
<p class="lede">{t(
 'Microbiologist and bioinformatician. Ph.D. in Quantitative and Systems Biology from the University of California, Merced, defended on December 4, 2026. I am looking for a role in industry in the San Francisco Bay Area.',
 'Microbiólogo y bioinformático. Doctor en Quantitative and Systems Biology por la University of California, Merced, con la tesis defendida el 4 de diciembre de 2026. Busco un puesto en la industria en la Bahía de San Francisco.')}</p>
<div class="actions">{copy_mail('btn', t('Copy email', 'Copiar correo'))}<span class="mail-text">{EMAIL}</span><a href="{href('cv')}">CV</a><a href="{GITHUB}">GitHub</a><a href="{LINKEDIN}">LinkedIn</a></div>
</div>
<figure>{img('portrait.jpg', t('Pedro Antonio Pérez-Ferrer in a laboratory, wearing a lab coat', 'Pedro Antonio Pérez-Ferrer en un laboratorio, con bata'), eager=True)}</figure>
</div></section>
"""
    glance = band(t("At a glance", "De un vistazo"), spec([
        (t("Genomes", "Genomas"),
         t("<b>14</b> bacterial genomes sequenced, assembled, and annotated. Six of reference quality from PacBio HiFi reads, eight hybrid from Oxford Nanopore and Illumina data.",
           "<b>14</b> genomas bacterianos secuenciados, ensamblados y anotados. Seis de calidad de referencia con lecturas PacBio HiFi y ocho híbridos de Oxford Nanopore e Illumina.")),
        (t("Workflows", "Workflows"),
         t("Complete Nextflow workflow from raw reads to annotation and phylogenomic placement. Python, R, Bash, Git, conda, SLURM.",
           "Workflow completo de Nextflow, de las lecturas crudas a la anotación y la ubicación filogenómica. Python, R, Bash, Git, conda, SLURM.")),
        (t("HPC", "HPC"),
         t("NERSC and the Pinnacles cluster at UC Merced.", "NERSC y el cluster Pinnacles de UC Merced.")),
        (t("Pipeline troubleshooting", "Diagnóstico de pipelines"),
         t("<b>47%</b> of about 600 failed genome annotations recovered at the DOE Joint Genome Institute.",
           "<b>47 %</b> de unas 600 anotaciones fallidas recuperadas en el DOE Joint Genome Institute.")),
        (t("Mass spectrometry", "Espectrometría de masas"),
         t("Targeted HPLC-MS/MS quantification in <b>36</b> strains over 24-hour time courses, against external calibration curves.",
           "Cuantificación dirigida por HPLC-MS/MS en <b>36</b> cepas en cursos temporales de 24 horas, con curvas de calibración externas.")),
        (t("Protein biochemistry", "Bioquímica de proteínas"),
         t("Recombinant expression, refolding from inclusion bodies, ÄKTA FPLC, EMSA, biolayer interferometry.",
           "Expresión recombinante, replegamiento a partir de cuerpos de inclusión, ÄKTA FPLC, EMSA, interferometría de biocapa.")),
        (t("Microbiology", "Microbiología"),
         t("BSL-2 practice. Isolation and culture of fastidious marine bacteria from host tissue, aerobic and anaerobic culture, growth kinetics, microplate assays.",
           "Trabajo en BSL-2. Aislamiento y cultivo de bacterias marinas exigentes a partir de tejido, cultivo aerobio y anaerobio, cinéticas de crecimiento, ensayos en microplaca.")),
        (t("Flow cytometry", "Citometría de flujo"),
         t("Bio-Rad ZE5 Cell Analyzer and Cytek Aurora spectral cytometer.",
           "Bio-Rad ZE5 Cell Analyzer y citómetro espectral Cytek Aurora.")),
        (t("Molecular biology", "Biología molecular"),
         t("High-molecular-weight DNA extraction, sequencing library preparation, molecular cloning, PCR and qPCR.",
           "Extracción de ADN de alto peso molecular, preparación de librerías de secuenciación, clonaje molecular, PCR y qPCR.")),
        (t("Training others", "Formación de otros"),
         t("<b>7</b> undergraduates supervised, <b>5</b> student teams mentored at the same time, new teaching assistants trained every year.",
           "<b>7</b> estudiantes de grado supervisados, <b>5</b> equipos de estudiantes a la vez, formación de los ayudantes nuevos cada año.")),
        (t("Languages", "Idiomas"),
         t("Spanish (native), English (fluent), French (basic).", "Español (nativo), inglés (fluido), francés (básico).")),
    ]))

    ledger = '<div class="ledger">' + "".join(
        f'<a href="{href("work")}#{c["id"]}"><span class="what">{c["title"]}</span><span>{c["short"]}</span></a>' for c in cases()) + "</div>"
    work = band(t("Work", "Trabajo"), ledger.replace("<b>", "").replace("</b>", "")
                + f'<p class="more"><a href="{href("work")}">{t("Problem, approach, and result for each project", "Problema, método y resultado de cada proyecto")}</a></p>')

    people = band(t("Working with people", "Trabajo con equipos"), f"""<div class="split">
<div>
<p>{t('I coordinated collaborations with University College London on genomic analysis and with Sorbonne Université on small-molecule characterization.',
      'Coordiné colaboraciones con University College London en análisis genómico y con Sorbonne Université en caracterización de moléculas pequeñas.')}</p>
<p>{t('As senior teaching assistant at UC Merced I trained the new teaching assistants every year for a laboratory course I taught for five semesters. In 2026 I directed five computational projects at the same time in the NIH U-RISE program, with students who started with no programming experience and finished with a conference presentation. I have supervised seven undergraduates in independent bench and bioinformatics projects. In 2026 UC Merced gave me its Outstanding Teaching Award.',
      'Como ayudante sénior en UC Merced formé cada año a los ayudantes nuevos de un laboratorio que impartí durante cinco semestres. En 2026 dirigí cinco proyectos computacionales a la vez en el programa NIH U-RISE, con estudiantes que empezaron sin experiencia en programación y terminaron con una presentación en un congreso. He supervisado a siete estudiantes de grado en proyectos independientes de laboratorio y de bioinformática. En 2026 UC Merced me concedió su Outstanding Teaching Award.')}</p>
<p>{t('I work in English and Spanish. In 2024 I received the Best Communication Award at the Quantitative and Systems Biology Retreat of UC Merced.',
      'Trabajo en inglés y en español. En 2024 recibí el Best Communication Award en el Quantitative and Systems Biology Retreat de UC Merced.')}</p>
</div>
{figure('defense.jpg',
        t('Pedro at a lectern presenting results to a seated audience', 'Pedro en un atril presentando resultados ante el público'),
        t('Dissertation defense at UC Merced. December 4, 2026.', 'Defensa de la tesis en UC Merced. 4 de diciembre de 2026.'), '')}
</div>""")

    background = band(t("Background", "Trayectoria"), rows([
        ("2026", t('<span class="title">Ph.D., Quantitative and Systems Biology.</span> University of California, Merced.',
                   '<span class="title">Ph.D., Quantitative and Systems Biology.</span> University of California, Merced.')),
        ("2024", t('<span class="title">Bioinformatics research intern.</span> DOE Joint Genome Institute, Lawrence Berkeley National Laboratory.',
                   '<span class="title">Prácticas de investigación en bioinformática.</span> DOE Joint Genome Institute, Lawrence Berkeley National Laboratory.')),
        ("2019–20", t('<span class="title">Professional Technician in Clinical Analysis and Microbiology.</span> Universidad Miguel de Cervantes, Spain.',
                      '<span class="title">Técnico profesional en Análisis Clínicos y Microbiología.</span> Universidad Miguel de Cervantes.')),
        ("2019", t('<span class="title">Research intern.</span> Sorbonne Université / CNRS, Banyuls-sur-Mer, France.',
                   '<span class="title">Estancia de investigación.</span> Sorbonne Université / CNRS, Banyuls-sur-Mer, Francia.')),
        ("2019", t('<span class="title">M.Sc., Research and Advances in Microbiology.</span> Universidad de Granada, Spain.',
                   '<span class="title">M.Sc., Research and Advances in Microbiology.</span> Universidad de Granada.')),
        ("2018", t('<span class="title">B.Sc., Biology.</span> Universidad de Málaga, Spain.',
                   '<span class="title">B.Sc., Biology.</span> Universidad de Málaga.')),
    ]) + f'<p class="more"><a href="{href("cv")}">{t("Full CV", "CV completo")}</a></p>')

    return shell("home",
                 t(f"{NAME}, Ph.D. | Genome analysis workflows and laboratory microbiology",
                   f"{NAME}, Ph.D. | Workflows de análisis genómico y microbiología de laboratorio"),
                 t("Microbiologist and bioinformatician. Long-read genome assembly and annotation, Nextflow workflows on HPC, HPLC-MS/MS, protein purification, and BSL-2 microbiology. Looking for a role in industry in the San Francisco Bay Area.",
                   "Microbiólogo y bioinformático. Ensamblaje y anotación de genomas con lecturas largas, workflows de Nextflow en HPC, HPLC-MS/MS, purificación de proteínas y microbiología BSL-2. Busca un puesto en la industria en la Bahía de San Francisco."),
                 hero + glance + work + people + background)


# --------------------------------------------------------------------------
# Work
# --------------------------------------------------------------------------

def work():
    head = f"""<section class="page-head"><div class="wrap">
<h1>{t('Work', 'Trabajo')}</h1>
<p class="lead">{t('Seven projects, each with the problem, what I did, and the result.',
                   'Siete proyectos, cada uno con el problema, lo que hice y el resultado.')}</p>
</div></section>
"""
    def case(c):
        tools = f'<p class="tools"><span>{t("Tools", "Herramientas")}</span> {c["tools"]}</p>' if c["tools"] else ""
        photo = figure(*c["photo"], "") if c.get("photo") else ""
        return f"""<article class="case" id="{c['id']}">
<h3>{c['title']}</h3>
<p class="meta">{c['meta']}</p>
<div class="cols">
<div><h4>{t('Problem', 'Problema')}</h4><p>{c['problem']}</p></div>
<div><h4>{t('What I did', 'Qué hice')}</h4><p>{c['did']}</p></div>
<div><h4>{t('Result', 'Resultado')}</h4><p>{c['result']}</p></div>
</div>
{tools}{photo}
</article>"""
    cs = cases()
    comp = band(t("Computational", "Computacional"), "".join(case(c) for c in cs[:3]))
    lab = band(t("Laboratory and field", "Laboratorio y campo"), "".join(case(c) for c in cs[3:]))
    return shell("work",
                 t(f"Work | {NAME}", f"Trabajo | {NAME}"),
                 t("Seven projects in genome analysis, pipeline troubleshooting, mass spectrometry, protein purification, field sampling, and microbial screening, each with problem, approach, and result.",
                   "Siete proyectos de análisis genómico, diagnóstico de pipelines, espectrometría de masas, purificación de proteínas, muestreo de campo y cribado microbiano, cada uno con problema, método y resultado."),
                 head + comp + lab)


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

BUILDERS = {"home": home, "work": work, "pubs": pubs, "cv": cv}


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
