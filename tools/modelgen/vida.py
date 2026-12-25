"""Motor de las animaciones del resto de familias.

Las acciones son datos: (duración, golpe, poses). Cada cuerpo tiene su repertorio (bipedos.py, bestias.py) y cada mob
elige del repertorio con su ficha (fichas.py). Aquí está lo común: cómo se escribe una pose, el zurdo, el carácter, lo que
cuelga (capas, colas, orejas), que se mueve solo con un muelle, y lo que se conserva de la animación de partida.
"""
import math
import random

from nether import C, LADOS, O, S, U, _baja, _reparte, acto, andar, ciclo, patas  # noqa: F401

NOMBRES = dict(T="torso", H="head", h="hips", y="hips.p", A="arm_*", F="forearm_*", L="leg_*", S="shin_*", J="jaw", N="neck",
               B="body", b="body.p", s="body.s", W="wing_*", V="wing2_*", t="tail1", u="tail2",
               Ar="arm_r", Al="arm_l", Fr="forearm_r", Fl="forearm_l", Lr="leg_r", Ll="leg_l", Sr="shin_r", Sl="shin_l",
               LF="leg_f*", LB="leg_b*", SF="shin_f*", SB="shin_b*", Lfr="leg_fr", Lfl="leg_fl", Lbr="leg_br", Lbl="leg_bl",
               Sfr="shin_fr", Sfl="shin_fl", Sbr="shin_br", Sbl="shin_bl", Cr="claw_r", Cl="claw_l", C="claw_*",
               FN="fin_*", E="ear_*", hs="hips.s", Hs="head.s", Hp="head.p", Ts="torso.s", Ap="arm_*.p", As="arm_*.s")


def _v(k, v):
    if isinstance(v, str):  # altura con nombre: la resuelve cada cuerpo
        return (0, v, 0)
    if isinstance(v, (int, float)):
        return (0, v, 0) if k.endswith(".p") else (v, v, v) if k.endswith(".s") else (v, 0, 0)
    return tuple(v) + (0,) * (3 - len(v))


def p(t, /, c=None, z=None, e=None, x=None, **k):
    """Pose en el instante `t` (0..1). c: rodillas dobladas; z: zancada con la derecha (negativa, con la izquierda);
    e: encabritado (cuadrúpedos); x: huesos con su nombre completo; el resto, abreviaturas de NOMBRES."""
    pose = {NOMBRES[a]: _v(NOMBRES[a], v) for a, v in k.items()}
    for a, v in (x or {}).items():
        pose[a] = _v(a, v)
    return t, dict(c=c, z=z, e=e), pose


def espejo(accion):
    """La misma acción con la otra mano."""
    cambia = lambda k: k.replace("_r", "_#").replace("_l", "_r").replace("_#", "_l").replace("fr", "f#").replace("fl", "fr").replace("f#", "fl").replace("br", "b#").replace("bl", "br").replace("b#", "bl") if "*" not in k else k
    T, g, poses = accion
    out = []
    for t, q, pose in poses:
        n = {}
        for k, v in pose.items():
            n[cambia(k)] = v if k.endswith(".s") or "*" in k else (-v[0], v[1], v[2]) if k.endswith(".p") else (v[0], -v[1], -v[2])
        out.append((t, dict(q, z=-q["z"] if q["z"] is not None else None), n))
    return T, g, out


class Caracter:
    """Lo que diferencia a dos mobs que comparten gesto: ritmo, fuerza y pequeñas manías que salen de su nombre."""

    def __init__(self, m, ritmo=1.0, fuerza=1.0):
        self.r = random.Random(m.seed)
        self.ritmo = ritmo * self.r.uniform(.94, 1.06)
        self.fuerza = fuerza * self.r.uniform(.94, 1.06)
        self.fase = self.r.random()


# ------------------------------------------------------------------ de la pose escrita a la del mob
CUERPO = ("torso", "head", "neck")


