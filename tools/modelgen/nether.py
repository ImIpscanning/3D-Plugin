"""Animaciones propias de la familia del Nether, una función por mob.

Cada pose es un diccionario {hueso: rotación}. `hueso.p` mueve, `hueso.s` escala y `*` significa «r y l»,
con los ejes Y y Z reflejados. Los tiempos de las acciones van de 0 a 1.
"""
import copy
import math

O, U = (0, 0, 0), (1, 1, 1)
LADOS = (("r", 1), ("l", -1))
CANAL = {"p": "position", "s": "scale"}


def S(p):
    return math.sin(2 * math.pi * p)


def C(p):
    return math.cos(2 * math.pi * p)


def _clave(k):
    b, _, c = k.partition(".")
    return b, CANAL.get(c, "rotation")


def _abre(m, k, v):
    """Convierte una entrada con `*` en las dos de verdad y descarta los huesos que el modelo no tiene."""
    b, ch = _clave(k)
    lados = [(b.replace("*", s), sx) for s, sx in LADOS] if "*" in b else [(b, 1)]
    for hueso, sx in lados:
        assert hueso in m.bones, (m.id, hueso)
        if callable(v):
            yield hueso, ch, (lambda p, sx=sx: v(p, sx)) if "*" in b else v
        elif ch == "scale":
            yield hueso, ch, v
        elif ch == "position":
            yield hueso, ch, (v[0] * sx, v[1], v[2])
        else:
            yield hueso, ch, (v[0], v[1] * sx, v[2] * sx)


def _reparte(m, pose):
    """{(hueso, canal): valor}. Lo escrito para un lado concreto manda sobre lo escrito con `*`."""
    out = {}
    for k in sorted(pose, key=lambda k: "*" not in k):
        for hueso, ch, w in _abre(m, k, pose[k]):
            out[(hueso, ch)] = w
    return out


def ciclo(m, nombre, T, pistas, n=3):
    """Bucle: cada pista es f(p) o, con `*`, f(p, lado). En escala devuelve lo que se suma a 1."""
    a = m.anim(nombre, T, True)
    for (hueso, ch), g in _reparte(m, pistas).items():
        a.fn(hueso, ch, g, n)


def acto(m, nombre, T, poses, golpe=None, sigue=(), hold=False, libre=False):
    """Acción por poses. `sigue`: (hueso, guía, fuerza, retraso) para lo que cuelga y llega tarde.

    Empieza y acaba en reposo, salvo `libre` (empieza donde diga la primera pose) y `hold` (se queda en la última).
    """
    pistas = {}
    for t, pose in poses:
        for hueso, w in _reparte(m, pose).items():
            pistas.setdefault(hueso, []).append((t, w))
    for hueso, guia, k, tarde in sigue:
        src = pistas.get((guia, "rotation"))
        if src and hueso in m.bones and (hueso, "rotation") not in pistas:
            n = len(src)
            pistas[(hueso, "rotation")] = [(min(t + tarde, .97 - (n - i) * .01), tuple(-k * c for c in v)) for i, (t, v) in enumerate(src)]
    a = m.anim(nombre, T)
    for (hueso, ch), ks in pistas.items():
        nada = U if ch == "scale" else O
        if ks[0][0] > 0 and not libre:
            ks.insert(0, (0, nada))
        if ks[-1][0] < 1 and not hold:
            ks.append((1, nada))
        a.keys(hueso, ch, *[(t * T, v) for t, v in ks])
    if golpe:
        info = dict(m.info.get(nombre, {}))
        info["hit"] = round(golpe * T, 3)
        info.setdefault("kind", "bite")
        m.info[nombre] = info


# ------------------------------------------------------------------ más huesos
def mueve(m, de, a, cual):
    """Pasa a otro hueso los cubos que cumplan `cual(cubo, x, y, z)`, con x, y, z del centro."""
    quedan = []
    for c in m.bones[de]["cubes"]:
        x, y, z = ((c["f"][i] + c["t"][i]) / 2 for i in range(3))
        (m.bones[a]["cubes"] if cual(c, x, y, z) else quedan).append(c)
    m.bones[de]["cubes"] = quedan


def parte(m, hueso, i, eje, corte, nuevo):
    """Corta un cubo largo en dos por `corte`: la segunda mitad (la más alejada del 0) pasa al hueso nuevo."""
    c = m.bones[hueso]["cubes"][i]
    q = copy.deepcopy(c)
    lejos = abs(c["t"][eje]) > abs(c["f"][eje])
    f, t = list(c["f"]), list(c["t"])
    (t if lejos else f)[eje] = corte
    c["f"], c["t"] = tuple(f), tuple(t)
    f, t = list(q["f"]), list(q["t"])
    (f if lejos else t)[eje] = corte
    q["f"], q["t"] = tuple(f), tuple(t)
    for k in (c, q):
        k["org"] = tuple((a + b) / 2 for a, b in zip(k["f"], k["t"]))
    m.bones[nuevo]["cubes"].append(q)


def alas(m):
    """Alas de murciélago en dos tramos, para que se doblen al batir."""
    for s, sx in LADOS:
        w = m.bones["wing_" + s]
        px, py, pz = w["pivot"]
        q = m.bone("punta_" + s, "wing_" + s, (sx * 9.5, py + 5.7, pz + 1))
        mueve(m, "wing_" + s, q, lambda c, x, y, z: abs(x) > 9.6)
        i = max(range(len(w["cubes"])), key=lambda i: w["cubes"][i]["t"][0] - w["cubes"][i]["f"][0])
        parte(m, "wing_" + s, i, 0, sx * 9.5, q)


def cola(m):
    """La cola rígida pasa a tener dos tramos."""
    b = m.bones["tailx"]
    i = max(range(len(b["cubes"])), key=lambda i: b["cubes"][i]["t"][2] - b["cubes"][i]["f"][2])
    c = b["cubes"][i]
    z = (c["f"][2] + c["t"][2]) / 2
    q = m.bone("tailx2", "tailx", (0, (c["f"][1] + c["t"][1]) / 2, z))
    otros = [k for j, k in enumerate(b["cubes"]) if j != i]
    parte(m, "tailx", i, 2, z, q)
    b["cubes"] = [c]
    m.bones[q]["cubes"] += otros


def despliega(a, z=0, t=0):
    """Alas a `a` grados hacia delante (0 = plegadas atrás, 25 = de lado a lado, 90 = envuelven el cuerpo).

    Al abrirse crecen: plegadas no abultan y abiertas asoman por fuera de los brazos.
    """
    k = 1 + .65 * max(0, min(1, a / 22))
    return {"wing_*": (0, a, z), "punta_*": (0, t, 0), "wing_*.s": (k, k, k)}


def brilla(c, *_):
    return c["mat"].glow > 0


def fuego(m, huesos, alto=.2, viento=0, vaiven=5):
    """Llamas que laten cada una a su ritmo; con `viento` se tumban hacia atrás al moverse."""
    for nombre, k in (("idle", 0), ("walk", .5), ("run", 1)):
        a = m.anims.get(nombre)
        for i, b in enumerate(huesos):
            if not a:
                continue
            f = .37 * i
            a.fn(b, "scale", lambda p, f=f, k=k: (.05 + .05 * S(3 * p + f), (alto + .08 * k) * (.7 * S(2 * p + f) + .5 * S(5 * p + 2 * f)), .05 + .05 * S(3 * p + f + .3)), 5)
            a.fn(b, "rotation", lambda p, f=f, k=k: (viento * k + .8 * vaiven * S(2 * p + f), 0, vaiven * S(p + f)), 5)


# ------------------------------------------------------------------ andares
def _baja(L, a):
    return L * (1 - math.cos(math.radians(a)))


def agacha(m, a):
    """Rodillas dobladas `a` grados con los pies en el suelo."""
    return {"leg_*": (a, 0, 0), "shin_*": (-2 * a, 0, 0), "hips.p": (0, -_baja(m.A["leg"], a), 0)}


def andar(m, nombre, T, A=30, K=50, lean=0, twist=8, arms=24, sway=4, elbow=10, crouch=0, vuelo=0, junto=0, mas=None, n=3):
    """Paso de bípedo. Los pies no patinan: la cadera baja lo que se abren las piernas. `junto` acerca a dar saltos."""
    L = m.A["leg"]
    fase = lambda p, sx: p + (0 if sx > 0 else .5 - junto)
    pistas = {
        "leg_*": lambda p, sx: (crouch + A * S(fase(p, sx)), 0, 0),
        "shin_*": lambda p, sx: (-2 * crouch - K * max(0, C(fase(p, sx))) ** 1.3, 0, 0),
        "hips.p": lambda p: (0, vuelo * abs(C(p)) - _baja(L, crouch + A * abs(S(p)) * .8), 0),
        "hips": lambda p: (0, twist * .6 * S(p), sway * S(p + .1)),
        "torso": lambda p: (lean + 2 * S(2 * p), -twist * 1.5 * S(p), -sway * .8 * S(p + .05)),
        "head": lambda p: (-lean * .85 - 2.5 * S(2 * p - .1), twist * .8 * S(p), 0),
        "arm_*": lambda p, sx: (-arms * S(fase(p, sx) - .04), 0, sx * 5),
        "forearm_*": lambda p, sx: (elbow + arms * .6 * max(0, -S(fase(p, sx) - .1)), 0, 0),
    }
    pistas.update(mas or {})
    ciclo(m, nombre, T, pistas, n)


def patas(m, nombre, T, fases, A, K, cabeceo=2, bote=1, mas=None, n=3):
    """Paso de cuadrúpedo. `fases`: delantera r, l, trasera r, l."""
    f = dict(zip(("fr", "fl", "br", "bl"), fases))
    pistas = {"body": lambda p: (cabeceo * S(p + .2), 0, 0), "body.p": lambda p: (0, bote * S(2 * p) if cabeceo < 5 else bote * S(p), 0)}
    for k, ph in f.items():
        pistas["leg_" + k] = lambda p, ph=ph: (A * S(p + ph), 0, 0)
        pistas["shin_" + k] = lambda p, ph=ph: (-K * max(0, C(p + ph)) ** 1.2, 0, 0)
    pistas.update(mas or {})
    ciclo(m, nombre, T, pistas, n)


def encabrita(m, a, delante=(0, 0, 0), codo=0):
    """Se levanta sobre las patas traseras sin despegarlas del suelo."""
    c, q = m.bones["body"]["pivot"], m.bones["leg_br"]["pivot"]
    y, z, r = q[1] - c[1], q[2] - c[2], math.radians(a)
    return {"body": (a, 0, 0), "body.p": (0, y - (y * math.cos(r) - z * math.sin(r)), 0), "leg_b*": (-a, 0, 0),
            "leg_f*": delante, "shin_f*": (codo, 0, 0)}


