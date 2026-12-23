"""Banda sonora de «Toni y las uvas». Los tiempos van a juego con uvas.js: si cambias uno, cambia el otro."""
from sonido import *
DUR, BELL0, BD, MID_ = 48.0, 10.9, 1.3, 26.4

def audio(path):
    N = int(DUR * SR); mus = np.zeros(N); fx = np.zeros(N)
    def add(b, s, t):
        i = int(t * SR)
        if i < N: e = min(N, i + len(s)); b[i:e] += s[:e-i]
    b = .325
    # A: pizzicato travieso
    mel = [72, None, 76, 74, 72, None, 67, None, 69, None, 72, 71, 69, None, 67, None]
    t = .1; i = 0
    while t < 7.3:
        m = mel[i % 16]; r = [48, 55, 45, 55][(i // 4) % 4]
        if i % 2 == 0: add(mus, pizz(r if i % 4 == 0 else r + 7, .16), t)
        if m: add(mus, pizz(m, .12), t)
        if i % 2: add(mus, hat(i), t)
        t += b; i += 1
    # C: suspense que sube con cada campanada
    for k in range(12):
        t0 = BELL0 + k * BD; root = 45 + k // 2
        for j in range(4):
            add(mus, pizz(root + [0, 7, 12, 7][j], .15), t0 + j * b)
            if k > 1: add(mus, pizz(root + 24 + [0, 3, 7, 3][j], .05 + k * .004), t0 + j * b + b / 2)
            if k > 3: add(mus, hat(j + k), t0 + j * b + b / 2)
            if k > 6 and j % 2 == 0: add(mus, kick(), t0 + j * b)
    n = int(1.3 * SR); add(mus, noise(1.3, .14, 200, 3000, 9, lambda n: np.linspace(0, 1, n)**2), MID_ - 1.3)
    # D/F/G: Auld Lang Syne alegre
    ALS = [(60,1),(65,1.5),(65,.5),(65,1),(69,1),(67,1.5),(65,.5),(67,1),(69,1),(65,1.5),(65,.5),(69,1),(72,1),(74,3),(74,1),(72,1.5),(69,.5),(69,1),(65,1),(67,1.5),(65,.5),(67,1),(69,1),(65,1.5),(62,.5),(62,1),(60,1),(65,3)]
    CH = [53, 48, 53, 58, 53, 48, 50, 53]
    def fiesta(t0, t1, start=0, amp=1):
        tt = t0; q = 2 * b * .5 * 1.0  # negra = .325 s
        beats = 0
        for m, d in ALS[start:]:
            if tt >= t1: break
            add(mus, glk(m + 12, .13 * amp), tt); add(mus, tone(hz(m), d * q + .1, .07 * amp, ((1, 1), (2, .5), (3, .33), (4, .2)), .01, .3), tt); tt += d * q
        k = 0
        while t0 + k * q < min(t1, tt):
            c = CH[max(0, (k - 1 + (0 if start == 0 else 16)) // 4) % 8] if start == 0 else CH[(4 + k // 4) % 8]
            tq = t0 + k * q
            add(mus, tone(hz(c - 12 if k % 2 else c - 5 - 0), .3, .17 * amp, ((1, 1), (2, .4)), .004, .12), tq)
            if k % 2 == 1: add(mus, kick() * amp, tq)
            else: add(mus, noise(.14, .13 * amp, 1200, 9000, k, lambda n: env(n, .001, .035)), tq)
            for iv in (12, 16, 19): add(mus, tone(hz(c + iv), .2, .028 * amp, ((1, 1), (2, .4)), .003, .07), tq + q / 2)
            add(mus, hat(k), tq + q / 2); k += 1
    fiesta(MID_, 29.6); fiesta(33.0, 41.95); fiesta(42.0, 47.2, 14)
    for m in (53, 60, 65, 69, 72): add(mus, glk(m + 12, .09), 46.55)
    for a, z in ((29.6, 33.0),): mus[int(a*SR):int(z*SR)] *= 0
    # efectos
    for t0 in (.15, 2.72, 4.88, 8.98, 7.35, 27.0, 29.78): add(fx, pop(), t0)
    add(fx, sweep(1500, 420, .42, .14), 2.15); add(fx, tone(190, .2, .5, ((1, 1), (2.3, .4)), .001, .05), 2.6)
    for i, t0 in enumerate((4.9, 5.55, 6.2, 6.85)):
        add(fx, bell(hz(79), .16, .35), t0); add(fx, bell(hz(75), .16, .4), t0 + .2)
        add(fx, sweep(700, 260, .07, .3), t0 + .33)
    add(fx, sweep(900, 180, .3, .2, True), 7.4)
    add(fx, gulp(), 9.28)
    for i in range(12): add(fx, sweep(500 + i*45, 900 + i*60, .05, .16), 9.45 + i * .055)
    for k in range(12):
        t0 = BELL0 + k * BD; add(fx, bell(hz(55), .30, .75), t0); add(fx, sweep(700, 260, .07, .28), t0 + .52)
        for c in range(3): add(fx, noise(.05, .10 + .004*k, 500, 2600, k*3+c), t0 + .7 + c * .15)
    for i, t0 in enumerate([MID_ + .15 + i*.62 for i in range(26)] + [42.6 + i*.6 for i in range(8)]):
        if 29.4 < t0 < 33 or 33.6 < t0 < 37.4: continue
        add(fx, noise(.6, .20, 60, 900, i, lambda n: env(n, .002, .13)), t0); add(fx, noise(.7, .05, 3000, 9000, i+50, lambda n: env(n, .05, .2)), t0 + .25)
    n = int(1.6 * SR); add(fx, noise(1.8, .16, 500, 4000, 77, lambda n: env(n, .15, .8)), MID_)      # vítores
    n = int(1.25 * SR); tt = np.arange(n) / SR; add(fx, .13*np.tanh(2.5*np.sin(2*np.pi*np.cumsum(430+18*np.sin(2*np.pi*28*tt))/SR))*np.sin(np.pi*np.linspace(0,1,n))**.4, 28.15)  # matasuegras
    n = int(.4 * SR); sc = np.interp(np.linspace(0, 1, n), [0, .3, .5, 1], [600, 3200, 900, 200]); add(fx, .22*np.tanh(2*np.sin(2*np.pi*np.cumsum(sc)/SR))*np.linspace(1, 0, n) + noise(.4, .2, 800, 6000, 5), 29.58)  # frenazo del disco
    for k in range(3): add(fx, tone(150, .28, .16, ((1, 1), (2, .5), (3, .5)), .01, .5), 29.65 + k * .5)
    for k in range(3): add(fx, tone(2600 - k%2*400, .05, .05, ((1, 1),), .001, .01), 30.5 + k * .35)   # grillos/tic
    add(fx, gulp() * 1.2, 31.55); add(fx, sweep(1700, 500, .38, .14), 32.55); add(fx, tone(110, .3, .6, ((1, 1), (1.5, .4)), .001, .09), 32.93)
    for f in (88, 92, 95): add(fx, glk(f, .10), 33.08)
    for i in range(5): add(fx, glk(84 + [0, 2, 4, 7, 9][i], .13), 34.6 + i * .16)
    add(fx, tone(900, .05, .3, ((1, 1),), .001, .01), 36.1)
    for j, f in enumerate((84, 88, 91, 96)): add(fx, glk(f, .14), 36.2 + j * .07)
    for t0 in (33.42, 37.32, 41.82): add(fx, noise(.45, .2, 400, 5000, 31), t0)
    add(fx, pop(), 37.78)
    for j, t0 in enumerate((42.2, 42.33, 42.46, 42.58)): add(fx, glk([77, 81, 84, 89][j], .12), t0)
    add(fx, pop(), 44.5); add(fx, bell(hz(91), .1, .5), 40.0)
    guardar(path, mus * .95 + fx)