def concreta(m, k, poses):
    """Traduce c, z y e a huesos del modelo, aplica el carácter y quita lo que el modelo no tiene."""
    b, L = m.bones, m.A.get("leg", 12)
    piernas = "leg_r" in b and m.A.get("lower") == "legs"
    esc = m.A.get("esc") or max(.55, min(1.3, L / 14))
    encorvado = "torso" in b and b["torso"]["rot"][0] < -14
    hay = lambda h: any(n in b for n in ((h.replace("*", "r"), h.replace("*", "l")) if "*" in h else (h,)))
    out = []
    for t, q, pose in poses:
        r = {}
        if q["c"] is not None:
            a = q["c"]
            if piernas:
                r = {"leg_*": (a, 0, 3), "shin_*": (-2 * a, 0, 0), "hips.p": (0, -_baja(L, a), 0)}
            elif "leg_fr" in b:
                r = {"leg_*r": (a, 0, 0)}
                r = {"leg_f*": (a, 0, 2), "shin_f*": (-2 * a, 0, 0), "leg_b*": (a, 0, 2), "shin_b*": (-2 * a, 0, 0),
                     ("body.p" if "body" in b else "hips.p"): (0, -_baja(L, a), 0)}
            elif "hips" in b:
                r = {"hips.p": (0, -a * .08, 0)}
            elif "leg_r" in b and "neck" in b:
                r = {"leg_*": (a, 0, 0), "shin_*": (-2 * a, 0, 0), "body.p": (0, -_baja(L, a), 0)}
        if q["z"] is not None:
            a = q["z"]
            if "leg_r" in b:
                f, d = ("r", "l") if a >= 0 else ("l", "r")
                a = abs(a)
                r = {"leg_" + f: (a, 0, 0), "shin_" + f: (-a, 0, 0), "leg_" + d: (-.85 * a, 0, 0), "shin_" + d: (-5, 0, 0),
                     ("hips.p" if "hips" in b else "body.p"): (0, -_baja(L, .85 * a), -.13 * a * esc)}
            elif "hips" in b:
                r = {"hips.p": (0, 0, -.15 * abs(a))}
        if q["e"] is not None and "leg_br" in b and "body" in b:
            a = q["e"]
            cc, w = b["body"]["pivot"], b["leg_br"]["pivot"]
            yy, zz, rad = w[1] - cc[1], w[2] - cc[2], math.radians(a)
            r = {"body": (a, 0, 0), "body.p": (0, yy - (yy * math.cos(rad) - zz * math.sin(rad)), 0), "leg_b*": (-a, 0, 0), "shin_b*": (0, 0, 0)}
        for h, v in pose.items():
            hueso, _, canal = h.partition(".")
            if not hay(hueso):
                continue
            if h in ("hips.p", "body.p"):
                v = tuple(u * esc for u in v)
                if h in r:
                    v = tuple(u + w for u, w in zip(r[h], v))
            elif hueso in CUERPO and not canal:
                f = k.fuerza * (.62 if encorvado and hueso == "torso" and v[0] < 0 else 1)
                v = (v[0] * f, v[1] * k.fuerza, v[2] * k.fuerza) if abs(v[1]) < 170 else v
            r[h] = v
        out.append((t, {h: v for h, v in r.items() if hay(h.partition(".")[0])}))
    return out


def actua(m, k, nombre, accion, hold=False, libre=False, ritmo=None):
    T, golpe, poses = accion
    T = round(T * (ritmo or k.ritmo), 2)
    poses = concreta(m, k, poses)
    dichos = {h for _, q in poses for h in q}
    if golpe and "jaw" in m.bones and "jaw" not in dichos:
        poses += [(golpe * .72, {"jaw": (-24 * k.fuerza, 0, 0)}), (min(.86, golpe + .16), {"jaw": (-7, 0, 0)})]
    if "wing_r" in m.bones and m.A.get("lower") != "fly" and "wing_*" not in dichos and "torso" in m.bones and not hold and not libre:
        g = golpe or .4
        poses += [(g * .7, {"wing_*": (0, 32, 0)}), (g, {"wing_*": (0, -8, 0)}), (min(.9, g + .2), {"wing_*": (0, 12, 0)})]
    poses.sort(key=lambda q: q[0])
    for _ in range(3):
        acto(m, nombre, T, poses, golpe, hold=hold, libre=libre)
        v = max([max(abs(a - b) for a, b in zip(u, w)) / max(1, (t1 - t0) * 20) for (h, c), ks in m.anims[nombre].tracks().items() if c == "rotation" for (t0, u), (t1, w) in zip(ks, ks[1:])] or [0])
        if v <= 60 or hold:  # más deprisa, el cliente ya no pinta el giro: se le da más tiempo
            break
        T = round(T * min(1.25, v / 58), 2)


