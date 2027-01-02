"""Generate static GitHub Pages files with Python 3."""
import json
from html import escape as esc
from pathlib import Path

src = Path(__file__).resolve().parent
root = src.parent
base = "https://" + (root / "CNAME").read_text().strip() + "/"
info = json.loads((src / "info.json").read_text())
references = json.loads((src / "references.json").read_text())
photo_sources = json.loads((src / "photos.json").read_text())
photos = {
    "curiosidades-cerebro": ("retina", "Fondo de ojo con el disco óptico a la izquierda", "Wikimedia Commons · CC0"),
    "percepcion-tiempo": ("clock_motion", "Reloj desenfocado por el movimiento", "Stefan van der Walt · dominio público"),
    "video": ("camera", "Fotógrafo ante una cámara sobre trípode", "Lav Varshney · CC0"),
    "regla-dos-minutos": ("coffee", "Taza de café sobre una mesa de madera", "Rachel Michetti · CC0"),
    "bloques-calendario": ("clock_motion", "Reloj desenfocado por el movimiento", "Stefan van der Walt · dominio público"),
}
photos.update({key: (key, p["alt"], p["author"]) for key, p in photo_sources.items()})
credits = "https://github.com/scikit-image/scikit-image/blob/v0.24.0/skimage/data/_fetchers.py"
extra = {
    "editorial": (credits, "Consultar los créditos y las condiciones de las fotografías"),
    "privacidad": ("https://github.com/github/docs/blob/main/content/pages/getting-started-with-github-pages/what-is-github-pages.md", "Documentación de GitHub Pages sobre las direcciones IP"),
    "contacto": ("https://github.com/elalamiz605-tech/momentum-media/issues", "Abrir las incidencias públicas en GitHub"),
}
pages = []

def photo(key, feature=False):
    if key not in photos:
        return ""
    name, alt, _ = photos[key]
    priority = 'fetchpriority="high"' if feature else 'loading="lazy"'
    width, height = (1100, 620) if key in photo_sources else (600, 400)
    return f'<img src="fotos/{name}.webp" width="{width}" height="{height}" {priority} decoding="async" alt="{esc(alt)}">'

def photo_credit(key):
    if key not in photo_sources:
        return esc(photos[key][2])
    p = photo_sources[key]
    note = " Imagen de archivo, no del eclipse de 2027." if key == "eclipse-solar-espana-2027" else ""
    return f'Fotografía ilustrativa · <a href="{esc(p["source"])}">{esc(p["author"])}</a> · <a href="{esc(p["licenseUrl"])}">{esc(p["license"])}</a> · Recorte y conversión a WebP.{note}'

def render(key, title, desc, body, article=False):
    path = "" if key == "index" else key + ".html"
    url = base + path
    pages.append(url)
    schema = {"@context":"https://schema.org", "@type":"Article" if article else "WebPage",
              "headline":title, "description":desc, "url":url,"inLanguage":"es"}
    image = ""
    if key in photos or not path:
        schema["image"] = base + "fotos/" + photos[key if path else "curiosidades-cerebro"][0] + ".webp"
        image = f'<meta property="og:image" content="{schema["image"]}">'
    verification = '<meta name="google-site-verification" content="qgb6RhDBrGrypI5Ncag9yuMgt-tvFdGiVCCLPGjZtGE" />' if key == "index" else ""
    title, desc = esc(title), esc(desc)
    footer = ''.join(f'<a href="{k}.html">{t}</a>' for k,t in zip(info,["Política editorial","Contacto","Privacidad y cookies","Aviso legal"]))
    (root / (path or "index.html")).write_text(f"""<!doctype html>
<html lang="es"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Momentum Media</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="{'article' if article else 'website'}">
{image}
{verification}
<link rel="icon" href="favicon.svg">
<link rel="stylesheet" href="style.css">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
</head><body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header><a class="brand" href="./"><img src="favicon.svg" width="36" height="36" alt=""><b>MOMENTUM <span>MEDIA</span></b></a>
<nav><a href="./#historias">Explorar</a><a href="editorial.html">La revista</a><a href="contacto.html">Contacto</a></nav></header>
<main id="contenido">
{body}
</main>
<footer><b>Momentum Media</b><nav aria-label="Información">{footer}</nav></footer>
</body></html>
""")