# =============================================================== DIABLILLO: travieso, no para quieto
def diablillo(m):
    alas(m)
    cola(m)
    aletea = lambda k, f, base: {
        "wing_*": lambda p, sx: (0, sx * (base + k * S(f * p)), sx * k * .5 * S(f * p)),
        "punta_*": lambda p, sx: (0, sx * k * 1.2 * S(f * p - .18), 0)}
    rabo = lambda k, f=1: {"tailx": lambda p: (6 * S(2 * p), k * S(f * p), 0), "tailx2": lambda p: (24 + 10 * S(2 * p - .2), k * 1.7 * S(f * p - .2), 0)}
    ciclo(m, "idle", 1.6, {
        "leg_*": lambda p, sx: (16 + 5 * S(2 * p), 0, sx * 5), "shin_*": lambda p, sx: (-32 - 10 * S(2 * p), 0, 0),
        "hips.p": lambda p: (.6 * S(p), -.5 - .45 * S(2 * p), 0), "hips": lambda p: (0, 5 * S(p), 3 * S(p)),
        "torso": lambda p: (-8 + 2 * S(2 * p - .1), -6 * S(p), -4 * S(p)), "head": lambda p: (6 - 3 * S(2 * p - .2), 10 * S(p + .1), 9 * S(p)),
        "arm_r": lambda p: (12 + 5 * S(2 * p), 0, 8), "forearm_r": lambda p: (14 + 6 * S(2 * p - .1), 0, 0),
        "arm_l": lambda p: (14 * S(p), 0, -16 - 6 * S(2 * p)), "forearm_l": lambda p: (40 + 14 * S(2 * p), 0, 0),
        "jaw": lambda p: (-6 - 6 * S(3 * p), 0, 0), **aletea(12, 2, 0), **rabo(26)})
    andar(m, "walk", .56, A=44, K=70, lean=-16, twist=14, arms=30, sway=9, crouch=10, vuelo=1.2, mas={
        "arm_r": lambda p: (24 - 10 * S(p), 0, 10), "forearm_r": lambda p: (16, 0, 0), **aletea(16, 1, 6), **rabo(20)})
    andar(m, "run", .5, A=56, K=80, lean=-30, twist=8, arms=20, sway=4, vuelo=4.5, junto=.32, mas={
        "arm_r": lambda p: (30 + 12 * S(p), 0, 12), "forearm_r": lambda p: (0, 0, 0),
        "arm_l": lambda p: (-60 + 20 * S(p), 0, -20), "jaw": lambda p: (-16 - 6 * S(2 * p), 0, 0), **aletea(38, 1, 20), **rabo(12)})
    cuelga = (("tailx", "torso", .9, .06), ("tailx2", "torso", 1.4, .12), ("jaw", "torso", -.5, 0))
    acto(m, "attack", .62, [
        (.28, {**agacha(m, 26), "hips": (0, -20, 0), "torso": (10, -46, 0), "head": (-6, 40, 0), "arm_r": (-62, 0, 22), "forearm_r": (60, 0, 0),
               "arm_l": (50, 0, -20), "wing_*": (0, -24, 0), "punta_*": (0, -20, 0)}),
        (.48, {"hips.p": (0, .6, -7), "leg_r": (52, 0, 0), "shin_r": (-20, 0, 0), "leg_l": (-46, 0, 0), "shin_l": (-14, 0, 0), "hips": (0, 14, 0),
               "torso": (-26, 40, 0), "head": (18, -40, 0), "arm_r": (56, 8, 0), "forearm_r": (-34, 0, 0), "arm_l": (-50, 0, -34),
               "wing_*": (0, 40, 20), "punta_*": (0, 34, 0)}),
        (.62, {"hips.p": (0, .4, -7.6), "torso": (-28, 44, 0), "arm_r": (60, 10, 0), "forearm_r": (-34, 0, 0), "head": (20, -42, 0)})], .48, cuelga)
    acto(m, "attack2", .9, [  # salta girando y clava desde arriba
        (.18, {**agacha(m, 40), "hips": (0, -50, 0), "torso": (-24, 0, 0), "arm_*": (-40, 0, 24), "wing_*": (0, -26, 0), "punta_*": (0, -30, 0), "head": (16, 30, 0)}),
        (.4, {"hips.p": (0, 9, -2), "hips": (0, 180, 0), "leg_*": (50, 0, 14), "shin_*": (-90, 0, 0), "torso": (12, 0, 0), "arm_*": (150, 0, 10),
              "forearm_*": (20, 0, 0), "wing_*": (0, 46, 30), "punta_*": (0, 40, 0), "head": (0, 0, 0)}),
        (.56, {**agacha(m, 34), "hips": (0, 360, 0), "torso": (-44, 0, 0), "arm_*": (34, 6, 0), "forearm_*": (-24, 0, 0), "wing_*": (0, -10, -10),
               "punta_*": (0, -30, 0), "head": (34, 0, 0)}),
        (.72, {**agacha(m, 30), "hips": (0, 360, 0), "torso": (-38, 0, 0), "arm_*": (30, 6, 0)}), (1, {"hips": (0, 360, 0)})], .55, cuelga)
    acto(m, "special", 1.05, [  # se queda flotando y lanza la bola de fuego con las dos manos
        (.14, {**agacha(m, 34), "torso": (-20, 0, 0), "arm_*": (-30, 0, 20), "wing_*": (0, -30, 0), "punta_*": (0, -30, 0)}),
        (.28, {"hips.p": (0, 7, 0), "leg_*": (20, 0, 8), "shin_*": (-50, 0, 0), "torso": (14, -20, 0), "arm_l": (168, 0, -16), "forearm_l": (20, 0, 0), "arm_r": (30, 0, 40), "wing_*": (0, 40, 30), "punta_*": (0, 50, 0)}),
        (.36, {"wing_*": (0, -30, -20), "punta_*": (0, -34, 0)}), (.44, {"wing_*": (0, 40, 30), "punta_*": (0, 50, 0), "hips.p": (0, 9, 1), "arm_l": (190, 0, -20), "torso": (22, -36, 0), "head": (-14, 30, 0)}),
        (.52, {"wing_*": (0, -30, -20), "punta_*": (0, -34, 0)}),
        (.6, {"hips.p": (0, 8, -4), "torso": (-34, 34, 0), "head": (24, -30, 0), "arm_l": (56, 0, 6), "forearm_l": (-20, 0, 0), "arm_r": (-40, 0, 40), "leg_*": (-24, 0, 6), "shin_*": (-20, 0, 0), "wing_*": (0, 44, 30), "punta_*": (0, 50, 0)}),
        (.8, {**agacha(m, 30), "torso": (-14, 10, 0), "wing_*": (0, -10, 0)})], .58, cuelga)
    acto(m, "idle2", 2.0, [  # se ríe a carcajadas agarrándose la barriga
        (.12, {"torso": (-26, 0, 0), "head": (10, 0, 0), "arm_l": (34, -40, 0), "forearm_l": (70, 0, 0)}),
        *[(.2 + i * .1, {"torso": (18 if i % 2 else 6, 0, 5 * (-1) ** i), "head": (-30 if i % 2 else -10, 0, 8 * (-1) ** i), "jaw": (-34 if i % 2 else -8, 0, 0),
                         "hips.p": (0, 1.6 if i % 2 else -.6, 0), "wing_*": (0, 18 if i % 2 else -8, 0), "arm_l": (34, -40, 0), "forearm_l": (76, 0, 0)}) for i in range(7)],
        (.9, {"torso": (-10, 0, 0), "head": (6, 0, 0)})], None, cuelga[:2])
    acto(m, "hurt", .4, [(.25, {"torso": (20, 14, 0), "head": (-22, 0, 14), "arm_*": (-20, 0, 40), "wing_*": (0, 30, 20), "tailx": (30, 0, 0)})])
    acto(m, "spawn", 1.0, [  # sale del suelo como un corcho, girando
        (0, {"hips.p": (0, -26, 0), "hips": (0, -540, 0), "arm_*": (170, 0, 0), "wing_*": (0, -40, 0), "punta_*": (0, -50, 0), "leg_*": O, "shin_*": O, "torso": O, "head": O}),
        (.45, {"hips.p": (0, 10, 0), "hips": (0, -90, 0), "arm_*": (160, 0, 20), "leg_*": (-10, 0, 10)}),
        (.6, {"hips.p": (0, 9, 0), "hips": O, "leg_*": (40, 0, 16), "shin_*": (-80, 0, 0), "arm_*": (60, 0, 70), "wing_*": (0, 44, 30), "punta_*": (0, 40, 0), "torso": (10, 0, 0)}),
        (.76, {**agacha(m, 44), "torso": (-36, 0, 0), "arm_*": (10, 0, 30), "wing_*": (0, -10, 0), "punta_*": (0, -20, 0), "head": (30, 0, 0)}),
        (.88, {"torso": (4, 0, 0), "head": (-6, 0, 0)})], None, libre=True)
    acto(m, "death", .95, [
        (.18, {"torso": (24, 0, 0), "head": (-30, 0, 0), "arm_*": (120, 0, 40), "hips.p": (0, 5, 0), "wing_*": (0, 40, 20), "jaw": (-34, 0, 0)}),
        (.45, {"hips": (60, 200, 0), "hips.p": (0, 4, 0), "leg_*": (30, 0, 20), "shin_*": (-60, 0, 0), "wing_*": (0, -30, 0)}),
        (.72, {"hips": (86, 360, 0), "hips.p": (0, -6.4, 0), "arm_*": (150, 0, 50), "torso": O, "head": (0, 30, 0), "leg_*": (4, 0, 24), "shin_*": (-10, 0, 0), "punta_*": (0, 30, 0)}),
        (.82, {"hips": (82, 360, 0), "hips.p": (0, -5.6, 0)}), (1, {"hips": (88, 360, 0), "hips.p": (0, -6.4, 0), "tailx2": (-20, 0, 0), "wing_*": (0, -44, 0)})], None, hold=True)


# =============================================================== CERBERO: tres cabezas con vida propia
def cerbero(m):
    m.bone("lomo", "body", (0, 26, -4))
    mueve(m, "body", "lomo", lambda c, x, y, z: brilla(c) and z < 0)
    m.bone("lomo2", "body", (0, 26, 6))
    mueve(m, "body", "lomo2", brilla)
    cabezas = {
        "head": lambda p: (4 * S(p), 16 * S(p + .1), 0), "head2": lambda p: (-14 - 9 * S(2 * p), 8 * S(p + .4), -6), "head3": lambda p: (10 * S(p + .6), -12 * S(p + .7), 7 * S(p)),
        "jaw": lambda p: (-6 - 5 * S(p), 0, 0), "jaw2": lambda p: (-4 - 4 * S(4 * p), 0, 0), "jaw3": lambda p: (-16 - 7 * S(3 * p), 0, 0)}
    rabo = lambda k, f=1: {"tail1": lambda p: (6 * S(2 * p), k * S(f * p), 0), "tail2": lambda p: (-10 + 6 * S(2 * p - .2), k * 1.5 * S(f * p - .2), 0)}
    ciclo(m, "idle", 2.8, {**cabezas, "body": lambda p: (1.2 * S(p), 0, 1.5 * S(p + .2)), "body.p": lambda p: (0, .4 * S(2 * p), 0), "neck": lambda p: (3 * S(2 * p - .15), 0, 0),
                           "leg_f*": lambda p, sx: (-1.2 * S(p), 0, 0), "leg_b*": lambda p, sx: (-1.2 * S(p), 0, 0), **rabo(18)}, 4)
    patas(m, "walk", .95, (0, .5, .6, .1), 26, 48, 1.5, .9, {
        "neck": lambda p: (-8 + 4 * S(2 * p), 4 * S(p), 0), "body": lambda p: (1.5 * S(2 * p), 3 * S(p), 3 * S(p)),
        "head": lambda p: (6 - 4 * S(2 * p - .1), -4 * S(p), 0), "head2": lambda p: (3 - 5 * S(2 * p - .25), 6 * S(p + .3), 0), "head3": lambda p: (3 - 5 * S(2 * p - .4), 6 * S(p + .6), 0),
        "jaw": lambda p: (-10 - 6 * S(2 * p), 0, 0), "jaw2": lambda p: (-8 - 6 * S(2 * p + .3), 0, 0), "jaw3": lambda p: (-8 - 6 * S(2 * p + .6), 0, 0), **rabo(14)})
    patas(m, "run", .52, (0, .1, .55, .65), 46, 62, 11, 3.4, {
        "neck": lambda p: (-12 - 12 * S(p + .2), 0, 0), "head": lambda p: (14 - 6 * S(p + .1), 0, 0), "head2": lambda p: (10 - 9 * S(p), 5, 0), "head3": lambda p: (10 - 9 * S(p + .25), -5, 0),
        "jaw": lambda p: (-26 - 8 * S(2 * p), 0, 0), "jaw2": lambda p: (-22 - 10 * S(2 * p + .3), 0, 0), "jaw3": lambda p: (-22 - 10 * S(2 * p + .6), 0, 0),
        "tail1": lambda p: (-26 + 14 * S(p - .1), 0, 0), "tail2": lambda p: (-14 + 18 * S(p - .3), 0, 0)})
    fuego(m, ["lomo", "lomo2"], .3, 34)
    abre, cierra = (-44, 0, 0), (2, 0, 0)
    rabos = (("tail1", "neck", .8, .06), ("tail2", "neck", 1.2, .12))
    acto(m, "attack", .95, [  # muerden una detrás de otra: izquierda, centro, derecha
        (.14, {"body.p": (0, -1.4, 3), "leg_f*": (18, 0, 0), "shin_f*": (-20, 0, 0), "neck": (12, 0, 0), "head3": (24, 20, 0), "jaw3": abre, "head": (10, 0, 0), "head2": (6, 0, 0)}),
        (.28, {"body.p": (0, 0, -3), "neck": (-6, -16, 0), "head3": (-14, -22, 0), "jaw3": cierra, "head": (30, 0, 0), "jaw": abre}),
        (.36, {"head3": (-10, -26, 10), "jaw3": cierra}),
        (.48, {"body.p": (0, .6, -7), "leg_f*": (-10, 0, 0), "shin_f*": (0, 0, 0), "neck": (-18, 0, 0), "head": (-8, 0, 0), "jaw": cierra, "head2": (30, -16, 0), "jaw2": abre, "head3": O, "jaw3": (-8, 0, 0)}),
        (.56, {"head": (-4, 0, 14), "jaw": cierra}), (.62, {"head": (-4, 0, -12)}),
        (.68, {"body.p": (0, 0, -5), "neck": (-8, 18, 0), "head2": (-14, 22, 0), "jaw2": cierra, "head": O}), (.78, {"head2": (-8, 26, -12), "jaw2": cierra})], .46, rabos)
    acto(m, "attack2", 1.0, [  # se alza y baja las dos zarpas
        (.16, {"body.p": (0, -2, 2), "leg_f*": (24, 0, 0), "shin_f*": (-40, 0, 0), "neck": (-10, 0, 0)}),
        (.38, {**encabrita(m, 34, (50, 0, 0), -50), "neck": (10, 0, 0), "head": (16, 0, 0), "head2": (20, -14, 0), "head3": (20, 14, 0), "jaw": abre, "jaw2": abre, "jaw3": abre, "lomo.s": (1.2, 1.9, 1.2), "lomo2.s": (1.2, 1.9, 1.2)}),
        (.46, {**encabrita(m, 36, (62, 0, 0), -34)}),
        (.6, {"body": (-9, 0, 0), "body.p": (0, -1.6, -5), "leg_b*": (9, 0, 0), "leg_f*": (24, 0, 0), "shin_f*": (-14, 0, 0), "neck": (-22, 0, 0), "head": (-4, 0, 0), "head2": (-4, 0, 0), "head3": (-4, 0, 0),
              "jaw": cierra, "jaw2": cierra, "jaw3": cierra, "lomo.s": (.9, .6, .9), "lomo2.s": (.9, .6, .9)}),
        (.76, {"body": (-5, 0, 0), "body.p": (0, -1, -3), "neck": (-12, 0, 0)})], .58, rabos)
    acto(m, "special", 1.7, [  # las tres cogen aire y barren con fuego
        (.2, {"body": (9, 0, 0), "body.p": (0, 0, 4), "leg_f*": (-2, 0, 0), "leg_b*": (-9, 0, 0), "neck": (24, 0, 0), "head": (18, 0, 0), "head2": (24, 10, 0), "head3": (24, -10, 0), "jaw": (-6, 0, 0), "lomo.s": (1.1, 1.5, 1.1), "lomo2.s": (1.1, 1.5, 1.1)}),
        (.32, {"neck": (30, 0, 0), "head": (22, 0, 0), "head2": (28, 12, 0), "head3": (28, -12, 0), "jaw2": (-6, 0, 0), "jaw3": (-6, 0, 0), "lomo.s": (1.2, 2.1, 1.2), "lomo2.s": (1.2, 2.1, 1.2)}),
        (.4, {"body": (-7, 0, 0), "body.p": (0, -1, -5), "leg_f*": (18, 0, 0), "shin_f*": (-14, 0, 0), "leg_b*": (7, 0, 0), "neck": (-22, 0, 0), "head": (2, -16, 0), "head2": (2, -22, 0), "head3": (2, 0, 0), "jaw": abre, "jaw2": abre, "jaw3": abre}),
        (.54, {"neck": (-20, 8, 0), "head": (0, 18, 0), "head2": (4, 4, 0), "head3": (0, 24, 0), "jaw": (-36, 0, 0), "jaw2": (-48, 0, 0), "jaw3": (-38, 0, 0)}),
        (.68, {"neck": (-20, -8, 0), "head": (4, -18, 0), "head2": (0, -20, 0), "head3": (4, -4, 0), "jaw": abre, "jaw2": (-36, 0, 0), "jaw3": abre, "lomo.s": (1.1, 1.6, 1.1), "lomo2.s": (1.1, 1.6, 1.1), "body.p": (0, -1, -5)}),
        (.8, {"neck": (-10, 0, 0), "head": O, "jaw": (-14, 0, 0), "jaw2": (-10, 0, 0), "jaw3": (-10, 0, 0), "lomo.s": (1, .7, 1), "lomo2.s": (1, .7, 1)})], .4, rabos)
    acto(m, "idle2", 2.8, [  # aúllan sentados, cada una entra más tarde
        (.16, {**encabrita(m, 20, (-16, 0, 0)), "body.p": (0, -2, 2), "leg_b*": (44, 0, 6), "shin_b*": (-100, 0, 0), "neck": (4, 0, 0)}),
        (.3, {"neck": (22, 0, 0), "head": (40, 0, 0), "jaw": (-26, 0, 0)}), (.38, {"head2": (38, 6, 0), "jaw2": (-26, 0, 0)}), (.46, {"head3": (40, -6, 0), "jaw3": (-26, 0, 0)}),
        (.6, {"neck": (24, 0, 0), "head": (46, 5, 4), "jaw": (-32, 0, 0), "head2": (42, 10, 0), "head3": (46, -10, 0)}),
        (.76, {**encabrita(m, 20, (-16, 0, 0)), "body.p": (0, -2, 2), "leg_b*": (44, 0, 6), "shin_b*": (-100, 0, 0), "neck": (20, 0, 0), "head": (36, -5, -4), "jaw": (-22, 0, 0), "jaw2": (-26, 0, 0), "jaw3": (-30, 0, 0), "head2": (36, 4, 0), "head3": (40, -4, 0)})],
        None, (("tail1", "neck", .5, .05), ("tail2", "neck", .8, .1)))
    acto(m, "hurt", .4, [(.25, {"neck": (16, 10, 0), "head": (10, 0, 12), "head2": (14, -12, 0), "head3": (14, 14, 0), "jaw": (-20, 0, 0), "jaw2": (-24, 0, 0), "jaw3": (-16, 0, 0), "body": (0, 0, 4), "tail1": (20, 0, 0)})])
    acto(m, "spawn", 1.5, [  # asoman las zarpas, luego las cabezas y sale trepando
        (0, {"body.p": (0, -36, 0), "body": (52, 0, 0), "leg_f*": (40, 0, 0), "shin_f*": O, "leg_b*": O, "neck": (-30, 0, 0), "head": (-10, 0, 0), "head2": (-10, 0, 0), "head3": (-10, 0, 0)}),
        (.24, {"body.p": (0, -26, 0), "leg_f*": (60, 0, 0), "shin_f*": (-40, 0, 0)}), (.34, {"body.p": (0, -20, 0), "leg_f*": (30, 0, 0), "neck": (0, 0, 0), "head": (20, 0, 0), "jaw": (-30, 0, 0)}),
        (.54, {"body.p": (0, -6, -3), "body": (30, 0, 0), "leg_f*": (10, 0, 0), "shin_f*": (-30, 0, 0), "leg_b*": (30, 0, 0), "shin_b*": (-70, 0, 0), "neck": (10, 0, 0), "head2": (24, 0, 0), "head3": (24, 0, 0)}),
        (.7, {"body.p": (0, 1, 0), "body": (-6, 0, 0), "leg_f*": (10, 0, 0), "shin_f*": (-8, 0, 0), "leg_b*": (4, 0, 0), "shin_b*": O, "neck": (-10, 0, 0), "jaw": (-6, 0, 0)}),
        (.82, {"neck": (12, 0, 0), "head": (16, 0, 0), "head2": (18, 14, 0), "head3": (18, -14, 0), "jaw": abre, "jaw2": abre, "jaw3": abre, "body": O, "body.p": O, "lomo.s": (1.1, 1.8, 1.1), "lomo2.s": (1.1, 1.8, 1.1)}),
        (.9, {"neck": (10, 0, 0), "head": (16, 0, 8), "jaw": abre, "jaw2": abre, "jaw3": abre})], None, libre=True)
    acto(m, "death", .98, [  # caen una a una
        (.14, {"neck": (18, 0, 0), "head": (20, 0, 0), "jaw": abre, "head2": (10, -10, 0), "head3": (16, 10, 0), "jaw3": abre}),
        (.34, {"head2": (-46, 10, -20), "jaw2": (-20, 0, 0), "body.p": (0, -4, 0), "leg_f*": (30, 0, 6), "shin_f*": (-70, 0, 0), "leg_b*": (10, 0, 4), "shin_b*": (-20, 0, 0), "body": (-12, 0, 0)}),
        (.52, {"head3": (-44, -14, 20), "neck": (-10, 0, 0), "body.p": (0, -9, -1), "body": (-8, 0, 8), "leg_f*": (60, 0, 20), "shin_f*": (-90, 0, 0), "leg_b*": (50, 0, 20), "shin_b*": (-90, 0, 0)}),
        (.72, {"head": (-34, 24, 30), "neck": (-26, 0, 0), "body.p": (0, -12.4, -1), "body": (0, 0, 14), "lomo.s": (.9, .4, .9), "lomo2.s": (.9, .4, .9), "tail1": (-40, 0, 0)}),
        (1, {"head": (-36, 26, 34), "jaw": (-14, 0, 0), "neck": (-28, 0, 0), "body.p": (0, -12.8, -1), "body": (0, 0, 15), "lomo.s": (.7, .06, .7), "lomo2.s": (.7, .06, .7), "leg_f*": (74, 0, 26), "leg_b*": (64, 0, 26), "tail2": (-10, 20, 0)})], None, hold=True)


