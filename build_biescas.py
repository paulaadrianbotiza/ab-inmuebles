#!/usr/bin/env python3
"""Genera biescas/index.html a partir de los datos del inmueble."""
import html, json, pathlib

E = html.escape

photos = [
    ("salon.jpg", "Salón", "Salón con muro de piedra, sofás y estufa de leña"),
    ("salon-2.jpg", "Salón", "Salón visto hacia la entrada, con escalera de madera"),
    ("vistas.jpg", "Vistas", "Vistas a las montañas del Valle de Tena"),
    ("terraza.jpg", "Terraza", "Terraza con mesa y sillas de forja"),
    ("dorm-principal.jpg", "Dormitorio principal", "Dormitorio principal con vigas de madera y balcón"),
    ("dorm-principal-2.jpg", "Dormitorio principal", "Dormitorio principal con armario empotrado"),
    ("buhardilla.jpg", "Buhardilla", "Dormitorio en la buhardilla con ventana de tejado"),
    ("buhardilla-2.jpg", "Buhardilla", "Zona de estar en la buhardilla con techo de madera"),
    ("dorm-literas.jpg", "Dormitorio de literas", "Dormitorio con literas y cama individual"),
    ("dorm-literas-2.jpg", "Dormitorio de literas", "Dormitorio de literas con armario blanco"),
    ("dorm-infantil.jpg", "Dormitorio", "Dormitorio con cama blanca y vigas de madera"),
    ("dorm-individual.jpg", "Dormitorio", "Dormitorio individual con ventana"),
    ("dorm-banco.jpg", "Dormitorio", "Dormitorio con banco de madera y burra para ropa"),
    ("bano-1.jpg", "Baño", "Baño con plato de ducha y azulejo gris"),
    ("bano-2.jpg", "Baño", "Baño con ducha y espejo de madera"),
]

story = [
    ("01", "Salón-cocina para reunirse", "En la planta baja, salón y cocina comparten 33 m² junto al muro de piedra vista y bajo vigas de madera. La estufa de leña lo convierte en el sitio donde acabar cada día de montaña.", ["Piedra vista", "Estufa de leña", "Cocina equipada"], "salon.jpg", "Salón con muro de piedra y estufa de leña"),
    ("02", "Cinco dormitorios", "Repartidos en dos plantas, cada una con su baño: un dormitorio con balcón, un cuarto de literas y habitaciones individuales. Hasta 9 personas duermen cómodas.", ["9 plazas", "Dormitorio con balcón", "Un baño por planta"], "dorm-principal.jpg", "Dormitorio principal con vigas y balcón"),
    ("03", "La buhardilla", "Toda la última planta es un dormitorio de 25 m² bajo la cubierta de madera, con ventana al cielo y sitio para un rincón de estar.", ["25 m²", "Techo de madera", "Ventana de tejado"], "buhardilla-2.jpg", "Buhardilla con techo de madera y ventana de tejado"),
    ("04", "Terraza con vistas", "Para el café de la mañana o la cena de verano, con las montañas del valle y los tejados del pueblo como paisaje.", ["Terraza", "Vistas a la montaña"], "terraza.jpg", "Terraza con mesa de forja y vistas"),
]

places = [
    ("Panticosa", "20 min", "16 km · estación de esquí"),
    ("Formigal", "25 min", "23 km · estación de esquí"),
    ("Jaca", "35 min", "30 km"),
    ("Francia", "35 min", "30 km · Portalet"),
    ("Huesca", "55 min", "67 km"),
    ("Zaragoza", "1 h 35", "137 km"),
]

ficha = [
    ("Tipo", "Casa de pueblo en esquina"), ("Superficie construida", "191 m²"), ("Superficie útil", "124 m²"),
    ("Parcela", "53 m²"), ("Plantas", "4"), ("Dormitorios", "5"), ("Baños", "2"),
    ("Construcción", "1735 · rehabilitada en 2009"), ("Estado", "Para entrar a vivir"),
    ("Calefacción", "Gasóleo + estufa de leña"), ("Exteriores", "Terraza y balcón"),
    ("Uso actual", "Vivienda de uso turístico"), ("Garaje", "No"), ("Certificado energético", "En trámite"),
]

plantas = [
    ("Planta baja", "34 m²", "Salón-cocina de 33 m² con estufa de leña"),
    ("Planta primera", "30 m²", "2 dormitorios, baño y terraza"),
    ("Planta segunda", "30 m²", "2 dormitorios y baño"),
    ("Bajo cubierta", "30 m²", "Dormitorio de 25 m² con ventana de tejado"),
]

negocio = [
    ("Licencia definitiva", "Vivienda de uso turístico inscrita en el Registro de Turismo de Aragón."),
    ("2 espigas · 9 plazas", "La licencia se transmite al comprador comunicando el cambio de titular al Registro de Turismo de Aragón."),
    ("Amueblada y equipada", "Se vende con el mobiliario y el equipamiento, lista para seguir alquilando."),
    ("En pleno Valle de Tena", "En el centro de Biescas, a 20 minutos de Panticosa y 25 de Formigal."),
]

