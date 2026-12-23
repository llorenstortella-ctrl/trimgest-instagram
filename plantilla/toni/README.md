# Toni: kit para hacer capítulos

Toni es el albañil de los cortos de TrimGest. Todo se dibuja con código en un canvas (no hay imágenes sueltas ni SVG) y el sonido se genera con numpy.

## Qué hay

| Archivo | Para qué sirve |
|---|---|
| `toni.js` | El personaje, por partes (`PARTES`: cuerpo, piernas, orejas, lápiz, barba, cara, mofletes, ojos, nariz, boca, casco, gorro, gafas, matasuegras, pajarita), 10 expresiones (`EXPR`) y 9 poses (`POSE`) |
| `escenarios.js` | Salón (tele con reloj, ventana, guirnalda), mesa, copa, uvas, plato, móvil; exteriores de día, tarde, noche y amanecer, furgoneta, facturas, montón de facturas, bocadillo, pared de ladrillos, paleta, calendario, sopa, taza |
| `motor.js` | Colores, curvas de animación, titulares, bocadillos de mensaje, fuegos, confeti, logo, transición en círculo |
| `sonido.py` | Notas, campanas y efectos |
| `render.py` | Saca fotogramas o el MP4 |
| `capitulos/uvas.js` + `uvas_audio.py` | «Toni y las uvas» completo, con los tiempos de cada escena arriba |
| `capitulos/ejemplo.js` | Capítulo mínimo de 6 s para copiar y empezar |
| `capitulos/muestrario.js` | Láminas con expresiones, poses y escenarios (ya sacadas en `laminas/`) |
| `original/reel_toni_uvas.py` | El script tal como se ejecutó para el corto publicado, en un solo archivo |

## Qué NO hay

El código original de **«Toni y las facturas»** no está aquí: se hizo en otra conversación y al repositorio solo se subió el MP4 (`posts/2026-12-22-toni-y-las-facturas/reel.mp4`). La furgoneta, las facturas, el bocadillo, la pared, los exteriores, el calendario, la sopa, la taza y las piernas de Toni están **redibujados mirando ese vídeo**: son equivalentes, no idénticos. Tampoco están su guion de tiempos ni su música.

## Instalar

- Python 3 con `numpy` y `playwright`, y Chromium: `pip install numpy playwright && playwright install chromium` (en los chats de Claude suele venir ya puesto; compruébalo antes).
- `ffmpeg` con libx264.
- Fuentes **Poppins** (600 y 700) e **Inter** (400 a 700) instaladas en el sistema. Son gratuitas, de Google Fonts. Si faltan, el texto sale con otra letra y sin avisar: compruébalo con `fc-list | grep -iE "poppins|inter"`.

## Renderizar

```
cd plantilla/toni
python3 render.py uvas frames 1 8.2 20.9 28.8     # fotogramas sueltos, para revisar
python3 render.py uvas video /tmp/uvas.mp4        # corto completo (1-2 minutos)
python3 render.py uvas audio /tmp/uvas.wav        # solo el sonido
python3 sonido.py /tmp/efectos                    # cada efecto en su WAV
```

Salida: 1080x1920, 30 fps, H.264 (crf 18) y AAC.

## Hacer un capítulo nuevo

1. Copia `capitulos/ejemplo.js` como `capitulos/NOMBRE.js`. Define `window.DUR` (segundos) y `window.draw = t => {...}`.
2. Dibuja de atrás hacia delante: escenario, Toni, mesa, objetos, titulares. Toni sentado va **antes** que `table(t)`.
3. Si lleva sonido, crea `capitulos/NOMBRE_audio.py` con una función `audio(path)` que acabe en `guardar(path, mezcla)`. Sin ese archivo, el vídeo sale en silencio.
4. Saca fotogramas de los momentos con más cosas y míralos antes del vídeo entero.

```js
toni(t, {x:540, y:965, ...POSE.mesa, ...EXPR.susto});                         // sentado, escala 1.25
toni(t, {x:250, y:980, ...POSE.dePie, ...EXPR.contento, pajarita:false});     // de pie, escala 1
```

## Trucos

- **Todo depende solo de `t`.** No uses `Math.random()` ni guardes estado: usa `rnd(i)`. El vídeo se graba en dos mitades a la vez y tienen que casar.
- Las manos (`L`, `R`) son `[distancia a x, altura absoluta]`. Con los brazos en alto pon `bend:250`, o taparán la cara.
- La boca llena se hace con `cheeks` de 0 a 1.
- Texto importante entre y=150 y y=1590: debajo Instagram pone sus botones.
- `title()` no parte líneas: a 88 px caben unas 20 letras.
- Los tiempos del dibujo y del sonido están en archivos distintos. Si mueves uno, mueve el otro.
- La pajarita es de Nochevieja: en la obra, `pajarita:false`.
- Portada recomendada de «uvas»: 24500 ms.

## Derechos del sonido

En «uvas» no hay samples ni archivos de terceros: todo se sintetiza en `sonido.py` y `uvas_audio.py`. La melodía de medianoche es «Auld Lang Syne», tradicional y de dominio público, en arreglo propio; el resto son figuras propias. Se puede usar. De la música de «Toni y las facturas» no hay información aquí.