# =============================================================== VERDUGO: lento, pesado y con toda la inercia del hacha
def verdugo(m):
    y, h = m.A["head"][0], m.A["head"][3]
    m.bone("capucha", "head", (0, y + h + 1.4, 1))
    mueve(m, "head", "capucha", lambda c, x, yy, z: c["f"][1] > y + h + 1)
    ciclo(m, "idle", 3.0, {
        "torso": lambda p: (-5 + 3.5 * S(p), 3 * S(p + .2), 0), "head": lambda p: (6 - 3 * S(p - .1), 9 * S(p + .3), 5 * S(p)), "hips.p": lambda p: (.6 * S(p), -.5 - .4 * S(p + .1), 0),
        "hips": lambda p: (0, 0, 2 * S(p)), "leg_*": lambda p, sx: (7 + 3 * S(p + .1), 0, sx * 6 - 2 * S(p)), "shin_*": lambda p, sx: (-14 - 6 * S(p + .1), 0, 0),
        "arm_r": lambda p: (6 + 5 * S(p - .1), 0, 5 + 2 * S(p)), "forearm_r": lambda p: (-6 + 6 * S(p - .2), 0, 0), "arm_l": lambda p: (-4 + 5 * S(p - .1), 0, -10 - 4 * S(p)), "forearm_l": lambda p: (18 + 8 * S(p - .2), 0, 0),
        "capucha": lambda p: (6 * S(p - .25), 0, 9 * S(p - .2))})
    hombro = {"arm_r": lambda p: (44 + 5 * S(2 * p), 0, 16), "forearm_r": lambda p: (104 + 4 * S(2 * p), 0, 0)}  # el hacha descansa en el hombro
    capucha = lambda k: {"capucha": lambda p: (k * S(2 * p - .2), 0, k * 1.4 * S(p - .2))}
    andar(m, "walk", 1.25, A=26, K=34, lean=-8, twist=9, arms=22, sway=8, mas={**hombro, **capucha(7)})
    andar(m, "run", .82, A=38, K=54, lean=-24, twist=12, arms=26, sway=9, vuelo=1.4, mas={
        "arm_*": lambda p, sx: (24 - 9 * S(p) * sx, sx * 24, sx * 4), "forearm_*": lambda p, sx: (-8 + 6 * S(2 * p), sx * 10, 0), **capucha(12)})
    cuelga = (("capucha", "torso", .9, .06), ("head", "torso", .55, .03))
    acto(m, "attack", 1.25, [  # verdugazo: la levanta despacio, la deja caer y le cuesta arrancarla
        (.16, {**agacha(m, 20), "torso": (-22, 0, 0), "arm_*": (8, 24, 0), "forearm_*": (-6, 10, 0)}),
        (.42, {"hips.p": (0, 1.2, 1), "leg_l": (16, 0, 0), "leg_r": (-12, 0, 0), "torso": (20, 0, 0), "arm_*": (156, 18, 0), "forearm_*": (46, 0, 0)}),
        (.52, {"hips.p": (0, 1.8, 2), "torso": (26, 0, 0), "arm_*": (166, 18, 0), "forearm_*": (58, 0, 0)}),
        (.62, {**agacha(m, 30), "hips.p": (0, -3, -4), "torso": (-46, 0, 0), "arm_*": (38, 18, 0), "forearm_*": (-24, 0, 0)}),
        (.72, {**agacha(m, 32), "hips.p": (0, -3.2, -4), "torso": (-48, 0, 0), "arm_*": (36, 18, 0), "forearm_*": (-22, 0, 0)}),
        (.8, {"torso": (-38, 0, 5), "arm_*": (30, 18, 0), "forearm_*": (-20, 0, 0)}), (.86, {"torso": (-42, 0, -4), "arm_*": (34, 18, 0)})], .6, cuelga)
    acto(m, "attack2", 1.1, [  # tajo horizontal con todo el cuerpo
        (.34, {**agacha(m, 18), "hips": (0, -40, 0), "torso": (-4, -62, 0), "head": (0, 80, 0), "arm_r": (-10, -10, 58), "forearm_r": (-10, 0, 0), "arm_l": (62, -56, 0), "forearm_l": (40, 0, 0)}),
        (.42, {"hips": (0, -44, 0), "torso": (-4, -68, 0), "head": (0, 88, 0), "arm_r": (-12, -10, 62)}),
        (.56, {**agacha(m, 22), "hips.p": (0, -1.4, -4), "hips": (0, 30, 0), "torso": (-16, 40, 0), "head": (8, -56, 0), "arm_r": (20, 20, 70), "forearm_r": (-26, 0, 0), "arm_l": (-30, 0, -40), "forearm_l": (20, 0, 0)}),
        (.68, {"hips": (0, 64, 0), "torso": (-14, 66, 0), "head": (6, -90, 0), "arm_r": (30, 40, 50), "forearm_r": (0, 0, 0), "arm_l": (-40, 0, -30)}),
        (.82, {"hips": (0, 34, 0), "torso": (-8, 36, 0), "head": (4, -40, 0)})], .54, (("capucha", "head", .5, .06),))
    giro = {"arm_r": (8, 0, 82), "forearm_r": (-28, 0, 0), "arm_l": (0, 0, -76), "forearm_l": (0, 0, 0)}
    acto(m, "special", 1.6, [  # dos vueltas que aceleran y acaban en mareo
        (.18, {**agacha(m, 26), "hips": (0, -70, 0), "torso": (-14, -20, 0), "arm_r": (-10, -20, 50), "arm_l": (40, -30, 0), "forearm_l": (30, 0, 0)}),
        (.32, {**agacha(m, 12), "hips": (0, 90, 0), "torso": (-6, 14, 5), **giro}), (.44, {"hips": (0, 330, 0), "torso": (-6, 16, -5), **giro}), (.56, {"hips": (0, 570, 0), "torso": (-6, 16, 5), **giro}),
        (.7, {**agacha(m, 16), "hips": (0, 712, 0), "torso": (-10, 10, 0), **giro}),
        (.8, {"hips": (0, 720, 8), "torso": (-16, 0, 12), "head": (12, 0, -20), "arm_r": (10, 0, 30), "arm_l": (0, 0, -40)}), (.9, {"hips": (0, 720, -5), "torso": (-12, 0, -9), "head": (8, 0, 16)}), (1, {"hips": (0, 720, 0)})], .46,
         (("capucha", "torso", 1.5, .05),))
    acto(m, "idle2", 2.8, [  # levanta el hacha y repasa el filo
        (.2, {"arm_r": (62, 34, 0), "forearm_r": (40, 0, 0), "head": (-4, -20, 0), "torso": (4, 10, 0)}),
        (.34, {"arm_r": (64, 36, 0), "forearm_r": (42, 0, 0), "arm_l": (74, -40, 0), "forearm_l": (20, 0, 0), "head": (-2, -14, 10)}),
        *[(.42 + i * .1, {"arm_l": (70 + 22 * (i % 2), -44 + 12 * (i % 2), 0), "forearm_l": (24 - 20 * (i % 2), 0, 0), "head": (-2, -14, 10 - 6 * (i % 2)), "arm_r": (64, 36, 0), "forearm_r": (42, 0, 0)}) for i in range(4)],
        (.84, {"arm_r": (50, 20, 0), "forearm_r": (90, 0, 0), "head": (-14, 0, 0), "torso": (8, 0, 0), "arm_l": O, "forearm_l": O})], None, (("capucha", "head", 1.2, .05),))
    acto(m, "hurt", .45, [(.25, {"torso": (12, 12, 0), "head": (-14, 0, 8), "capucha": (-26, 0, 14), "arm_l": (0, 0, -22)})])
    acto(m, "spawn", 1.6, [  # primero asoma el hacha; se apoya en ella para salir
        (0, {"hips.p": (0, -52, 0), "torso": (0, 0, 0), "arm_r": (150, 0, 0), "forearm_r": (-28, 0, 0), "arm_l": O, "leg_*": O, "shin_*": O, "head": (0, 0, 0)}),
        (.22, {"hips.p": (0, -40, 0), "arm_r": (165, 0, 0)}), (.34, {"hips.p": (0, -36, 0), "arm_r": (90, 0, 0), "torso": (-30, 0, 0), "head": (30, 0, 0)}),
        (.5, {"hips.p": (0, -20, 0), "arm_r": (60, 0, 0), "arm_l": (60, 0, -20), "torso": (-36, 0, 0)}),
        (.68, {"hips.p": (0, -6.4, 0), "leg_l": (88, 0, 0), "shin_l": (-88, 0, 0), "leg_r": (-6, 0, 0), "shin_r": (-84, 0, 0), "torso": (-30, 0, 0), "arm_l": (30, 0, 0), "head": (10, 0, 0)}),
        (.86, {"hips.p": (0, .4, 0), "leg_*": O, "shin_*": O, "torso": (14, 0, 0), "arm_*": (20, 0, 40), "forearm_*": (30, 0, 0), "head": (-16, 0, 0)})], None, (("capucha", "torso", 1, .05),), libre=True)
    acto(m, "death", .98, [  # se le doblan las rodillas y cae de cara
        (.14, {"torso": (16, 0, 0), "head": (-20, 0, 0), "arm_*": (20, 0, 40)}),
        (.42, {"hips.p": (0, -6.6, 0), "leg_*": (4, 0, 8), "shin_*": (-92, 0, 0), "torso": (-6, 0, 6), "head": (-24, 0, 10), "arm_*": (-10, 0, 20), "forearm_*": (0, 0, 0)}),
        (.54, {"hips.p": (0, -6.6, 0), "hips": O, "torso": (-10, 0, 8), "head": (-20, 0, 12), "leg_*": (4, 0, 8), "shin_*": (-92, 0, 0)}),
        (.8, {"hips.p": (0, -8.4, -4), "hips": (-78, 0, 0), "leg_*": (-10, 0, 10), "shin_*": (-4, 0, 0), "torso": (-6, 0, 0), "head": (-6, 40, 0), "arm_*": (160, 0, 20)}),
        (.87, {"hips": (-73, 0, 0), "hips.p": (0, -7.6, -4)}), (1, {"hips": (-80, 0, 0), "hips.p": (0, -8.6, -4), "capucha": (-14, 0, 24), "arm_*": (164, 0, 26)})], None, hold=True)


