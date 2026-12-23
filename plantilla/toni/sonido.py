"""SONIDO de los cortos de Toni. Todo se sintetiza aquí con numpy: no hay samples ni archivos de terceros.
Melodías: "Auld Lang Syne" es tradicional (dominio público); el resto son figuras propias.
Piezas: tone (nota), sweep (barrido), noise (ruido filtrado), bell (campana), pizz (pizzicato), glk (glockenspiel), kick, hat.
Uso suelto: python3 sonido.py carpeta   -> exporta cada efecto a WAV."""
import sys, os, wave
import numpy as np
SR = 44100
def env(n, a, d):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def tone(f, dur, amp, parts=((1, 1),), a=.004, d=.2):
    n = int(dur * SR); t = np.arange(n) / SR
    return amp * sum(k * np.sin(2*np.pi*f*r*t) for r, k in parts) * env(n, a, d)
def sweep(f0, f1, dur, amp, sq=False):
    n = int(dur * SR); f = np.geomspace(f0, f1, n); s = np.sin(2*np.pi*np.cumsum(f)/SR)
    if sq: s = np.tanh(3*s)
    return amp * s * np.sin(np.pi*np.linspace(0, 1, n))**.5
def noise(dur, amp, lo, hi, seed=1, shape=None):
    n = int(dur * SR); X = np.fft.rfft(np.random.default_rng(seed).standard_normal(n)); fr = np.fft.rfftfreq(n, 1/SR)
    X[(fr < lo) | (fr > hi)] = 0; y = np.fft.irfft(X, n); y /= np.abs(y).max() + 1e-9
    return amp * y * (np.sin(np.pi*np.linspace(0, 1, n))**2 if shape is None else shape(n))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def bell(f, amp, d): return tone(f, d*3, amp, ((.5, .5), (1, 1), (1.19, .45), (1.5, .3), (2, .55), (2.74, .25), (4.1, .12)), .003, d)


def pizz(m, amp=.13): return tone(hz(m), .35, amp, ((1, 1), (2, .35), (3, .12)), .003, .09)
def glk(m, amp=.1): return tone(hz(m), 1.1, amp, ((1, 1), (2.0, .3), (3.01, .15)), .002, .3)
def kick(): n = int(.25*SR); return .5*np.sin(2*np.pi*np.cumsum(110*np.exp(-np.arange(n)/SR*25)+46)/SR)*env(n, .001, .09)
def hat(s=1): return noise(.05, .06, 6000, 14000, s, lambda n: env(n, .001, .012))
def pop(): return sweep(420, 980, .08, .3)
def gulp(): return np.concatenate([sweep(320, 130, .12, .5), sweep(150, 420, .1, .4)])
def matasuegras():
    n = int(1.25*SR); tt = np.arange(n)/SR
    return .13*np.tanh(2.5*np.sin(2*np.pi*np.cumsum(430+18*np.sin(2*np.pi*28*tt))/SR))*np.sin(np.pi*np.linspace(0, 1, n))**.4
def frenazo():
    n = int(.4*SR); sc = np.interp(np.linspace(0, 1, n), [0, .3, .5, 1], [600, 3200, 900, 200])
    return .22*np.tanh(2*np.sin(2*np.pi*np.cumsum(sc)/SR))*np.linspace(1, 0, n) + noise(.4, .2, 800, 6000, 5)
def petardo(i=0): return noise(.6, .20, 60, 900, i, lambda n: env(n, .002, .13))
def vitores(): return noise(1.8, .16, 500, 4000, 77, lambda n: env(n, .15, .8))
def whoosh(): return noise(.45, .2, 400, 5000, 31)
def boing(): return tone(190, .2, .5, ((1, 1), (2.3, .4)), .001, .05)
def vibra(): return tone(150, .28, .16, ((1, 1), (2, .5), (3, .5)), .01, .5)
def campanada(): return bell(hz(55), .30, .75)
EFECTOS = dict(pop=pop, gulp=gulp, matasuegras=matasuegras, frenazo=frenazo, petardo=petardo, vitores=vitores, whoosh=whoosh, boing=boing, vibra=vibra, campanada=campanada)

def guardar(path, mix, fundido=1.0):
    """Limita, normaliza, funde el final y escribe un WAV estéreo."""
    mix = np.tanh(mix * 1.15); fo = int(fundido * SR)
    if fo: mix[-fo:] *= np.linspace(1, 0, fo)
    mix *= .87 / (np.abs(mix).max() + 1e-9)
    d = int(.011 * SR); R = mix.copy(); R[d:] = .86*mix[d:] + .14*mix[:-d]
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([mix, R], 1)*32767).astype('<i2').tobytes())

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, f in EFECTOS.items(): guardar(os.path.join(sys.argv[1], k + '.wav'), f().copy(), 0); print(k)
