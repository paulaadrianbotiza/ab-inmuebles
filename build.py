#!/usr/bin/env python3
"""Plantilla de landing de Adrián Botiza Inmobiliaria.

Uso:  python3 build.py calle-malaga
Lee   <carpeta>/datos.json   y escribe   <carpeta>/index.html
Las fotos van en <carpeta>/img/ y en datos.json se nombran solo por su archivo.

Secciones opcionales en datos.json:
  tour: null            -> sin sección de vídeo / tour 3D
  tour.tour3d: ""       -> sin botón de tour 3D
  portal: null          -> sin botón «Ver en Idealista»
  zona.lugares[].tiempo vacío -> la tarjeta muestra solo nombre y nota
  zona.nota vacío       -> sin nota al pie de la ubicación
"""
import html, json, pathlib, re, sys

E = html.escape
ROOT = pathlib.Path(__file__).parent
TPL = ROOT / "plantilla"


def digits(s):
    return re.sub(r"\D", "", s or "")


def build(slug):
    base = ROOT / slug
    d = json.loads((base / "datos.json").read_text(encoding="utf-8"))
    img = lambda f: f"img/{f}"
    ag = d["agente"]
    tel, wa = digits(ag["telefono"]), digits(ag["whatsapp"])
    url = f'{d["dominio"].rstrip("/")}/{slug}/'

    # Frase que se ilumina palabra a palabra
    words = d["frase"].split()
    words_html = "".join(f'<span class="w" style="--i:{i}">{E(w)} </span>' for i, w in enumerate(words))

    # Estancias
    st = d["estancias"]
    story_imgs = "\n      ".join(
        f'<img class="story-img{" on" if i == 0 else ""}" data-img="{i}" src="{img(s["foto"]["src"])}" alt="{E(s["foto"]["alt"])}" loading="{"eager" if i == 0 else "lazy"}">'
        for i, s in enumerate(st))
    story_dots = "".join(f'<span class="dot{" on" if i == 0 else ""}" data-dot="{i}"></span>' for i in range(len(st)))
    story_steps = "\n      ".join(f'''<article class="story-step{" on" if i == 0 else ""}" data-step="{i}">
        <img class="step-img" src="{img(s["foto"]["src"])}" alt="" aria-hidden="true" loading="lazy">
        <span class="num">{i + 1:02d}</span>
        <h2>{E(s["titulo"])}</h2>
        <p>{E(s["texto"])}</p>
        <ul class="tags">{"".join(f"<li>{E(t)}</li>" for t in s["tags"])}</ul>
      </article>''' for i, s in enumerate(st))

    # Galería
    fotos = d["fotos"]
    gallery = "\n    ".join(f'''<button type="button" class="g-card" data-open="{i}" aria-label="Ampliar foto: {E(f["label"])}">
      <span class="g-frame"><img class="card-img" src="{img(f["src"])}" alt="{E(f["alt"])}" loading="lazy"></span>
      <span class="g-label">{E(f["label"])}</span>
    </button>''' for i, f in enumerate(fotos))
    photos_json = json.dumps([{"src": img(f["src"]), "label": f["label"], "alt": f["alt"]} for f in fotos], ensure_ascii=False)

    # Cifras
    facts = "\n    ".join(
        f'<div class="fact" data-reveal style="--d:{i * 90}ms"><dt>{E(c["label"])}</dt><dd>{E(c["valor"])}{f" <small>{E(c["unidad"])}</small>" if c.get("unidad") else ""}</dd></div>'
        for i, c in enumerate(d["cifras"]))
    facts += f'\n    <div class="fact dark" data-reveal style="--d:{len(d["cifras"]) * 90}ms"><dt>Precio</dt><dd class="price">{E(d["precio"])}</dd><dd class="sub">{E(d["precioNota"])}</dd></div>'

    portal = d.get("portal")
    share = f'''<div class="share">
    <span>Compartir</span>
    <a class="sbtn" id="share-wa" href="https://wa.me/" target="_blank" rel="noopener">WhatsApp</a>
    <button type="button" class="sbtn" id="share-copy">Copiar enlace</button>
    {f'<a class="sbtn" href="{E(portal["url"])}" target="_blank" rel="noopener">Ver en {E(portal["nombre"])}</a>' if portal else ""}
  </div>'''

    # Vídeo / tour 3D
    tour = d.get("tour")
    tour_html, tour_nav = "", ""
    if tour:
        tour_nav = '<a href="#tour">Tour 3D</a>' if tour.get("tour3d") else '<a href="#tour">Vídeo</a>'
        btn = ""
        if tour.get("tour3d"):
            btn = f'''<a class="pill tour3d" href="{E(tour["tour3d"])}" target="_blank" rel="noopener"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/></svg>Abrir el tour virtual 3D</a>'''
        tour_html = f'''
<section id="tour" class="tour" data-progress="through" aria-label="Vídeo y tour 3D">
  <div class="wrap">
    <div class="tour-head" data-reveal>
      <span class="eyebrow">{E(tour["etiqueta"])}</span>
      <h2 class="h2">{E(tour["titulo"])}</h2>
      <p class="lead">{E(tour["texto"])}</p>
    </div>
    <div class="tour-frame">
      <video src="{img(tour["video"])}" poster="{img(tour["poster"])}" autoplay muted loop playsinline preload="metadata" aria-label="Vídeo de la vivienda"></video>
    </div>
    {btn}
  </div>
</section>'''

    ficha = "\n      ".join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in d["ficha"])
    z = d["zona"]
    places = "\n      ".join(
        f'<li class="place" data-reveal style="--d:{i * 70}ms"><span class="pn">{E(p["nombre"])}</span><span class="pt">{E(p.get("tiempo") or "")}</span><span class="pk">{E(p["nota"])}</span></li>'
        for i, p in enumerate(z["lugares"]))
    znota = f'<p class="note">{E(z["nota"])}</p>' if z.get("nota") else ""

    css = (TPL / "estilos.css").read_text(encoding="utf-8")
    share_text = f'{d["titular1"]} {d["titular2"]} {d["resumen"]}'
    js = ((TPL / "script.js").read_text(encoding="utf-8")
          .replace("__PHOTOS__", photos_json)
          .replace("__TEL__", ag["telefono"])
          .replace("__SHARE__", json.dumps(share_text, ensure_ascii=False)))

    seo = d["seo"]
    ARROW_L = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>'
    ARROW_R = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
    CLOSE = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    ref = d["ref"]

    page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(seo["titulo"])}</title>
