"""Banda sonora de «Las 5 fases del autónomo». Tiempos a juego con fases.js. Todo sintetizado con sonido.py."""
from sonido import *
DUR = 32.0
CUTS = [3.2, 7.6, 12.0, 16.2, 20.6, 23.0, 26.4, 28.4]
FASES = [3.2, 7.6, 12.0, 16.2, 20.6]

def audio(path):
    N = int(DUR * SR); mus = np.zeros(N); fx = np.zeros(N)
    def add(b, s, t):
        i = int(t * SR)
        if 0 <= i < N: e = min(N, i + len(s)); b[i:e] += s[:e-i]
    b = .3
    def pizzloop(t0, t1, raices, mel, amp=1.0, hats=True):
        t = t0; i = 0
        while t < t1:
            r = raices[(i // 4) % len(raices)]; m = mel[i % len(mel)]
            if i % 2 == 0: add(mus, pizz(r if i % 4 == 0 else r + 7, .15 * amp), t)
            if m: add(mus, pizz(m, .1 * amp), t)
            if hats and i % 2: add(mus, hat(i), t)
            t += b; i += 1
    # gancho + fase 1: tranquilo, en Do
    pizzloop(.05, 7.5, [48, 53], [72, None, 76, None, 79, None, 76, None], .9)
    # fase 2: más rápido y travieso
    t = 7.65; i = 0
    while t < 11.95:
        r = [50, 45][(i // 4) % 2]; add(mus, pizz(r + [0, 7, 12, 7][i % 4], .15), t)
        add(mus, pizz([74, 77, 81, 77, 74, 72, 74, 77][i % 8], .1), t); add(mus, hat(i), t + b / 4)
        t += b / 1.5; i += 1
    # fase 3: pánico, menor, con bombo y cuerda que sube
    t = 12.05; i = 0
    while t < 16.1:
        r = [45, 44][(i // 8) % 2]; add(mus, pizz(r + [0, 3, 7, 3][i % 4], .16), t)
        if i % 2 == 0: add(mus, kick(), t)
        add(mus, hat(i), t + b / 4); t += b / 1.5; i += 1
    add(mus, noise(1.2, .12, 300, 4000, 9, lambda n: np.linspace(0, 1, n)**2), 14.8)
    # fase 4: negociación, vals pícaro
    t = 16.25; i = 0
    while t < 20.5:
        r = [43, 48][(i // 3) % 2]; add(mus, pizz(r if i % 3 == 0 else r + 12, .14 if i % 3 == 0 else .08), t)
        if i % 3 == 0: add(mus, pizz([79, 76, 74, 72][(i // 3) % 4], .1), t)
        t += b * 1.1; i += 1
    # fase 5 + app + cierre: groove con glockenspiel
    tema = [76, 79, 81, 79, 76, 74, 72, 74]
    k = 0; t0 = 20.65
    while t0 + k * b < 31.0:
        tq = t0 + k * b; c = [48, 45, 41, 43][(k // 8) % 4]
        add(mus, tone(hz(c - 12 if k % 2 else c - 5), .3, .17, ((1, 1), (2, .4)), .004, .12), tq)
        if k % 2 == 0: add(mus, kick(), tq)
        else: add(mus, noise(.14, .11, 1200, 9000, k, lambda n: env(n, .001, .035)), tq)
        add(mus, hat(k), tq + b / 2)
        if k % 2 == 0: add(mus, glk(tema[(k // 2) % 8], .085), tq)
        k += 1
    for m in (60, 64, 67, 72, 76): add(mus, glk(m + 12, .09), 31.0)
    # ---------- efectos ----------
    add(fx, vibra(), .1); add(fx, vibra(), .45); add(fx, pop(), .15)
    add(fx, boing(), 1.65)
    for k, t0 in enumerate(FASES):                       # cartel de cada fase
        add(fx, tone(hz(72 + [0, 2, 4, 5, 7][k]), .25, .22, ((1, 1), (2, .3)), .002, .08), t0 + .08)
        add(fx, pop(), t0 + .1)
    add(fx, pop(), 4.6)
    for k in range(2): add(fx, noise(.25, .05, 200, 1200, 70 + k, lambda n: env(n, .02, .08)), 5.2 + k * 1.4)   # sorbo de café
    add(fx, sweep(300, 120, .3, .2), 9.05)
    for k in range(6): add(fx, tone(180, .06, .18, ((1, 1), (2, .3)), .001, .02), 7.8 + k * .22)   # pasos                                                                       # puertas de la furgo
    for i in range(22): add(fx, noise(.08, .08, 1500, 7000, 40 + i, lambda n: env(n, .001, .02)), 9.3 + i * .09)
    add(fx, boing(), 9.32)  # papeles
    for k in range(26): add(fx, noise(.07, .07, 1500, 7000, 80 + k, lambda n: env(n, .001, .02)), 12.2 + k * .054)
    add(fx, sweep(400, 1300, .2, .14), 12.8); add(fx, boing(), 12.85)
    for t0 in (16.9, 17.8, 18.6, 19.4): add(fx, glk(88 if t0 in (16.9, 18.6) else 81, .07), t0)
    for t0 in (17.82, 19.42): add(fx, tone(95, .35, .45, ((1, 1), (1.5, .4)), .001, .12), t0)  # «No.» / «Tampoco.»
    add(fx, sweep(1700, 500, .38, .14), 21.0); add(fx, tone(110, .3, .6, ((1, 1), (1.5, .4)), .001, .09), 21.45); add(fx, glk(96, .07), 21.65)
    for i in range(5): add(fx, glk(84 + [0, 2, 4, 5, 7][i], .07), 23.5 + i * .12)
    add(fx, tone(900, .05, .2, ((1, 1),), .001, .015), 24.85); add(fx, whoosh(), 25.0); add(fx, glk(91, .08), 25.05)
    for k in range(6): add(fx, petardo(k) * .6, 29.0 + k * .55)
    add(fx, pop(), 26.6); add(fx, boing(), 26.65)
    for k in range(4): add(fx, noise(.12, .09, 300, 2500, 120 + k, lambda n: env(n, .005, .05)), 27.3 + k * .28)   # ñam ñam
    add(fx, pop(), 1.85)
    for t0 in CUTS: add(fx, whoosh() * .6, t0 - .18)
    guardar(path, mus * .9 + fx, 1.0)