phrase = ("Una casa de 1735 hecha para quedarse: piedra vista, vigas de madera, la estufa de leña "
          "encendida y las montañas del Valle de Tena asomando por el balcón.")

FORM_EMAIL = "paula@adrianbotiza.es"
REF = "PR00632"

words_html = "".join(f'<span class="w" style="--i:{i}">{E(w)} </span>' for i, w in enumerate(phrase.split()))
n_words = len(phrase.split())

story_imgs = "\n".join(
    f'<img class="story-img{" on" if i == 0 else ""}" data-img="{i}" src="img/{src}" alt="{E(alt)}" loading="{"eager" if i == 0 else "lazy"}">'
    for i, (_, _, _, _, src, alt) in enumerate(story))
story_dots = "".join(f'<span class="dot{" on" if i == 0 else ""}" data-dot="{i}"></span>' for i in range(len(story)))
story_steps = "\n".join(f'''<article class="story-step{" on" if i == 0 else ""}" data-step="{i}">
  <img class="step-img" src="img/{src}" alt="" aria-hidden="true" loading="lazy">
  <span class="num">{num}</span>
  <h2>{E(t)}</h2>
  <p>{E(txt)}</p>
  <ul class="tags">{"".join(f"<li>{E(tag)}</li>" for tag in tags)}</ul>
</article>''' for i, (num, t, txt, tags, src, alt) in enumerate(story))

gallery = "\n".join(f'''<button type="button" class="g-card" data-open="{i}" aria-label="Ampliar foto: {E(label)}">
  <span class="g-frame"><img class="card-img" src="img/{src}" alt="{E(alt)}" loading="lazy"></span>
  <span class="g-label">{E(label)}</span>
</button>''' for i, (src, label, alt) in enumerate(photos))

places_html = "\n".join(f'''<li class="place" data-reveal style="--d:{i*70}ms"><span class="pn">{E(n)}</span><span class="pt">{E(t)}</span><span class="pk">{E(k)}</span></li>'''
                        for i, (n, t, k) in enumerate(places))
plantas_html = "\n".join(f'''<li class="planta" data-reveal style="--d:{i*90}ms"><span class="lvl">0{i+1}</span><h3>{E(n)}</h3><p>{E(d)}</p><span class="m2">{E(m.split()[0])}<small>m² útiles</small></span></li>'''
                         for i, (n, m, d) in enumerate(plantas))
negocio_html = "\n".join(f'<li data-reveal style="--d:{i*90}ms"><b>{E(t)}</b><span>{E(d)}</span></li>' for i, (t, d) in enumerate(negocio))
ficha_html = "\n".join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in ficha)
photos_json = json.dumps([{"src": f"img/{s}", "label": l, "alt": a} for s, l, a in photos], ensure_ascii=False)

ARROW_L = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>'
ARROW_R = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
CLOSE = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'