<meta name="description" content="{E(seo["descripcion"])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{E(seo["ogTitulo"])}">
<meta property="og:description" content="{E(seo["ogDescripcion"])}">
<meta property="og:image" content="{url}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FBF8F4">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<script>if(!matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('motion')</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:ital,wght@0,300..700;1,300..500&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="{img(d["portada"]["src"])}">
<style>
{css}</style>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>

<header class="nav">
  <div class="nav-in">
    <a href="#inicio" aria-label="Adrián Botiza Inmobiliaria, inicio"><img src="img/logo-ab.png" alt="Adrián Botiza Inmobiliaria" width="299" height="297"></a>
    <nav class="nav-links" aria-label="Secciones">
      <a href="#casa">La vivienda</a>
      <a href="#galeria">Fotos</a>
      {tour_nav}
      <a href="#ubicacion">Ubicación</a>
      <a class="pill" href="#contacto">Visitar</a>
    </nav>
  </div>
</header>

<main id="contenido">
<section id="inicio" class="hero" data-progress="pin" aria-label="Portada">
  <div class="hero-pin">
    <div class="hero-media"><img src="{img(d["portada"]["src"])}" alt="{E(d["portada"]["alt"])}" fetchpriority="high"></div>
    <div class="hero-copy">
      <div class="wrap">
        <span class="chip">{E(d["etiqueta"])}</span>
        <h1>{E(d["titular1"])}<br><em>{E(d["titular2"])}</em></h1>
        <p>{E(d["entradilla"])}</p>
      </div>
    </div>
    <div class="hero-after"><p>{E(d["resumen"])}</p></div>
  </div>
</section>

<section class="facts" aria-label="Datos principales">
  <dl>
    {facts}
  </dl>
  {share}
</section>

<section id="casa" class="statement" data-progress="through" aria-label="La vivienda" style="--n:{len(words)}">
  <p>{words_html}</p>
</section>

<section class="story" aria-label="Estancias">
  <div class="wrap">
    <div class="story-media" aria-hidden="true">
      {story_imgs}
      <div class="dots">{story_dots}</div>
    </div>
    <div class="steps">
      {story_steps}
    </div>
  </div>
</section>

<section id="galeria" class="gallery" aria-label="Galería de fotos">
  <div class="gal-head">
    <div data-reveal><span class="label">GALERÍA · {len(fotos)} FOTOS</span><h2 class="h2">{E(d["galeriaTitulo"])}</h2></div>
    <div class="arrows">
      <button type="button" class="arrow l" data-scroll="-1" aria-label="Fotos anteriores">{ARROW_L}</button>
      <button type="button" class="arrow r" data-scroll="1" aria-label="Fotos siguientes">{ARROW_R}</button>
    </div>
  </div>
  <div class="track" id="gal-track">
    {gallery}
  </div>
</section>
{tour_html}

<section class="ficha" aria-label="Ficha técnica"{' style="padding-top:140px"' if not tour else ""}>
  <div class="box">
    <div class="intro" data-reveal><h2 style="font-size:48px;line-height:1;letter-spacing:-.03em">La ficha.</h2><p class="lead" style="font-size:18px">Todo lo que necesitas saber, de un vistazo.</p></div>
    <dl data-reveal style="--d:120ms">
      {ficha}
    </dl>
  </div>
</section>

<section id="ubicacion" class="loc" aria-label="Ubicación">
  <div class="wrap">
    <div class="parallax" data-progress="through" data-reveal="zoom">
      <img src="{img(z["foto"]["src"])}" alt="{E(z["foto"]["alt"])}" loading="lazy">
      <div class="cap"><span style="font-size:15px;letter-spacing:.08em">UBICACIÓN</span><h2>{E(z["titulo"])}</h2></div>
    </div>
    <p class="lead" data-reveal style="max-width:760px">{E(z["texto"])}</p>
    <ul class="places">
      {places}
    </ul>
    {znota}
  </div>
</section>

<section id="contacto" class="contact" aria-label="Contacto">
  <div class="box" data-reveal>
    <div class="side">
      <h2 class="h2">Ven a <em>conocerlo.</em></h2>
      <p class="lead">Déjanos tus datos y te llamamos para organizar la visita cuando mejor te venga.</p>
      <div class="agent"><img src="img/logo-ab.png" alt="" aria-hidden="true"><div><b>{E(ag["nombre"])}</b><span>Adrián Botiza Inmobiliaria</span></div></div>
      <div class="ghosts">
        <a class="ghost" href="tel:+34{tel}">Llamar · {E(ag["telefono"])}</a>
        <a class="ghost" href="https://wa.me/34{wa}?text={E(d["mensaje"])}">WhatsApp · {E(ag["whatsapp"])}</a>
      </div>
    </div>

    <form id="form" action="https://formsubmit.co/{E(d["formEmail"])}" method="POST">
      <input type="hidden" name="_subject" value="Nueva solicitud de visita · {E(d["etiqueta"].replace("En venta · ", ""))} ({E(ref)})">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_captcha" value="false">
      <input type="hidden" name="Inmueble" value="{E(d["titular1"] + " " + d["titular2"])} · Ref. {E(ref)}">
      <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="row">
        <div class="f"><label for="f-nombre">Nombre</label><input class="field" id="f-nombre" name="Nombre" type="text" autocomplete="name" required></div>
        <div class="f"><label for="f-tel">Teléfono</label><input class="field" id="f-tel" name="Teléfono" type="tel" autocomplete="tel" required></div>
      </div>
      <div class="f"><label for="f-email">Email</label><input class="field" id="f-email" name="email" type="email" autocomplete="email"></div>
      <div class="f"><label for="f-msg">Mensaje</label><textarea class="field" id="f-msg" name="Mensaje" rows="4">{E(d["mensaje"])}</textarea></div>
      <div class="check"><input id="f-priv" type="checkbox" name="Privacidad" value="Aceptada" required><label for="f-priv">Acepto la política de privacidad y que Adrián Botiza Inmobiliaria me contacte sobre este inmueble.</label></div>
      <button class="pill" type="submit">Solicitar visita</button>
      <p class="msg" id="form-msg" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <img src="img/logo-ab.png" alt="Adrián Botiza Inmobiliaria">
    <span><a href="tel:+34{tel}">{E(ag["telefono"])}</a> · Ref. {E(ref)} · {E(d["pie"])}</span>
  </div>
</footer>

<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Visor de fotos" hidden>
  <div class="lb-top"><span id="lb-cap"></span><button type="button" class="round close" id="lb-close" aria-label="Cerrar visor">{CLOSE}</button></div>
  <div class="lb-mid">
    <button type="button" class="round" id="lb-prev" aria-label="Foto anterior">{ARROW_L}</button>
    <img id="lb-img" src="" alt="">
    <button type="button" class="round" id="lb-next" aria-label="Foto siguiente">{ARROW_R}</button>
  </div>
</div>

<script>
{js}</script>
</body>
</html>
'''
    # Comprobación: todas las imágenes referenciadas existen
    missing = sorted({m for m in re.findall(r'img/([\w.-]+)', page) if not (base / "img" / m).exists()})
    if missing:
        sys.exit(f"Faltan archivos en {slug}/img/: {', '.join(missing)}")
    out = base / "index.html"
    out.write_text(page, encoding="utf-8")
    print("ok", out, len(page))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 build.py <carpeta-del-inmueble>")
    build(sys.argv[1])