# =============================================================== CALAVERA: fuego vivo y mandíbula loca
def calavera(m):
    up = 18
    fila = [m.bone(f"llama{i}", "body", (0, up + 10, z)) for i, z in enumerate((-3, 2, 6, 8))]
    for i, b in enumerate(fila):
        lim = (-1, 3.4, 7.9, 99)[i]
        mueve(m, "fire", b, lambda c, x, y, z, lim=lim: z < lim)
    del m.bones["fire"]
    todas = lambda e, t=0: {f"llama{i}.s": e if i < 3 else (e[0], 1 + (e[1] - 1) * .5, e[2]) for i in range(4)} | ({f"llama{i}": (t, 0, 0) for i in range(4)} if t else {})
    ciclo(m, "idle", 2.4, {
        "body.p": lambda p: (2.2 * S(p), 1.6 * S(2 * p), 0), "body": lambda p: (4 * S(2 * p + .2), 8 * S(p + .1), 7 * S(p + .05)), "head": lambda p: (3 * S(2 * p), 0, 0),
        "jaw": lambda p: (-5 - 5 * S(p) - 9 * max(0, S(6 * p)) * (.55 < p < .9), 0, 0)}, 6)
    ciclo(m, "walk", .9, {"body.p": lambda p: (1.4 * S(p), 1.6 * S(2 * p), 0), "body": lambda p: (-14 + 4 * S(2 * p), 6 * S(p), 10 * S(p)), "jaw": lambda p: (-10 - 9 * S(2 * p), 0, 0)})
    ciclo(m, "run", .5, {"body.p": lambda p: (0, 1.8 * S(p), 0), "body": lambda p: (-24 + 10 * S(p + .1), 0, 8 * S(p + .3)), "head": lambda p: (12 + 10 * S(p), 0, 0), "jaw": lambda p: (-26 - 24 * S(p), 0, 0)})
    fuego(m, fila, .24, 12, 1.2)
    acto(m, "attack", .75, [  # muerde y sacude como un perro
        (.24, {"body.p": (0, 2, 7), "body": (26, 0, 0), "jaw": (-46, 0, 0), **todas((1.05, 1.5, 1.05), -8)}),
        (.44, {"body.p": (0, -1, -11), "body": (-20, 0, 0), "jaw": (-50, 0, 0), **todas((.9, .8, 1.1), 18)}), (.5, {"body.p": (0, -1, -12), "jaw": (2, 0, 0), "body": (-14, 0, 0)}),
        (.6, {"body": (-10, 26, 16), "jaw": (2, 0, 0)}), (.7, {"body": (-10, -26, -16)}), (.8, {"body": (-6, 16, 10), "body.p": (0, 0, -7), "jaw": (0, 0, 0)})], .48)
    acto(m, "attack2", 1.0, [  # voltereta y cabezazo
        (.22, {"body.p": (0, 4, 8), "body": (40, 0, 0), "jaw": (-12, 0, 0), **todas((1.1, 1.4, 1.1))}), (.38, {"body.p": (0, 9, 0), "body": (-150, 0, 0), **todas((1, 1.7, 1), 16)}),
        (.56, {"body.p": (0, -2, -11), "body": (-375, 0, 0), "jaw": (4, 0, 0), **todas((1.2, .7, 1.2))}), (.66, {"body.p": (0, 1, -4), "body": (-346, 0, 0), "jaw": (-22, 0, 0)}), (.8, {"body": (-366, 0, 0)}), (1, {"body": (-360, 0, 0)})], .55)
    acto(m, "special", 1.1, [  # aspira el fuego, se hincha y lo escupe
        (.2, {"body.p": (0, 1, 3), "body": (12, 0, 0), "jaw": (-30, 0, 0), **todas((.9, .5, .9), -12)}),
        (.42, {"body.p": (0, 2, 5), "body": (22, 0, 0), "body.s": (1.24, 1.24, 1.24), "jaw": (-4, 0, 0), **todas((1.1, 1.9, 1.1))}), (.5, {"body.s": (1.28, 1.28, 1.28), "body.p": (.6, 2, 5), "body": (24, 0, 4)}),
        (.58, {"body.p": (0, 0, -7), "body": (-16, 0, 0), "body.s": (.92, .92, 1.08), "jaw": (-54, 0, 0), **todas((1.1, .7, 1.1), 20)}), (.72, {"body.p": (0, 1, 6), "body": (18, 0, 0), "body.s": U, "jaw": (-30, 0, 0), **todas((1, 1.3, 1))})], .56)
    acto(m, "idle2", 2.2, [  # carcajada mientras da una vuelta
        (.12, {"body": (20, 0, 0), "jaw": (-20, 0, 0)}), *[(.18 + i * .06, {"jaw": (-40 if i % 2 else -4, 0, 0), "body.p": (0, 1.6 if i % 2 else -.4, 0), "body": (22, i * 36, 0)}) for i in range(11)],
        (.88, {"body": (6, 360, 0), "jaw": (-6, 0, 0)}), (1, {"body": (0, 360, 0)})])
    acto(m, "hurt", .4, [(.25, {"body": (16, 24, 14), "body.p": (0, 1, 3), "jaw": (-26, 0, 0), "llama0.s": (1.2, .5, 1.2), "llama1.s": (1.2, .5, 1.2)})])
    acto(m, "spawn", 1.3, [  # se enciende una llama y de ella sale el cráneo
        (0, {"head.s": (.01, .01, .01), "body.p": (0, -14, 0), **todas((.05, .05, .05)), "body": O, "jaw": O}), (.25, {**todas((.6, 1.3, .6))}), (.42, {"head.s": (.05, .05, .05), "body.p": (0, -8, 0), "body": (0, -300, 0), **todas((1, 2.3, 1))}),
        (.64, {"head.s": (1.2, 1.2, 1.2), "body.p": (0, 2, 0), "body": (10, -20, 0), "jaw": (-50, 0, 0), **todas((1.2, 1.7, 1.2))}), (.78, {"head.s": (.95, .95, .95), "body": O, "jaw": (-46, 0, 0)}), (.88, {"head.s": U, "jaw": (4, 0, 0)})], None, libre=True)
    acto(m, "death", .98, [  # se apaga, cae, rebota y pierde la mandíbula
        (.2, {"body.p": (0, 3, 0), "body": (30, 0, 10), "jaw": (-50, 0, 0), **todas((1.2, 1.6, 1.2))}), (.34, {**todas((.5, .2, .5))}),
        (.5, {"body.p": (0, -up + .4, 0), "body": (-10, 40, 20), **todas((.02, .02, .02))}), (.62, {"body.p": (1, -up + 5, 0), "body": (-20, 70, -14), "jaw.p": (0, -2, -4), "jaw": (-20, 40, 0)}),
        (.78, {"body.p": (2, -up + .4, 0), "body": (0, 90, -22), "jaw.p": (0, -1.6, -9), "jaw": (6, 60, 10)}), (1, {"body.p": (2, -up + .6, 0), "body": (0, 96, -26), "jaw.p": (0, -.4, -10), "jaw": (6, 66, 24)})], None, hold=True)


# =============================================================== GÁRGOLA: estatua que despierta
def gargola(m):
    alas(m)
    cola(m)
    ala = despliega
    tic = lambda p: max(0, S(3 * p)) if .33 < p < .7 else 0
    ciclo(m, "idle", 3.4, {  # casi de piedra: solo respira y, de vez en cuando, un tic de alas
        "torso": lambda p: (-6 + 1.6 * S(p), 0, 0), "head": lambda p: (4 - 1.5 * S(p), 20 * S(p) ** 3, 0), "hips.p": lambda p: (0, -2.2 - .2 * S(p), 0),
        "leg_*": lambda p, sx: (34, 0, sx * 10), "shin_*": lambda p, sx: (-68, 0, 0), "arm_*": lambda p, sx: (8 + 1.5 * S(p), 0, sx * 6), "forearm_*": lambda p, sx: (4, 0, 0),
        "wing_*": lambda p, sx: (0, sx * (-26 + 22 * tic(p)), 0), "punta_*": lambda p, sx: (0, sx * (-40 + 46 * tic(p - .03)), 0),
        "tailx": lambda p: (0, 10 * S(p + .3), 0), "tailx2": lambda p: (10, 26 * S(p + .15), 0), "jaw": lambda p: (-3 - 3 * S(p), 0, 0)}, 4)
    alas_ = lambda k, base: {"wing_*": lambda p, sx: (0, sx * (base + k * S(p)), 0), "punta_*": lambda p, sx: (0, sx * (base * 1.3 + k * S(p - .15)), 0)}
    rabo = {"tailx": lambda p: (8 * S(2 * p), 12 * S(p), 0), "tailx2": lambda p: (10, 20 * S(p - .2), 0)}
    andar(m, "walk", 1.1, A=30, K=46, lean=-26, twist=12, arms=30, sway=7, crouch=20, elbow=0, mas={**alas_(8, -20), **rabo})  # a cuatro, apoyando los nudillos
    ciclo(m, "run", .62, {  # galope de gorila: caen los brazos y luego saltan las piernas
        "hips": lambda p: (12 * S(p), 0, 0), "hips.p": lambda p: (0, -1.5 + 3.4 * S(p + .05), 0), "torso": lambda p: (-34 - 10 * S(p + .2), 0, 0), "head": lambda p: (28 + 6 * S(p), 0, 0),
        "arm_*": lambda p, sx: (24 + 52 * S(p + .06 * sx), 0, sx * 8), "forearm_*": lambda p, sx: (-6 + 18 * max(0, C(p)), 0, 0),
        "leg_*": lambda p, sx: (20 + 46 * S(p + .5 + .06 * sx), 0, sx * 8), "shin_*": lambda p, sx: (-34 - 44 * max(0, C(p + .5)), 0, 0),
        "wing_*": lambda p, sx: (0, sx * (10 + 34 * S(p + .3)), sx * 16 * S(p + .3)), "punta_*": lambda p, sx: (0, sx * 40 * S(p + .12), 0), "wing_*.s": lambda p, sx: (.35, .35, .35),
        "tailx": lambda p: (-10 + 16 * S(p - .1), 0, 0), "tailx2": lambda p: (20 * S(p - .3), 0, 0), "jaw": lambda p: (-14 - 8 * S(p), 0, 0)})
    cuelga = (("tailx", "torso", .8, .06), ("tailx2", "torso", 1.2, .12))
    acto(m, "attack", .95, [  # zarpazo de derecha y revés de izquierda
        (.2, {**agacha(m, 24), "torso": (-4, -46, 0), "head": (0, 40, 0), "arm_r": (60, 0, 74), "forearm_r": (30, 0, 0), "arm_l": (10, 0, -20), **ala(-30, 0, -30), "jaw": (-20, 0, 0)}),
        (.4, {**agacha(m, 26), "hips.p": (0, -2, -4), "torso": (-28, 44, 0), "head": (20, -40, 0), "arm_r": (70, 50, 0), "forearm_r": (-10, 0, 0), "arm_l": (50, 0, -78), "forearm_l": (30, 0, 0), **ala(20, 0, 20)}),
        (.6, {**agacha(m, 26), "hips.p": (0, -2, -6), "torso": (-30, -44, 0), "head": (20, 40, 0), "arm_l": (70, -50, 0), "forearm_l": (-10, 0, 0), "arm_r": (-30, 0, 30), "forearm_r": O, **ala(24, 0, 30), "jaw": (-34, 0, 0)}),
        (.78, {"torso": (-20, -26, 0), "head": (12, 24, 0), **ala(0)})], .4, cuelga)
    acto(m, "attack2", 1.0, [  # abre las alas del todo y las cierra de golpe contra ti
        (.34, {**agacha(m, 30), "torso": (18, 0, 0), "head": (-10, 0, 0), "arm_*": (-20, 0, 60), "forearm_*": (30, 0, 0), **ala(22, 26, 10), "jaw": (-36, 0, 0)}), (.42, {"torso": (22, 0, 0), **ala(18, 32, 14)}),
        (.56, {**agacha(m, 20), "hips.p": (0, -1, -7), "torso": (-36, 0, 0), "head": (28, 0, 0), "arm_*": (84, 14, 0), "forearm_*": (-20, 0, 0), **ala(88, 0, 50), "jaw": (-10, 0, 0)}),
        (.72, {"hips.p": (0, -1, -6), "torso": (-30, 0, 0), "arm_*": (70, 14, 0), **ala(76, 0, 44)})], .54, cuelga)
    acto(m, "special", 1.3, [  # se lanza en picado
        (.2, {**agacha(m, 52), "torso": (-26, 0, 0), "head": (20, 0, 0), "arm_*": (20, 0, 10), **ala(24, 30, 30)}),
        (.34, {"hips.p": (0, 4, 0), "hips": (-12, 0, 0), "leg_*": (-20, 0, 6), "shin_*": (-20, 0, 0), "torso": (0, 0, 0), "arm_*": (150, 0, 30), **ala(-40, -30, -30)}),
        (.48, {"hips.p": (0, 7, 0), "hips": (-30, 0, 0), "leg_*": (-40, 0, 6), "arm_*": (172, 0, 24), **ala(24, 34, 40), "head": (34, 0, 0), "jaw": (-36, 0, 0)}),
        (.6, {"hips.p": (0, 4, -2), "hips": (-56, 0, 0), "arm_*": (150, 0, 8), "leg_*": (-24, 0, 4), **ala(-10, 0, -20)}),
        (.7, {**agacha(m, 56), "hips": O, "torso": (-44, 0, 0), "head": (34, 0, 0), "arm_*": (50, 10, 10), "forearm_*": (-20, 0, 0), **ala(20, 10, 30)}), (.82, {**agacha(m, 40), "torso": (-34, 0, 0), "arm_*": (36, 0, 10), **ala(-20, 0, -20)})], .7, cuelga)
    acto(m, "idle2", 2.6, [  # se despereza, sacude el polvo y ruge
        (.18, {"torso": (10, 0, 0), "hips.p": (0, 1.8, 0), "leg_*": (-24, 0, 0), "shin_*": (52, 0, 0), "arm_*": (30, 0, 50), **ala(24, 20, 30)}), (.3, {"torso": (18, 0, 0), "hips.p": (0, 2.2, 0), "arm_*": (60, 0, 80), "forearm_*": (40, 0, 0), **ala(24, 30, 46), "head": (-16, 0, 0)}),
        *[(.38 + i * .05, {"torso": (0, 16 * (-1) ** i, 0), "head": (0, -20 * (-1) ** i, 12 * (-1) ** i), **ala(20 + 10 * (-1) ** i, 0, 20 * (-1) ** i)}) for i in range(5)],
        (.7, {"torso": (-20, 0, 0), "head": (34, 0, 0), "jaw": (-42, 0, 0), "arm_*": (-10, 0, 40), **ala(24, 20, 40)}), (.82, {"torso": (-18, 0, 0), "head": (32, 6, 0), "jaw": (-38, 0, 0), "arm_*": (-10, 0, 40), **ala(24, 20, 40)})], None, cuelga)
    acto(m, "hurt", .4, [(.25, {"torso": (12, 12, 0), "head": (-14, 0, 10), "wing_*": (0, 34, 0), "punta_*": (0, 30, 0), "jaw": (-24, 0, 0)})])
    piedra = {**agacha(m, 62), "torso": (-30, 0, 0), "head": (-14, 0, 0), "arm_*": (64, 20, 0), "forearm_*": (30, 0, 0), **ala(98, 0, 62), "tailx": (0, 40, 0), "tailx2": (0, 60, 0)}
    acto(m, "spawn", 1.8, [  # sube como estatua envuelta en sus alas, tiembla y se abre
        (0, {**piedra, "hips.p": (0, -40, 0), "jaw": O}), (.3, piedra), (.42, piedra), *[(.45 + i * .03, {**piedra, "torso": (-30, 0, 3 * (-1) ** i), "head": (-14, 5 * (-1) ** i, 0)}) for i in range(5)],
        (.7, {**agacha(m, 30), "torso": (16, 0, 0), "head": (-10, 0, 0), "arm_*": (-10, 0, 70), "forearm_*": (30, 0, 0), **ala(24, 34, 16), "tailx": O, "tailx2": (20, 0, 0), "jaw": (-44, 0, 0)}),
        (.84, {"torso": (-10, 0, 0), "head": (24, 0, 0), "arm_*": (-10, 0, 50), **ala(20, 26, 12), "jaw": (-42, 0, 0)})], None, libre=True)
    acto(m, "death", .98, [  # se vuelve piedra, cae rígida y se rompe
        (.16, {"torso": (10, 0, 0), "arm_*": (110, 0, 20), "forearm_*": (30, 0, 0), "head": (-14, 0, 0), "jaw": (-40, 0, 0), **ala(24, 20, 30)}), (.32, {"hips": (0, 0, 0), "hips.p": O, "arm_*": (112, 0, 20), **ala(24, 20, 30)}),
        (.58, {"hips": (82, 0, 0), "hips.p": (0, -8, 0), "head.p": O, "arm_*.p": O, "leg_*.p": O, "wing_*.p": O}),
        (.74, {"hips": (84, 0, 0), "hips.p": (0, -8, 0), "head.p": (3, 6, -1), "head": (-14, 70, 20), "arm_*.p": (6, 2, 0), "arm_*": (112, 0, 60), "wing_*.p": (8, -4, 0), "leg_*.p": (2, -5, 0)}),
        (1, {"hips": (84, 0, 0), "head.p": (5, 9, 1), "head": (-14, 110, 40), "arm_*.p": (8, 3, 2), "arm_*": (112, 0, 74), "wing_*.p": (10, -6, 2), "leg_*.p": (3, -7, 1)})], None, hold=True)