page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Casa de pueblo en venta en Biescas (Valle de Tena) · Adrián Botiza Inmobiliaria</title>
<meta name="description" content="Casa de pueblo de 1735 rehabilitada en venta en Biescas, Valle de Tena: 191 m², 5 dormitorios, 2 baños, 9 plazas y licencia de vivienda de uso turístico. A 20 minutos de Panticosa y 25 de Formigal.">
<meta property="og:type" content="website">
<meta property="og:title" content="Casa de pueblo en venta en Biescas · Valle de Tena">
<meta property="og:description" content="191 m² · 5 dormitorios · 9 plazas · Licencia turística. Piedra, madera y Pirineo.">
<meta property="og:image" content="img/og.jpg">
<meta name="theme-color" content="#FBF8F4">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<script>if(!matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('motion')</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:ital,wght@0,300..700;1,300..500&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="img/salon.jpg">
<style>
:root{{--bg:#FBF8F4;--sand:#F1EAE0;--ink:#2B2724;--txt:#4A4643;--mut:#6B645E;--line:#DDD2C4;--red:#EF3340;--screen:860px}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:Jost,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}}
img{{display:block;max-width:100%}}
input,textarea,button{{font:inherit}}
a{{color:var(--ink)}}a:hover{{color:var(--red)}}
h1,h2{{font-weight:400;margin:0}}
.wrap{{max-width:1280px;margin:0 auto}}
.eyebrow{{font-size:15px;letter-spacing:.08em;font-weight:600;color:var(--red)}}
.h2{{font-size:clamp(40px,5vw,64px);line-height:1;letter-spacing:-.03em}}
.lead{{margin:0;font-size:20px;line-height:1.6;color:var(--txt)}}
.skip{{position:absolute;left:-9999px}}.skip:focus{{left:16px;top:16px;z-index:100;background:#fff;padding:12px 16px;border-radius:8px}}

.motion [data-reveal]{{opacity:0;transform:translateY(36px);transition:opacity 1s cubic-bezier(.2,.7,.2,1),transform 1.1s cubic-bezier(.2,.7,.2,1);transition-delay:var(--d,0ms)}}
.motion [data-reveal].in{{opacity:1;transform:none}}
.motion [data-reveal="zoom"]{{transform:scale(.94)}}
.motion [data-reveal="zoom"].in{{transform:none}}

header.nav{{position:sticky;top:0;z-index:40;background:rgba(251,248,244,.82);backdrop-filter:saturate(1.4) blur(18px);-webkit-backdrop-filter:saturate(1.4) blur(18px);border-bottom:1px solid rgba(43,39,36,.08)}}
.nav-in{{max-width:1280px;margin:0 auto;padding:8px 24px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px}}
.nav-in img{{height:60px;width:auto}}
.nav-links{{display:flex;flex-wrap:wrap;align-items:center;gap:28px;font-size:16px}}
.nav-links a{{text-decoration:none}}
.pill{{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;color:#fff!important;background:var(--red);border:0;border-radius:999px;font-weight:700;font-size:19px;min-height:48px;padding:10px 22px;cursor:pointer;transition:transform .3s ease,box-shadow .3s ease}}
.pill:hover{{transform:translateY(-2px);box-shadow:0 10px 24px rgba(239,51,64,.28)}}
@media (max-width:700px){{.nav-links a:not(.pill){{display:none}}.nav-in img{{height:48px}}}}

.hero{{position:relative;height:calc(var(--screen) * 1.8)}}
.hero-pin{{position:sticky;top:var(--nav,76px);height:calc(var(--screen) - var(--nav,76px));overflow:hidden}}
.hero-media{{position:absolute;inset:0;clip-path:inset(calc(var(--p,0)*6%) calc(var(--p,0)*4.5%) calc(var(--p,0)*6%) calc(var(--p,0)*4.5%) round calc(var(--p,0)*36px));will-change:clip-path}}
.hero-media img{{width:100%;height:100%;object-fit:cover;transform:scale(calc(1.14 - var(--p,0)*.14));will-change:transform}}
.hero-media::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,13,0) 35%,rgba(20,16,13,.72) 100%)}}
.hero-copy{{position:absolute;left:0;right:0;bottom:0;padding:0 24px 64px;opacity:calc(1 - var(--p,0)*2.2);transform:translateY(calc(var(--p,0)*-80px))}}
.hero-copy .wrap{{display:flex;flex-direction:column;gap:20px;color:#fff}}
.chip{{align-self:flex-start;font-size:15px;letter-spacing:.06em;padding:8px 16px;border-radius:999px;background:rgba(255,255,255,.18);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border:1px solid rgba(255,255,255,.3)}}
.hero h1{{font-size:clamp(52px,8vw,124px);line-height:.92;letter-spacing:-.035em}}
.hero h1 em{{font-weight:300}}
.hero-copy p{{margin:0;max-width:560px;font-size:20px;line-height:1.5;color:rgba(255,255,255,.92)}}
.hero-after{{position:absolute;left:0;right:0;bottom:9%;padding:0 24px;display:flex;justify-content:center;opacity:calc((var(--p,0) - .55)*3);transform:translateY(calc((1 - var(--p,0))*40px))}}
.hero-after p{{margin:0;padding:14px 26px;border-radius:999px;background:rgba(251,248,244,.92);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);font-size:18px;text-align:center}}

.facts{{padding:40px 24px 0}}
.facts dl{{max-width:1280px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:16px}}
.fact{{background:#fff;border-radius:24px;padding:28px;display:flex;flex-direction:column;gap:6px;box-shadow:0 1px 2px rgba(43,39,36,.04),0 12px 32px rgba(43,39,36,.06)}}
.fact dt{{font-size:15px;color:var(--mut)}}
.fact dd{{margin:0;font-size:44px;letter-spacing:-.03em}}
.fact dd small{{font-size:24px}}
.fact .sub2{{font-size:15px;color:var(--mut);letter-spacing:0}}
.fact.dark{{background:var(--ink);color:var(--bg)}}
.fact.dark dt,.fact.dark .sub{{color:#D9CFC4;font-size:14px}}
.fact.dark dd{{font-size:34px;line-height:1.15;letter-spacing:-.02em}}

.statement{{padding:160px 24px 140px}}
.statement p{{max-width:1080px;margin:0 auto;font-size:clamp(32px,4.4vw,60px);line-height:1.18;letter-spacing:-.025em}}
.motion .w{{opacity:clamp(.16, calc(var(--p,1) * {n_words} * 1.35 - var(--i,0)), 1);transition:opacity .2s linear}}

.story{{padding:0 24px 80px}}
.story .wrap{{display:flex;flex-wrap:wrap;gap:72px;align-items:flex-start}}
.story-media{{flex:1 1 520px;min-width:0;position:sticky;top:112px;height:640px;border-radius:32px;overflow:hidden;background:#E9E1D6;box-shadow:0 30px 60px rgba(43,39,36,.14)}}
.story-img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.08);transition:opacity .9s ease,transform 1.6s cubic-bezier(.2,.7,.2,1)}}
.story-img.on{{opacity:1;transform:none}}
.dots{{position:absolute;left:24px;bottom:24px;display:flex;gap:8px}}
.dot{{display:block;height:6px;width:6px;border-radius:3px;background:#fff;opacity:.6;transition:width .5s ease,opacity .5s ease}}
.dot.on{{width:28px;opacity:1}}
.steps{{flex:999 1 400px;min-width:0;display:flex;flex-direction:column}}
.story-step{{min-height:640px;display:flex;flex-direction:column;justify-content:center;gap:18px;opacity:.32;transition:opacity .6s ease}}
.story-step.on{{opacity:1}}
.story-step .num{{font-size:15px;color:var(--red);font-weight:600;letter-spacing:.08em}}
.story-step h2{{font-size:48px;line-height:1.02;letter-spacing:-.03em}}
.story-step p{{margin:0;font-size:20px;line-height:1.6;color:var(--txt);max-width:520px}}
.tags{{list-style:none;margin:6px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}}
.tags li{{font-size:15px;padding:8px 14px;border-radius:999px;background:var(--sand)}}
.step-img{{display:none;width:100%;height:280px;object-fit:cover;border-radius:24px}}
@media (max-width:860px){{.story-media{{display:none}}.step-img{{display:block}}.story-step{{min-height:0;opacity:1;padding:32px 0}}}}

.gallery{{background:var(--ink);color:var(--bg);padding:120px 0}}
.gal-head{{max-width:1280px;margin:0 auto;padding:0 24px 40px;display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:20px}}
.gal-head .label{{font-size:15px;color:#D9CFC4;letter-spacing:.08em}}
.gal-head h2{{color:#fff;margin-top:12px}}
.arrows{{display:flex;gap:10px}}
.arrow{{width:52px;height:52px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center}}
.arrow.l{{border:1px solid rgba(251,248,244,.35);background:transparent;color:var(--bg)}}
.arrow.r{{border:0;background:var(--bg);color:var(--ink)}}
.track{{display:flex;gap:20px;overflow-x:auto;padding:0 max(24px,calc((100% - 1232px)/2)) 8px;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:none}}
.track::-webkit-scrollbar{{display:none}}
.g-card{{flex:none;scroll-snap-align:start;width:min(78vw,560px);border:0;padding:0;background:transparent;color:inherit;cursor:zoom-in;text-align:left;display:flex;flex-direction:column;gap:14px}}
.g-frame{{display:block;width:100%;height:400px;border-radius:24px;overflow:hidden}}
.card-img{{width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}}
.g-card:hover .card-img,.g-card:focus-visible .card-img{{transform:scale(1.05)}}
.g-card:focus-visible{{outline:3px solid var(--red);outline-offset:4px;border-radius:24px}}
.g-label{{font-size:17px;color:#D9CFC4}}
@media (max-width:700px){{.g-frame{{height:300px}}}}

.tour{{padding:140px 24px}}
.tour .wrap{{display:flex;flex-direction:column;align-items:center;gap:48px}}
.tour-head{{max-width:760px;text-align:center;display:flex;flex-direction:column;gap:18px;align-items:center}}
.tour-frame{{width:100%;overflow:hidden;background:var(--ink);box-shadow:0 40px 80px rgba(43,39,36,.22);transform:scale(calc(.86 + var(--p,1)*.14));border-radius:calc(48px - var(--p,1)*20px)}}
.tour-frame video{{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}}

.plantas{{padding:40px 24px 120px}}
.plantas .wrap{{display:flex;flex-direction:column;gap:40px}}
.plantas ol{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}}
.planta{{position:relative;background:#fff;border-radius:28px;padding:28px;display:flex;flex-direction:column;gap:10px;min-height:220px;box-shadow:0 1px 2px rgba(43,39,36,.04),0 12px 32px rgba(43,39,36,.06)}}
.planta .lvl{{font-size:15px;color:var(--red);font-weight:600;letter-spacing:.08em}}
.planta h3{{margin:0;font-weight:400;font-size:28px;letter-spacing:-.02em}}
.planta .m2{{font-size:44px;letter-spacing:-.03em;margin-top:auto}}
.planta .m2 small{{font-size:16px;color:var(--mut);letter-spacing:0;margin-left:6px}}
.planta p{{margin:0;font-size:17px;line-height:1.5;color:var(--txt)}}
.negocio{{padding:0 24px 140px}}
.negocio .box{{max-width:1280px;margin:0 auto;background:var(--ink);color:var(--bg);border-radius:40px;padding:clamp(32px,5vw,80px);display:flex;flex-direction:column;gap:48px}}
.negocio .head{{max-width:820px;display:flex;flex-direction:column;gap:18px}}
.negocio .label{{font-size:15px;color:#D9CFC4;letter-spacing:.08em}}
.negocio h2{{color:#fff}}
.negocio .lead{{color:#E6DDD2}}
.negocio ul{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}}
.negocio li{{border:1px solid rgba(251,248,244,.18);border-radius:24px;padding:26px;display:flex;flex-direction:column;gap:10px}}
.negocio li b{{font-weight:500;font-size:22px;color:#fff}}
.negocio li span{{font-size:16px;line-height:1.55;color:#D9CFC4}}
.negocio .cta{{display:flex;flex-wrap:wrap;align-items:center;gap:20px}}
.negocio .cta p{{margin:0;font-size:16px;color:#D9CFC4}}
.ficha{{padding:0 24px 140px}}
.ficha .box{{max-width:1280px;margin:0 auto;background:var(--sand);border-radius:40px;padding:clamp(32px,5vw,72px);display:flex;flex-wrap:wrap;gap:56px}}
.ficha .intro{{flex:1 1 320px;display:flex;flex-direction:column;gap:16px}}
.ficha dl{{flex:999 1 560px;min-width:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));column-gap:40px;font-size:17px}}
.ficha dl div{{display:flex;justify-content:space-between;gap:16px;padding:16px 0;border-bottom:1px solid var(--line)}}
.ficha dt{{color:var(--mut)}}.ficha dd{{margin:0;text-align:right}}

.loc{{padding:0 24px 140px}}
.loc .wrap{{display:flex;flex-direction:column;gap:32px}}
.parallax{{position:relative;height:620px;border-radius:40px;overflow:hidden}}
.parallax img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:translateY(calc((var(--p,.5) - .5)*-90px)) scale(1.16)}}
.parallax::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,13,.55) 0%,rgba(20,16,13,0) 55%)}}
.parallax .cap{{position:absolute;z-index:1;left:0;right:0;top:0;padding:clamp(28px,5vw,64px);display:flex;flex-direction:column;gap:12px;color:#fff}}
.parallax h2{{font-size:clamp(40px,5.6vw,76px);line-height:.98;letter-spacing:-.03em;max-width:820px}}
@media (max-width:700px){{.parallax{{height:440px}}}}
.places{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px}}
.place{{background:#fff;border-radius:22px;padding:22px 24px;display:flex;flex-direction:column;gap:6px;box-shadow:0 1px 2px rgba(43,39,36,.04),0 10px 28px rgba(43,39,36,.06)}}
.pn{{font-size:18px;font-weight:500}}.pt{{font-size:30px;letter-spacing:-.02em}}.pk{{font-size:15px;color:var(--mut)}}
.note{{margin:0;font-size:14px;color:var(--mut)}}

.contact{{padding:0 24px 120px}}
.contact .box{{max-width:1280px;margin:0 auto;background:#fff;border-radius:40px;padding:clamp(28px,5vw,72px);display:flex;flex-wrap:wrap;gap:56px;box-shadow:0 1px 2px rgba(43,39,36,.04),0 30px 70px rgba(43,39,36,.08)}}
.contact .side{{flex:1 1 340px;display:flex;flex-direction:column;gap:22px}}
.contact h2 em{{font-weight:300}}
.agent{{display:flex;align-items:center;gap:16px;padding:18px;border-radius:22px;background:var(--bg)}}
.agent img{{width:64px;height:64px;object-fit:contain}}
.agent b{{font-weight:600;font-size:18px;display:block}}.agent span{{font-size:15px;color:var(--mut)}}
.ghosts{{display:flex;flex-wrap:wrap;gap:10px}}
.ghost{{text-decoration:none;color:var(--ink);border:1.5px solid var(--ink);padding:12px 20px;border-radius:999px;font-weight:500;min-height:48px;display:inline-flex;align-items:center;transition:background .3s ease,color .3s ease}}
.ghost:hover{{background:var(--ink);color:#fff}}
form{{flex:999 1 520px;min-width:0;display:flex;flex-direction:column;gap:18px}}
.row{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}}
.f{{display:flex;flex-direction:column;gap:8px}}
.f label{{font-size:15px;font-weight:500}}
.field{{height:54px;padding:0 18px;border:1.5px solid #8F877F;border-radius:16px;background:var(--bg);font-size:17px;color:var(--ink)}}
textarea.field{{height:auto;padding:14px 18px;resize:vertical}}
.field:focus{{outline:none;border-color:var(--ink);box-shadow:0 0 0 4px rgba(43,39,36,.12)}}
.check{{display:flex;align-items:flex-start;gap:12px}}
.check input{{width:22px;height:22px;margin:1px 0 0;accent-color:var(--ink);flex:none}}
.check label{{font-size:15px;line-height:1.5;color:var(--mut)}}
form .pill{{align-self:flex-start;padding:14px 32px;min-height:56px}}
form .pill[disabled]{{opacity:.6;cursor:wait}}
.msg{{margin:0;font-size:17px;font-weight:500}}
.msg.err{{color:#B3261E}}
.hp{{position:absolute;left:-9999px}}

footer{{border-top:1px solid #E8E0D5}}
footer .wrap{{padding:32px 24px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;font-size:15px;color:var(--mut)}}
footer img{{height:56px;width:auto}}

.lb{{position:fixed;inset:0;z-index:60;background:rgba(28,24,21,.95);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;padding:24px}}
.lb[hidden]{{display:none}}
.lb-top,.lb-mid{{width:100%;max-width:1200px;display:flex;align-items:center}}
.lb-top{{justify-content:space-between;color:var(--bg)}}
.lb-mid{{gap:14px}}
.lb-mid img{{flex:1 1 auto;min-width:0;max-height:80vh;object-fit:contain;border-radius:16px}}
.round{{flex:none;width:52px;height:52px;border:0;border-radius:50%;background:var(--bg);color:var(--ink);cursor:pointer;display:flex;align-items:center;justify-content:center}}
.round.close{{width:48px;height:48px;background:rgba(251,248,244,.12);color:#fff}}
@media (max-width:700px){{.lb-mid .round{{display:none}}}}

@media (prefers-reduced-motion: reduce){{
  html{{scroll-behavior:auto}}
  .hero,.parallax,.tour{{--p:0 !important}}
  .tour{{--p:1 !important}}
  .hero-after{{opacity:1;transform:none}}
}}
</style>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>

<header class="nav">
  <div class="nav-in">
    <a href="#inicio" aria-label="Adrián Botiza Inmobiliaria, inicio"><img src="img/logo-ab.png" alt="Adrián Botiza Inmobiliaria" width="299" height="297"></a>
    <nav class="nav-links" aria-label="Secciones">
      <a href="#casa">La casa</a>
      <a href="#galeria">Fotos</a>
      <a href="#plantas">Plantas</a>
      <a href="#negocio">Negocio</a>
      <a href="#ubicacion">Ubicación</a>
      <a class="pill" href="#contacto">Visitar</a>
    </nav>
  </div>
</header>

<main id="contenido">
<section id="inicio" class="hero" data-progress="pin" aria-label="Portada">
  <div class="hero-pin">
    <div class="hero-media"><img src="img/salon.jpg" alt="Salón con muro de piedra vista, vigas de madera y estufa de leña" fetchpriority="high"></div>
    <div class="hero-copy">
      <div class="wrap">
        <span class="chip">En venta · Biescas, Valle de Tena</span>
        <h1>Piedra, madera<br>y <em>Pirineo.</em></h1>
        <p>Una casa de pueblo con alma de montaña, lista para entrar a vivir.</p>
      </div>
    </div>
    <div class="hero-after"><p>191 m² · 5 dormitorios · 9 plazas · Licencia turística</p></div>
  </div>
</section>

<section class="facts" aria-label="Datos principales">
  <dl>
    <div class="fact" data-reveal style="--d:0ms"><dt>Superficie</dt><dd>191 <small>m²</small></dd><dd class="sub2">124 m² útiles</dd></div>
    <div class="fact" data-reveal style="--d:90ms"><dt>Dormitorios</dt><dd>5</dd></div>
    <div class="fact" data-reveal style="--d:180ms"><dt>Plazas</dt><dd>9</dd><dd class="sub2">2 baños</dd></div>
    <div class="fact" data-reveal style="--d:270ms"><dt>Construida en</dt><dd>1735</dd><dd class="sub2">Rehabilitada en 2009</dd></div>
    <div class="fact dark" data-reveal style="--d:360ms"><dt>Precio</dt><dd>A consultar</dd><dd class="sub">Ref. {REF} · En exclusiva</dd></div>
  </dl>
</section>

<section id="casa" class="statement" data-progress="through" aria-label="La casa">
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

<section id="plantas" class="plantas" aria-label="Distribución por plantas">
  <div class="wrap">
    <div data-reveal style="display:flex;flex-direction:column;gap:14px;max-width:760px">
      <span class="eyebrow">DISTRIBUCIÓN</span>
      <h2 class="h2">Cuatro plantas, una casa.</h2>
      <p class="lead">Cada planta tiene su sitio: la vida en común abajo y el descanso arriba, con un baño en cada planta de dormitorios.</p>
    </div>
    <ol>
      {plantas_html}
    </ol>
    <p class="note">Superficies útiles según planos de junio de 2026. Superficie útil total: 124 m².</p>
  </div>
</section>

<section id="galeria" class="gallery" aria-label="Galería de fotos">
  <div class="gal-head">
    <div data-reveal><span class="label">GALERÍA</span><h2 class="h2">Rincón a rincón.</h2></div>
    <div class="arrows">
      <button type="button" class="arrow l" data-scroll="-1" aria-label="Fotos anteriores">{ARROW_L}</button>
      <button type="button" class="arrow r" data-scroll="1" aria-label="Fotos siguientes">{ARROW_R}</button>
    </div>
  </div>
  <div class="track" id="gal-track">
    {gallery}
  </div>
</section>

<section id="tour" class="tour" data-progress="through" aria-label="Tour 3D">
  <div class="wrap">
    <div class="tour-head" data-reveal>
      <span class="eyebrow">TOUR VIRTUAL 3D</span>
      <h2 class="h2">Recórrela antes de venir.</h2>
      <p class="lead">Hemos escaneado la casa en 3D para que veas cómo se distribuye. Si te encaja, te la enseñamos en persona.</p>
    </div>
    <div class="tour-frame">
      <video src="img/tour.mp4" poster="img/tour-poster.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Vídeo del recorrido 3D de la casa"></video>
    </div>
  </div>
</section>

<section id="negocio" class="negocio" aria-label="Negocio de alquiler turístico">
  <div class="box" data-reveal>
    <div class="head">
      <span class="label">PARA INVERTIR</span>
      <h2 class="h2">Una casa con negocio en marcha.</h2>
      <p class="lead">Hoy funciona como vivienda de uso turístico con licencia y se vende junto con su actividad: puedes vivirla, alquilarla o las dos cosas.</p>
    </div>
    <ul>
      {negocio_html}
    </ul>
    <div class="cta">
      <a class="pill" href="#contacto" data-msg="Me interesa la casa de Biescas (Ref. {REF}) como inversión. ¿Podéis enviarme el dossier de rentabilidad?">Pedir dossier de rentabilidad</a>
      <p>Te enviamos ingresos, gastos y condiciones de la venta del negocio.</p>
    </div>
  </div>
</section>

<section class="ficha" aria-label="Ficha técnica">
  <div class="box">
    <div class="intro" data-reveal><h2 style="font-size:48px;line-height:1;letter-spacing:-.03em">La ficha.</h2><p class="lead" style="font-size:18px">Todo lo que necesitas saber, de un vistazo.</p></div>
    <dl data-reveal style="--d:120ms">
      {ficha_html}
    </dl>
  </div>
</section>

<section id="ubicacion" class="loc" aria-label="Ubicación">
  <div class="wrap">
    <div class="parallax" data-progress="through" data-reveal="zoom">
      <img src="img/vistas.jpg" alt="Vistas a las montañas del Valle de Tena desde la casa" loading="lazy">
      <div class="cap"><span style="font-size:15px;letter-spacing:.08em">UBICACIÓN</span><h2>Biescas, la puerta del Valle de Tena.</h2></div>
    </div>
    <p class="lead" data-reveal style="max-width:760px">Un pueblo con todos los servicios en pleno Pirineo aragonés, a un paso de las pistas de Formigal y Panticosa, de las rutas de montaña y de Francia.</p>
    <ul class="places">
      {places_html}
    </ul>
    <p class="note">Distancias por carretera y tiempos aproximados en coche desde Biescas.</p>
  </div>
</section>

<section id="contacto" class="contact" aria-label="Contacto">
  <div class="box" data-reveal>
    <div class="side">
      <h2 class="h2">Ven a <em>conocerla.</em></h2>
      <p class="lead">Déjanos tus datos y te llamamos para organizar la visita cuando mejor te venga.</p>
      <div class="agent"><img src="img/logo-ab.png" alt="" aria-hidden="true"><div><b>Adrián Botiza</b><span>Adrián Botiza Inmobiliaria</span></div></div>
      <div class="ghosts">
        <a class="ghost" href="tel:+34876645518">Llamar · 876 645 518</a>
        <a class="ghost" href="https://wa.me/34628907967?text={E('Hola, me interesa la casa de Biescas (Ref. ' + REF + ').')}">WhatsApp · 628 907 967</a>
      </div>
    </div>

    <form id="form" action="https://formsubmit.co/{FORM_EMAIL}" method="POST">
      <input type="hidden" name="_subject" value="Nueva solicitud de visita · Casa en Biescas ({REF})">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_captcha" value="false">
      <input type="hidden" name="Inmueble" value="Casa de pueblo en Biescas · Ref. {REF}">
      <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="row">
        <div class="f"><label for="f-nombre">Nombre</label><input class="field" id="f-nombre" name="Nombre" type="text" autocomplete="name" required></div>
        <div class="f"><label for="f-tel">Teléfono</label><input class="field" id="f-tel" name="Teléfono" type="tel" autocomplete="tel" required></div>
      </div>
      <div class="f"><label for="f-email">Email</label><input class="field" id="f-email" name="email" type="email" autocomplete="email"></div>
      <div class="f"><label for="f-msg">Mensaje</label><textarea class="field" id="f-msg" name="Mensaje" rows="4">Me interesa la casa de Biescas (Ref. {REF}). Me gustaría visitarla.</textarea></div>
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
    <span><a href="tel:+34876645518">876 645 518</a> · Ref. {REF} · Certificado energético en trámite. Información orientativa, no contractual.</span>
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
(function(){{
  var root = document.documentElement;
  var motion = root.classList.contains('motion');
  var navEl = document.querySelector('header.nav');
  function setScreen(){{ root.style.setProperty('--screen', Math.min(window.innerHeight, 980) + 'px'); root.style.setProperty('--nav', navEl.offsetHeight + 'px'); }}
  setScreen();

  // Aparición al entrar en pantalla
  var reveals = document.querySelectorAll('[data-reveal]');
  if (motion && 'IntersectionObserver' in window) {{
    var io = new IntersectionObserver(function(es){{ es.forEach(function(e){{ if (e.isIntersecting) {{ e.target.classList.add('in'); io.unobserve(e.target); }} }}); }}, {{ rootMargin: '0px 0px -8% 0px', threshold: 0.12 }});
    reveals.forEach(function(el){{ io.observe(el); }});
  }} else {{ reveals.forEach(function(el){{ el.classList.add('in'); }}); }}

  // Estancias: la foto fija cambia según el texto que se lee
  var steps = document.querySelectorAll('.story-step'), imgs = document.querySelectorAll('.story-img'), dots = document.querySelectorAll('.dot');
  function setStep(n){{
    steps.forEach(function(s,i){{ s.classList.toggle('on', i===n); }});
    imgs.forEach(function(s,i){{ s.classList.toggle('on', i===n); }});
    dots.forEach(function(s,i){{ s.classList.toggle('on', i===n); }});
  }}
  if ('IntersectionObserver' in window) {{
    var sio = new IntersectionObserver(function(es){{ es.forEach(function(e){{ if (e.isIntersecting) setStep(Number(e.target.getAttribute('data-step'))); }}); }}, {{ rootMargin: '-48% 0px -48% 0px', threshold: 0 }});
    steps.forEach(function(el){{ sio.observe(el); }});
  }}

  // Progreso de scroll para portada, frase, vídeo y paralaje
  var prog = document.querySelectorAll('[data-progress]'), raf = 0;
  function tick(){{
    raf = 0;
    var h = window.innerHeight, scr = Math.min(h, 980);
    prog.forEach(function(el){{
      var r = el.getBoundingClientRect(), p;
      if (el.getAttribute('data-progress') === 'pin') {{ var nav = navEl.offsetHeight; p = (nav - r.top) / Math.max(1, r.height - (scr - nav)); }}
      else p = (h * 0.92 - r.top) / (r.height * 0.55 + h * 0.5);
      p = Math.max(0, Math.min(1, p));
      el.style.setProperty('--p', p.toFixed(4));
    }});
  }}
  if (motion) {{
    window.addEventListener('scroll', function(){{ if (!raf) raf = requestAnimationFrame(tick); }}, {{ passive: true }});
    window.addEventListener('resize', function(){{ setScreen(); tick(); }});
    tick();
  }}

  // Galería horizontal
  var track = document.getElementById('gal-track');
  document.querySelectorAll('[data-scroll]').forEach(function(b){{
    b.addEventListener('click', function(){{ track.scrollBy({{ left: Number(b.getAttribute('data-scroll')) * Math.min(track.clientWidth * 0.8, 600), behavior: 'smooth' }}); }});
  }});

  // Visor de fotos
  var photos = {photos_json};
  var lb = document.getElementById('lb'), lbImg = document.getElementById('lb-img'), lbCap = document.getElementById('lb-cap'), cur = 0, lastFocus = null;
  function show(i){{ cur = (i + photos.length) % photos.length; lbImg.src = photos[cur].src; lbImg.alt = photos[cur].alt; lbCap.textContent = photos[cur].label + ' · ' + (cur + 1) + ' / ' + photos.length; }}
  function open(i){{ lastFocus = document.activeElement; show(i); lb.hidden = false; document.body.style.overflow = 'hidden'; document.getElementById('lb-close').focus(); }}
  function close(){{ lb.hidden = true; document.body.style.overflow = ''; if (lastFocus) lastFocus.focus(); }}
  document.querySelectorAll('[data-open]').forEach(function(b){{ b.addEventListener('click', function(){{ open(Number(b.getAttribute('data-open'))); }}); }});
  document.getElementById('lb-close').addEventListener('click', close);
  document.getElementById('lb-prev').addEventListener('click', function(){{ show(cur - 1); }});
  document.getElementById('lb-next').addEventListener('click', function(){{ show(cur + 1); }});
  lb.addEventListener('click', function(e){{ if (e.target === lb) close(); }});
  lb.addEventListener('keydown', function(e){{
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowLeft') show(cur - 1);
    else if (e.key === 'ArrowRight') show(cur + 1);
  }});

  document.querySelectorAll('[data-msg]').forEach(function(a){{ a.addEventListener('click', function(){{ var m = document.getElementById('f-msg'); if (m) m.value = a.getAttribute('data-msg'); }}); }});

  // Formulario (FormSubmit). Si el envío AJAX falla, se envía de forma clásica.
  var form = document.getElementById('form'), msg = document.getElementById('form-msg');
  form.addEventListener('submit', function(e){{
    if (!form.checkValidity()) return;
    e.preventDefault();
    var btn = form.querySelector('button[type=submit]');
    btn.disabled = true; msg.className = 'msg'; msg.textContent = 'Enviando…';
    var data = {{}}; new FormData(form).forEach(function(v,k){{ data[k] = v; }});
    fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), {{ method: 'POST', headers: {{ 'Content-Type': 'application/json', 'Accept': 'application/json' }}, body: JSON.stringify(data) }})
      .then(function(r){{ return r.json().then(function(j){{ if (!r.ok || String(j.success) !== 'true') throw new Error(j.message || 'Error'); }}); }})
      .then(function(){{ form.reset(); msg.textContent = 'Gracias. Te llamaremos en breve para concertar la visita.'; btn.disabled = false; }})
      .catch(function(err){{
        console.error('[Formulario]', err.message);
        if (/activ/i.test(err.message)) {{ msg.className = 'msg err'; msg.textContent = 'El formulario está pendiente de activación. Mientras tanto, llámanos al 876 645 518.'; btn.disabled = false; }}
        else {{ form.submit(); }}
      }});
  }});
}})();
</script>
</body>
</html>
'''

out = pathlib.Path(__file__).parent / "biescas" / "index.html"
out.write_text(page, encoding="utf-8")
print("ok", out, len(page))