# ------------------------------------------------------------------ lo que cuelga: un muelle por hueso
#          frecuencia, amortiguación, cuánto acusa el giro, avance -> cabeceo, altura -> cabeceo, tope
SUELTO = dict(cape=(1.5, .5, .75, -2.4, 1.6, 42), cape2=(1.9, .4, .6, -1.8, 1.6, 20), tailx=(1.5, .35, .6, 0, 2.2, 34), tailx2=(1.9, .3, .7, 0, 2.4, 34),
              tail1=(1.5, .4, .45, 0, 1.6, 30), tail2=(1.9, .32, .6, 0, 2.2, 36), tail3=(2.1, .3, .6, 0, 2.2, 36), ear=(2.8, .28, .7, -1, 2, 34), coleta=(1.8, .25, .8, -1.5, 2, 48),
              bigote=(1.9, .3, .7, -1.5, 1.5, 34), cola=(1.6, .35, .5, 0, 2, 26), trunk1=(1.4, .4, .5, 1, 1.5, 26), trunk2=(1.8, .3, .7, 1, 1.5, 34),
              cresta=(2.6, .3, .7, 0, 1.6, 26), cable=(1.7, .3, .7, 1.4, 1.2, 30), pendulo=(1.2, .2, .9, 0, .6, 40), llave=(2.6, .3, .3, 0, .6, 14))


def _tramo(ks, t):
    if t <= ks[0][0]:
        return ks[0][1]
    for (t0, a), (t1, b) in zip(ks, ks[1:]):
        if t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0)
            u = u * u * (3 - 2 * u)
            return tuple(i + (j - i) * u for i, j in zip(a, b))
    return ks[-1][1]


def cuelga(m, nombre):
    """Capas, colas y orejas llegan tarde: se simula un muelle por hueso con lo que se mueve su padre."""
    a = m.anims[nombre]
    sueltos = [b for b in m.bones if (b in SUELTO or b.rstrip("0123456789_rl") in SUELTO)]
    if not sueltos:
        return
    pistas, h, n = a.tracks(), .05, max(4, round(a.length / .05))
    nace = lambda hueso: m.bones[hueso]["rot"][0]
    for hueso in [b for b in m.bones if b in sueltos]:
        f, amort, giro, avance, altura, tope = SUELTO.get(hueso) or SUELTO[hueso.rstrip("0123456789_rl")]
        cadena, q = [], m.bones[hueso]["parent"]
        while q:
            cadena.append(q)
            q = m.bones[q]["parent"]
        R, P = [], []
        for i in range(n + 1):
            t, r, d = a.length * i / n, [0, 0, 0], [0, 0, 0]
            for q in cadena:
                if q in sueltos:
                    continue
                if (q, "rotation") in pistas:
                    r = [u + v for u, v in zip(r, _tramo(pistas[(q, "rotation")], t))]
                if (q, "position") in pistas:
                    d = [u + v for u, v in zip(d, _tramo(pistas[(q, "position")], t))]
            R.append(r)
            P.append(d)
        if a.loop and max(abs(R[-1][i] - R[0][i]) for i in range(3)) > 20:
            continue  # cuelga de algo que gira sin parar
        w, x, v, out = 2 * math.pi * f, [0.0] * 3, [0.0] * 3, []
        for vuelta in range(4 if a.loop else 1):
            out = []
            for i in range(n + 1):
                i0, i1 = ((i - 1) % n, (i + 1) % n) if a.loop else (max(0, i - 1), min(n, i + 1))
                vel = [(R[i1][j] - R[i0][j]) / (2 * h) for j in range(3)]
                vp = [(P[i1][j] - P[i0][j]) / (2 * h) for j in range(3)]
                meta = [-giro * .12 * vel[0] - avance * -.16 * vp[2] + altura * -.14 * vp[1], -giro * .1 * vel[1], -giro * .12 * vel[2]]
                for _ in range(5):
                    for j in range(3):
                        ac = w * w * (meta[j] - x[j]) - 2 * amort * w * v[j]
                        v[j] += ac * h / 5
                        x[j] += v[j] * h / 5
                out.append(tuple(tope * math.tanh(u / tope) for u in x))
        base = pistas.get((hueso, "rotation"))
        ks = []
        for i in range(n + 1):
            t, peso = a.length * i / n, 1
            if not a.loop:
                peso = min(1, i / 2) * (1 if nombre in ("death",) else min(1, (n - i) / 4))
            u = out[i if not (a.loop and i == n) else 0]
            s = _tramo(base, t) if base else O
            y = u[0]
            if hueso.startswith("cape"):
                inclinado = R[i if not (a.loop and i == n) else 0][0] + s[0] + nace(hueso)  # cuánto la levanta ya lo que lleva encima
                q = m.bones[hueso]["parent"]
                while q:
                    inclinado, q = inclinado + nace(q), m.bones[q]["parent"]
                y = max(min(6 - s[0], -64 - inclinado), y)
                y = max(-10 if nombre == "death" else -60, min(max(6, 6 - s[0]), y))  # la capa no atraviesa la espalda
            ks.append((t, (s[0] + y * peso, s[1] + u[1] * peso, s[2] + u[2] * peso)))
        if nombre == "death" and base is None:  # al final todo se posa
            u = ks[-1][1]
            ks = [(t, tuple(c - d * max(0, (i - n * .7) / (n * .3)) for c, d in zip(v, u))) for i, (t, v) in enumerate(ks)]
        a.waves.pop((hueso, "rotation"), None)
        a.keys(hueso, "rotation", *ks)
        pistas[(hueso, "rotation")] = ks


