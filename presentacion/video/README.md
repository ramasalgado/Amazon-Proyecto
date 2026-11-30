# Video de presentación (preview sin voz)
- `clips.js`: graba el prototipo funcionando (clips A, B, C y D) con Playwright.
- `conv.sh`: convierte cada clip a una secuencia de imágenes a 30 fps.
- `render.html`: las 14 slides animadas. Las duraciones por slide están en el arreglo `D` y el guion en `SUB`.
- `render.js`: renderiza cada cuadro (`node render.js full 4`). Luego se codifica con ffmpeg.
Los clips y los cuadros no se versionan porque pesan cientos de MB.
