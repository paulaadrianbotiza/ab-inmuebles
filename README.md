# Adrián Botiza Inmobiliaria · Landings de inmuebles en venta

Cada inmueble es una carpeta con su `index.html` y sus fotos en `img/`.
Vercel publica el repositorio automáticamente con cada cambio en `main`.

| Inmueble | Carpeta | URL |
|---|---|---|
| Casa de pueblo en Biescas (Ref. PR00632) | `biescas/` | `/biescas` |
| Piso con terraza en Torrero, calle Málaga (Ref. V-011-007) | `calle-malaga/` | `/calle-malaga` |

## Formulario

Se envía con [FormSubmit](https://formsubmit.co) a **paula@adrianbotiza.es** (igual que la landing de alquileres).
La primera solicitud genera un email de activación: hay que pulsar **Activate Form**.

## Regenerar la landing de Biescas

`python3 build_biescas.py` reescribe `biescas/index.html` con los datos del script.

## Plantilla para inmuebles nuevos

1. Crea una carpeta con el nombre de la URL (p. ej. `calle-malaga/`) y dentro `img/` con las fotos, `logo.png`, `og.jpg` (1200×630, la foto que sale al compartir el enlace) y, si hay, `tour.mp4` y `tour-poster.jpg`. Copia `favicon.png` y `apple-touch-icon.png` de otra carpeta.
2. Copia `calle-malaga/datos.json` a la carpeta nueva y cambia los datos. Las fotos se nombran solo por su archivo.
3. Ejecuta `python3 build.py <carpeta>`. Genera `<carpeta>/index.html` y avisa si falta alguna foto.
4. Sube los cambios a `main`: Vercel lo publica en unos segundos.

Secciones opcionales en `datos.json`: `"tour": null` quita el vídeo; `"tour3d": ""` quita el botón del tour 3D; `"portal": null` quita el botón del portal; un lugar con `"tiempo": ""` se muestra sin cifra; `"nota": ""` quita la nota de la ubicación.

El estilo y el código comunes están en `plantilla/estilos.css` y `plantilla/script.js`.