def sections(fields):
    return '\n'.join(f'<h2>{esc(h)}</h2>\n<p>{esc(p)}</p>' for h,p in zip(fields[::2],fields[1::2]))

for key,(title,desc,*fields) in info.items():
    link = '<a href="%s">%s</a>' % extra[key] if key in extra else ''
    render(key,title,desc,f'<div class="story"><h1>{title}</h1><p class="lead">{desc}</p>{sections(fields)}{link}</div>')

guides = {}
for group in ["ciencia","vida","digital","medios","nuevas-guias"]:
    for line in (src / (group+".txt")).read_text().splitlines():
        fields = line.split("|")
        assert len(fields)==12 and fields[0] not in guides, fields[0]
        guides[fields[0]] = fields[1:]
assert len(guides)==53
assert set(references) == set(guides)
assert set(photos) == set(guides)
assert all((root / "fotos" / (value[0] + ".webp")).is_file() for value in photos.values())
featured = "curiosidades-cerebro"
cards = []
order = ["regla-dos-minutos","video",featured] + [line.split("|")[0] for line in (src / "nuevas-guias.txt").read_text().splitlines()]
for key in order + [k for k in guides if k not in order]:
    cat,title,desc,*fields,url,label = guides[key]
    name = esc(title)
    cards.append(f"""<article data-category="{cat}">
{photo(key)}<small>{cat}</small>
<h3><a href="{key}.html">{name}</a></h3>
<p>{esc(desc)}</p></article>""")
    visual = f'<figure>{photo(key,True)}<figcaption>{photo_credit(key)}</figcaption></figure>' if key in photos else ''
    exercise = src / (key+".html")
    refs = references[key]
    assert refs and all(u.startswith("https://") for u, _, _ in refs)
    resource = '\n'.join(f'<li><a href="{esc(u)}">{esc(t)}</a><span>{esc(d)}</span></li>' for u,t,d in refs)
    related = [f'<a href="{k}.html">{esc(g[1])}</a>' for k,g in guides.items() if k!=key and g[0]==cat][:3]
    render(key,title,desc,f"""<article class="story"><small>{cat}</small>
<h1>{name}</h1><p class="lead">{esc(desc)}</p>
{visual}
{sections(fields)}
{exercise.read_text() if exercise.exists() else ''}
<aside class="article-references" aria-labelledby="referencias">
<h2 id="referencias">Fuentes y referencias</h2>
<ul>
{resource}
</ul>
<p class="reference-note">Los ejemplos prácticos y las cifras hipotéticas de la guía son ilustrativos; no son resultados publicados por las fuentes.</p>
</aside>
<h2>También en {cat}</h2>
<ul><li>{'</li><li>'.join(related)}</li></ul>
<a href="./#historias">← Ver todas las guías</a></article>""",True)

filters = ''.join(f'<button data-filter="{c}">{c}</button>' for c in ["Todas"]+sorted({g[0] for g in guides.values()}))
render("index","Ciencia, hábitos y vida digital","Explora guías prácticas en español con experimentos, ejemplos de ahorro y herramientas para aprender y organizar tu día.",f"""
<section class="hero"><div><small>En portada · Curiosidades</small>
<h1><a href="{featured}.html">El punto ciego del ojo y la línea que parece intacta</a></h1>
<p>Haz desaparecer un punto sin borrar nada. Solo necesitas un lápiz y una hoja de papel.</p>
<a href="{featured}.html"><strong>Probar el experimento →</strong></a></div>
{photo(featured,True)}</section>
<section id="historias"><h2>Explora la revista</h2>
<div id="controls" hidden><input type="search" id="search" aria-label="Buscar artículos" placeholder="Buscar artículos">
<div class="filters">{filters}</div><p id="count" role="status"></p></div>
<div class="grid">{chr(10).join(cards)}</div></section>
<script src="app.js" defer></script>""")
(root/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n")
(root/"sitemap.xml").write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
    ''.join(f'  <url><loc>{url}</loc></url>\n' for url in sorted(pages))+'</urlset>\n')
