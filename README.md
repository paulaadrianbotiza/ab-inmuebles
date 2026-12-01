# Adrián Botiza Inmobiliaria · Landings de inmuebles en venta

Cada inmueble es una carpeta con su `index.html` y sus fotos en `img/`.
Vercel publica el repositorio automáticamente con cada cambio en `main`.

| Inmueble | Carpeta | URL |
|---|---|---|
| Casa de pueblo en Biescas (Ref. PR00632) | `biescas/` | `/biescas` |

## Formulario

Se envía con [FormSubmit](https://formsubmit.co) a **paula@adrianbotiza.es** (igual que la landing de alquileres).
La primera solicitud genera un email de activación: hay que pulsar **Activate Form**.

## Regenerar la landing de Biescas

`python3 build_biescas.py` reescribe `biescas/index.html` con los datos del script.