# =============================================================== CORCEL: crines de fuego al viento
def corcel(m):
    m.bone("crin1", "neck", (0, 28, -10))
    mueve(m, "neck", "crin1", lambda c, x, y, z: brilla(c) and y < 34)
    m.bone("crin2", "neck", (0, 33, -14))
    mueve(m, "neck", "crin2", brilla)
    m.bone("crin3", "head", (0, m.A["head"][0] + m.A["head"][3] - 1, m.A["head"][1]))
    mueve(m, "head", "crin3", lambda c, x, y, z: brilla(c) and abs(x) < .1 and y > m.A["head"][0] + m.A["head"][3] - 1)
    crines = lambda y, t: {k + ".s": (1, y, 1) for k in ("crin1", "crin2", "crin3")} | {k: (t, 0, 0) for k in ("crin1", "crin2", "crin3")}
    rabo = lambda x, k, f=1: {"tail1": lambda p: (x + 8 * S(2 * p), k * S(f * p), 0), "tail2": lambda p: (x * .5 + 12 * S(2 * p - .2), k * 1.4 * S(f * p - .2), 0)}
    pisa = lambda p: max(0, S(2 * p)) if p < .5 else 0
    ciclo(m, "idle", 3.0, {  # escarba con el casco y mueve el cuello
        "body": lambda p: (.8 * S(p), 0, 1.2 * S(p)), "neck": lambda p: (-3 + 5 * S(p + .1), 7 * S(p), 0), "head": lambda p: (3 * S(2 * p), 6 * S(p + .2), 0), "jaw": lambda p: (-4 - 4 * S(2 * p), 0, 0),
        "leg_fr": lambda p: (34 * pisa(p) - 20 * (max(0, S(2 * p - .3)) if .15 < p < .65 else 0), 0, 0), "shin_fr": lambda p: (-70 * pisa(p), 0, 0), "leg_bl": lambda p: (6, 0, 0), "shin_bl": lambda p: (-14, 0, 0), **rabo(4, 22)}, 4)
    patas(m, "walk", .78, (0, .5, .5, 0), 32, 74, 1.5, 1.3, {"neck": lambda p: (4 + 5 * S(2 * p), 0, 0), "head": lambda p: (-6 - 5 * S(2 * p - .1), 0, 0), "body": lambda p: (1.5 * S(2 * p), 2 * S(p), 2 * S(p)), **rabo(12, 14)})  # trote altivo
    patas(m, "run", .46, (0, .12, .5, .62), 58, 78, 12, 4.4, {
        "neck": lambda p: (-22 - 13 * S(p + .2), 0, 0), "head": lambda p: (18 + 8 * S(p + .1), 0, 0), "jaw": lambda p: (-12 - 6 * S(p), 0, 0),
        "tail1": lambda p: (36 + 12 * S(p - .1), 8 * S(p), 0), "tail2": lambda p: (10 + 20 * S(p - .3), 12 * S(p - .2), 0)})
    fuego(m, ["crin1", "crin2", "crin3"], .3, 40)
    cuelga = (("tail1", "neck", 1, .06), ("tail2", "neck", 1.4, .12))
    acto(m, "attack", 1.05, [  # se encabrita y aplasta con los cascos
        (.12, {"body.p": (0, -2, 1), "leg_f*": (20, 0, 0), "shin_f*": (-44, 0, 0), "neck": (-16, 0, 0)}),
        (.36, {**encabrita(m, 46, (50, 0, 0), -80), "neck": (-14, 0, 0), "head": (-14, 0, 0), "jaw": (-20, 0, 0), **crines(1.6, 10)}), (.46, {**encabrita(m, 48, (84, 0, 0), -40), "neck": (-18, 0, 0), "leg_fl": (56, 0, 0), "shin_fl": (-90, 0, 0)}),
        (.6, {"body": (-10, 0, 0), "body.p": (0, -1, -6), "leg_b*": (10, 0, 0), "leg_f*": (30, 0, 0), "shin_f*": (-8, 0, 0), "neck": (-34, 0, 0), "head": (10, 0, 0), **crines(.7, 40)}), (.74, {"body": (-5, 0, 0), "body.p": (0, -1, -4), "neck": (-18, 0, 0)})], .58, cuelga)
    acto(m, "attack2", 1.05, [  # media vuelta y coz
        (.2, {"body": (0, 90, 0), "leg_fr": (20, 0, 0), "shin_fr": (-40, 0, 0), "leg_bl": (20, 0, 0), "shin_bl": (-40, 0, 0), "neck": (0, 30, 0)}),
        (.34, {"body": (-14, 180, 0), "body.p": (0, 0, 2), "leg_f*": (14, 0, 0), "shin_f*": O, "leg_b*": (54, 0, 0), "shin_b*": (-96, 0, 0), "neck": (-20, 40, 0), "head": (0, 24, 0)}),
        (.5, {"body": (-26, 180, 0), "body.p": (0, 3, -4), "leg_f*": (28, 0, 0), "leg_b*": (-74, 0, 0), "shin_b*": (-4, 0, 0), "neck": (-8, 40, 0), "jaw": (-22, 0, 0), **crines(1.5, 0)}),
        (.6, {"body": (-22, 180, 0), "leg_b*": (-64, 0, 0), "shin_b*": (-20, 0, 0)}), (.74, {"body": (0, 200, 0), "body.p": O, "leg_f*": O, "leg_b*": O, "shin_b*": O, "neck": O}), (.92, {"body": (0, 360, 0)}), (1, {"body": (0, 360, 0)})], .48, cuelga)
    zancada = lambda t, a: (t, {"body": (-4 + 9 * a, 0, 0), "body.p": (0, 2 + 2 * a, -2), "leg_f*": (54 * a, 0, 0), "shin_f*": (-30 - 30 * a, 0, 0), "leg_b*": (-54 * a, 0, 0), "shin_b*": (-30 + 26 * a, 0, 0), "neck": (-44 - 8 * a, 0, 0), "head": (8, 0, 0), "jaw": (-14, 0, 0), **crines(1.7, 62)})
    acto(m, "special", 1.0, [  # carga con la cabeza baja, a galope tendido
        (.1, {"body": (6, 0, 0), "neck": (12, 0, 0), "leg_f*": (30, 0, 0), "shin_f*": (-70, 0, 0)}), zancada(.24, 1), zancada(.36, -1), zancada(.48, 1), zancada(.6, -1), zancada(.7, 1),
        (.82, {"body": (8, 0, 0), "body.p": (0, 0, 0), "leg_f*": (24, 0, 0), "shin_f*": O, "leg_b*": (20, 0, 0), "shin_b*": (-20, 0, 0), "neck": (10, 0, 0)})], .7, (("tail1", "neck", .9, .04), ("tail2", "neck", .5, .08)))
    acto(m, "idle2", 2.2, [  # relincha y sacude la crin
        (.18, {"neck": (-14, 0, 0), "head": (-10, 0, 0)}), (.34, {**encabrita(m, 26, (40, 0, 0), -80), "neck": (16, 0, 0), "head": (24, 0, 0), "jaw": (-26, 0, 0), **crines(1.7, 0)}), (.5, {**encabrita(m, 28, (54, 0, 0), -60), "leg_fl": (30, 0, 0), "neck": (18, 0, 8), "head": (26, 0, 0), "jaw": (-30, 0, 0)}),
        (.64, {"body": (-3, 0, 0), "body.p": O, "leg_f*": (6, 0, 0), "shin_f*": O, "leg_b*": O, "neck": (-20, 0, 0), "head": O, "jaw": O}), *[(.72 + i * .05, {"neck": (-12, 16 * (-1) ** i, 0), "head": (0, 0, 24 * (-1) ** i)}) for i in range(4)]], None, cuelga)
    acto(m, "hurt", .4, [(.25, {"neck": (18, 12, 0), "head": (14, 0, 12), "jaw": (-22, 0, 0), "body": (3, 0, 5), "tail1": (24, 0, 0)})])
    acto(m, "spawn", 1.4, [  # salta desde dentro del suelo
        (0, {"body.p": (0, -48, 18), "body": (58, 0, 0), "leg_f*": (50, 0, 0), "shin_f*": (-90, 0, 0), "leg_b*": (-30, 0, 0), "shin_b*": O, "neck": (-30, 0, 0), **crines(1, 0)}), (.36, {"body.p": (0, -4, 8), "body": (44, 0, 0), "leg_f*": (70, 0, 0), "shin_f*": (-100, 0, 0), "leg_b*": (-50, 0, 0), "neck": (-10, 0, 0), **crines(1.9, 20)}),
        (.52, {"body.p": (0, 9, 0), "body": (6, 0, 0), "leg_f*": (50, 0, 0), "shin_f*": (-50, 0, 0), "leg_b*": (-50, 0, 0), "shin_b*": (-30, 0, 0), "neck": (-20, 0, 0)}), (.66, {"body.p": (0, -1, -2), "body": (-10, 0, 0), "leg_f*": (26, 0, 0), "shin_f*": (-8, 0, 0), "leg_b*": (20, 0, 0), "shin_b*": (-30, 0, 0), "neck": (-30, 0, 0)}),
        (.84, {"body": O, "body.p": O, "leg_f*": O, "leg_b*": O, "shin_b*": O, "neck": (14, 0, 0), "head": (16, 0, 0), "jaw": (-24, 0, 0), **crines(1.5, 0)})], None, cuelga, libre=True)
    acto(m, "death", .98, [  # las patas ceden y cae de lado, la crin se apaga
        (.16, {**encabrita(m, 24, (40, 0, 0), -60), "neck": (18, 0, 0), "head": (20, 0, 0), "jaw": (-30, 0, 0), **crines(1.6, 0)}), (.4, {"body": (-10, 0, 14), "body.p": (0, -6, 0), "leg_f*": (30, 0, 0), "shin_f*": (-90, 0, 0), "leg_b*": (20, 0, 0), "shin_b*": (-50, 0, 0), "neck": (-20, 0, 0)}),
        (.68, {"body": (0, 0, 84), "body.p": (0, -16.6, 0), "leg_f*": (20, 0, 0), "shin_f*": (-30, 0, 0), "leg_b*": (-10, 0, 0), "shin_b*": (-20, 0, 0), "neck": (-30, 0, -10), **crines(.5, 0)}), (.76, {"body": (0, 0, 79), "body.p": (0, -15.8, 0)}),
        (1, {"body": (0, 0, 86), "body.p": (0, -16.8, 0), "neck": (-40, 0, 6), "head": (-20, 0, 0), "jaw": (-14, 0, 0), "leg_fr": (34, 0, 0), "leg_bl": (-24, 0, 0), "tail1": (-30, 0, 0), **crines(.05, 0)})], None, hold=True)