# ------------------------------------------------------------------ conservar lo que ya hacían los adornos
def hereda(m, viejas, golpes, propios):
    """Los huesos que no son del cuerpo (aros, órbitas, tapas...) siguen haciendo lo suyo en las animaciones nuevas."""
    de = dict(idle="idle", walk="walk", run="walk", attack="attack", attack2="attack", special="special", death="death")
    for nueva, vieja in de.items():
        a = m.anims[nueva]
        ya = {h for h, _ in a.tracks()}
        g0, g1 = golpes.get(vieja), None if a.loop or nueva == "death" else m.info[nueva]["hit"]
        L0 = viejas[vieja][0]
        for (hueso, canal), ks in viejas[vieja][1].items():
            if hueso in propios or hueso in ya:
                continue
            if a.loop or not (g0 and g1):
                f = lambda t: t * a.length / L0
            else:  # el golpe del adorno cae a la vez que el del cuerpo
                f = lambda t: t * g1 / g0 if t <= g0 else g1 + (t - g0) * (a.length - g1) / (L0 - g0)
            a.keys(hueso, canal, *[(f(t), v) for t, v in ks])
    giran = [h for (h, c), ks in viejas["idle"][1].items() if c == "rotation" and max(abs(u - v) for u, v in zip(ks[0][1], ks[-1][1])) > 300]
    return giran


def recuerda(m):
    return {n: (a.length, a.tracks()) for n, a in m.anims.items()}, {n: i["hit"] for n, i in m.info.items() if isinstance(i, dict)}


def zancada(m, anda, corre):
    m.info["stride"], m.info["run"] = anda * m.scale / 16, corre * m.scale / 16


def pulso(q, a, b):
    """Un tirón suave entre a y b; cero el resto del bucle."""
    return S((q - a) / (b - a) / 2) if a < q < b else 0


HURT = [
    (.42, None, [p(.25, T=(14, 14), H=(-16, 0, 8), Al=(10, 0, -26), J=-20)]),
    (.42, None, [p(.25, T=(12, -16), H=(-12, 12, -8), Ar=(12, 0, 24), J=-20)]),
    (.4, None, [p(.22, T=(-16, 8), H=(18, 0, 6), y=-1, A=(26, 0, 14), J=-14)]),
    (.45, None, [p(.2, T=(16, 0, 6), H=(-22, 8, 6), A=(-14, 0, 22), y=(0, 0, 1.6), J=-26), p(.5, T=(-6), H=(8))]),
]
