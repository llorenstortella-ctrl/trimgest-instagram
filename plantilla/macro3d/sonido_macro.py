"""Banda sonora de «Dentro de TrimGest» (macro 3D). Todo sintetizado (sonido.py del kit de Toni), sin samples.
Tiempos a juego con escena.html.  Uso: python3 sonido_macro.py salida.wav"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toni'))
from sonido import *
DUR = 27.0
CORTES = [3.7, 7.4, 14.5, 19.1, 23.2]
FICHAS = [7.7, 9.0, 10.3, 11.6, 12.9]

def pad(m, dur, amp):
    return tone(hz(m), dur, amp, ((1, 1), (2, .25), (3, .08), (1.003, .7)), min(1.2, dur / 3), dur / 2.5)

def audio(path):
    N = int(DUR * SR); mus = np.zeros(N); fx = np.zeros(N)
    def add(b, s, t):
        i = int(t * SR)
        if 0 <= i < N: e = min(N, i + len(s)); b[i:e] += s[:e - i]
    # colchón de acordes (La m, Fa, Do, Sol) cada 3,7 s, más presente desde 7,4
    acordes = [[45, 52, 57, 60], [41, 48, 53, 57], [48, 55, 60, 64], [43, 50, 55, 59]]
    t, k = 0.0, 0
    while t < 23.2:
        amp = .028 if t < 7.4 else .036
        for m in acordes[k % 4]: add(mus, pad(m, 4.2, amp), t)
        add(mus, pad(acordes[k % 4][0] - 12, 4.2, amp * 1.4), t)
        t += 3.7; k += 1
    # notas de piano suaves (arpegio lento)
    arpe = [69, 72, 76, 74, 72, 76, 79, 77]
    for i in range(int(23 / .925)):
        tt = .4 + i * .925
        if tt > 23: break
        add(mus, tone(hz(arpe[i % 8]), 1.6, .05, ((1, 1), (2, .4), (3, .15), (4.2, .05)), .003, .45), tt)
    # pulso (latido) de 7,4 a 19,1
    tt = 7.4
    while tt < 19.1:
        add(mus, kick() * .35, tt); add(mus, kick() * .2, tt + .26); tt += 1.0
    # zumbido del haz de escaneo
    for a, b in ((.3, 3.6), (4.5, 7.6)):
        n = int((b - a) * SR); x = np.arange(n) / SR
        hum = (np.sin(2 * np.pi * 110 * x) * .5 + np.sin(2 * np.pi * 220.5 * x) * .3 + np.sin(2 * np.pi * 880 * x) * .05) * np.sin(np.pi * x / (b - a)) * .05
        add(fx, hum, a); add(fx, noise(b - a, .03, 2000, 9000, 5, lambda n: np.sin(np.linspace(0, np.pi, n))), a)
    add(fx, sweep(200, 900, 3.3, .05), .3)
    # fichas: «tink» cristalino ascendente
    for i, t0 in enumerate(FICHAS):
        add(fx, glk(84 + [0, 2, 4, 7, 9][i], .11), t0 + .05); add(fx, tone(hz(96 + [0, 2, 4, 7, 9][i]), .4, .04, ((1, 1), (2.76, .3)), .001, .1), t0 + .05)
        add(fx, sweep(300, 1200, .25, .06), t0)
    # vuelo al móvil y destello de pantalla
    for i in range(5): add(fx, whoosh() * .35, 14.9 + i * .22)
    add(fx, bell(hz(76), .09, .5), 16.4); add(fx, glk(88, .09), 16.45); add(fx, glk(91, .08), 16.55)
    add(fx, tone(1800, .05, .1, ((1, 1), (2.4, .3)), .001, .02), 21.0); add(fx, glk(93, .07), 21.05)
    # logo: cuatro piezas y acorde final
    for i in range(4): add(fx, tone(90, .3, .35, ((1, 1), (1.5, .3)), .001, .08), 23.75 + i * .16); add(fx, glk(81 + i * 3, .06), 23.75 + i * .16)
    for m in (57, 60, 64, 69, 72, 76): add(mus, pad(m, 3.2, .04), 24.0)
    for m in (69, 72, 76, 81): add(mus, glk(m + 12, .07), 24.1)
    for c in CORTES: add(fx, whoosh() * .55, c - .25)
    guardar(path, mus + fx, 1.5)

if __name__ == '__main__':
    audio(sys.argv[1])
