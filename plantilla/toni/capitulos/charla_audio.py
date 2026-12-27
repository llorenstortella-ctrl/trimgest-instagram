"""Banda sonora de «Toni le enseña TrimGest a Paco» (charla). Tiempos a juego con charla.js: si cambias uno, cambia el otro.
Todo sintetizado con sonido.py (sin samples ni música de terceros)."""
from sonido import *
DUR = 30.0
CUTS = [3.2, 6.4, 14.6, 17.6, 20.6, 24.0, 26.2]

def audio(path):
    N = int(DUR * SR); mus = np.zeros(N); fx = np.zeros(N)
    def add(b, s, t):
        i = int(t * SR)
        if 0 <= i < N: e = min(N, i + len(s)); b[i:e] += s[:e-i]
    b = .3
    tema = [72, 76, 79, 76, 74, 77, 81, 77, 72, 76, 79, 84, 83, 79, 74, 77]
    acordes = [48, 53, 43, 48]
    def groove(t0, t1, amp=1.0, bombo=False, mel=True):
        k = 0
        while t0 + k * b < t1:
            tq = t0 + k * b; c = acordes[(k // 8) % 4]
            if k % 2 == 0: add(mus, pizz(c if k % 4 == 0 else c + 7, .15 * amp), tq)
            if mel and k % 2 == 0: add(mus, pizz(tema[(k // 2) % 16], .10 * amp), tq)
            if bombo and k % 4 == 0: add(mus, kick() * .8 * amp, tq)
            if bombo and k % 4 == 2: add(mus, noise(.12, .09 * amp, 1200, 9000, k, lambda n: env(n, .001, .03)), tq)
            add(mus, hat(k) * .8, tq + b / 2)
            k += 1
    groove(0.1, 6.3, .85)
    groove(6.45, 14.5, .9, bombo=True, mel=False)
    for i, t0 in enumerate((6.6, 9.15, 11.9)):
        for j, m in enumerate((79, 83, 86)): add(mus, glk(m + 2 * i, .07), t0 + j * .08)
    groove(14.65, 24.0, 1.0, bombo=True)
    groove(24.05, 26.2, 1.0, bombo=True)
    for m in (60, 64, 67, 72, 76, 79): add(mus, glk(m + 12, .085), 26.3)
    groove(26.4, 29.4, .7, mel=False)
    # efectos
    for t0 in (0.05, 14.65, 27.3): add(fx, tone(110, .3, .55, ((1, 1), (1.5, .4)), .001, .09), t0)          # golpes de rótulo
    for t0 in (1.3, 3.35, 4.85, 15.6, 18.4, 20.75, 22.35, 24.2): add(fx, pop(), t0)                           # bocadillos
    for t0 in (0.45, 7.7, 10.0, 12.6, 14.8, 15.0, 24.5, 24.8): add(fx, sweep(600, 1500, .12, .14), t0)        # emojis
    add(fx, sweep(300, 1100, .35, .12), 6.4); add(fx, whoosh() * .6, 6.4)                                     # sube el móvil
    for t0 in (7.85, 13.15): add(fx, tone(1800, .05, .14, ((1, 1), (2.4, .3)), .001, .02), t0)                 # toques
    add(fx, boing(), 14.7); add(fx, sweep(400, 1400, .25, .16), 14.75)                                        # ¡hostia!
    add(fx, sweep(1700, 500, .38, .14), 17.8); add(fx, glk(96, .07), 18.35)                                   # gafas
    add(fx, glk(91, .07), 22.5); add(fx, glk(95, .07), 22.62)                                                  # plan gratis
    for t0 in (24.1, 24.4): add(fx, vibra(), t0)
    for t0 in CUTS: add(fx, whoosh() * .55, t0 - .2)
    guardar(path, mus * .9 + fx, 1.2)
