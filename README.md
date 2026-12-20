# 🪙 Monedas de 2 €
App web instalable (PWA) para coleccionar monedas de 2 €. Funciona en Mac, iPhone y Windows, también sin conexión.

## Publicar
1. Crea un repo en GitHub y sube esta carpeta a `main`.
2. Settings → Pages → Source: **GitHub Actions**.
3. Actions → "Actualizar y publicar" → Run workflow. Tu app quedará en `https://TU_USUARIO.github.io/NOMBRE_REPO/`.

## Instalar
- iPhone: Safari → Compartir → Añadir a pantalla de inicio.
- Mac/Windows: Chrome o Edge → icono de instalar en la barra de direcciones (Safari en Mac: Archivo → Añadir al Dock).

## Datos nuevos
Cada lunes el workflow ejecuta `scripts/update_coins.py`, que añade monedas nuevas a `data/coins.json`. La app recarga los datos al abrirse y marca las nuevas.
