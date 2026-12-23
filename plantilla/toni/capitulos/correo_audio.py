"""Banda sonora de «Toni y el correo del proveedor». Los tiempos van a juego con correo.js: si cambias uno, cambia el otro.
Todo sintetizado con sonido.py (sin samples ni música de terceros)."""
from sonido import *
DUR = 38.0

def audio(path):
    N = int(DUR * SR); mus = np.zeros(N); fx = np.zeros(N)
    def add(b, s, t):
        i = int(t * SR)
        if 0 <= i < N: e = min(N, i + len(s)); b[i:e] += s[:e-i]
    b = .33
    # A-B (0-8.6): pizzicato alegre de obra, en Do
    mel = [72, None, 74, 76, 79, None, 76, None, 74, None, 72, 74, 76, None, 72, None]
    t = .1; i = 0
    while t < 8.5:
        m = mel[i % 16]; r = [48, 53, 55, 48][(i // 4) % 4]
        if i % 2 == 0: add(mus, pizz(r if i % 4 == 0 else r + 7, .16), t)
        if m: add(mus, pizz(m, .11), t)
        if i % 2: add(mus, hat(i), t)
        t += b; i += 1
    # C (8.6-14.6): tres semanas después, en menor y más lento
    t = 8.7; i = 0
    while t < 14.5:
        r = [45, 41, 43, 40][(i // 4) % 4]
        add(mus, pizz(r + [0, 7, 12, 7][i % 4], .14), t)
        if i % 4 == 0: add(mus, tone(hz(r + 24), 1.4, .035, ((1, 1), (2, .3)), .2, .8), t)
        t += b * 1.5; i += 1
    add(mus, noise(1.0, .10, 300, 3000, 9, lambda n: np.linspace(0, 1, n)**2), 13.6)
    # D-E-F (14.6-32.6): ritmo con bombo, palmas y glockenspiel
    tema = [76, 79, 81, 79, 76, 74, 72, 74, 76, 79, 84, 83, 81, 79, 76, 79]
    acordes = [48, 45, 41, 43]
    def groove(t0, t1, amp=1.0):
        k = 0
        while t0 + k * b < t1:
            tq = t0 + k * b; c = acordes[(k // 8) % 4]
            add(mus, tone(hz(c - 12 if k % 2 else c - 5), .3, .17 * amp, ((1, 1), (2, .4)), .004, .12), tq)
            if k % 2 == 0: add(mus, kick() * amp, tq)
            else: add(mus, noise(.14, .11 * amp, 1200, 9000, k, lambda n: env(n, .001, .035)), tq)
            add(mus, hat(k), tq + b / 2)
            if k % 2 == 0: add(mus, glk(tema[(k // 2) % 16], .085 * amp), tq)
            for iv in (12, 16, 19): add(mus, tone(hz(c + iv), .2, .022 * amp, ((1, 1), (2, .4)), .003, .07), tq + b / 2)
            k += 1
    groove(14.65, 20.15, .9); groove(20.25, 26.95, 1.0); groove(27.05, 32.55, .9)
    # cierre (32.6-38)
    groove(32.65, 36.6, .8)
    for m in (60, 64, 67, 72, 76): add(mus, glk(m + 12, .09), 36.6)
    # ---------- efectos ----------
    for t0 in [.5 + i * .4 for i in range(9)]: add(fx, tone(330, .09, .18, ((1, 1), (2.7, .3)), .001, .03), t0)   # ladrillos
    for t0 in (4.4, 5.4, 28.1): add(fx, vibra(), t0); add(fx, vibra(), t0 + .35)                                  # móvil
    for t0 in (4.6, 6.1, 11.3, 28.2): add(fx, pop(), t0)                                                          # bocadillos
    for k in range(26): add(fx, noise(.07, .07, 1500, 7000, 40 + k, lambda n: env(n, .001, .02)), 9.0 + k * .115)  # sobres cayendo
    add(fx, boing(), 11.32); add(fx, sweep(400, 1200, .18, .14), 11.3)                                            # susto
    add(fx, sweep(1700, 500, .38, .14), 15.0); add(fx, tone(110, .3, .6, ((1, 1), (1.5, .4)), .001, .09), 15.45)    # gafas
    add(fx, glk(96, .07), 15.65)                                                                                   # brillo
    for k in range(20): add(fx, tone(2400 + (k % 3) * 200, .03, .05, ((1, 1),), .001, .008), 17.5 + k * .035)     # tecleo
    add(fx, tone(900, .05, .2, ((1, 1),), .001, .015), 18.55); add(fx, whoosh(), 18.7)                            # reenviar
    for i in range(5): add(fx, glk(84 + [0, 2, 4, 5, 7][i], .07), 21.4 + i * .35)                                 # checks
    add(fx, pop(), 23.6); add(fx, glk(91, .08), 23.7)
    add(fx, glk(84, .07), 24.8); add(fx, glk(88, .07), 24.92)                                                     # aviso del email
    add(fx, tone(1800, .05, .12, ((1, 1), (2.4, .3)), .001, .02), 29.75); add(fx, pop(), 30.0); add(fx, glk(91, .07), 30.05)  # tic con la paleta
    for k in range(6): add(fx, petardo(k) * .6, 33.3 + k * .7)
    for t0 in CUTS: add(fx, whoosh() * .7, t0 - .2)
    guardar(path, mus * .9 + fx, 1.2)

CUTS = [8.6, 17.0, 20.2, 27.0, 32.6]