# =============================================================== JAULA: el alma pelea por salir
def jaula(m):
    up = 14
    m.bone("tapa", "body", (0, up + 22, 7.5))
    mueve(m, "body", "tapa", lambda c, x, y, z: c["f"][1] >= up + 21.9)
    m.bone("cadena", "tapa", (0, up + 30, 0))
    mueve(m, "tapa", "cadena", lambda c, x, y, z: c["f"][1] >= up + 29.9)
    m.bone("cola", "head", (0, up + 8, .4))
    mueve(m, "head", "cola", lambda c, x, y, z: c["t"][1] <= up + 8.5)
    cad = lambda k, f=1: {"cadena": lambda p: (k * S(f * p - .15), 0, k * S(f * p + .1))}
    ciclo(m, "idle", 3.2, {  # se mece como un farol y el alma va de un lado a otro agarrándose a los barrotes
        "body": lambda p: (4 * S(p + .25), 5 * S(p), 9 * S(p)), "body.p": lambda p: (1.8 * S(p), 1.2 * S(2 * p), 0), **cad(16),
        "head.p": lambda p: (2.2 * S(p + .5), 1.2 * S(2 * p), -1.4 * S(2 * p + .1)), "head": lambda p: (6 * S(2 * p), 40 * S(p + .5), -8 * S(p)), "cola.s": lambda p: (.12 * S(2 * p), .25 * S(p), .12 * S(2 * p)),
        "cola": lambda p: (14 * S(p), 0, 12 * S(p + .3)), "arm_*": lambda p, sx: (22 + 16 * S(2 * p + .25 * sx), sx * 10, 0), "tapa": lambda p: (1.5 + 1.5 * S(4 * p), 0, 0)}, 4)
    ciclo(m, "walk", 1.0, {  # avanza a tirones
        "body": lambda p: (-12 + 12 * S(p), 0, 7 * S(p + .3)), "body.p": lambda p: (0, 2.6 * abs(S(p)), 1.6 * S(p)), **cad(24), "tapa": lambda p: (5 * abs(S(p)), 0, 0),
        "head.p": lambda p: (0, .8 * S(2 * p), -2.4 - S(p)), "head": lambda p: (8 * S(p), 10 * S(p), 0), "arm_*": lambda p, sx: (30 + 14 * S(p + .25 * sx), 0, 0), "cola": lambda p: (22 + 10 * S(p), 0, 0)})
    ciclo(m, "run", .56, {
        "body": lambda p: (-30 + 9 * S(p), 0, 9 * S(p + .25)), "body.p": lambda p: (0, 2.4 * S(p), 0), **cad(30), "cola": lambda p: (44 + 10 * S(2 * p), 0, 0), "tapa": lambda p: (8 + 7 * S(2 * p), 0, 0),
        "head.p": lambda p: (.6 * S(3 * p), 0, -3), "head": lambda p: (22, 6 * S(2 * p), 0), "arm_*": lambda p, sx: (46 + 26 * S(p + .5 * (sx < 0)), 0, 0)})
    cuelga = (("cadena", "body", .8, .08),)
    acto(m, "attack", 1.1, [  # se voltea como un mazo
        (.24, {"body": (50, 0, 0), "body.p": (0, 4, 8), "head.p": (0, 0, 2), "tapa": (10, 0, 0)}), (.38, {"body": (-60, 0, 0), "body.p": (0, 10, 0)}), (.52, {"body": (-250, 0, 0), "body.p": (0, 3, -10), "head.p": (0, -1, -3), "tapa": (0, 0, 0)}),
        (.6, {"body": (-330, 0, 0), "body.p": (0, 0, -9)}), (.74, {"body": (-374, 0, 0), "body.p": (0, 1, -4), "tapa": (16, 0, 0)}), (.86, {"body": (-352, 0, 0)}), (1, {"body": (-360, 0, 0)})], .5, (("cadena", "tapa", 3, .04),))
    acto(m, "attack2", .85, [  # los brazos del alma se estiran entre los barrotes
        (.26, {"body": (14, 0, 0), "body.p": (0, 0, 3), "head.p": (0, 0, 2.6), "arm_*": (60, 0, 20), "arm_*.s": (1, 1, .5), "head": (-10, 0, 0)}),
        (.46, {"body": (-14, 0, 0), "body.p": (0, 0, -5), "head.p": (0, 0, -3), "arm_*": (4, 0, 0), "arm_*.s": (1.3, 1.3, 3), "head": (10, 0, 0), "head.s": (1.12, 1.12, 1.12)}), (.56, {"arm_*": (-20, 14, 0), "arm_*.s": (1.3, 1.3, 3.1), "body": (-18, 0, 0)}),
        (.74, {"arm_*": (10, 0, 0), "arm_*.s": (1, 1, 1.2), "body": (-4, 0, 0), "head.p": O, "head.s": U})], .45, cuelga)
    acto(m, "special", 1.4, [  # se abre la tapa, el alma sale y grita
        (.12, {"body": (0, 0, 9), "tapa": (6, 0, 0)}), (.18, {"body": (0, 0, -9)}), (.24, {"body": (0, 0, 7), "head.p": (0, -2, 0), "tapa": (4, 0, 0)}),
        (.36, {"body": O, "tapa": (104, 0, 0), "head.p": (0, 12, 0), "head.s": (1.1, 1.3, 1.1), "arm_*": (60, 0, 30), "cola.s": (1, 2, 1)}), (.48, {"tapa": (112, 0, 0), "head.p": (0, 17, 1), "head": (-14, 0, 0), "head.s": (1.5, 1.5, 1.5), "arm_*": (110, 0, 50), "cola.s": (.8, 3, .8)}),
        (.58, {"tapa": (100, 0, 0), "head.p": (0, 15, -5), "head": (22, 0, 0), "head.s": (1.6, 1.5, 1.7), "arm_*": (10, 0, 10), "body": (-10, 0, 0), "cola.s": (.8, 3, .8)}), (.7, {"tapa": (108, 0, 0), "head.p": (0, 15, -4), "head.s": (1.4, 1.4, 1.4), "head": (16, 0, 0)}),
        (.82, {"head.p": (0, 2, 0), "head.s": (.9, 1.1, .9), "tapa": (60, 0, 0), "cola.s": U, "body": O}), (.88, {"tapa": (-3, 0, 0), "body.p": (0, -1.4, 0), "head.p": O, "head.s": U})], .57, cuelga)
    sacude = [(.2 + i * .05, {"body": (6 * (-1) ** (i // 2), 0, 8 * (-1) ** i), "head.p": (2.4 * (-1) ** i, 0, -2), "arm_*": (40 + 20 * (-1) ** i, 0, 0), "tapa": (9 * (i % 2), 0, 0)}) for i in range(9)]
    acto(m, "idle2", 2.0, [(.12, {"head": (0, 0, 0), "head.p": (0, 0, -2.4), "arm_*": (40, 0, 0)}), *sacude, (.74, {"head": (14, 0, 0), "head.p": (0, -2.4, 0), "body": O, "tapa": O, "arm_*": (-40, 0, 0)}), (.88, {"head": (14, 0, 0), "head.p": (0, -2.4, 0), "arm_*": (-40, 0, 0)})], None, (("cadena", "body", 1.6, .02),))
    acto(m, "hurt", .4, [(.25, {"body": (16, 0, 16), "tapa": (18, 0, 0), "cadena": (-26, 0, -20), "head.p": (0, -1.5, 2), "head": (0, 60, 0)}), (.6, {"body": (-7, 0, -8), "tapa": O})])
    acto(m, "spawn", 1.4, [  # cae del cielo, rebota y el alma se enciende
        (0, {"body.p": (0, 60, 0), "body": (0, 0, 14), "head.s": (.01, .01, .01), "cadena": (0, 0, 10), "tapa": O}), (.3, {"body.p": (0, -up + 4, 0), "body": (0, 0, 6)}), (.36, {"tapa": (30, 0, 0)}), (.44, {"body.p": (0, -2, 0), "body": (0, 0, -12)}), (.54, {"body.p": (0, -up + 4, 0), "body": (0, 0, 4), "tapa": O, "head.s": (.01, .01, .01)}),
        (.66, {"head.s": (.5, 1.5, .5), "body": O, "head": (0, -200, 0)}), (.78, {"head.s": (1.25, 1.25, 1.25), "body.p": (0, 2, 0), "head": (0, 0, 0), "arm_*": (60, 0, 20), "cadena": O}), (.9, {"head.s": U, "arm_*": O})], None, libre=True)
    acto(m, "death", .98, [  # cae, se abre y el alma por fin se va
        (.14, {"body.p": (0, 3, 0), "body": (0, 0, 14), "tapa": (10, 0, 0)}), (.4, {"body.p": (0, -up + 3, 0), "body": (0, 20, 30), "head.p": O}), (.52, {"body.p": (0, -up + 7, 0), "body": (0, 40, 60), "tapa": (60, 0, 0), "cadena": (0, 0, 40)}),
        (.64, {"body.p": (0, -up - 4, 0), "body": (0, 50, 90), "tapa": (130, 0, 0), "head.p": (4, 0, 0), "head.s": (1.1, 1.1, 1.1)}), (1, {"body.p": (0, -up - 4, 0), "body": (0, 50, 90), "tapa": (120, 0, 0), "head": (0, 0, -90), "head.p": (34, 4, 0), "head.s": (.05, .2, .05), "cadena": (0, 0, 70)})], None, hold=True)


# =============================================================== DEMONIO GLOTÓN: todo gira alrededor de la barriga
def gloton(m):
    z = -15.2
    m.bone("boca", "torso", (0, 17.6, z + 1))
    m.bone("muelas", "torso", (0, 13.4, z + 1))
    mueve(m, "torso", "boca", lambda c, x, y, q: c["mat"].kind == "bone" and q < z and y > 18)
    mueve(m, "torso", "muelas", lambda c, x, y, q: q < z + .4 and y < 16 and c["t"][1] - c["f"][1] < 5 and abs(x) < 9 and c["t"][0] - c["f"][0] < 12)
    abre = lambda k: {"boca.p": (0, 3.4 * k, 0), "boca": (14 * k, 0, 0), "muelas.p": (0, -3 * k, 0), "muelas": (-18 * k, 0, 0)}
    masca = lambda f, k: {"boca.p": lambda p: (0, k * (.5 + .5 * S(f * p)), 0), "muelas.p": lambda p: (0, -k * (.5 + .5 * S(f * p)), 0)}
    ciclo(m, "idle", 2.6, {
        "torso": lambda p: (2 + 2.5 * S(p), 0, 3 * S(p + .1)), "torso.s": lambda p: (.02 * S(2 * p), -.015 * S(2 * p), .035 * S(2 * p)), "head": lambda p: (-3 * S(p), 10 * S(p + .3), -4 * S(p)), "hips.p": lambda p: (.8 * S(p), -.3 - .25 * S(2 * p), 0),
        "leg_*": lambda p, sx: (6 + 4 * S(2 * p), 0, sx * 8), "shin_*": lambda p, sx: (-12 - 8 * S(2 * p), 0, 0), "arm_r": lambda p: (24 + 6 * S(p), 18, 6), "forearm_r": lambda p: (30 + 12 * S(2 * p), 0, 0),
        "arm_l": lambda p: (6 * S(p + .4), 0, -14), "forearm_l": lambda p: (14 + 10 * S(p), 0, 0), "tongue": lambda p: (12 * S(2 * p), 22 * S(p), 0), "tongue.s": lambda p: (0, 0, .2 * S(p + .2)), "jaw": lambda p: (-4 - 4 * S(2 * p), 0, 0), **masca(3, 1.1)})
    panza = lambda f, k: {"torso.s": lambda p: (k * .5 * S(f * p), -k * .6 * S(f * p), k * S(f * p))}
    andar(m, "walk", 1.0, A=26, K=30, lean=5, twist=16, arms=22, sway=13, mas={**panza(2, .06), "tongue": lambda p: (16 * S(2 * p - .2), 20 * S(p - .2), 0), **masca(2, .8)})
    andar(m, "run", .62, A=36, K=44, lean=-8, twist=20, arms=20, sway=15, vuelo=2, mas={
        **panza(2, .1), "arm_*": lambda p, sx: (110 + 26 * S(2 * p + .2 * sx), 0, sx * (24 + 14 * S(2 * p))), "forearm_*": lambda p, sx: (20 + 20 * S(2 * p), 0, 0), "jaw": lambda p: (-22, 0, 0),
        "tongue": lambda p: (-20 + 22 * S(2 * p), 26 * S(p), 0), "boca.p": lambda p: (0, 1.8 + S(2 * p), 0), "muelas.p": lambda p: (0, -1.8 - S(2 * p), 0)})
    lengua = (("tongue", "torso", 1.3, .07),)
    acto(m, "attack", .95, [  # barrigazo
        (.3, {**agacha(m, 26), "hips.p": (0, -1, 6), "torso": (-20, 0, 0), "torso.s": (.94, 1.05, .86), "arm_*": (-40, 0, 40), "forearm_*": (40, 0, 0), "head": (14, 0, 0)}),
        (.5, {"hips.p": (0, 1.6, -9), "leg_*": (-24, 0, 6), "shin_*": (-6, 0, 0), "torso": (26, 0, 0), "torso.s": (1.1, .95, 1.22), "arm_*": (-60, 0, 60), "head": (-20, 0, 0), "jaw": (-26, 0, 0), **abre(.6)}),
        (.6, {"hips.p": (0, 0, -8), "torso": (18, 0, 0), "torso.s": (.95, 1.04, .92)}), (.7, {"torso.s": (1.04, .97, 1.07), "torso": (8, 0, 0), "hips.p": (0, -.6, -4)}), (.82, {"torso.s": (.98, 1.02, .97)})], .48, lengua)
    acto(m, "attack2", 1.15, [  # martillazo con las dos manos; la panza rebota
        (.4, {"hips.p": (0, 1, 1), "torso": (20, 0, 0), "torso.s": (.95, 1.08, .94), "arm_*": (176, 8, 0), "forearm_*": (30, 0, 0), "head": (-10, 0, 0), "jaw": (-26, 0, 0)}), (.5, {"torso": (24, 0, 0), "arm_*": (184, 8, 0), "forearm_*": (36, 0, 0)}),
        (.62, {**agacha(m, 36), "torso": (-36, 0, 0), "torso.s": (1.1, .88, 1.1), "arm_*": (52, 10, 0), "forearm_*": (-20, 0, 0), "head": (26, 0, 0), "jaw": O}), (.72, {**agacha(m, 30), "torso": (-32, 0, 0), "torso.s": (.96, 1.06, .96)}), (.82, {"torso.s": (1.02, .98, 1.03), "torso": (-18, 0, 0)})], .6, lengua)
    acto(m, "special", 1.35, [  # la boca de la barriga se abre, la lengua te engancha y traga
        (.2, {**agacha(m, 20), "torso": (8, 0, 0), "arm_*": (30, 0, 50), "forearm_*": (50, 0, 0), **abre(.8), "tongue": (-20, 0, 0), "tongue.s": (1, 1, .4)}), (.3, {**abre(1.5), "torso": (12, 0, 0), "tongue.s": (1, 1, .3), "tongue": (-30, 0, 0)}),
        (.42, {**abre(1.6), "torso": (-14, 0, 0), "hips.p": (0, -1, -4), "tongue": (4, 0, 0), "tongue.s": (1.25, 1.1, 3.2), "head": (12, 0, 0), "jaw": (-30, 0, 0)}), (.48, {"tongue": (10, 14, 0), "tongue.s": (1.25, 1.1, 3.3), **abre(1.6)}),
        (.58, {**abre(1.2), "torso": (-26, 0, 0), "hips.p": (0, -1, -7), "tongue.s": (1, 1, .6), "tongue": (-10, 0, 0)}), (.63, {**abre(-.3), "torso": (-24, 0, 0), "torso.s": (1.05, .95, 1.12), "arm_*": (70, 20, 0)}),
        (.71, {**abre(.6), "torso.s": (.98, 1.02, 1.02)}), (.77, {**abre(-.3), "torso.s": (1.04, .97, 1.1)}), (.84, abre(.5)), (.9, {**abre(-.2), "torso": (6, 0, 0), "hips.p": O})], .61)
    acto(m, "idle2", 2.8, [  # le da el muslo a la barriga, mastica y eructa
        (.14, {"arm_l": (60, -20, 0), "forearm_l": (60, 0, 0), "head": (0, 24, 0), **abre(.2)}), (.24, {"arm_l": (36, -50, 0), "forearm_l": (40, 0, 0), "head": (-22, 14, 0), **abre(1.2), "tongue": (30, 0, 0)}), (.3, {**abre(-.2), "arm_l": (38, -52, 0), "forearm_l": (38, 0, 0)}),
        (.36, {"arm_l": (10, 0, -20), "forearm_l": (20, 0, 0), "head": (-10, 0, 0), "tongue": (-10, 0, 0)}), *[(.4 + i * .05, abre(.5 if i % 2 else -.2)) for i in range(6)], (.72, {"torso": (-6, 0, 0), "torso.s": (1.05, .96, 1.12), "arm_r": (50, 40, 0), "head": (-16, 0, 0)}),
        (.8, {"torso": (14, 0, 0), "torso.s": (.96, 1.05, .92), "head": (24, 0, 0), "jaw": (-40, 0, 0), "arm_r": (50, 40, 0), **abre(.9), "tongue": (-26, 0, 0)}), (.88, {"jaw": (-34, 0, 0), "head": (20, 0, 0), "torso": (10, 0, 0)})])
    acto(m, "hurt", .5, [(.2, {"torso": (10, 8, 0), "torso.s": (1.06, .95, .9), "head": (-14, 0, 10), "tongue": (30, 0, 0)}), (.45, {"torso.s": (.97, 1.03, 1.08), "torso": (-4, 0, 0)}), (.7, {"torso.s": (1.02, .99, .97)})])
    acto(m, "spawn", 1.5, [  # sale a presión, la panza se atasca y salta
        (0, {"hips.p": (0, -42, 0), "arm_*": (170, 0, 10), "torso": O, "torso.s": U, "leg_*": O, "shin_*": O, "head": O}), (.26, {"hips.p": (0, -22, 0), "arm_*": (150, 0, 30), "head": (10, 0, 0)}), (.34, {"arm_*": (60, 0, 60), "torso.s": (.9, 1.1, .9)}), (.42, {"hips.p": (0, -20, 0), "torso": (0, 0, 8)}), (.5, {"hips.p": (0, -21, 0), "torso": (0, 0, -8), "torso.s": (.86, 1.14, .86)}),
        (.62, {"hips.p": (0, 9, 0), "torso": O, "torso.s": (1.08, .94, 1.12), "arm_*": (100, 0, 70), "leg_*": (30, 0, 20), "shin_*": (-50, 0, 0)}), (.74, {**agacha(m, 40), "torso.s": (1.16, .86, 1.16), "torso": (-14, 0, 0), "arm_*": (20, 0, 50)}), (.84, {"torso.s": (.95, 1.06, .95), "torso": (6, 0, 0)}), (.92, {"torso.s": (1.03, .98, 1.04)})], None, lengua, libre=True)
    acto(m, "death", .98, [  # se desinfla de espaldas
        (.16, {"torso": (-10, 0, 0), "torso.s": (1.08, .96, 1.14), "arm_*": (50, 20, 0), "head": (-20, 0, 0)}), (.34, {"torso": (12, 0, 0), "torso.s": (1.12, 1, 1.2), "arm_*": (60, 0, 60), "jaw": (-34, 0, 0), "hips": O, "hips.p": O, **abre(1)}),
        (.62, {"hips": (84, 0, 0), "hips.p": (0, 1.6, 0), "arm_*": (110, 0, 70), "leg_*": (40, 0, 14), "torso.s": (1.1, 1, .92), "torso": O}), (.7, {"hips": (78, 0, 0), "torso.s": (1.02, 1, 1.12)}),
        (1, {"hips": (86, 0, 0), "hips.p": (0, -1.4, 0), "torso.s": (1.16, 1, .55), "arm_*": (20, 0, 84), "leg_*": (6, 0, 20), "tongue": (-50, 40, 0), "tongue.s": (1, 1, 1.6), "head": (-10, 24, 0), **abre(.8)})], None, hold=True)


# =============================================================== RUEDA: rueda de verdad, con peso y equilibrio
def rueda(m):
    R, up = 13, 4
    m.bone("eje", "body", (0, up + R, 0))  # `body` orienta y `eje` tumba: así puede bailar como una moneda
    for b in ("wheel", "head"):
        m.bones[b] = {**m.bones.pop(b), "parent": "eje"}  # el padre tiene que ir antes en la lista
    for i in range(2):
        m.bone(f"llama{i}", "wheel", (0, up + R, 0))
    for i, c in enumerate(filter(brilla, m.bones["wheel"]["cubes"])):
        m.bones[f"llama{i % 2}"]["cubes"].append(c)
    m.bones["wheel"]["cubes"] = [c for c in m.bones["wheel"]["cubes"] if not brilla(c)]
    late = lambda k: {f"llama{i}.s": lambda p, i=i: (k * S(3 * p + i / 2), k * S(3 * p + i / 2) - k * .5, k * S(3 * p + i / 2) - k * .5) for i in range(2)}
    lla = lambda k: {"llama0.s": (1.1, k, k), "llama1.s": (1.1, k, k)}
    ciclo(m, "idle", 3.0, {  # guarda el equilibrio adelante y atrás
        "body.p": lambda p: (1.4 * S(p + .1), 0, 3.4 * S(p)), "wheel": lambda p: (15 * S(p), 0, 0), "body": lambda p: (0, 9 * S(p + .3), 0), "eje": lambda p: (0, 0, 6 * S(p + .1)), "head": lambda p: (6 * S(p + .4), 10 * S(2 * p), -5 * S(p + .1)), **late(.05)}, 4)
    ciclo(m, "walk", 1.6, {"wheel": lambda p: (-360 * p, 0, 0), "body": lambda p: (0, 5 * S(p), 0), "eje": lambda p: (0, 0, 7 * S(p)), "body.p": lambda p: (0, .8 * abs(S(2 * p)), 0), "head": lambda p: (-8 + 7 * S(2 * p), 0, -5 * S(p)), **late(.06)}, 4)
    ciclo(m, "run", 1.2, {"wheel": lambda p: (-720 * p, 0, 0), "body": lambda p: (0, 5 * S(2 * p), 0), "eje": lambda p: (0, 0, 13 * S(p)), "body.p": lambda p: (0, 1.8 * abs(S(2 * p)), 0), "head": lambda p: (-18 + 5 * S(4 * p), 0, -9 * S(p)), **late(.09)}, 6)
    m.info["stride"], m.info["run"] = 5.1, 10.2  # el perímetro: no patina
    acto(m, "attack", .95, [  # patina en el sitio, coge vueltas y embiste
        (.12, {"wheel": (40, 0, 0), "body.p": (0, 0, 5), "head": (10, 0, 0)}), (.24, {"wheel": (-60, 0, 0), "body.p": (.8, 0, 6)}), (.36, {"body.p": (-.8, 0, 6), "wheel": (-220, 0, 0), **lla(1.08)}),
        (.5, {"wheel": (-440, 0, 0), "body.p": (0, 2, -13), "head": (-24, 0, 0), **lla(1.08)}), (.62, {"wheel": (-600, 0, 0), "body.p": (0, 4, -6), "head": (20, 0, 0)}), (.78, {"wheel": (-725, 0, 0), "body.p": (0, 0, -2), **lla(.95)}), (1, {"wheel": (-720, 0, 0)})], .48)
    acto(m, "attack2", 1.05, [  # se tumba y gira como una moneda, barriendo
        (.2, {"body": (0, -40, 0), "eje": (0, 0, -14), "head": (0, 20, 0)}), (.38, {"body": (0, 90, 0), "eje": (0, 0, 56), "body.p": (0, -4, -3), "wheel": (-100, 0, 0), **lla(1.08)}), (.52, {"body": (0, 230, 0), "eje": (0, 0, 64), "body.p": (0, -5, -7), "wheel": (-200, 0, 0)}),
        (.68, {"body": (0, 340, 0), "eje": (0, 0, 34), "wheel": (-290, 0, 0), "body.p": (0, -2, -3)}), (.82, {"body": (0, 366, 0), "eje": (0, 0, -12), "wheel": (-340, 0, 0), "head": O}), (.92, {"body": (0, 359, 0), "eje": (0, 0, 6)}), (1, {"body": (0, 360, 0), "wheel": (-360, 0, 0)})], .5)
    acto(m, "special", 1.1, [  # se comprime, salta dando vueltas y cae a plomo
        (.2, {"body.s": (1.14, .72, 1.14), "body.p": (0, -5, 3), "wheel": (40, 0, 0), "head": (14, 0, 0)}), (.34, {"body.s": (.9, 1.18, .9), "body.p": (0, 6, 0), "wheel": (-120, 0, 0), **lla(1.1)}), (.5, {"body.s": U, "body.p": (0, 13, 0), "wheel": (-360, 0, 0), "head": (-16, 0, 0)}),
        (.64, {"body.s": (.92, 1.1, .92), "body.p": (0, 4, -3), "wheel": (-580, 0, 0)}), (.7, {"body.s": (1.24, .66, 1.24), "body.p": (0, -5.6, -3), "wheel": (-640, 0, 0), "head": (16, 0, 0), **lla(1.1)}), (.82, {"body.s": (.95, 1.08, .95), "body.p": (0, 1.6, 0), "wheel": (-700, 0, 0), **lla(.95)}), (1, {"wheel": (-720, 0, 0)})], .68)
    acto(m, "idle2", 2.6, [  # se tambalea como una moneda y recupera el equilibrio con esfuerzo
        (.12, {"eje": (0, 0, 16), "body.p": (-2, -.4, 0)}), (.26, {"body": (0, 30, 0), "eje": (0, 0, -26), "body.p": (3, -1, 0), "head": (0, 0, 20)}), (.4, {"body": (0, 80, 0), "eje": (0, 0, 38), "body.p": (-3, -2.4, 0), "head": (0, 0, -26)}),
        (.54, {"body": (0, 180, 0), "eje": (0, 0, 50), "body.p": (3, -4, 0), "head": (0, 0, -30), "wheel": (-90, 0, 0)}), (.68, {"body": (0, 300, 0), "eje": (0, 0, 30), "body.p": (-2, -1.6, 0), "head": (0, 0, -20), "wheel": (-200, 0, 0)}),
        (.8, {"body": (0, 362, 0), "eje": (0, 0, -10), "body.p": O, "head": (10, 0, 6), "wheel": (-350, 0, 0)}), (.9, {"body": (0, 359, 0), "eje": (0, 0, 4)}), (1, {"body": (0, 360, 0), "wheel": (-360, 0, 0)})])
    acto(m, "hurt", .4, [(.25, {"body": (0, 16, 0), "eje": (0, 0, 20), "head": (16, 24, 0), "llama0.s": (1, .9, .9)}), (.6, {"body": (0, -6, 0), "eje": (0, 0, -9)})])
    acto(m, "spawn", 1.3, [  # sube rodando desde el suelo y derrapa
        (0, {"body.p": (0, -36, 14), "wheel": (540, 0, 0), "body": O, "eje": O, **lla(.7)}), (.44, {"body.p": (0, 7, 2), "wheel": (200, 0, 0), **lla(1.1)}), (.6, {"body.p": (0, 0, -3), "wheel": (90, 0, 0), "body": O, "eje": (0, 0, 10)}),
        (.74, {"body": (0, 70, 0), "eje": (0, 0, 26), "body.p": (0, -.8, 0), "wheel": (40, 0, 0), "head": (0, -40, 0)}), (.88, {"body": (0, -8, 0), "eje": (0, 0, -8), "wheel": O, "head": O})], None, libre=True)
    acto(m, "death", .98, [  # pierde velocidad, cae plana y baila hasta pararse
        (.2, {"body": (0, 50, 0), "eje": (0, 0, 24), "wheel": (-120, 0, 0), "body.p": (0, -.6, 0)}), (.42, {"body": (0, 190, 0), "eje": (0, 0, 66), "body.p": (0, -9, 0), "wheel": (-200, 0, 0), **lla(.8)}), (.56, {"body": (0, 330, 0), "eje": (0, 0, 80), "body.p": (0, -12, 0)}),
        (.72, {"body": (0, 470, 0), "eje": (0, 0, 84), "body.p": (0, -13, 0), **lla(.75)}), (.86, {"body": (0, 560, 0), "eje": (0, 0, 88), "body.p": (0, -13.4, 0)}), (1, {"body": (0, 580, 0), "eje": (0, 0, 90), "body.p": (0, -13.6, 0), "wheel": (-230, 0, 0), "llama0.s": (.5, .7, .7), "llama1.s": (.5, .7, .7)})], None, hold=True)


# =============================================================== ARCHIDUQUE: jefe, cada gesto con autoridad
def archiduque(m):
    alas(m)
    y, z, w, h, d = m.A["head"]
    m.bone("corona", "head", (0, y + 14, 0))
    mueve(m, "head", "corona", lambda c, x, yy, q: brilla(c) and yy > y + 14 and abs(x) < .1 and c["t"][0] - c["f"][0] < 6)
    ala = despliega
    vuelo = lambda k, base, f=1: {"wing_*": lambda p, sx: (0, sx * (base + k * S(f * p)), sx * (k * .7 * S(f * p + .05))), "punta_*": lambda p, sx: (0, sx * k * 1.3 * S(f * p - .15), 0)}
    ciclo(m, "idle", 3.6, {
        "torso": lambda p: (2 + 2 * S(p), 3 * S(p + .2), 0), "head": lambda p: (-2 - 2 * S(p - .1), 12 * S(p), 3 * S(p + .3)), "hips.p": lambda p: (.5 * S(p), -.25 - .2 * S(p), 0), "leg_*": lambda p, sx: (4 + 2 * S(p), 0, sx * 5), "shin_*": lambda p, sx: (-8 - 4 * S(p), 0, 0),
        "arm_r": lambda p: (20 + 3 * S(p), 0, 12), "forearm_r": lambda p: (16 + 3 * S(p - .1), 0, 0), "arm_l": lambda p: (6 + 6 * S(p - .1), 0, -14 - 4 * S(p)), "forearm_l": lambda p: (30 + 14 * S(p - .2), 0, 0), "jaw": lambda p: (-3 - 3 * S(2 * p), 0, 0), **vuelo(16, -6)})
    andar(m, "walk", 1.2, A=27, K=38, lean=-4, twist=9, arms=20, sway=5, mas={"arm_r": lambda p: (24 - 8 * S(p), 0, 12), "forearm_r": lambda p: (18 + 4 * S(2 * p), 0, 0), **vuelo(9, -14)})
    ciclo(m, "run", .9, {  # no corre: se desliza por el aire con las alas
        "hips.p": lambda p: (0, 8 + 2.4 * S(p + .35), 0), "hips": lambda p: (-26 + 4 * S(p), 0, 4 * S(p)), "torso": lambda p: (-8 + 4 * S(p + .2), 0, 0), "head": lambda p: (32 - 4 * S(p), 0, 0), "leg_*": lambda p, sx: (-16 + 8 * S(p + .12 * sx), 0, sx * 4), "shin_*": lambda p, sx: (-30 - 10 * S(p + .12 * sx), 0, 0),
        "arm_r": lambda p: (-26 + 6 * S(p), 0, 34), "forearm_r": lambda p: (10, 0, 0), "arm_l": lambda p: (60 + 10 * S(p), 0, -14), "forearm_l": lambda p: (20, 0, 0), "jaw": lambda p: (-14, 0, 0), **vuelo(44, 20), "wing_*.s": lambda p, sx: (.75, .75, .75)})
    fuego(m, ["corona"], .3, 40)
    cuelga = (("jaw", "torso", -.5, 0),)
    acto(m, "attack", 1.05, [  # siega de lado a lado
        (.34, {**agacha(m, 20), "hips": (0, -30, 0), "torso": (6, -60, 0), "head": (-4, 74, 0), "arm_r": (20, -30, 76), "forearm_r": (0, 0, 0), "arm_l": (60, -50, 0), "forearm_l": (30, 0, 0), **ala(24, 16, 30)}), (.42, {"hips": (0, -34, 0), "torso": (8, -66, 0), "head": (-4, 82, 0), "arm_r": (18, -34, 80), **ala(24, 18, 36)}),
        (.56, {**agacha(m, 24), "hips.p": (0, -1.4, -6), "hips": (0, 26, 0), "torso": (-26, 44, 0), "head": (20, -52, 0), "arm_r": (36, 30, 56), "forearm_r": (-34, 0, 0), "arm_l": (-40, 0, -50), **ala(-40, -10, -30), "corona.s": (1.1, 1.8, 1.1)}),
        (.68, {"hips": (0, 46, 0), "torso": (-24, 64, 0), "head": (18, -76, 0), "arm_r": (40, 46, 40), "forearm_r": (-20, 0, 0), "hips.p": (0, -1.4, -6), **ala(-20, 0, -10)}), (.84, {"hips": (0, 20, 0), "torso": (-10, 30, 0), "head": (6, -30, 0)})], .54, cuelga)
    acto(m, "attack2", 1.35, [  # se eleva, gira la guadaña por encima y la descarga
        (.16, {**agacha(m, 34), "torso": (-22, 0, 0), "arm_*": (-20, 0, 24), **ala(24, 26, 30)}), (.32, {"hips.p": (0, 9, 0), "hips": (0, 40, 0), "leg_*": (-10, 0, 8), "shin_*": (-40, 0, 0), "torso": (10, 0, 0), "arm_*": (160, 10, 0), "forearm_*": (20, 0, 0), **ala(-34, -24, -30)}),
        (.46, {"hips.p": (0, 13, 0), "hips": (0, 200, 0), "torso": (22, 0, 0), "arm_*": (182, 10, 0), "forearm_*": (40, 0, 0), **ala(24, 34, 40), "corona.s": (1.2, 2.2, 1.2)}), (.54, {"hips": (0, 325, 0), "hips.p": (0, 12, -2), **ala(24, 30, 34)}),
        (.63, {**agacha(m, 42), "hips.p": (0, -5, -7), "hips": (0, 360, 0), "torso": (-46, 0, 0), "head": (34, 0, 0), "arm_*": (34, 12, 0), "forearm_*": (-20, 0, 0), **ala(-44, -10, -36), "corona.s": (1.1, .7, 1.1)}),
        (.78, {**agacha(m, 38), "hips": (0, 360, 0), "torso": (-42, 0, 0), "head": (32, 0, 0), "arm_*": (32, 12, 0), "forearm_*": (-20, 0, 0), **ala(-10, 0, -10)}), (1, {"hips": (0, 360, 0)})], .61, cuelga)
    acto(m, "special", 1.9, [  # planta la guadaña y llama a los suyos
        (.18, {**agacha(m, 24), "torso": (-30, 0, 0), "head": (-10, 0, 0), "arm_*": (20, 20, 0), "forearm_*": (30, 0, 0), **ala(-40, 0, -40)}), (.38, {"hips.p": (0, 4, 0), "leg_*": (-6, 0, 6), "shin_*": (-20, 0, 0), "torso": (20, 0, 0), "head": (-18, 0, 0), "arm_r": (150, 0, 20), "forearm_r": (10, 0, 0), "arm_l": (130, 0, -50), "forearm_l": (10, 0, 0), **ala(24, 26, 44), "jaw": (-36, 0, 0), "corona.s": (1.2, 2, 1.2)}),
        (.52, {"hips.p": (0, 5.4, 0), "torso": (24, 0, 0), "arm_r": (156, 0, 22), "arm_l": (140, 0, -56), **ala(24, 28, 48), "corona.s": (1.3, 2.6, 1.3)}), (.6, {**agacha(m, 40), "torso": (-26, 0, 0), "head": (24, 0, 0), "arm_r": (46, 0, 8), "forearm_r": (34, 0, 0), "arm_l": (40, 0, -30), "forearm_l": (60, 0, 0), **ala(-20, 0, -20)}),
        (.68, {**agacha(m, 36), "torso": (-20, 0, 0), "head": (24, 0, 0), "arm_l": (50, 0, -50), "forearm_l": (70, 0, 0), "arm_r": (44, 0, 8), "forearm_r": (36, 0, 0)}), (.82, {"torso": (10, 0, 0), "head": (6, 0, 0), "arm_l": (116, 0, -44), "forearm_l": (16, 0, 0), "arm_r": (30, 0, 12), "forearm_r": (30, 0, 0), "leg_*": (4, 0, 4), "shin_*": (-8, 0, 0), "hips.p": O, **ala(24, 20, 40), "jaw": (-40, 0, 0)})], .6)
    acto(m, "idle2", 3.0, [  # despliega las alas y suelta una risa de villano
        (.18, {**ala(24, 20, 44), "torso": (8, 0, 0), "head": (-10, 0, 0), "arm_l": (60, 0, -60), "forearm_l": (20, 0, 0)}), *[(.3 + i * .06, {"torso": (12 + 7 * (i % 2), 0, 0), "head": (-22 + 10 * (i % 2), 0, 4 * (-1) ** i), "jaw": (-38 if i % 2 else -10, 0, 0), "arm_l": (64, 0, -64), **ala(20 + 8 * (i % 2), 24 + 8 * (i % 2), 14)}) for i in range(7)],
        (.8, {"torso": (-10, 0, 0), "head": (10, 0, 0), "arm_l": (70, -30, 0), "forearm_l": (60, 0, 0), "corona.s": (1.2, 1.9, 1.2), **ala(-30, 0, -20)}), (.9, {"torso": (-6, 0, 0), "head": (8, 0, 0)})])
    acto(m, "hurt", .4, [(.25, {"torso": (8, 8, 0), "head": (-10, 0, 7), "wing_*": (0, 24, 0), "corona.s": (1, .5, 1), "jaw": (-14, 0, 0)})])
    rodilla = {"hips.p": (0, -8, 0), "leg_l": (88, 0, 0), "shin_l": (-88, 0, 0), "leg_r": (-8, 0, 0), "shin_r": (-82, 0, 0)}
    acto(m, "spawn", 2.2, [  # surge arrodillado, envuelto en sus alas, y se alza
        (0, {**rodilla, "hips.p": (0, -58, 0), "torso": (-34, 0, 0), "head": (-20, 0, 0), "arm_*": (50, 20, 0), "forearm_*": (50, 0, 0), **ala(96, 0, 60), "corona.s": (.2, .1, .2), "jaw": O}), (.34, {**rodilla, "torso": (-34, 0, 0), "head": (-20, 0, 0), "arm_*": (50, 20, 0), "forearm_*": (50, 0, 0), **ala(96, 0, 60), "corona.s": (.3, .2, .3)}),
        (.46, {**rodilla, "head": (14, 0, 0), "torso": (-30, 0, 0), "corona.s": (1.3, 2.4, 1.3), **ala(92, 0, 58)}), (.66, {"hips.p": (0, 0, 0), "leg_*": O, "shin_*": O, "torso": (-6, 0, 0), "head": (6, 0, 0), "arm_*": (30, 0, 20), "forearm_*": (30, 0, 0), **ala(70, 0, 40), "corona.s": (1, 1.4, 1)}),
        (.78, {"torso": (18, 0, 0), "head": (-14, 0, 0), "arm_*": (40, 0, 76), "forearm_*": (30, 0, 0), **ala(24, 26, 48), "jaw": (-40, 0, 0), "corona.s": (1.3, 2.3, 1.3)}), (.9, {"torso": (14, 0, 0), "head": (-10, 0, 0), "arm_*": (36, 0, 66), "forearm_*": (30, 0, 0), **ala(24, 22, 44), "jaw": (-34, 0, 0)})], None, libre=True)
    acto(m, "death", .98, [  # hinca la rodilla, se le apaga la corona y se desploma
        (.16, {"torso": (22, 0, 0), "head": (-26, 0, 0), "arm_*": (60, 0, 60), "jaw": (-40, 0, 0), **ala(24, 24, 44), "corona.s": (1.4, 2.4, 1.4)}), (.42, {**rodilla, "hips": O, "torso": (-24, 0, 0), "head": (-20, 0, 0), "arm_*": (20, 10, 0), "forearm_*": (20, 0, 0), **ala(-10, -10, -30), "corona.s": (.8, .5, .8)}), (.56, {**rodilla, "torso": (-20, 0, 8), "head": (-24, 0, 10), "hips": O}),
        (.82, {"hips.p": (0, -11.6, -4), "hips": (-76, 0, 0), "leg_*": (-10, 0, 8), "shin_*": (-8, 0, 0), "torso": (-8, 0, 0), "head": (-4, 34, 0), "arm_*": (150, 0, 30), **ala(30, 0, 20), "corona.s": (.4, .1, .4)}), (1, {"hips.p": (0, -12, -4), "hips": (-79, 0, 0), "head": (-4, 40, 0), "arm_*": (156, 0, 40), **ala(24, 0, 40), "corona.s": (.05, .02, .05)})], None, hold=True)


def zancadas(m, andando, corriendo):
    m.info["stride"], m.info["run"] = andando * m.scale, corriendo * m.scale
