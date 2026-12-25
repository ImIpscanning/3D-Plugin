"""Animaciones propias de la familia del End, una función por mob. Mismas reglas de poses que en nether.py."""
from nether import C, LADOS, O, S, U, _baja, acto, agacha, andar, brilla, ciclo, encabrita, mueve, parte, patas

NADA = (.02, .02, .02)


# ------------------------------------------------------------------ más huesos
def cristal(c, *_):
    return c["mat"].kind == "gem"


def capa(m):
    """La capa pasa a tener dos tramos para que ondee."""
    _, y, z = m.bones["cape"]["pivot"]
    corte = y - (y - 3) * .36
    m.bone("cape2", "cape", (0, corte, z + .8))
    mueve(m, "cape", "cape2", lambda c, x, yy, zz: yy < corte)


def envuelve(m, nuevo, hueso, pivote=None):
    """Mete `hueso` dentro de uno nuevo: el nuevo hace los gestos y el de dentro sigue girando a su aire."""
    b = m.bones[hueso]
    m.bone(nuevo, b["parent"], pivote or b["pivot"])
    b["parent"] = nuevo
    dentro = [hueso]
    for k, v in m.bones.items():
        if v["parent"] in dentro:
            dentro.append(k)
    for k in dentro:  # el padre tiene que ir antes en la lista
        m.bones[k] = m.bones.pop(k)


# ------------------------------------------------------------------ poses de bípedo
def rodilla(m):
    """Una rodilla en tierra, la izquierda delante."""
    return {"hips.p": (0, -m.A["leg"] / 2 + .4, 0), "leg_l": (88, 0, 0), "shin_l": (-88, 0, 0), "leg_r": (-8, 0, 0), "shin_r": (-80, 0, 0)}


def rodillas(m):
    return {"hips.p": (0, -m.A["leg"] / 2 + 2.2, 0), "leg_*": (4, 0, 7), "shin_*": (-92, 0, 0)}


def tumbado(m):
    """De bruces en el suelo."""
    return {"hips.p": (0, 5 - m.A["leg"], -4), "hips": (-82, 0, 0), "leg_*": (-6, 0, 9), "shin_*": (-4, 0, 0)}


def paso(t, a, codo=0):
    """Una zancada a mitad de carrera, para meterla dentro de una acción. `a`: 1 adelanta la derecha, -1 la izquierda."""
    return (t, {"leg_r": (46 * a, 0, 0), "leg_l": (-46 * a, 0, 0), "shin_r": (-40 + 24 * a, 0, 0), "shin_l": (-40 - 24 * a, 0, 0), "hips.p": (0, .8, -2), "hips": (0, 9 * a, 0)})


def ondea(base, k, f=2):
    return {"cape": lambda p: (-base - k * S(f * p), 0, .5 * k * S(p + .1)), "cape2": lambda p: (-base * .5 - 1.5 * k * S(f * p - .2), 0, .7 * k * S(p - .05))}


def gesto(m, nombre, T, poses, golpe=None, **k):
    """`acto` con la capa puesta: se levanta según lo deprisa que se mueva el cuerpo y cae después."""
    if "cape2" in m.bones and not any("cape" in p for _, p in poses):
        antes, t0, extra = None, 0, []
        for t, p in poses:
            ahora = {**(antes or {"torso": O, "hips": O, "hips.p": O}), **{q: p[q] for q in ("torso", "hips", "hips.p") if q in p}}
            if (antes or not k.get("libre")) and t > t0 and t < .94:
                a = antes or {"torso": O, "hips": O, "hips.p": O}
                d = lambda q, i: ahora[q][i] - a[q][i]
                giro = d("torso", 1) + d("hips", 1)
                fuerza = .35 * min(180, abs(giro)) + .7 * abs(d("torso", 0)) + 3 * max(0, -d("hips.p", 2)) + 2 * max(0, -d("hips.p", 1))
                v = min(58, .16 * fuerza / ((t - t0) * T))
                lado = max(-20, min(20, -.2 * giro))
                extra.append((min(.97, t + .03), {"cape": (-v, 0, lado), "cape2": (-.7 * v, 0, lado)}))
            antes, t0 = ahora, t
        if k.get("hold"):
            extra.append((1, {"cape": O, "cape2": O}))
        if k.get("libre"):
            extra.insert(0, (0, {"cape": O, "cape2": O}))
        poses = list(poses) + extra
    acto(m, nombre, T, poses, golpe, **k)


# =============================================================== CENTINELA: guardia disciplinado, alabarda y escudo
def centinela(m):
    capa(m)
    y, z, w, h, d = m.A["head"]
    m.bone("cresta", "head", (0, y + h + 1.6, 0))
    mueve(m, "head", "cresta", cristal)
    late = lambda k: {"cresta.s": lambda p: (0, k * S(2 * p) + k * .5 * S(5 * p), 0)}
    escudo = {"arm_l": (22, -66, 0), "forearm_l": (16, 0, 0)}  # el escudo por delante
    firme = {"arm_r": (6, 0, 7), "forearm_r": (54, 0, 0)}  # la alabarda derecha, al costado
    mira = lambda p: 26 * max(-1, min(1, 2.6 * S(p)))
    ciclo(m, "idle", 4.0, {  # en su puesto: la cabeza vigila a un lado y a otro
        "torso": lambda p: (1 + 1.8 * S(2 * p), .12 * mira(p - .06), 0), "head": lambda p: (-3 * abs(S(p)), mira(p), 0), "hips.p": lambda p: (.5 * S(p), -.2 - .15 * S(2 * p), 0), "hips": lambda p: (0, 0, 1.2 * S(p)),
        "leg_*": lambda p, sx: (3 + 1.4 * S(2 * p), 0, sx * 5 - 1.2 * S(p)), "shin_*": lambda p, sx: (-6 - 2.8 * S(2 * p), 0, 0),
        "arm_r": lambda p: (6 + 2 * S(2 * p - .1), 0, 7), "forearm_r": lambda p: (54 + 2 * S(2 * p - .15), 0, 0), "arm_l": lambda p: (8 + 2 * S(2 * p - .1), -30, -4), "forearm_l": lambda p: (2, 0, 0), **ondea(3, 3), **late(.08)}, 6)
    andar(m, "walk", 1.0, A=30, K=58, lean=2, twist=5, arms=10, sway=3, mas={  # desfila
        "arm_r": lambda p: (6 + 5 * S(p), 0, 7), "forearm_r": lambda p: (54 - 5 * S(p), 0, 0), "arm_l": lambda p: (14 + 10 * S(p), -40, 0), "forearm_l": lambda p: (12, 0, 0), **ondea(13, 6), **late(.08)})
    andar(m, "run", .68, A=44, K=66, lean=-20, twist=8, sway=4, vuelo=2.2, mas={  # escudo al frente y la alabarda en ristre
        "arm_r": lambda p: (16 - 8 * S(p), 0, 12), "forearm_r": lambda p: (-26 + 6 * S(p), 0, 0), "arm_l": lambda p: (40 + 4 * S(2 * p), -66, 0), "forearm_l": lambda p: (20, 0, 0), **ondea(46, 12), **late(.16)})
    gesto(m, "attack", .95, [  # estocada a fondo
        (.27, {**agacha(m, 24), "hips": (0, -26, 0), "torso": (2, -42, 0), "head": (0, 60, 0), "arm_r": (-46, 0, 12), "forearm_r": (14, 0, 0), "arm_l": (40, -40, 0), "forearm_l": (16, 0, 0)}),
        (.34, {"hips": (0, -28, 0), "torso": (4, -46, 0), "arm_r": (-50, 0, 12)}),
        (.48, {"hips.p": (0, -3.2, -8), "leg_r": (54, 0, 0), "shin_r": (-50, 0, 0), "leg_l": (-48, 0, 0), "shin_l": (-8, 0, 0), "hips": (0, 18, 0), "torso": (-26, 34, 0), "head": (20, -48, 0), "arm_r": (48, 6, 0), "forearm_r": (-38, 0, 0), "arm_l": (-40, 0, -30), "forearm_l": O, "cresta.s": (1, 1.5, 1)}),
        (.6, {"hips.p": (0, -3.4, -8.4), "torso": (-28, 36, 0), "arm_r": (52, 6, 0), "forearm_r": (-38, 0, 0), "head": (20, -50, 0)})], .48)
    gesto(m, "attack2", 1.15, [  # golpe de escudo y tajo de vuelta
        (.18, {**agacha(m, 26), "torso": (0, 40, 0), "head": (0, -36, 0), "arm_l": (-6, -70, -8), "forearm_l": (30, 0, 0), "arm_r": (-10, 0, 20), "forearm_r": (30, 0, 0)}),
        (.32, {"hips.p": (0, -1.4, -6), "leg_l": (42, 0, 0), "shin_l": (-34, 0, 0), "leg_r": (-34, 0, 0), "shin_r": (-10, 0, 0), "torso": (-14, -46, 0), "head": (8, 44, 0), "arm_l": (58, -74, 0), "forearm_l": (20, 0, 0), "arm_r": (30, 0, 66), "forearm_r": (30, 0, 0)}),
        (.42, {"torso": (-4, -56, 0), "head": (4, 54, 0), "arm_r": (96, -20, 50), "forearm_r": (40, 0, 0), "arm_l": (40, -50, 0)}),
        (.56, {"hips.p": (0, -2.4, -8), "hips": (0, 24, 0), "torso": (-26, 40, 0), "head": (16, -52, 0), "arm_r": (30, 34, 14), "forearm_r": (-24, 0, 0), "arm_l": (-24, 0, -40), "forearm_l": O}),
        (.68, {"hips": (0, 30, 0), "torso": (-26, 52, 0), "head": (16, -66, 0), "arm_r": (6, 40, 0), "forearm_r": (-20, 0, 0), "hips.p": (0, -2.2, -7)})], .55)
    lanza = {"torso": (-30, 10, 0), "head": (24, -8, 0), "arm_r": (28, 0, 8), "forearm_r": (-28, 0, 0), "arm_l": (46, -62, 0), "forearm_l": (20, 0, 0), "cape": (-54, 0, 0), "cape2": (-26, 0, 0), "cresta.s": (1, 1.5, 1)}
    gesto(m, "special", 1.25, [  # carga en ristre y ensarta hacia arriba
        (.12, {**agacha(m, 34), "torso": (-16, -20, 0), "head": (10, 20, 0), "arm_r": (-30, 0, 12), "forearm_r": (4, 0, 0), **escudo, "cape": (-8, 0, 0), "cape2": O}),
        *[(t, {**q, **lanza}) for t, q in (paso(.24, 1), paso(.33, -1), paso(.42, 1), paso(.51, -1))],
        (.62, {"hips.p": (0, -2.6, -8), "leg_r": (54, 0, 0), "shin_r": (-46, 0, 0), "leg_l": (-46, 0, 0), "shin_l": (-6, 0, 0), "hips": (0, 14, 0), "torso": (-24, 26, 0), "head": (16, -36, 0), "arm_r": (56, 0, 0), "forearm_r": (-34, 0, 0), "arm_l": (-30, 0, -40), "forearm_l": O, "cape": (-60, 0, 0), "cape2": (-40, 0, 0), "cresta.s": (1, 1.9, 1)}),
        (.74, {"hips.p": (0, .6, -5), "leg_*": (4, 0, 6), "shin_*": (-8, 0, 0), "torso": (10, 14, 0), "head": (-6, -14, 0), "arm_r": (104, 0, 6), "forearm_r": (-6, 0, 0), "cape": (-14, 0, 0), "cape2": (-20, 0, 0)})], .62)
    golpea = lambda t: [(t, {"hips.p": (0, .6, 0), "leg_*": O, "shin_*": O, "arm_r": (34, 0, 8), "forearm_r": (50, 0, 0)}), (t + .05, {**agacha(m, 16), "arm_r": (-4, 0, 7), "forearm_r": (62, 0, 0), "torso": (-3, 0, 0), "head": (-4, 0, 0)}), (t + .11, {**agacha(m, 12), "arm_r": (-2, 0, 7), "torso": (0, 0, 0), "head": O})]
    gesto(m, "idle2", 2.8, [  # tres golpes de alabarda contra el suelo y saludo
        (.08, firme), *golpea(.14), *golpea(.28), *golpea(.42),
        (.62, {"leg_*": O, "shin_*": O, "hips.p": (0, .4, 0), "torso": (8, 0, 0), "head": (6, 0, 0), "arm_r": (6, 0, 9), "forearm_r": (56, 0, 0), "arm_l": (20, -84, 0), "forearm_l": (70, 0, 0), "cresta.s": (1, 1.7, 1)}),
        (.78, {"torso": (8, 0, 0), "head": (6, 0, 0), "arm_l": (20, -84, 0), "forearm_l": (72, 0, 0), "cresta.s": (1, 1.5, 1)}), (.88, {"torso": (-8, 0, 0), "head": (-10, 0, 0), "arm_l": (10, -30, 0), "forearm_l": (10, 0, 0), **firme})])
    acto(m, "hurt", .4, [(.25, {"torso": (12, -14, 0), "head": (-12, 12, 6), "arm_l": (16, -24, 0), "cresta.s": (1, .5, 1), "cape": (-18, 0, 0)})])
    tras = {**rodilla(m), "torso": (-24, 0, 0), "head": (-16, 0, 0), "arm_l": (34, -72, 0), "forearm_l": (24, 0, 0), "arm_r": (10, 0, 8), "forearm_r": (74, 0, 0)}
    gesto(m, "spawn", 1.8, [  # surge arrodillado tras el escudo y se cuadra
        (0, {**tras, "hips.p": (0, -60, 0), "hips": (0, -120, 0), "cresta.s": NADA}), (.36, {**tras, "hips": O, "cresta.s": (.3, .1, .3)}), (.48, {**tras, "head": (6, 0, 0), "cresta.s": (1.1, 2, 1.1)}),
        (.66, {"hips.p": O, "leg_*": O, "shin_*": O, "torso": (6, 0, 0), "head": O, "arm_l": (30, -50, 0), "forearm_l": (16, 0, 0), "arm_r": (40, 0, 10), "forearm_r": (50, 0, 0), "cresta.s": (1, 1.4, 1)}),
        (.74, {**agacha(m, 18), "torso": (-6, 0, 0), "arm_r": (-4, 0, 7), "forearm_r": (62, 0, 0), "arm_l": (0, -20, -10), "forearm_l": (0, 0, 0)}), (.88, {**firme, "torso": (2, 0, 0), "leg_*": O, "shin_*": O, "hips.p": O})], libre=True)
    gesto(m, "death", .98, [  # se agarra a la alabarda, cede y cae de cara
        (.16, {"torso": (16, 0, 0), "head": (-20, 0, 0), "arm_*": (30, 0, 40), "cresta.s": (1, 1.7, 1)}), (.42, {**rodillas(m), "hips": O, "torso": (-14, 0, 4), "head": (-20, 0, 6), "arm_r": (24, 0, 10), "forearm_r": (56, 0, 0), "arm_l": (0, 0, -16)}),
        (.56, {**rodillas(m), "hips": O, "torso": (-18, 0, -4), "head": (-26, 0, -6), "arm_r": (26, 0, 10), "forearm_r": (56, 0, 0), "cresta.s": (1, .5, 1)}),
        (.82, {**tumbado(m), "torso": (-4, 0, 0), "head": (0, 34, 0), "arm_r": (0, 90, 120), "forearm_r": O, "arm_l": (0, 60, -70), "forearm_l": O}), (.88, {"hips": (-77, 0, 0)}), (1, {"hips": (-83, 0, 0), "arm_r": (0, 90, 130), "forearm_r": O, "arm_l": (0, 60, -76), "cresta.s": (1, .1, 1)})], hold=True)


# =============================================================== ACECHADOR: cuatro brazos y nada de humano
def acechador(m):
    tic = lambda p, a, b: max(0, S((p - a) / (b - a) / 2)) if a < p < b else 0
    abre = lambda k: {"quijada_*": (0, 0, k)}
    encoge = lambda a, b: {"arm2_*": (a, 0, b)}
    ciclo(m, "idle", 3.6, {  # se balancea encogido; la cabeza da tirones como un insecto
        "leg_*": lambda p, sx: (24 + 4 * S(p), 0, sx * 7), "shin_*": lambda p, sx: (-48 - 8 * S(p), 0, 0), "hips.p": lambda p: (1.2 * S(p + .2), -2.2 - .7 * S(p), 0), "hips": lambda p: (0, 5 * S(p), 2 * S(p + .2)),
        "torso": lambda p: (-20 + 3 * S(p - .1), -6 * S(p), -3 * S(p + .2)), "head": lambda p: (16 - 3 * S(p), 34 * tic(p, .1, .3) - 38 * tic(p, .5, .72), 26 * tic(p, .15, .34) - 30 * tic(p, .55, .8)),
        "arm_*": lambda p, sx: (22 + 6 * S(p + .1 * sx), 0, sx * (8 + 3 * S(p))), "forearm_*": lambda p, sx: (26 + 10 * S(p - .2 + .1 * sx), 0, 0), "arm2_*": lambda p, sx: (16 + 12 * S(2 * p + .2 * sx), 0, sx * 10 * S(p)), "mano2_*": lambda p, sx: (20 * S(2 * p - .2 + .2 * sx), 0, 0),
        "quijada_*": lambda p, sx: (0, 0, sx * (5 + 5 * S(2 * p) + 16 * tic(p, .2, .3) + 16 * tic(p, .62, .72)))}, 6)
    andar(m, "walk", 1.1, A=30, K=50, lean=-26, twist=12, arms=26, sway=5, crouch=22, elbow=24, mas={  # al acecho
        "hips.p": lambda p: (0, 2 - _baja(m.A["leg"], 22 + 24 * abs(S(p))), 0), "head": lambda p: (20, -8 * S(p), 8 * S(p)), "arm2_*": lambda p, sx: (24 + 22 * S(p + .25 * (1 - sx)), 0, sx * 6), "mano2_*": lambda p, sx: (16 * S(p - .2 + .25 * (1 - sx)), 0, 0), "quijada_*": lambda p, sx: (0, 0, sx * (6 + 6 * S(2 * p)))})
    ciclo(m, "run", .6, {  # se tira al suelo y corretea a seis patas
        "hips.p": lambda p: (0, -6.6 + .9 * S(2 * p), 0), "hips": lambda p: (0, 7 * S(p), 4 * S(p)), "torso": lambda p: (-60 + 3 * S(2 * p), -10 * S(p), 0), "head": lambda p: (56 - 3 * S(2 * p), 6 * S(p), 0),
        "leg_*": lambda p, sx: (42 + 36 * S(p + (0 if sx > 0 else .5)), 0, sx * 16), "shin_*": lambda p, sx: (-88 - 26 * max(0, C(p + (0 if sx > 0 else .5))), 0, 0),
        "arm_*": lambda p, sx: (62 - 32 * S(p + (0 if sx > 0 else .5)), 0, sx * 16), "forearm_*": lambda p, sx: (-16 + 22 * max(0, -C(p + (0 if sx > 0 else .5))), 0, 0),
        "arm2_*": lambda p, sx: (22 + 30 * S(p + (.1 if sx > 0 else .6)), 0, sx * 22), "mano2_*": lambda p, sx: (-30 + 20 * S(p + (0 if sx > 0 else .5)), 0, 0), "quijada_*": lambda p, sx: (0, 0, sx * (20 + 10 * S(2 * p)))}, 4)
    acto(m, "attack", 1.0, [  # cuatro zarpazos seguidos: arriba derecha, arriba izquierda y los dos de abajo
        (.16, {**agacha(m, 26), "torso": (-6, -40, 0), "head": (4, 36, 0), "arm_r": (130, 0, 40), "forearm_r": (40, 0, 0), "arm_l": (10, 0, -20), **encoge(-34, 40), **abre(22)}),
        (.3, {**agacha(m, 28), "hips.p": (0, -2.6, -4), "torso": (-30, 34, 0), "head": (24, -30, 0), "arm_r": (44, 40, 0), "forearm_r": (-10, 0, 0), "arm_l": (130, 0, -40), "forearm_l": (40, 0, 0), **encoge(-40, 46)}),
        (.46, {**agacha(m, 28), "hips.p": (0, -2.6, -6), "torso": (-34, -34, 0), "head": (28, 32, 0), "arm_l": (44, -40, 0), "forearm_l": (-10, 0, 0), "arm_r": (10, 0, 40), **encoge(-46, 50), **abre(34)}),
        (.62, {**agacha(m, 10), "hips.p": (0, .4, -7), "torso": (-14, 0, 0), "head": (6, 0, 0), "arm_*": (-20, 0, 50), "forearm_*": (30, 0, 0), "arm2_*": (92, 10, -20), "mano2_*": (-20, 0, 0), **abre(40)}), (.76, {"torso": (-12, 0, 0), "arm2_*": (100, 10, -14), "arm_*": (-10, 0, 40), **abre(10)})], .46)
    acto(m, "attack2", 1.1, [  # te agarra con los cuatro brazos y cierra las quijadas
        (.24, {**agacha(m, 34), "torso": (12, 0, 0), "head": (6, 0, 0), "arm_*": (50, 0, 84), "forearm_*": (40, 0, 0), "arm2_*": (20, 0, 60), "mano2_*": (-30, 0, 0), **abre(46)}), (.32, {"torso": (16, 0, 0), "head": (10, 0, 0), "arm_*": (50, 0, 90), **abre(54)}),
        (.46, {**agacha(m, 26), "hips.p": (0, -1.6, -7), "torso": (-38, 0, 0), "head": (30, 0, 0), "arm_*": (64, 34, 0), "forearm_*": (30, 0, 0), "arm2_*": (64, 20, -30), "mano2_*": (10, 0, 0), **abre(56)}),
        (.54, {"head": (14, 0, 0), "torso": (-44, 0, 0), **abre(-6)}), (.62, {"head": (20, 0, 16), "torso": (-40, 10, 0), **abre(-4)}), (.7, {"head": (20, 0, -18), "torso": (-40, -10, 0), **abre(-6)}), (.8, {"head": (10, 0, 6), "torso": (-20, 0, 0), "arm_*": (40, 20, 20), **abre(20)})], .53)
    raya = {"hips.s": (.05, 1.2, .05)}
    acto(m, "special", 1.3, [  # se pliega en una raya de sombra y reaparece encima
        (.18, {**agacha(m, 40), "torso": (-34, 0, 0), "head": (30, 0, 20), "arm_*": (30, 40, 0), "forearm_*": (80, 0, 0), "arm2_*": (40, 20, -30), **abre(10), "hips.s": U}), (.3, {"hips.s": (1.1, .84, 1.1), "hips": O}),
        (.4, {**raya, "hips": (0, 160, 0), "leg_*": O, "shin_*": O, "torso": O, "head": O, "arm_*": (-10, 0, -4), "forearm_*": (-20, 0, 0), "arm2_*": O}), (.5, {**raya, "hips": (0, 200, 0), "torso": O, "arm_*": (-10, 0, -4), "head": O}),
        (.57, {"hips.s": (1.08, 1.04, 1.08), "hips": (0, 350, 0), "hips.p": (0, 3, 0), "torso": (12, 0, 0), "head": (10, 0, 0), "arm_*": (150, 0, 40), "forearm_*": (30, 0, 0), "arm2_*": (10, 0, 70), "mano2_*": (-30, 0, 0), **abre(54)}),
        (.66, {**agacha(m, 34), "hips.p": (0, -3.6, -6), "hips.s": U, "hips": (0, 360, 0), "torso": (-46, 0, 0), "head": (36, 0, 0), "arm_*": (46, 24, 0), "forearm_*": (-10, 0, 0), "arm2_*": (70, 0, -20), "mano2_*": O}),
        (.8, {**agacha(m, 30), "torso": (-38, 0, 0), "head": (30, 0, 0), "arm_*": (40, 20, 0), **abre(30)}), (1, {"hips": (0, 360, 0)})], .66)
    acto(m, "idle2", 3.0, [  # la cabeza da una vuelta entera, a chasquidos
        (.1, {**agacha(m, 20), "torso": (-12, 0, 0), "head": (6, 0, 0)}), *[(.16 + i * .1 + j, {"head": (6, 60 * (i + (j > 0)), 14 * (-1) ** i * (j > 0)), **abre(20 if j else 2)}) for i in range(6) for j in (0, .035)],
        (.84, {**agacha(m, 26), "torso": (-24, 0, 0), "head": (20, 360, 0), "arm_*": (40, 0, 40), "forearm_*": (50, 0, 0), "arm2_*": (40, 0, 40), **abre(50)}), (.92, {"head": (18, 360, 6), "torso": (-22, 0, 0), **abre(44)}), (1, {"head": (0, 360, 0)})])
    acto(m, "hurt", .4, [(.25, {"torso": (16, 16, 0), "head": (-12, 0, 22), "arm_*": (10, 0, 26), "arm2_*": (-20, 0, 34), **abre(30)})])
    acto(m, "spawn", 1.6, [  # una grieta en el aire; dos pares de garras la abren
        (0, {"hips.s": NADA, "hips.p": (0, 4, 0), "hips": O, "leg_*": O, "shin_*": O, "torso": O, "head": O, "arm_*": (-10, 0, -4), "forearm_*": (-20, 0, 0), "arm2_*": O, "mano2_*": O, **abre(0)}), (.2, {"hips.s": (.04, 1.35, .04)}), (.36, {"hips.s": (.04, 1.35, .04), "hips.p": (0, 2, 0)}),
        (.42, {"hips.s": (.4, 1.2, .1)}), (.46, {"hips.s": (.24, 1.24, .1), "arm_*": (70, 0, 10)}), (.6, {"hips.s": (1.12, .96, 1.12), **agacha(m, 30), "arm_*": (70, 0, 96), "forearm_*": (10, 0, 0), "arm2_*": (40, 0, 76), "mano2_*": (-40, 0, 0), "torso": (12, 0, 0), "head": (-20, 0, 0), **abre(20)}),
        (.72, {"hips.s": U, "torso": (-28, 0, 0), "head": (34, 0, 0), "arm_*": (20, 0, 60), "arm2_*": (20, 0, 50), **abre(60)}), (.86, {**agacha(m, 26), "torso": (-24, 0, 0), "head": (28, 0, 8), "arm_*": (20, 0, 50), **abre(52)})], libre=True)
    acto(m, "death", .98, [  # se cierra como una araña muerta y se lo traga la grieta
        (.16, {"torso": (22, 0, 0), "head": (20, 0, 20), "arm_*": (120, 0, 60), "arm2_*": (60, 0, 60), **abre(60), "hips.s": U}), (.42, {**rodillas(m), "torso": (-50, 0, 0), "head": (-30, 0, 30), "arm_*": (60, 40, 0), "forearm_*": (100, 0, 0), "arm2_*": (60, 20, -30), "mano2_*": (50, 0, 0), **abre(10), "hips": O}),
        (.62, {**rodillas(m), "torso": (-60, 0, 10), "head": (-40, 0, 36), "hips.s": (1.05, .92, 1.05), "hips": O}), (.8, {"hips.p": (0, -10, 0), "hips": (0, 90, 0), "hips.s": (.4, 1.1, .4), "torso": (-60, 0, 0)}), (1, {"hips.p": (0, -12, 0), "hips": (0, 200, 0), "hips.s": (.03, .5, .03)})], hold=True)


# =============================================================== GÓLEM DE PURPUR: bloques encajados con un corazón de cristal
def golem(m):
    m.bone("nucleo", "torso", (0, 21.4, -7))
    mueve(m, "torso", "nucleo", lambda c, x, y, z: z < -5 and abs(x) < 1 and (cristal(c) or brilla(c)))
    for s, sx in LADOS:
        b = m.bone("varas_" + s, "torso", (sx * 8.5, 31, 1.5))
        mueve(m, "torso", b, lambda c, x, y, z, sx=sx: x * sx > 3 and brilla(c) and y > 28)
    nuc = lambda k: {"nucleo.s": (k, k, 1 + (k - 1) * 1.6)}
    vara = lambda k: {"varas_*.s": (1 + .2 * (k > 1), k, 1 + .2 * (k > 1))}
    lub = lambda f, k: {"nucleo.s": lambda p: (k * max(0, S(f * p)) ** 3,) * 3}  # latido
    sube = lambda f, k: {"varas_*.s": lambda p, sx: (0, k * S(f * p + .25 * sx), 0)}
    ciclo(m, "idle", 3.6, {"torso": lambda p: (1.6 * S(p), 2 * S(p + .3), 1.5 * S(p)), "head": lambda p: (2 * S(p - .1), 14 * S(p + .2), 0), "hips.p": lambda p: (.6 * S(p), -.3 - .3 * S(2 * p), 0), "leg_*": lambda p, sx: (6 + 3 * S(2 * p), 0, sx * 6), "shin_*": lambda p, sx: (-12 - 6 * S(2 * p), 0, 0),
                           "arm_*": lambda p, sx: (4 * S(p + .1 * sx), 0, sx * (6 + 2 * S(2 * p))), "forearm_*": lambda p, sx: (-6 + 6 * S(p - .1 + .1 * sx), 0, 0), **lub(3, .16), **sube(1, .14)}, 6)
    andar(m, "walk", 1.4, A=27, K=34, lean=-6, twist=13, arms=24, sway=9, mas={**lub(2, .14), **sube(2, .16)})
    andar(m, "run", .95, A=36, K=46, lean=-20, twist=15, arms=40, sway=11, vuelo=1.2, elbow=20, mas={**lub(2, .24), **sube(2, .3)})
    acto(m, "attack", 1.2, [  # puñetazo que arranca de los pies
        (.34, {**agacha(m, 24), "hips": (0, -26, 0), "torso": (2, -48, 0), "head": (0, 60, 0), "arm_r": (-54, 0, 26), "forearm_r": (74, 0, 0), "arm_l": (54, -20, 0), "forearm_l": (24, 0, 0), **nuc(1.2), **vara(1.3)}), (.42, {"torso": (4, -54, 0), "arm_r": (-60, 0, 26), "hips": (0, -28, 0), "head": (0, 66, 0)}),
        (.56, {"hips.p": (0, -1.4, -8), "leg_r": (40, 0, 0), "shin_r": (-34, 0, 0), "leg_l": (-40, 0, 0), "shin_l": (-6, 0, 0), "hips": (0, 24, 0), "torso": (-20, 44, 0), "head": (14, -58, 0), "arm_r": (74, 10, 0), "forearm_r": (-26, 0, 0), "arm_l": (-40, 0, -24), **nuc(1.5), **vara(.6)}),
        (.68, {"hips.p": (0, -1.4, -8), "torso": (-22, 48, 0), "arm_r": (78, 10, 0), "forearm_r": (-26, 0, 0), "head": (14, -62, 0), **nuc(1.1)})], .54)
    acto(m, "attack2", 1.25, [  # palmada que aplasta lo que pille en medio
        (.36, {**agacha(m, 20), "torso": (16, 0, 0), "head": (-10, 0, 0), "arm_*": (70, 0, 92), "forearm_*": (0, 0, 0), **nuc(1.35), **vara(1.5)}), (.44, {"torso": (20, 0, 0), "arm_*": (70, 0, 98), "head": (-12, 0, 0)}),
        (.56, {**agacha(m, 22), "hips.p": (0, -1.2, -6), "torso": (-24, 0, 0), "head": (18, 0, 0), "arm_*": (62, 26, 0), "forearm_*": (10, 14, 0), **nuc(.8), **vara(.5)}), (.62, {"arm_*": (62, 20, 6), "torso": (-22, 0, 0)}), (.74, {"arm_*": (58, 26, 2), "torso": (-20, 0, 0), "forearm_*": (10, 14, 0), **nuc(1.1), **vara(1.1)})], .55)
    acto(m, "special", 1.7, [  # el núcleo se carga, las varas suben y descarga los dos puños
        (.16, {**agacha(m, 30), "torso": (-22, 0, 0), "head": (-14, 0, 0), "arm_*": (20, 30, 0), "forearm_*": (60, 0, 0), **nuc(.7), **vara(.4)}), (.36, {"hips.p": (0, .6, 0), "leg_*": (-4, 0, 6), "shin_*": O, "torso": (22, 0, 0), "head": (-14, 0, 0), "arm_*": (168, 0, 14), "forearm_*": (10, 0, 0), **nuc(1.5), **vara(1.9)}),
        (.42, {"torso": (24, 0, 3), "arm_*": (172, 0, 14), **nuc(1.7)}), (.46, {"torso": (24, 0, -3), "arm_*": (172, 0, 14), **nuc(1.5)}), (.5, {"torso": (26, 0, 0), "hips.p": (0, 5, 0), "leg_*": (20, 0, 10), "shin_*": (-40, 0, 0), **nuc(1.8), **vara(2.1)}),
        (.6, {**agacha(m, 34), "torso": (-46, 0, 0), "head": (32, 0, 0), "arm_*": (52, 6, 0), "forearm_*": (-20, 0, 0), **nuc(.6), **vara(.3)}), (.72, {**agacha(m, 32), "torso": (-42, 0, 0), "head": (30, 0, 0), "arm_*": (48, 6, 0), "forearm_*": (-20, 0, 0), **nuc(1.2), **vara(.6)})], .59)
    acto(m, "idle2", 3.0, [  # se golpea el pecho dos veces y el corazón le contesta
        (.14, {"torso": (10, 0, 0), "head": (-6, 0, 0), "arm_*": (20, 0, 60), "forearm_*": (60, 0, 0)}), *[k for i in range(3) for k in (
            (.24 + i * .16, {"arm_" + "rlr"[i]: (40, (40, -40, 40)[i], 0), "forearm_" + "rlr"[i]: (92, 0, 0), "torso": (2, (10, -10, 10)[i], 0), **nuc(.8)}), (.29 + i * .16, {"arm_" + "rlr"[i]: (20, 0, (56, -56, 56)[i]), "forearm_" + "rlr"[i]: (60, 0, 0), "torso": (8, 0, 0), **nuc(1.7), **vara(1.7)}), (.36 + i * .16, {**nuc(1), **vara(1)}))],
        (.82, {"torso": (-10, 0, 0), "head": (10, 0, 0), "arm_*": (0, 0, 10), "forearm_*": O})])
    acto(m, "hurt", .45, [(.25, {"torso": (8, 8, 0), "head": (-10, 0, 6), "nucleo.s": (1.3, 1.3, 1.3), "varas_*.s": (1, .5, 1), "arm_*": (0, 0, 12)})])
    acto(m, "spawn", 2.0, [  # los bloques llegan volando y se encajan uno a uno
        (0, {"hips.p": (0, -40, 0), "torso": (-20, 0, 0), "leg_*": O, "shin_*": O, "leg_*.p": (0, 0, 0), "head.p": (0, 40, 0), "head": (0, 260, 0), "head.s": NADA, "arm_*.p": (34, 24, 10), "arm_*": (120, 0, 120), "arm_*.s": NADA, **nuc(.05), "varas_*.s": NADA}),
        (.3, {"hips.p": (0, 2, 0), "torso": (6, 0, 0), "head.s": NADA, "arm_*.s": NADA, "varas_*.s": NADA, **nuc(.05)}), (.36, {"hips.p": O, "arm_*.s": (.8, .8, .8), "arm_*.p": (22, 14, 6), "torso": O}),
        (.5, {"arm_*.p": (0, 0, 0), "arm_*": (0, 0, 10), "arm_*.s": U, "head.s": (.8, .8, .8), "head.p": (0, 22, 0), "head": (0, 180, 0), "torso": O}), (.54, {"torso": (0, 0, 4), "arm_*.p": (-.8, 0, 0)}), (.66, {"head.p": (0, -1.6, 0), "head": O, "head.s": U, "torso": (-6, 0, 0), "arm_*.p": O, **nuc(.05), "varas_*.s": NADA}),
        (.76, {"head.p": O, **nuc(1.9), "varas_*.s": (1, 1.9, 1), "torso": (14, 0, 0), "head": (-14, 0, 0), "arm_*": (20, 0, 60), "forearm_*": (50, 0, 0)}), (.88, {"torso": (-6, 0, 0), **nuc(.95), **vara(.9), "arm_*": (10, 0, 14)})], libre=True)
    acto(m, "death", .98, [  # el corazón revienta y los bloques se sueltan
        (.16, {"torso": (14, 0, 0), "head": (-16, 0, 0), "arm_*": (30, 0, 70), **nuc(1.8), **vara(1.8), "head.p": O, "arm_*.p": O}), (.26, {**nuc(.05), "varas_*.s": NADA, "hips.p": O, "hips": O}),
        (.52, {"hips.p": (0, -5, 0), "leg_*": (40, 0, 24), "shin_*": (-84, 0, 0), "torso": (-14, 0, 6), "arm_*.p": (7, -7, -2), "arm_*": (40, 0, 60), "head.p": (2, 4, -2), "head": (-20, 20, 10)}),
        (.72, {"hips.p": (0, -8, 0), "torso": (-20, 0, 10), "arm_*.p": (10, -9, -4), "arm_*": (84, 0, 30), "forearm_*": (-20, 0, 0), "head.p": (4, -5, -14), "head": (-80, 40, 0)}), (.84, {"head.p": (6, -1, -18), "head": (-140, 50, 20)}), (1, {"hips.p": (0, -7, 0), "torso": (-24, 0, 14), "arm_*.p": (11, -9.6, -4), "arm_*": (88, 0, 20), "head.p": (7, -5, -21), "head": (-176, 60, 14)})], hold=True)


# =============================================================== BESTIA DE CHORUS: un jardín que embiste
def bestia(m):
    plantas = [m.bone(f"planta{i}", "body", (x, 24, zz)) for i, (x, zz) in enumerate(((0, -5), (-5, 2), (5, 4), (0, 9)))]
    alto = [c for c in m.bones["body"]["cubes"] if c["f"][1] >= 23.95]
    m.bones["body"]["cubes"] = [c for c in m.bones["body"]["cubes"] if c["f"][1] < 23.95]
    for c in alto:  # cada pieza, a la planta de cuyo tallo cuelga
        x, zz = (c["f"][0] + c["t"][0]) / 2, (c["f"][2] + c["t"][2]) / 2
        i = min(range(4), key=lambda i: abs(zz - (-5, 2, 4, 9)[i]) * 10 + abs(x - (0, -5, 5, 0)[i]))
        m.bones[plantas[i]]["cubes"].append(c)
    mece = lambda k, f=1: {b: lambda p, i=i: (k * S(f * p + .17 * i), 0, k * .8 * S(f * p + .3 + .23 * i)) for i, b in enumerate(plantas)}
    todas = lambda x=0, z=0, s=None: {b: (x, 0, z) for b in plantas} | ({b + ".s": s for b in plantas} if s else {})
    rabo = lambda k, f=1: {"tail1": lambda p: (6 * S(2 * p), k * S(f * p), 0), "tail2": lambda p: (10 * S(2 * p - .2), k * 1.4 * S(f * p - .2), 0)}
    masca = lambda p: max(0, S(8 * p)) * (.1 < p < .6)
    ciclo(m, "idle", 4.0, {  # pasta: baja la cabeza, mastica y vuelve a mirar
        "neck": lambda p: (-20 + 22 * S(p + .25), 6 * S(p), 0), "head": lambda p: (-6 + 10 * S(p + .2), 8 * S(p), 0), "jaw": lambda p: (-3 - 13 * masca(p), 4 * S(4 * p) * (.1 < p < .6), 0), "body": lambda p: (1.2 * S(p), 0, 1.2 * S(p + .3)), "body.p": lambda p: (0, .3 * S(2 * p), 0),
        "leg_f*": lambda p, sx: (-1.2 * S(p), 0, 0), "leg_b*": lambda p, sx: (-1.2 * S(p), 0, 0), **mece(4), **rabo(20, 2)}, 9)
    patas(m, "walk", 1.1, (0, .5, .75, .25), 25, 40, 1.4, .8, {"body": lambda p: (1.2 * S(2 * p), 2.5 * S(p), 3.4 * S(p)), "neck": lambda p: (-6 + 5 * S(2 * p), 4 * S(p), 0), "head": lambda p: (6 - 4 * S(2 * p - .1), -3 * S(p), 0), "jaw": lambda p: (-3 - 3 * S(p), 0, 0), **mece(7), **rabo(14)})
    patas(m, "run", .62, (0, .1, .5, .6), 42, 56, 9, 3, {"neck": lambda p: (-26 - 10 * S(p + .2), 0, 0), "head": lambda p: (6 + 6 * S(p + .1), 0, 0), "jaw": lambda p: (-14 - 8 * S(p), 0, 0), "tail1": lambda p: (-46 + 14 * S(p - .1), 8 * S(p), 0), "tail2": lambda p: (-10 + 18 * S(p - .3), 0, 0),
                                                     **{b: lambda p, i=i: (16 + 12 * S(p - .15 - .06 * i), 0, 6 * S(p + .25 * i)) for i, b in enumerate(plantas)}})
    cuelga = (("tail1", "neck", .7, .06), ("tail2", "neck", 1.1, .12))
    acto(m, "attack", 1.05, [  # mete los cuernos por debajo y te lanza
        (.26, {"body": (3, 0, 0), "body.p": (0, -.6, 5), "leg_f*": (16, 0, 0), "shin_f*": (-20, 0, 0), "neck": (16, 0, 0), "head": (-30, 0, 0), "jaw": (-14, 0, 0), **todas(-8)}),
        (.42, {"body": (-7, 0, 0), "body.p": (0, -2, -5), "leg_f*": (24, 0, 0), "shin_f*": (-40, 0, 0), "leg_b*": (-12, 0, 0), "shin_b*": O, "neck": (-44, 0, 0), "head": (-26, 0, 0), "jaw": (0, 0, 0), **todas(14)}),
        (.56, {"body": (7, 0, 0), "body.p": (0, 1, -7), "leg_f*": (10, 0, 0), "shin_f*": (-10, 0, 0), "leg_b*": (-14, 0, 0), "neck": (26, 0, 0), "head": (26, 0, 10), "jaw": (-20, 0, 0), **todas(-18)}), (.7, {"neck": (18, 0, 0), "head": (18, 0, -8), "body.p": (0, .4, -4), **todas(8)}), (.82, todas(-4))], .5, cuelga)
    acto(m, "attack2", 1.15, [  # barre con la cornamenta de lado a lado
        (.28, {"body": (0, 22, 0), "neck": (-14, 34, 0), "head": (-10, 24, 14), "leg_fr": (20, 0, 0), "shin_fr": (-40, 0, 0), "body.p": (0, -.6, 2), **todas(0, 10)}), (.36, {"neck": (-14, 38, 0), "head": (-10, 28, 16), "body": (0, 25, 0)}),
        (.54, {"body": (0, -26, 0), "body.p": (0, -1.4, -5), "leg_fr": (-10, 0, 0), "shin_fr": O, "leg_fl": (24, 0, 0), "shin_fl": (-30, 0, 0), "neck": (-26, -36, 0), "head": (-6, -30, -18), "jaw": (-24, 0, 0), **todas(0, -26)}),
        (.66, {"body": (0, -30, 0), "neck": (-20, -40, 0), "head": (0, -30, -10), "body.p": (0, -1, -5), **todas(0, 12)}), (.8, {"body": (0, -8, 0), "neck": (0, -10, 0), **todas(0, -6)})], .46, (("tail1", "body", 1, .05), ("tail2", "body", 1.6, .1)))
    acto(m, "special", 1.4, [  # se alza y su caída hace brotar todo el jardín
        (.14, {"body.p": (0, -2.4, 2), "leg_f*": (24, 0, 0), "shin_f*": (-40, 0, 0), "neck": (-20, 0, 0), **todas(10, 0, (1.1, .7, 1.1))}),
        (.36, {**encabrita(m, 40, (46, 0, 0), -70), "neck": (6, 0, 0), "head": (14, 0, 0), "jaw": (-26, 0, 0), **todas(-16, 0, (.95, 1.1, .95))}), (.44, {**encabrita(m, 43, (64, 0, 0), -40), "neck": (8, 0, 0), "head": (16, 0, 0), "jaw": (-30, 0, 0), **todas(-20, 0, (.95, 1.1, .95))}),
        (.58, {"body": (-9, 0, 0), "body.p": (0, -2, -4), "leg_b*": (9, 0, 0), "leg_f*": (22, 0, 0), "shin_f*": (-10, 0, 0), "neck": (-30, 0, 0), "head": (4, 0, 0), "jaw": O, **todas(18, 0, (1.2, .6, 1.2))}), (.66, {**todas(-8, 0, (1.15, 1.7, 1.15)), "body": (-7, 0, 0), "neck": (-26, 0, 0)}),
        (.76, {**todas(5, 0, (1.05, 1.35, 1.05)), "body": (-4, 0, 0), "body.p": (0, -1, -2), "neck": (-14, 0, 0)}), (.88, todas(-3, 0, (1, 1.05, 1)))], .57, cuelga)
    sacude = [(.3 + i * .055, {"body": (0, 0, 11 * (-1) ** i), "neck": (-8, 16 * (-1) ** i, 0), "head": (0, 0, 30 * (-1) ** i), **{b: (0, 0, -(18 + 4 * j) * (-1) ** i) for j, b in enumerate(plantas)}, "leg_f*": (0, 0, 0), "tail1": (0, 30 * (-1) ** i, 0)}) for i in range(8)]
    acto(m, "idle2", 2.4, [(.14, {"neck": (-20, 0, 0), "head": (-10, 0, 0), "body.p": (0, -1.2, 0)}), *sacude, (.8, {"neck": (16, 0, 0), "head": (20, 0, 0), "jaw": (-26, 0, 0), "body": O, "body.p": O, **todas(0, 6)}), (.9, {"neck": (10, 0, 0), "head": (14, 0, 0), "jaw": (-20, 0, 0), **todas(0, -4)})])  # se sacude como un perro mojado
    acto(m, "hurt", .4, [(.25, {"neck": (16, 10, 0), "head": (12, 0, 12), "jaw": (-22, 0, 0), "body": (2, 0, 4), **todas(-10, 8)})])
    bajo = {"body.p": (0, -25, 0), "neck": (-50, 0, 0), "head": (-20, 0, 0), "leg_f*": O, "leg_b*": O, "shin_f*": O, "shin_b*": O, "body": O}
    brota = lambda k: {b + ".s": (min(1, k[i]), k[i], min(1, k[i])) for i, b in enumerate(plantas)}
    acto(m, "spawn", 2.2, [  # primero crecen las plantas; luego se levanta lo que había debajo
        (0, {**bajo, "body.p": (0, -46, 0), **brota((.02,) * 4), "jaw": O}), (.08, {**bajo, "body.p": (0, -27, 0), **brota((.02,) * 4)}), (.18, brota((1.2, .02, .02, .02))), (.26, brota((.95, 1.2, .02, .02))), (.34, brota((1, .95, 1.2, .02))), (.42, {**bajo, **brota((1, 1, .95, 1.2))}),
        (.5, {**bajo, "body": (0, 0, 5), **todas(0, -10), **brota((1, 1, 1, 1))}), (.55, {**bajo, "body": (0, 0, -5), **todas(0, 10)}), (.6, {**bajo, "body": (0, 0, 3)}),
        (.74, {"body.p": (0, 2, 0), "body": (8, 0, 0), "neck": O, "head": O, "leg_f*": (10, 0, 0), "shin_f*": (-20, 0, 0), "leg_b*": (-8, 0, 0), **todas(-14)}),
        (.82, {"body.p": (0, -1, 0), "body": (-2, 0, 0), "leg_f*": (8, 0, 0), "shin_f*": (-14, 0, 0), "leg_b*": O, "neck": (20, 0, 0), "head": (22, 0, 0), "jaw": (-34, 0, 0), **todas(8)}),
        (.91, {"neck": (16, 0, 0), "head": (18, 0, 8), "jaw": (-30, 0, 0), "body": O, "body.p": O, "leg_f*": O, "shin_f*": O})], None, cuelga, libre=True)
    acto(m, "death", .98, [  # se tumba y las flores se marchitan
        (.16, {**encabrita(m, 16, (30, 0, 0), -40), "neck": (18, 0, 0), "head": (20, 0, 0), "jaw": (-30, 0, 0)}), (.38, {"body": (-8, 0, 10), "body.p": (0, -5, 0), "leg_f*": (30, 0, 0), "shin_f*": (-90, 0, 0), "leg_b*": (20, 0, 0), "shin_b*": (-50, 0, 0), "neck": (-20, 0, 0), "head": O}),
        (.66, {"body": (0, 0, 80), "body.p": (0, -10, 0), "leg_f*": (24, 0, 0), "shin_f*": (-30, 0, 0), "leg_b*": (-14, 0, 0), "shin_b*": (-24, 0, 0), "neck": (-24, 0, -8), "head": (-10, 0, 0), "jaw": (-14, 0, 0), **todas(0, -14, U)}), (.74, {"body": (0, 0, 75), **todas(0, 10, U)}),
        (1, {"body": (0, 0, 83), "body.p": (0, -10, 0), "neck": (-30, 0, 6), "head": (-16, 0, 0), "tail1": (-30, 0, 0), **todas(30, -40, (.7, .45, .7))})], hold=True)


# =============================================================== POLILLA: aletea a tirones, siempre hacia la luz
def polilla(m):
    y, z, w, h, d = m.A["head"]
    for s, sx in LADOS:
        b = m.bone("antena_" + s, "head", (sx * 1.8, y + h - .6, z - 1.6))
        mueve(m, "head", b, lambda c, x, yy, q, sx=sx: x * sx > .5 and yy > y + h)
    bate = lambda k, base, f, y=0: {"wing_*": lambda p, sx: (0, sx * y, sx * (base + k * S(f * p))), "wing2_*": lambda p, sx: (0, 0, sx * k * .8 * S(f * p - .2))}
    ala = lambda a, b=0, y=0, x=0: {"wing_*": (x, y, a), "wing2_*": (0, 0, b)}
    ant = lambda k, f, x=0: {"antena_*": lambda p, sx: (x + k * S(f * p), 0, sx * k * .8 * S(f * p + .2 * sx))}
    panza = lambda x, k, f: {"tail1": lambda p: (x + k * S(f * p), 0, 0), "tail2": lambda p: (x * 1.2 + 1.4 * k * S(f * p - .2), 0, 0)}
    ciclo(m, "idle", 1.5, {"body.p": lambda p: (1.6 * S(p), -2 * S(2 * p - .1), .8 * S(p + .3)), "body": lambda p: (12 + 4 * S(2 * p + .2), 6 * S(p), 6 * S(p + .1)), "head": lambda p: (-10 + 4 * S(2 * p), 12 * S(p + .2), 0), **bate(46, 8, 2), **ant(9, 3), **panza(12, 8, 2), "leg_*": lambda p, sx: (4 + 9 * S(2 * p + .2 * sx), 0, 0)}, 4)
    ciclo(m, "walk", 1.0, {"body.p": lambda p: (2.4 * S(p), -2.4 * S(2 * p - .1) + 1.4 * S(p), 0), "body": lambda p: (-8 + 5 * S(2 * p), 8 * S(p), 12 * S(p + .1)), "head": lambda p: (4, -6 * S(p), 0), **bate(54, 8, 2, -8), **ant(9, 2, -14), **panza(6, 9, 2), "leg_*": lambda p, sx: (-14 + 8 * S(2 * p + .2 * sx), 0, 0)}, 4)
    ciclo(m, "run", .7, {"body.p": lambda p: (1.6 * S(p), -2 * S(2 * p - .1), 0), "body": lambda p: (-26 + 6 * S(2 * p), 0, 16 * S(p)), "head": lambda p: (20, 0, -10 * S(p)), **bate(52, 6, 2, -26), **ant(7, 2, -34), **panza(-8, 9, 2), "leg_*": lambda p, sx: (-40 + 6 * S(2 * p), 0, 0)}, 4)
    acto(m, "attack", .85, [  # coge aire, pliega las alas y embiste de cabeza
        (.26, {"body.p": (0, 4, 6), "body": (32, 0, 0), "head": (-10, 0, 0), **ala(62, 40), "tail1": (20, 0, 0), "tail2": (24, 0, 0), "antena_*": (-20, 0, 10)}), (.36, {"body.p": (0, 4.6, 7), "body": (34, 0, 0), **ala(66, 44)}),
        (.5, {"body.p": (0, -3, -11), "body": (-30, 0, 0), "head": (16, 0, 0), **ala(4, -10, -56), "tail1": (-10, 0, 0), "tail2": (-14, 0, 0), "antena_*": (-50, 0, 0), "leg_*": (-30, 0, 0)}), (.64, {"body.p": (0, 1, -4), "body": (14, 0, 0), "head": (-6, 0, 0), **ala(50, 34, 10)}), (.8, {"body.p": (0, 1.6, -1), **ala(-26, -20)})], .48)
    acto(m, "attack2", .95, [  # se encoge y te araña con las patas
        (.22, {"body.p": (0, 3, 4), "body": (24, 0, 0), **ala(56, 30), "leg_*": (-40, 0, 0), "tail1": (30, 0, 0), "tail2": (30, 0, 0)}), (.36, {"body.p": (0, 1, -5), "body": (58, 0, 0), "head": (-36, 0, 0), **ala(-20, -20), "leg_*": (70, 0, 10)}),
        (.46, {"leg_r": (24, 0, 0), "leg_l": (90, 0, 0), "body": (60, 0, 8), "body.p": (0, 2, -8), **ala(44, 30)}), (.56, {"leg_r": (90, 0, 0), "leg_l": (24, 0, 0), "body": (60, 0, -8), **ala(-20, -20)}), (.66, {"leg_r": (24, 0, 0), "leg_l": (90, 0, 0), "body": (56, 0, 8), "body.p": (0, 2, -7), "head": (-34, 0, 0), **ala(44, 30)}), (.82, {"body": (12, 0, 0), "leg_*": (10, 0, 0), **ala(-16, -10)})], .5)
    tiembla = [(.42 + i * .05, {**ala(34 if i % 2 else 14, 16 if i % 2 else -10, 34), "body": (52, 0, 3 * (-1) ** i), "head": (-34, 0, 0), "body.p": (0, 3, -2)}) for i in range(8)]
    acto(m, "special", 1.5, [  # enseña los ojos de las alas y las sacude soltando polvo
        (.16, {"body.p": (0, -1, 3), "body": (-6, 0, 0), **ala(-50, -40, 10), "tail1": (-10, 0, 0)}), (.32, {"body.p": (0, 4, 0), "body": (54, 0, 0), "head": (-36, 0, 0), **ala(24, 6, 30), "tail1": (-34, 0, 0), "tail2": (-44, 0, 0), "antena_*": (10, 0, 30), "leg_*": (30, 0, 20)}), *tiembla,
        (.88, {"body": (14, 0, 0), "head": (-6, 0, 0), **ala(-20, -20), "tail1": O, "tail2": O, "body.p": (0, 0, 0)})], .42)
    acto(m, "idle2", 2.4, [  # da un rizo completo y se peina las antenas
        (.08, {"body": (-14, 0, 0), "body.p": (0, -2, 0), **ala(50, 30)}), (.16, {"body": (60, 0, 0), "body.p": (0, 5, -5), **ala(-34, -24)}), (.25, {"body": (190, 0, 0), "body.p": (0, 13, 0), **ala(46, 30)}), (.34, {"body": (310, 0, 0), "body.p": (0, 5, 5), **ala(-34, -24)}), (.42, {"body": (366, 0, 0), "body.p": (0, 0, 0), **ala(30, 20)}),
        (.5, {"body": (380, 0, 0), "head": (-30, 0, 0), "leg_*": (96, 0, -10), "antena_*": (-60, 0, 0), **ala(-24, -20)}), *[(.56 + i * .05, {"leg_*": (96 if i % 2 else 70, 0, -10), "antena_*": (-66 if i % 2 else -40, 0, 0), "head": (-32, 0, 8 * (-1) ** i), "body": (380, 0, 0), **ala(34 if i % 2 else -24, 20 if i % 2 else -20)}) for i in range(6)],
        (.9, {"body": (364, 0, 0), "head": O, "leg_*": O, "antena_*": O, **ala(20, 10)}), (1, {"body": (360, 0, 0)})])
    acto(m, "hurt", .4, [(.25, {"body": (16, 20, 24), "body.p": (0, 1.6, 3), "wing_*": (0, 0, 24), "antena_*": (-30, 0, 20), "tail1": (20, 0, 0)})])
    crisalida = {**ala(-84, -40, 46), "tail1": (-30, 0, 0), "tail2": (-30, 0, 0), "head": (-40, 0, 0), "leg_*": (60, 0, 0), "antena_*": (-70, 0, 0)}
    acto(m, "spawn", 1.7, [  # cuelga cabeza abajo envuelta en sus alas y se abre
        (0, {**crisalida, "body": (-90, 0, 0), "body.p": (0, 6, 0), "body.s": NADA}), (.2, {**crisalida, "body": (-90, 0, 0), "body.p": (0, 6, 0), "body.s": U}), *[(.26 + i * .05, {**crisalida, "body": (-90, 0, 9 * (-1) ** i), "body.s": (1.05, 1.05, .97)}) for i in range(5)],
        (.6, {"body": (-20, 0, 0), "body.p": (0, 0, 0), "body.s": U, "head": (10, 0, 0), **ala(40, 30, 10), "tail1": (10, 0, 0), "tail2": (20, 0, 0), "leg_*": O, "antena_*": (0, 0, 20)}), (.7, {"body": (30, 0, 0), "body.p": (0, 4, 0), "head": (-14, 0, 0), **ala(-40, -30)}), (.8, {"body": (20, 0, 0), "body.p": (0, 5, 0), **ala(56, 40)}), (.9, {"body": (6, 0, 0), "body.p": (0, 2, 0), **ala(-24, -20)})], libre=True)
    up = m.A["leg"]
    acto(m, "death", .98, [  # cae girando como una hoja seca
        (.14, {"body": (40, 20, 0), "body.p": (0, 3, 0), **ala(60, 40), "antena_*": (30, 0, 30)}), (.34, {"body": (-10, 130, 24), "body.p": (5, -4, 0), **ala(74, 30)}), (.54, {"body": (10, 270, -24), "body.p": (-4, -9, 0), **ala(80, 34)}), (.74, {"body": (0, 380, 14), "body.p": (2, -up + 1.4, 0), **ala(40, 20), "leg_*": (40, 0, 0)}),
        (1, {"body": (4, 400, 0), "body.p": (2, -up + .6, 0), **ala(-6, -8), "leg_*": (60, 0, 20), "tail1": (6, 0, 0), "tail2": (-8, 0, 0), "head": (-14, 0, 0), "antena_*": (-60, 0, 0)})], hold=True)


# =============================================================== CAPARAZÓN: tímido, vive de abrir y cerrar la tapa
def caparazon(m):
    m.bone("bicho", "body", (0, 8, 0))
    mueve(m, "body", "bicho", lambda c, x, y, z: abs(x) < 5 and y > 8.4 and c["f"][1] >= 7.9)
    m.bone("ojos", "bicho", (0, 12.1, -5))
    mueve(m, "bicho", "ojos", lambda c, x, y, z: abs(x) > 1 and z < -5 and y < 13.4)
    m.bone("cristal", "tapa", (0, 24, 0))
    mueve(m, "tapa", "cristal", lambda c, x, y, z: abs(x) < 2.5 and abs(z) < 2.5 and c["f"][1] >= 23.9)
    tapa = lambda a: {"tapa": (a, 0, 0)}  # -10 la cierra del todo
    asoma = lambda k: {"bicho.p": (0, k, 0), "bicho.s": (1 - .02 * k, 1 + .03 * k, 1 - .02 * k)}
    dentro = {"bicho.p": (0, -5, 0), "bicho.s": (1, .8, 1), **tapa(-10), "tapa.p": (0, -5, 0)}  # concha cerrada
    guino = lambda p: -.9 * max(0, S((p - .7) / .1)) * (.7 < p < .75)
    ciclo(m, "idle", 4.0, {  # respira, mira a los lados y parpadea
        "body.s": lambda p: (.02 * S(2 * p), -.02 * S(2 * p), .02 * S(2 * p)), "bicho.p": lambda p: (0, .8 * S(2 * p), 0), "bicho": lambda p: (0, 16 * max(-1, min(1, 2 * S(p))), 0), "tapa": lambda p: (6 + 6 * S(2 * p - .1), 0, 2 * S(p)), "ojos.s": lambda p: (0, guino(p) + guino(p + .09), 0),
        "cristal.s": lambda p: (.06 * S(4 * p), .14 * S(4 * p), .06 * S(4 * p)), "cristal": lambda p: (0, 90 * p * 4, 0)}, 14)
    bota = lambda p: max(0, S((p - .22) / 1.16)) if .22 < p < .8 else 0
    ciclo(m, "walk", .9, {  # a saltitos: se aplasta, salta y la tapa le golpea al caer
        "body.p": lambda p: (0, 7 * bota(p), 0), "body": lambda p: (7 * S(p + .1), 0, 0), "body.s": lambda p: tuple(k * (.1 * C(p) if not .22 < p < .8 else -.06) for k in (1, -1.6, 1)), "tapa": lambda p: (4 + 22 * max(0, S(p - .45)) + 5 * S(2 * p), 0, 0), "bicho.p": lambda p: (0, 1.6 * S(p - .4), 0), "foot_*": lambda p, sx: (-24 * S(p), 0, 0),
        "cristal": lambda p: (0, 360 * p, 0)}, 5)
    ciclo(m, "run", .6, {  # se encierra y sale disparado como una peonza
        "body": lambda p: (0, 360 * p, 0), "body.p": lambda p: (1.6 * S(p), .8 + .8 * S(2 * p), 0), "body.s": lambda p: (.05, -.06, .05), "bicho.p": lambda p: (0, -3.4 + .5 * S(2 * p), 0), "bicho.s": lambda p: (0, -.12, 0), "tapa": lambda p: (-8 + 3 * S(2 * p), 0, 5 * S(p)), "tapa.p": lambda p: (0, -3.4, 0), "cristal.s": lambda p: (.1, .3 + .2 * S(2 * p), .1)}, 4)
    acto(m, "attack", 1.1, [  # se esconde, coge aire y escupe con retroceso
        (.2, {**dentro, "body.s": (1.06, .9, 1.06), "ojos.s": (1, .5, 1)}), (.34, {**dentro, "body.s": (1.1, .84, 1.1), "cristal.s": (.8, .6, .8), "body": (6, 0, 0)}),
        (.5, {**tapa(58), "tapa.p": O, **asoma(7), "body.s": (.95, 1.08, .95), "body": (-16, 0, 0), "body.p": (0, 1, -3), "ojos.s": (1.15, 1.3, 1), "cristal.s": (1.2, 1.7, 1.2)}), (.6, {**tapa(50), **asoma(4), "body": (12, 0, 0), "body.p": (0, 0, 3), "body.s": (1.04, .95, 1.04)}), (.72, {**tapa(20), **asoma(1), "body": (-3, 0, 0), "ojos.s": U, "cristal.s": U}), (.84, tapa(-6))], .5)
    acto(m, "attack2", 1.2, [  # se inclina como un mortero y dispara de un tapazo
        (.18, {**dentro, "body": (24, 0, 0), "body.p": (0, 1.6, 2)}), (.36, {**dentro, "body": (32, 0, 0), "body.p": (0, 2, 3), "body.s": (1.08, .86, 1.08)}), (.4, {"body": (32, 0, 5)}), (.44, {**dentro, "body": (32, 0, -5), "body.s": (1.12, .8, 1.12)}),
        (.54, {**tapa(96), "tapa.p": O, **asoma(3), "body": (20, 0, 0), "body.p": (0, -.4, 4), "body.s": (.92, 1.14, .92), "ojos.s": (1.2, 1.2, 1), "cristal.s": (.8, .7, .8)}), (.66, {**tapa(80), **asoma(2), "body": (-10, 0, 0), "body.p": O, "body.s": U}), (.76, tapa(-10)), (.83, {**tapa(12), "body": (3, 0, 0), "ojos.s": U, "cristal.s": U}), (.9, tapa(-4))], .53)
    acto(m, "special", 1.4, [  # salta encerrado, da la vuelta y cae a plomo
        (.16, {**dentro, "body.s": (1.2, .7, 1.2)}), (.3, {**dentro, "body.s": (.88, 1.16, .88), "body.p": (0, 14, 0), "body": (0, 90, 0)}), (.44, {**dentro, "body.s": U, "body.p": (0, 25, 0), "body": (0, 270, 0), "cristal.s": (1.2, 1.8, 1.2)}), (.5, {"body.p": (0, 25, 0), "body": (0, 340, 0)}),
        (.6, {**dentro, "body.p": (0, 0, 0), "body": (0, 360, 0), "body.s": (1.28, .6, 1.28)}), (.7, {**tapa(40), "tapa.p": O, **asoma(3), "body.s": (.94, 1.1, .94), "body.p": (0, 2, 0), "cristal.s": U}), (.8, {"body.s": (1.05, .95, 1.05), "body.p": O, **asoma(0), **tapa(-6)}), (.9, {**tapa(6), "body.s": U}), (1, {"body": (0, 360, 0)})], .6)
    acto(m, "idle2", 3.0, [  # se esconde, espía por la rendija y sale de un salto
        (.06, {**dentro, "body.s": (1.05, .92, 1.05)}), (.14, {**dentro, "body.s": U}), (.24, {"tapa": (4, 0, 0), "tapa.p": (0, -2, 0), "bicho.p": (0, -1.6, 0), "bicho.s": (1, .84, 1), "ojos.s": (1, .6, 1), "bicho": O}), (.32, {"bicho": (0, 30, 0), "ojos.s": (1, .6, 1)}), (.44, {"bicho": (0, 30, 0)}), (.52, {"bicho": (0, -30, 0)}), (.62, {"bicho": (0, -30, 0), **{k: v for k, v in dentro.items() if k != "tapa"}, "tapa": (4, 0, 0), "tapa.p": (0, -2, 0), "bicho.p": (0, -1.6, 0)}), (.67, {**dentro, "bicho": O, "ojos.s": U}), (.72, dentro),
        (.79, {**tapa(64), "tapa.p": O, **asoma(7), "body.p": (0, 5, 0), "body.s": (.94, 1.08, .94), "ojos.s": (1.2, 1.3, 1)}), (.86, {**tapa(30), **asoma(2), "body.p": O, "body.s": (1.08, .9, 1.08)}), (.93, {**tapa(-4), "body.s": U, "ojos.s": U})])
    acto(m, "hurt", .45, [(.2, {"tapa": (-14, 0, 0), "bicho.p": (0, -3, 0), "body": (6, 0, 7), "body.s": (1.06, .9, 1.06), "ojos.s": (1, .3, 1)}), (.55, {"tapa": (8, 0, 0), "body": (-2, 0, -3)})])
    acto(m, "spawn", 1.6, [  # cae cerrado del cielo, rebota y asoma
        (0, {**dentro, "body.p": (0, 90, 0), "body": (0, -200, 0), "body.s": (.94, 1.08, .94), "ojos.s": (1, .1, 1), "bicho": O, "cristal.s": U}), (.28, {**dentro, "body.p": O, "body": (0, 0, 0), "body.s": (.94, 1.1, .94)}), (.32, {"body.s": (1.26, .64, 1.26)}), (.42, {"body.p": (0, 9, 0), "body": (0, 20, 8), "body.s": (.95, 1.06, .95)}), (.52, {"body.p": O, "body": O, "body.s": (1.1, .88, 1.1)}),
        (.6, {**dentro, "body.s": U, "ojos.s": (1, .1, 1)}), (.7, {"tapa": (4, 0, 0), "tapa.p": (0, -1.6, 0), "bicho.p": (0, -1.6, 0), "ojos.s": (1, .7, 1), "bicho.s": (1, .9, 1)}), (.78, {"bicho": (0, 24, 0)}), (.84, {"bicho": (0, -20, 0), "ojos.s": U}), (.92, {**tapa(20), "tapa.p": O, **asoma(1), "bicho": O})], libre=True)
    acto(m, "death", .98, [  # salta la tapa y el bicho se desinfla
        (.12, {"tapa": (-14, 0, 0), "body.s": (1.12, .84, 1.12), "ojos.s": (1.2, 1.4, 1)}), (.3, {"tapa": (70, 0, 0), "tapa.p": (0, 14, 4), **asoma(6), "body.s": (.96, 1.06, .96)}), (.52, {"tapa": (190, 0, 0), "tapa.p": (2, 10, 14), "bicho.p": (0, 2, 0), "bicho.s": (1.1, .8, 1.1), "bicho": (0, 0, 14), "ojos.s": (1, .4, 1), "body.s": U}),
        (.7, {"tapa": (330, 0, 0), "tapa.p": (3, -13, 23), "bicho.s": (1.2, .4, 1.2)}), (.8, {"tapa": (356, 0, 0), "tapa.p": (3, -12.4, 24)}), (1, {"tapa": (350, 0, 0), "tapa.p": (3, -15, 24), "bicho.p": (0, -2, 0), "bicho.s": (1.3, .12, 1.2), "bicho": (0, 0, 4), "ojos.s": (1, .06, 1), "cristal.s": (.5, .2, .5)})], hold=True)


# =============================================================== OJO DEL PORTAL: lo mira todo; el marco es su cuerpo
def ojo(m):
    up = 14
    m.bone("pupila", "head", (0, up + 13, 0))
    mueve(m, "head", "pupila", lambda c, x, y, z: z < -7.55 and abs(x) < 2.7)
    m.bone("parpado", "head", (0, up + 19, -7))
    mueve(m, "head", "parpado", lambda c, x, y, z: c["rot"] is not None)
    envuelve(m, "portal", "marco")
    envuelve(m, "orbita", "anillo")
    cierra = lambda k: {"pupila.s": (1 + .04 * k, 1 - .94 * k, 1), "parpado.p": (0, -5.4 * k, 0)}
    seg = lambda p, a, b: max(0, S((p - a) / (b - a) / 2)) if a < p < b else 0
    lado = lambda p: 16 * seg(p, .05, .4) - 18 * seg(p, .5, .9)
    sin = lambda T: {"marco": lambda p: (0, 0, 360 * T * p), "anillo": lambda p: (0, -360 * T * p, 0)}  # giran siempre, hagan lo que hagan los demás
    ciclo(m, "idle", 4.0, {  # busca con la pupila, parpadea y la cabeza la sigue tarde
        "body.p": lambda p: (0, 1.6 * S(2 * p), 0), "body": lambda p: (2 * S(p), 0, 2 * S(p + .3)), "pupila": lambda p: (7 * S(2 * p + .1), lado(p), 0), "head": lambda p: (4 * S(2 * p), .9 * lado(p - .06), 0), "pupila.s": lambda p: (0, -.95 * (seg(p, .43, .49) + seg(p, .92, .99)), 0), "parpado.p": lambda p: (0, .4 * S(2 * p) - 5 * (seg(p, .43, .49) + seg(p, .92, .99)), 0),
        "portal": lambda p: (3 * S(p + .2), 5 * S(p), 0), "orbita": lambda p: (5 * S(p), 0, 6 * S(p + .25)), **sin(1)}, 10)
    ciclo(m, "walk", 1.6, {"body.p": lambda p: (1.2 * S(p), 1.8 * S(2 * p), 0), "body": lambda p: (-10 + 3 * S(2 * p), 0, 6 * S(p)), "head": lambda p: (6, 8 * S(p), 0), "pupila": lambda p: (0, 6 * S(p + .1), 0), "portal": lambda p: (-8 + 4 * S(p), 10 * S(p), 0), "orbita": lambda p: (10 * S(p), 0, 8 * S(p + .25)), **sin(1)}, 4)
    ciclo(m, "run", 1.2, {  # el marco se vuelve hélice y tira de él
        "body.p": lambda p: (0, 1.4 * S(2 * p), 0), "body": lambda p: (-16 + 3 * S(2 * p), 0, 9 * S(p)), "head": lambda p: (14, 0, -6 * S(p)), "portal.p": lambda p: (0, 0, -7 + S(2 * p)), "portal": lambda p: (6 * S(p), 6 * S(p + .25), 0), "portal.s": lambda p: (-.06 + .04 * S(2 * p),) * 2 + (0,), "orbita": lambda p: (70 + 8 * S(p), 0, 0), **sin(2), "parpado.p": lambda p: (0, -1.6, 0)}, 6)
    marco = lambda k, z=0: {"portal.s": (k, k, 1), "portal.p": (0, 0, z)}
    pup = lambda k: {"pupila.s": (k, k, 1)}
    acto(m, "attack", 1.05, [  # el marco se cierra como un diafragma y dispara por el centro
        (.32, {"body": (12, 0, 0), "body.p": (0, 0, 4), "head.s": (.86,) * 3, **marco(.72, -9), "portal": (0, 0, -90), **pup(.7), "parpado.p": (0, -2, 0)}), (.42, {"body": (14, 0, 0), "head.s": (.84,) * 3, "head.p": (0, 0, 3), **marco(.68, -10), "portal": (0, 0, -120)}),
        (.5, {"body": (-10, 0, 0), "body.p": (0, 0, -4), "head.s": (1.18,) * 3, "head.p": (0, 0, -3), **marco(1.24, -4), "portal": (0, 0, 0), **pup(1.25), "parpado.p": (0, 2, 0)}), (.62, {"body": (10, 0, 0), "body.p": (0, .6, 5), "head.p": (0, 0, 2), "head.s": (1.04,) * 3, **marco(1.1), "portal": (0, 0, 24)}), (.8, {**marco(.97), "head.s": (.98,) * 3, "body": (-2, 0, 0)})], .5)
    acto(m, "attack2", 1.2, [  # el marco voltea dos veces y suelta el tiro de canto
        (.16, {"portal": (0, -40, 0), **pup(.8), "body": (6, 0, 0)}), (.34, {"portal": (0, 140, 0), **marco(.9), "body.p": (0, 2, 2)}), (.48, {"portal": (0, 330, 0), **marco(1.15), "head.s": (.9,) * 3, "head.p": (0, 0, 3)}),
        (.55, {"portal": (0, 420, 0), "body": (-12, 0, 0), "body.p": (0, 0, -3), "head.s": (1.16,) * 3, "head.p": (0, 0, -4), **pup(1.25)}), (.72, {"portal": (0, 630, 0), **marco(1.05), "body": (6, 0, 0), "head.p": O, "head.s": U, **pup(1)}), (.86, {"portal": (0, 728, 0), **marco(1)}), (1, {"portal": (0, 720, 0)})], .54)
    acto(m, "special", 1.7, [  # abre el portal de par en par y barre con la mirada
        (.14, {**cierra(1), "head.s": (.9,) * 3, **marco(.8)}), (.26, {**cierra(1), "head.s": (.86,) * 3, **marco(.74, -4), "portal": (0, 0, -80), "body": (12, 0, 0)}),
        (.38, {**pup(1.35), "parpado.p": (0, 2.6, 0), "head.s": (1.24,) * 3, **marco(1.36, -5), "portal": (0, 0, 0), "body": (-8, 0, 0), "orbita": (0, 0, 60), "head": O, "pupila": O}),
        (.5, {**pup(1.3), "head": (-6, 20, 0), "pupila": (-6, 10, 0), "body": (-8, 0, 0), **marco(1.32, -5), "portal": (0, 0, 90)}), (.66, {**pup(1.35), "parpado.p": (0, 2.6, 0), "head": (-6, -20, 0), "pupila": (-6, -10, 0), "head.s": (1.2,) * 3, **marco(1.36, -5), "portal": (0, 0, 220), "orbita": (0, 0, 60)}),
        (.76, {"head": (-4, 0, 0), "pupila": O, **pup(1.1), "portal": (0, 0, 290), "body": (-4, 0, 0)}), (.86, {**cierra(.8), "head": O, "head.s": (.94,) * 3, **marco(.94), "body": (4, 0, 0)}), (1, {"portal": (0, 0, 360)})], .38)
    acto(m, "idle2", 3.0, [  # juega a giróscopo, se marea y se le cruza la mirada
        (.1, {"portal": (0, 40, 0), "orbita": (60, 0, 0)}), (.26, {"portal": (180, 180, 0), "orbita": (200, 0, 60), "pupila": (0, 14, 0)}), (.42, {"portal": (360, 360, 0), "orbita": (360, 0, 0), "pupila": (0, -14, 0)}), *[(.5 + i * .06, {"head": (9 * S(i / 4), 9 * C(i / 4), 14 * (-1) ** i), "pupila": (14 * S(i / 4 + .3), 14 * C(i / 4 + .3), 0), "body": (0, 0, 8 * (-1) ** i), "parpado.p": (0, -2, 0)}) for i in range(5)],
        (.8, {**cierra(1), "head": O, "pupila": O, "body": O}), (.86, cierra(.9)), (.92, {"pupila.s": (1.15, 1.15, 1), "parpado.p": (0, 1.6, 0)}), (1, {"portal": (360, 360, 0), "orbita": (360, 0, 0)})])
    acto(m, "hurt", .4, [(.25, {"pupila.s": (1, .1, 1), "parpado.p": (0, -5, 0), "head": (10, 20, 10), "body.p": (0, 1, 3), "portal": (14, 20, 0), "portal.s": (.92, .92, 1)}), (.6, {"pupila.s": U, "portal": (-6, -8, 0)})])
    acto(m, "spawn", 2.0, [  # se abre un portal tumbado en el suelo y el ojo sube por él
        (0, {"portal": (-90, 0, 0), "portal.p": (0, -up - 11, 0), "portal.s": NADA, "head.s": NADA, "head.p": (0, -40, 0), "head": O, "orbita.s": NADA, **cierra(1), "body": O}), (.24, {"portal.s": (1.25, 1.25, 1), "portal": (-90, 0, 0), "portal.p": (0, -up - 11, 0)}), (.3, {"portal.s": (1.1, 1.1, 1), "head.s": NADA, "head.p": (0, -34, 0)}), (.36, {"head.s": (.9,) * 3, "head.p": (0, -30, 0), "portal": (-90, 0, 0), "portal.p": (0, -up - 11, 0)}),
        (.54, {"head.p": (0, 4, 0), "head.s": U, "portal.p": (0, -up - 4, 0), "portal": (-84, 0, 0), **cierra(1)}), (.7, {"head.p": O, "portal": (0, 0, 0), "portal.p": O, "portal.s": (1.12, 1.12, 1), "orbita.s": NADA, **cierra(1)}), (.78, {**cierra(0), "pupila.s": (1.3, 1.3, 1), "parpado.p": (0, 2.4, 0), "portal.s": (.95, .95, 1), "orbita.s": (1.2, 1.2, 1.2), "head": (0, 0, 0)}), (.86, {"pupila.s": U, "pupila": (0, 14, 0), "orbita.s": U, "portal.s": U}), (.93, {"pupila": (0, -12, 0), "parpado.p": O})], libre=True)
    acto(m, "death", .98, [  # se cierra el portal; el ojo cae y rueda
        (.14, {**pup(.5), "parpado.p": (0, 2, 0), "head.s": (1.12,) * 3, **marco(1.2)}), (.34, {"portal": (40, 60, 0), "portal.s": (.8, .8, 1), "orbita.s": (1.3, 1.3, 1.3), "head.p": O, "head": O}), (.54, {"head.p": (0, -up - 5, 0), "head": (-40, 0, 20), "portal": (-60, 160, 0), "portal.p": (0, -10, 0), "portal.s": (.6, .6, 1), "orbita.s": (.6, .6, .6), "head.s": U, **pup(.8)}),
        (.66, {"head.p": (1, -up, -4), "head": (-90, 0, 30)}), (.78, {"head.p": (2, -up - 5.4, -8), "head": (-140, 0, 40), "portal": (-88, 250, 0), "portal.p": (0, -up - 9, 0), "portal.s": (1, 1, 1), "orbita.s": NADA, **cierra(.5)}), (1, {"head.p": (3, -up - 5.6, -11), "head": (-196, 10, 44), "portal": (-90, 280, 0), "portal.p": (0, -up - 11.6, 0), "portal.s": (1.06, 1.06, 1), **cierra(1)})], hold=True)


# =============================================================== CABALLERO: dos espadas y unas alas que se abren en abanico
def caballero(m):
    for s, sx in LADOS:
        px, py, pz = m.bones["wing_" + s]["pivot"]
        b = m.bone("pluma_" + s, "wing_" + s, (sx * 6, py, pz + 1))
        mueve(m, "wing_" + s, b, lambda c, x, y, z: abs(x) > 6 and y < py - 1)
    y, z, w, h, d = m.A["head"]
    m.bone("penacho", "head", (0, y + h + 1.2, -2))
    mueve(m, "head", "penacho", lambda c, x, yy, q: abs(x) < .1 and yy > y + h + 1.6 and c["t"][0] - c["f"][0] < 2)
    ala = lambda x, z_, p=0, y_=0: {"wing_*": (x, y_, z_), "pluma_*": (0, 0, p)}
    roza = lambda x, z_, k, f=1: {"wing_*": lambda p, sx: (x + k * .6 * S(f * p), 0, sx * (z_ + k * S(f * p))), "pluma_*": lambda p, sx: (0, 0, sx * (z_ * .5 + k * 1.2 * S(f * p - .15)))}
    pluma = lambda x, k, f: {"penacho": lambda p: (x + k * S(f * p - .15), 0, 0)}
    ciclo(m, "idle", 3.2, {  # en guardia, las alas se recolocan solas
        "torso": lambda p: (-3 + 2 * S(p), 10 + 2 * S(p + .2), 0), "head": lambda p: (3 - 2 * S(p - .1), -10 + 10 * S(p + .3), 0), "hips.p": lambda p: (.4 * S(p), -.8 - .3 * S(2 * p), 0), "leg_r": lambda p: (18 + 2 * S(2 * p), 0, 5), "shin_r": lambda p: (-26 - 4 * S(2 * p), 0, 0), "leg_l": lambda p: (-6 + 2 * S(2 * p), 0, -6), "shin_l": lambda p: (-20 - 4 * S(2 * p), 0, 0),
        "arm_r": lambda p: (28 + 4 * S(p - .1), 0, 10), "forearm_r": lambda p: (14 + 5 * S(p - .2), 0, 0), "arm_l": lambda p: (6 + 4 * S(p), 0, -12), "forearm_l": lambda p: (4 + 5 * S(p - .2), 0, 0), "wing_*": lambda p, sx: (2 * S(p), 0, sx * (3 + 3 * S(p) + 14 * max(0, S(2 * p + .1)) * (.4 < p < .9))), "pluma_*": lambda p, sx: (0, 0, sx * (3 * S(p - .1) + 16 * max(0, S(2 * p + .02)) * (.44 < p < .94))), **pluma(0, 5, 2)}, 7)
    andar(m, "walk", .92, A=30, K=48, lean=-4, twist=10, arms=26, sway=4, elbow=8, mas={**roza(-4, 4, 4, 2), **pluma(-8, 8, 2)})
    andar(m, "run", .62, A=48, K=74, lean=-34, twist=8, sway=4, vuelo=3, mas={  # inclinado, espadas atrás y alas a medio abrir
        "arm_*": lambda p, sx: (36 + 6 * S(2 * p), sx * 160, sx * 10), "forearm_*": lambda p, sx: (4 + 6 * S(2 * p - .1), 0, 0), **roza(-22, 34, 9, 2), **pluma(-40, 12, 2)})
    cuelga = (("penacho", "torso", 1, .05),)
    acto(m, "attack", 1.0, [  # tajo de derecha, tajo de izquierda y cruzado
        (.16, {**agacha(m, 18), "torso": (2, -44, 0), "head": (0, 40, 0), "arm_r": (110, 0, 50), "forearm_r": (30, 0, 0), "arm_l": (20, 0, -20), **ala(-8, 16, 10)}),
        (.3, {"hips.p": (0, -1, -4), "leg_r": (34, 0, 0), "shin_r": (-28, 0, 0), "leg_l": (-28, 0, 0), "shin_l": (-8, 0, 0), "torso": (-18, 38, 0), "head": (12, -36, 0), "arm_r": (30, 40, 0), "forearm_r": (-20, 0, 0), "arm_l": (110, 0, -50), "forearm_l": (30, 0, 0), **ala(-14, 30, 20)}),
        (.46, {"hips.p": (0, -1, -6), "torso": (-22, -38, 0), "head": (16, 36, 0), "arm_l": (30, -40, 0), "forearm_l": (-20, 0, 0), "arm_r": (60, 20, 0), "forearm_r": (40, 0, 0), **ala(-14, 24, 10)}),
        (.6, {**agacha(m, 16), "hips.p": (0, -.6, -6), "torso": (-12, 0, 0), "head": (8, 0, 0), "arm_*": (56, 0, 74), "forearm_*": (-20, 0, 0), **ala(-20, 60, 34)}), (.76, {"torso": (-8, 0, 0), "arm_*": (40, 0, 60), **ala(-14, 40, 20)})], .46, cuelga)
    giro = {"arm_*": (10, 0, 80), "forearm_*": (-24, 0, 0)}
    acto(m, "attack2", 1.1, [  # peonza: las dos espadas y las alas barren alrededor
        (.2, {**agacha(m, 30), "hips": (0, -50, 0), "torso": (-14, -24, 0), "head": (6, 60, 0), "arm_*": (20, 30, 0), "forearm_*": (30, 0, 0), **ala(6, -6, 0)}), (.36, {**agacha(m, 14), "hips": (0, 110, 0), "torso": (-8, 0, 0), "head": (4, 10, 0), **giro, **ala(-20, 66, 40)}),
        (.5, {"hips": (0, 290, 0), "hips.p": (0, 2, -4), **giro, **ala(-20, 72, 44), "torso": (-8, 0, 0), "head": (4, 10, 0)}), (.62, {**agacha(m, 26), "hips": (0, 380, 0), "torso": (-18, 10, 0), "head": (12, -10, 0), "arm_*": (20, 0, 60), **ala(-14, 40, 20)}), (.8, {"hips": (0, 358, 0), "torso": (-8, 0, 0), "arm_*": (10, 0, 24)}), (1, {"hips": (0, 360, 0)})], .46, cuelga)
    acto(m, "special", 1.35, [  # salto, planeo y las dos espadas de punta
        (.18, {**agacha(m, 50), "torso": (-30, 0, 0), "head": (24, 0, 0), "arm_*": (-40, 0, 20), "forearm_*": (10, 0, 0), **ala(4, 0, 0)}), (.3, {"hips.p": (0, 5, 0), "hips": (-8, 0, 0), "leg_*": (-26, 0, 5), "shin_*": (-20, 0, 0), "torso": (6, 0, 0), "head": (0, 0, 0), "arm_*": (120, 0, 40), "forearm_*": (30, 0, 0), **ala(-26, 84, 44)}),
        (.44, {"hips.p": (0, 9, 0), "hips": (-26, 0, 0), "leg_*": (-34, 0, 5), "shin_*": (-30, 0, 0), "torso": (10, 0, 0), "head": (20, 0, 0), "arm_*": (168, 0, 16), "forearm_*": (30, 0, 0), **ala(-22, 92, 50)}), (.52, {"hips.p": (0, 8, -2), "hips": (-40, 0, 0), "arm_*": (172, 0, 10), **ala(-30, 40, 10)}),
        (.62, {**agacha(m, 50), "hips": O, "torso": (-46, 0, 0), "head": (36, 0, 0), "arm_*": (34, 14, 0), "forearm_*": (-24, 0, 0), **ala(-34, 60, 30)}), (.76, {**agacha(m, 46), "torso": (-42, 0, 0), "head": (34, 0, 0), "arm_*": (30, 14, 0), "forearm_*": (-24, 0, 0), **ala(-14, 26, 10)})], .62, cuelga)
    chispa = [(.36 + i * .09, {"arm_r": (64 + 8 * (i % 2), 30 - 16 * (i % 2), 0), "forearm_r": (30 - 14 * (i % 2), 0, 0), "arm_l": (64 - 8 * (i % 2), -30 + 16 * (i % 2), 0), "forearm_l": (16 + 14 * (i % 2), 0, 0), "head": (-14, 0, 5 * (-1) ** i), "torso": (2, 0, 0)}) for i in range(4)]
    acto(m, "idle2", 2.8, [  # afila una espada con otra y abre las alas con orgullo
        (.18, {"arm_*": (60, 30, 0), "forearm_*": (24, 0, 0), "head": (-14, 0, 0)}), (.27, {"arm_*": (64, 30, 0), "forearm_*": (30, 0, 0), "head": (-14, 0, 0)}), *chispa, (.76, {"torso": (14, 0, 0), "head": (-2, 0, 0), "arm_*": (40, 0, 70), "forearm_*": (20, 0, 0), "hips.p": (0, .4, 0), **ala(-24, 86, 46), "penacho": (-20, 0, 0)}),
        (.86, {"torso": (12, 0, 0), "arm_*": (36, 0, 66), "forearm_*": (20, 0, 0), **ala(-22, 78, 40), "penacho": (8, 0, 0)})])
    acto(m, "hurt", .4, [(.25, {"torso": (12, 14, 0), "head": (-14, 0, 8), "penacho": (-26, 0, 0), "arm_*": (0, 0, 16), "wing_*": (-10, 0, 22), "pluma_*": (0, 0, 14)})])
    acto(m, "spawn", 1.7, [  # baja planeando y clava la rodilla
        (0, {"hips.p": (0, 110, 26), "hips": (-50, 0, 0), "leg_*": (-20, 0, 5), "shin_*": (-20, 0, 0), "torso": (6, 0, 0), "head": (36, 0, 0), "arm_*": (-20, 0, 30), "forearm_*": O, **ala(-20, 88, 48), "penacho": (-40, 0, 0)}), (.22, {"hips.p": (0, 44, 9), "hips": (-40, 0, 0), **ala(-20, 76, 40)}), (.36, {"hips.p": (0, 10, 0), "hips": (14, 0, 0), "leg_*": (30, 0, 8), "shin_*": (-30, 0, 0), "torso": (0, 0, 0), "head": (-6, 0, 0), "arm_*": (60, 0, 60), **ala(-30, 104, 54)}),
        (.48, {**rodilla(m), "hips": O, "torso": (-34, 0, 0), "head": (10, 0, 0), "arm_*": (24, 0, 14), "forearm_*": (-10, 0, 0), **ala(-34, 60, 30), "penacho": (10, 0, 0)}), (.62, {**rodilla(m), "hips": O, "torso": (-30, 0, 0), "head": (6, 0, 0), "arm_*": (22, 0, 14), "forearm_*": (-10, 0, 0), **ala(-10, 20, 6), "penacho": O}),
        (.76, {"hips.p": O, "leg_*": O, "shin_*": O, "torso": (6, 0, 0), "head": (-4, 0, 0), "arm_*": (50, 0, 40), "forearm_*": (20, 0, 0), **ala(-16, 40, 20)}), (.88, {"torso": (-4, 0, 0), "arm_*": (10, 0, 8), "forearm_*": O, "head": O, **ala(0, -3, 0)})], libre=True)
    acto(m, "death", .98, [  # se le abren las alas, cae de rodillas y se desploma
        (.16, {"torso": (22, 0, 0), "head": (-26, 0, 0), "arm_*": (50, 0, 70), **ala(-24, 80, 40), "penacho": (-30, 0, 0)}), (.42, {**rodillas(m), "hips": O, "torso": (-16, 0, 6), "head": (-26, 0, 8), "arm_*": (0, 0, 20), **ala(-4, 10, 0)}), (.56, {**rodillas(m), "hips": O, "torso": (-20, 0, 8), "head": (-28, 0, 10), "arm_*": (-6, 0, 16)}),
        (.82, {**tumbado(m), "torso": (-4, 0, 0), "head": (0, -30, 0), "arm_*": (0, 90, 110), "forearm_*": O, **ala(10, 60, 24)}), (.88, {"hips": (-77, 0, 0)}), (1, {"hips": (-83, 0, 0), "arm_*": (0, 90, 120), "forearm_*": O, **ala(16, 68, 34), "penacho": (0, 0, 20)})], hold=True)


# =============================================================== ASTRÓLOGO: no pisa el suelo; el cielo le da vueltas
def astrologo(m):
    capa(m)
    m.bone("falda", "hips", m.bones["hips"]["pivot"])
    mueve(m, "hips", "falda", lambda *_: True)
    y, z, w, h, d = m.A["head"]
    m.bone("halo", "head", (0, y + 7.8, z + 4))
    mueve(m, "head", "halo", lambda c, x, yy, q: q > z + 3.2 and c["t"][2] - c["f"][2] < 1.6 and c["t"][0] - c["f"][0] < 4 and abs((x ** 2 + (yy - y - 7.8) ** 2) ** .5 - 10.5) < 3.4)
    envuelve(m, "cielo", "orbit")
    gira = lambda n: {"orbit": lambda p: (0, 360 * n * p, 0)}
    flota = lambda k, base=2.4: {"hips.p": lambda p: (0, base + k * S(p), 0)}
    cuelgan = lambda x, k: {"leg_*": lambda p, sx: (x + k * S(p - .15 + .1 * sx), 0, sx * 3), "shin_*": lambda p, sx: (-16 - k * S(p - .25 + .1 * sx), 0, 0)}
    leve = {"leg_*": (-6, 0, 3), "shin_*": (-18, 0, 0)}
    libro = {"arm_l": (34, -26, 0), "forearm_l": (34, 0, 0)}
    ciclo(m, "idle", 4.0, {  # flota leyendo; levanta la vista al cielo de vez en cuando
        **flota(1.3), **cuelgan(-4, 5), "hips": lambda p: (0, 5 * S(p + .3), 2 * S(p)), "torso": lambda p: (-3 + 2 * S(p - .1), 4 * S(p), 0), "head": lambda p: (-8 + 22 * max(0, S(p - .1)) ** 2, 14 * S(p + .4), 0), "arm_r": lambda p: (20 + 4 * S(p - .1), 0, 12), "forearm_r": lambda p: (34 + 5 * S(p - .2), 0, 0), "arm_l": lambda p: (34 + 3 * S(p), -26, 0), "forearm_l": lambda p: (34 + 5 * S(p - .1), 0, 0),
        "halo": lambda p: (0, 0, 16 * S(p)), "halo.s": lambda p: (.05 * S(3 * p),) * 2 + (0,), "cielo": lambda p: (7 * S(p), 0, 8 * S(p + .25)), "cielo.p": lambda p: (0, 1.6 * S(p + .4), 0), **gira(1), **ondea(5, 5, 1)}, 5)
    ciclo(m, "walk", 2.0, {**flota(1), **cuelgan(-16, 6), "hips": lambda p: (-9, 0, 4 * S(p)), "torso": lambda p: (-2 + 2 * S(2 * p), 4 * S(p), 0), "head": lambda p: (9, -4 * S(p), 0), "arm_r": lambda p: (26 + 5 * S(p), 0, 12), "forearm_r": lambda p: (28, 0, 0), "arm_l": lambda p: (24 + 4 * S(p + .3), -20, 0), "forearm_l": lambda p: (30, 0, 0),
                           "halo": lambda p: (0, 0, 16 * S(p)), "cielo": lambda p: (-8 + 5 * S(p), 0, 7 * S(p + .25)), **gira(1), **ondea(26, 9)}, 4)
    ciclo(m, "run", 1.2, {  # vuela casi tumbado, con el bastón por delante
        **flota(1.4, 7), **cuelgan(-14, 9), "hips": lambda p: (-40 + 3 * S(p), 0, 6 * S(p)), "torso": lambda p: (-10 + 3 * S(p + .2), 0, 0), "head": lambda p: (44 - 3 * S(p), 0, 0), "arm_r": lambda p: (76 + 5 * S(p), 0, 6), "forearm_r": lambda p: (-20, 0, 0), "arm_l": lambda p: (-30 + 6 * S(p), 0, -24), "forearm_l": lambda p: (10, 0, 0),
        "halo": lambda p: (0, 0, 20 * S(p)), "cielo": lambda p: (24, 0, 10 * S(p)), "cielo.s": lambda p: (-.14,) * 3, **gira(1), **ondea(34, 13)}, 4)
    cielo = lambda s, x=0, z_=0, y_=0, p=0: {"cielo.s": (s,) * 3, "cielo": (x, y_, z_), "cielo.p": (0, p, 0)}
    gesto(m, "attack", 1.25, [  # traza un círculo con el bastón y señala
        (.18, {**leve, "hips.p": (0, 3, 1), "torso": (6, -30, 0), "head": (0, 26, 0), "arm_r": (60, 0, 60), "forearm_r": (30, 0, 0), **libro, **cielo(.9, 14)}), (.32, {"torso": (10, -10, 0), "head": (-4, 10, 0), "arm_r": (150, 0, 30), "forearm_r": (20, 0, 0), **cielo(.75, 0, 0, 90)}), (.44, {"torso": (12, -40, 0), "head": (-2, 36, 0), "arm_r": (100, -20, 40), "forearm_r": (60, 0, 0), "hips.p": (0, 4, 2), **cielo(.7, -10, 0, 180)}),
        (.56, {**leve, "hips.p": (0, 2.4, -5), "hips": (-8, 0, 0), "torso": (-16, 34, 0), "head": (18, -32, 0), "arm_r": (74, 0, 0), "forearm_r": (-26, 0, 0), "arm_l": (-20, 0, -40), "forearm_l": (20, 0, 0), "halo.s": (1.3, 1.3, 1), **cielo(1.3, -16, 0, 300)}), (.7, {"torso": (-14, 36, 0), "arm_r": (76, 0, 0), "forearm_r": (-26, 0, 0), "head": (16, -34, 0), "hips.p": (0, 2, -4), "halo.s": U, **cielo(1.15, -8, 0, 350)}), (1, cielo(1, 0, 0, 360))], .55)
    gesto(m, "attack2", 1.35, [  # inclina el cielo entero y te lanza un planeta
        (.24, {**leve, "hips.p": (0, 4, 2), "torso": (14, 20, 0), "head": (6, -14, 0), "arm_l": (150, 0, -30), "forearm_l": (20, 0, 0), "arm_r": (10, 0, 40), **cielo(.8, 30, 0, -60, 6)}), (.4, {"torso": (18, 30, 0), "head": (6, -20, 0), "arm_l": (176, 0, -20), "forearm_l": (30, 0, 0), **cielo(.7, 60, 0, -90, 11), "halo.s": (1.25, 1.25, 1)}),
        (.54, {**leve, "hips.p": (0, 1.6, -5), "hips": (-10, 0, 0), "torso": (-26, -30, 0), "head": (24, 26, 0), "arm_l": (56, 10, 0), "forearm_l": (-20, 0, 0), "arm_r": (-20, 0, 50), **cielo(1.3, -46, 0, 110, 2)}), (.68, {"torso": (-22, -28, 0), "head": (20, 24, 0), "arm_l": (46, 10, 0), "forearm_l": (-20, 0, 0), "hips.p": (0, 2, -4), **cielo(1.2, -30, 0, 220), "halo.s": U}), (1, cielo(1, 0, 0, 360))], .54)
    gesto(m, "special", 1.9, [  # alinea los planetas sobre su cabeza y abre el cielo
        (.16, {**leve, "hips.p": (0, 1, 0), "torso": (-20, 0, 0), "head": (-14, 0, 0), "arm_*": (40, 30, 0), "forearm_*": (50, 0, 0), **cielo(1.1, 0, 0, 40, -4)}), (.34, {"hips.p": (0, 9, 0), "torso": (12, 0, 0), "head": (24, 0, 0), "arm_*": (150, 0, 30), "forearm_*": (10, 0, 0), **cielo(.6, 0, 0, 180, 16), "halo.s": (1.2, 1.2, 1)}), (.46, {"hips.p": (0, 11, 0), "torso": (16, 0, 0), "head": (28, 0, 0), "arm_*": (164, 0, 22), "forearm_*": (10, 0, 0), **cielo(.3, 0, 0, 360, 24), "halo.s": (1.5, 1.5, 1), "halo": (0, 0, 60)}),
        (.52, {**cielo(.24, 0, 0, 420, 24), "hips.p": (0, 11.4, 0), "arm_*": (168, 0, 20)}), (.6, {**leve, "hips.p": (0, 8, 0), "torso": (-6, 0, 0), "head": (6, 0, 0), "arm_*": (70, 0, 84), "forearm_*": (0, 0, 0), **cielo(1.5, 0, 0, 540, 4), "halo": (0, 0, 0), "halo.s": (1.35, 1.35, 1)}), (.76, {"hips.p": (0, 5, 0), "torso": (-2, 0, 0), "arm_*": (60, 0, 74), "forearm_*": O, **cielo(1.3, 0, 0, 660, 1), "halo.s": U}), (1, cielo(1, 0, 0, 720))], .6)
    hoja = lambda i: {"arm_r": (54, 34 - 30 * (i % 2), 0), "forearm_r": (50, 0, 0), "head": (-22, -10 + 12 * (i % 2), 0)}
    gesto(m, "idle2", 3.2, [  # pasa páginas, no le cuadra y consulta el cielo
        (.1, {**leve, **libro, "torso": (-6, 0, 0), "hips.p": (0, 1.6, 0)}), *[(.18 + i * .07, {**hoja(i), **libro, "torso": (-6, 0, 0)}) for i in range(5)], (.56, {"head": (-20, 0, 16), **libro, "arm_r": (30, 0, 10), "forearm_r": (30, 0, 0)}),
        (.68, {"torso": (12, 0, 0), "head": (30, 0, -8), "arm_r": (150, 0, 10), "forearm_r": (0, 0, 0), "arm_l": (20, -10, 0), "forearm_l": (30, 0, 0), "hips.p": (0, 4, 0), **cielo(1.2, 24, 0, 60, 8), "halo.s": (1.3, 1.3, 1)}), (.84, {"torso": (12, 0, 0), "head": (30, 0, 8), "arm_r": (152, 0, 14), **cielo(1.2, 10, 20, 160, 8), "hips.p": (0, 4, 0), "halo.s": U}), (1, cielo(1, 0, 0, 360))])
    acto(m, "hurt", .4, [(.25, {"torso": (14, 12, 0), "head": (-14, 0, 8), "cielo": (20, 0, 16), "cielo.s": (1.15,) * 3, "cape": (-20, 0, 0), "halo": (0, 0, 30)})])
    raya = {"torso": O, "head": O, "arm_*": (0, 0, -4), "forearm_*": O}
    gesto(m, "spawn", 2.0, [  # aparecen los planetas, giran cada vez más cerrados y de su centro sale él
        (0, {**leve, **raya, "torso.s": NADA, "falda.s": NADA, "leg_*.s": NADA, "hips.p": (0, 2, 0), **cielo(.05, 0, 0, -540, 0), "halo.s": NADA}), (.2, cielo(1.3, 0, 0, -300)), (.4, {"torso.s": NADA, "falda.s": NADA, "leg_*.s": NADA, **cielo(.4, 0, 0, -80, 2), "hips.p": (0, 4, 0)}), (.5, {"torso.s": (.1, 1.2, .1), "falda.s": (.1, 1.2, .1), "leg_*.s": (.1, 1, .1), **cielo(.2, 0, 0, 40, 2), **raya}),
        (.6, {"torso.s": (1.08, .98, 1.08), "falda.s": U, "leg_*.s": U, **cielo(1.4, 0, 0, 180), "arm_*": (60, 0, 80), "torso": (10, 0, 0), "head": (-10, 0, 0), "halo.s": NADA, "hips.p": (0, 6, 0)}), (.72, {"torso.s": U, "halo.s": (1.5, 1.5, 1), **cielo(1.15, 0, 0, 260), "arm_*": (56, 0, 74), "torso": (8, 0, 0), "head": (10, 0, 0)}), (.86, {"halo.s": U, "hips.p": (0, 3, 0), **leve, **libro, "arm_r": (24, 0, 12), "forearm_r": (30, 0, 0), **cielo(1, 0, 0, 340)}), (1, cielo(1, 0, 0, 360))], libre=True)
    gesto(m, "death", .98, [  # los planetas se caen y la túnica se queda vacía
        (.16, {"hips.p": (0, 4, 0), "torso": (20, 0, 0), "head": (20, 0, 0), "arm_*": (110, 0, 60), **cielo(1.4, 0, 0, 40), "halo.s": (1.5, 1.5, 1), "hips.s": U, "torso.s": U, "head.s": U}), (.4, {"hips.p": (0, 0, 0), "torso": (-14, 0, 0), "head": (-30, 0, 0), "arm_*": (10, 0, 20), "forearm_*": (0, 0, 0), **cielo(1.2, 20, 14, 70, -14), "halo.s": (.4, .4, 1), "leg_*": (6, 0, 6), "shin_*": (-12, 0, 0)}),
        (.68, {"hips.p": (0, -9, 0), "hips.s": (1.2, .5, 1.2), "leg_*": (70, 0, 20), "shin_*": (-130, 0, 0), "torso": (-30, 0, 0), "torso.s": (1.1, .7, 1.1), "head": (-30, 0, 10), "arm_*": (20, 0, 50), **cielo(1.1, 4, 0, 90, -22), "halo.s": NADA}),
        (1, {"hips.p": (0, -13, 0), "hips.s": (1.5, .16, 1.5), "torso.s": (1.1, .5, 1.1), "torso": (-20, 0, 0), "head": (-20, 0, 14), "head.s": (.9, .9, .9), "arm_*": (30, 0, 74), **cielo(1, 0, 0, 100, -24)})], hold=True)


# =============================================================== EMPERADOR DRAGÓN: peso, aire y una cola con maza
def dragon(m):
    x, y, z = m.bones["head"]["pivot"]
    m.bone("cuello", "body", (x, y, z))
    m.bones["head"]["parent"] = "cuello"
    for k in ("head", "jaw"):
        m.bones[k] = m.bones.pop(k)
    mueve(m, "head", "cuello", lambda c, x, yy, q: abs(x) < .1 and q > -9.6)
    hy, hz, w, h, d = m.A["head"]
    m.bones["head"]["pivot"] = (0, hy + 2, hz + 10 + d * .4)
    for s, sx in LADOS:  # la punta del ala, tercer tramo
        a = m.bones["wing2_" + s]
        px, py, pz = a["pivot"]
        corte = abs(px) + 18
        q = m.bone("wing3_" + s, "wing2_" + s, (sx * corte, py, pz))
        mueve(m, "wing2_" + s, q, lambda c, x, yy, zz: abs(x) > corte - .2)
        i = max(range(len(a["cubes"])), key=lambda i: a["cubes"][i]["t"][0] - a["cubes"][i]["f"][0])
        parte(m, "wing2_" + s, i, 0, sx * corte, q)
    envuelve(m, "cielo", "orbit")
    gira = {"orbit": lambda p: (0, 360 * p, 0)}
    bate = lambda k, base, y=0, f=1, g=lambda p: 1: {  # cada tramo llega más tarde que el anterior
        "wing_*": lambda p, sx: (0, sx * y, sx * (base + k * S(f * p) * g(p))), "wing2_*": lambda p, sx: (0, sx * y * .5, sx * (-base * .4 + k * .75 * S(f * p - .14) * g(p))), "wing3_*": lambda p, sx: (0, 0, sx * k * .8 * S(f * p - .27) * g(p))}
    ala = lambda a, b=0, c=0, y=0: {"wing_*": (0, y, a), "wing2_*": (0, y * .5, b), "wing3_*": (0, 0, c)}
    rabo = lambda x, k, l, f=1: {f"tail{i + 1}": lambda p, i=i: (x + k * S(f * p - .14 * i), l * S(p - .14 * i), 0) for i in range(3)}
    rab = lambda x, y_=0: {f"tail{i}": (x, y_, 0) for i in (1, 2, 3)}
    garras = lambda x, k: {"foot_*": lambda p, sx: (x + k * S(p + .12 * sx), 0, 0), "leg_*": lambda p, sx: (x * .8 + k * S(p - .2 + .12 * sx), 0, 0)}
    ciclo(m, "idle", 3.4, {  # dos aletazos profundos por vuelta; el cuerpo sube cuando bajan las alas
        "body.p": lambda p: (1.2 * S(p), -2.6 * S(2 * p - .16), 0), "body": lambda p: (7 + 2.5 * S(2 * p - .1), 3 * S(p), 2.5 * S(p + .2)), "cuello": lambda p: (4 - 4 * S(2 * p - .2), 9 * S(p + .1), 0), "head": lambda p: (-10 + 4 * S(2 * p - .3), 14 * S(p + .2), 4 * S(p)), "jaw": lambda p: (-4 - 4 * S(p), 0, 0),
        **bate(30, 9, 0, 2), **rabo(2, 7, 12, 2), **garras(6, 7), "cielo": lambda p: (6 * S(p), 0, 6 * S(p + .25)), **gira}, 7)
    ciclo(m, "walk", 2.4, {"body.p": lambda p: (0, -2.8 * S(2 * p - .16), 0), "body": lambda p: (-4 + 3 * S(2 * p - .1), 0, 6 * S(p)), "cuello": lambda p: (-8 - 4 * S(2 * p - .2), 8 * S(p), 0), "head": lambda p: (12 + 4 * S(2 * p - .3), 6 * S(p + .1), 0), "jaw": lambda p: (-5 - 3 * S(2 * p), 0, 0), **bate(35, 8, -6, 2), **rabo(-2, 8, 13, 2), **garras(-22, 6), "cielo": lambda p: (-6, 0, 7 * S(p)), **gira}, 7)
    rema = lambda p: .5 - .5 * C(min(1, p / .66))  # dos aletazos y luego planea
    ciclo(m, "run", 2.0, {"body.p": lambda p: (0, -3.4 * S(3 * p - .16) * rema(p) + 1.4 * S(p), 0), "body": lambda p: (-12 + 3 * S(3 * p) * rema(p) + 4 * S(p + .1), 0, 11 * S(p)), "cuello": lambda p: (-20 - 4 * S(p), 0, 0), "head": lambda p: (28 + 4 * S(p), 0, -8 * S(p)), "jaw": lambda p: (-14 - 8 * S(p), 0, 0),
                           **bate(42, 6, -16, 3, rema), **rabo(-3, 9, 9, 1), **garras(-46, 5), "cielo": lambda p: (-16, 0, 11 * S(p)), "cielo.s": lambda p: (-.12,) * 3, **gira}, 7)
    cola = (("tail1", "cuello", .5, .05), ("tail2", "cuello", .7, .1), ("tail3", "cuello", .8, .15))
    abre = (-46, 0, 0)
    acto(m, "attack", 1.1, [  # recoge el cuello en S y muerde agarrando con las garras
        (.28, {"body": (20, 0, 0), "body.p": (0, 3, 6), "cuello": (34, 0, 0), "head": (-40, 0, 0), "jaw": (-14, 0, 0), **ala(40, 24, 16), "foot_*": (-36, 0, 10), "leg_*": (20, 0, 0)}), (.38, {"body": (22, 0, 0), "body.p": (0, 3.6, 7), "cuello": (38, 0, 0), "head": (-40, 0, 0), "jaw": abre, **ala(46, 30, 22)}),
        (.5, {"body": (-14, 0, 0), "body.p": (0, -3, -9), "cuello": (-34, 0, 0), "head": (22, 0, 0), "jaw": (-50, 0, 0), **ala(-26, -20, -16, -10), "foot_*": (64, 0, -6), "leg_*": (40, 0, 0)}), (.55, {"jaw": (3, 0, 0), "cuello": (-36, 0, 0), "head": (16, 0, 0)}), (.64, {"cuello": (-28, 14, 0), "head": (14, 12, 18), "jaw": (2, 0, 0), "body": (-10, 0, 0), "body.p": (0, -1, -7), **ala(-10, -16, -20)}),
        (.74, {"cuello": (-20, -14, 0), "head": (10, -12, -18), "jaw": (2, 0, 0), "foot_*": (30, 0, 0), **ala(20, 0, -10)}), (.86, {"cuello": (-4, 0, 0), "head": (2, 0, 0), "jaw": (-10, 0, 0), "body": (2, 0, 0)})], .52, cola)
    acto(m, "attack2", 1.6, [  # gira entero y descarga la maza de la cola
        (.2, {"body": (4, -34, 10), "body.p": (0, 1, 0), "cuello": (0, -26, 0), "head": (0, -20, 0), **rab(-4, 14), **ala(26, 10, 4), "foot_*": (-20, 0, 0)}), (.36, {"body": (-6, 90, -16), "body.p": (0, 0, -3), "cuello": (0, 34, 0), "head": (0, 24, 0), **rab(0, 26), **ala(34, 20, 14)}),
        (.5, {"body": (-10, 200, -18), "body.p": (0, -2, -8), "cuello": (6, 40, 0), "head": (0, 24, 0), "jaw": (-30, 0, 0), **rab(5, -20), **ala(20, 26, 24)}), (.62, {"body": (-6, 300, -10), "body.p": (0, 0, -4), "cuello": (0, 24, 0), "head": (0, 14, 0), **rab(0, -24), **ala(10, 6, 0)}), (.78, {"body": (2, 366, 4), "cuello": (0, -8, 0), "head": (0, -4, 0), "jaw": (-6, 0, 0), **rab(0, 10), **ala(24, 14, 8)}), (.9, {"body": (0, 359, 0), **rab(0, -4)}), (1, {"body": (0, 360, 0)})], .5)
    acto(m, "special", 1.8, [  # se alza, carga el aliento y lo reparte de lado a lado
        (.18, {"body": (24, 0, 0), "body.p": (0, 4, 4), "cuello": (26, 0, 0), "head": (-20, 0, 0), "jaw": (-8, 0, 0), **ala(44, 24, 14), "foot_*": (-30, 0, 14), "cielo.s": (1.1,) * 3, "cielo": (0, 90, 0)}), (.32, {"body": (32, 0, 0), "body.p": (0, 6, 6), "cuello": (38, 0, 0), "head": (-10, 0, 0), "jaw": (-4, 0, 0), **ala(54, 34, 24), "foot_*": (-36, 0, 18), "cielo.s": (.7,) * 3, "cielo": (0, 200, 0)}),
        (.42, {"body": (-4, 0, 0), "body.p": (0, 1, -5), "cuello": (-26, 16, 0), "head": (8, 12, 0), "jaw": (-52, 0, 0), **ala(24, 10, 4, 10), "foot_*": (30, 0, 0), "cielo.s": (1.3,) * 3, "cielo": (0, 300, 0)}), (.54, {"body": (-5, 0, 0), "body.p": (0, 0, -6), "cuello": (-28, -4, 0), "head": (6, -4, 0), "jaw": (-46, 0, 0), **ala(-14, -14, -12, 10)}),
        (.66, {"body": (-4, 0, 0), "body.p": (0, 1.6, -5), "cuello": (-24, -22, 0), "head": (6, -14, 0), "jaw": (-52, 0, 0), **ala(26, 14, 8, 10), "cielo.s": (1.25,) * 3, "cielo": (0, 480, 0)}), (.76, {"cuello": (-20, 0, 0), "head": (6, 0, 0), "jaw": (-40, 0, 0), "body.p": (0, 0, -3), **ala(-16, -14, -10), "foot_*": (16, 0, 0)}), (.88, {"cuello": (4, 0, 0), "head": (-4, 0, 0), "jaw": (-6, 0, 0), **ala(18, 10, 6), "body": (4, 0, 0), "cielo.s": U}), (1, {"cielo": (0, 720, 0)})], .42, cola)
    acto(m, "idle2", 3.2, [  # abre las alas de par en par y ruge al cielo
        (.12, {"body": (-6, 0, 0), "body.p": (0, -3, 0), "cuello": (-20, 0, 0), "head": (-8, 0, 0), **ala(-34, -24, -16)}), (.28, {"body": (30, 0, 0), "body.p": (0, 5, 4), "cuello": (30, 0, 0), "head": (10, 0, 0), "jaw": (-10, 0, 0), **ala(34, 12, 4, 12), "foot_*": (-20, 0, 24), "cielo.s": (.9,) * 3}),
        *[(.38 + i * .07, {"body": (32, 0, 1.5 * (-1) ** i), "body.p": (0, 6 - .6 * (i % 2), 4), "cuello": (34, 4 * (-1) ** i, 0), "head": (24, 6 * (-1) ** i, 7 * (-1) ** i), "jaw": (-52 + 6 * (i % 2), 0, 0), **ala(38 - 12 * (i % 2), 16 - 12 * (i % 2), 8 - 10 * (i % 2), 14), "cielo.s": (1.3 + .06 * (i % 2),) * 3}) for i in range(6)],
        (.86, {"body": (6, 0, 0), "body.p": (0, 0, 0), "cuello": (-6, 0, 0), "head": (-6, 0, 0), "jaw": (-8, 0, 0), **ala(-14, -14, -10), "foot_*": O, "cielo.s": U}), (.93, ala(10, 6, 4))], None, cola)
    acto(m, "hurt", .4, [(.25, {"cuello": (12, 8, 0), "head": (6, 0, 10), "jaw": (-20, 0, 0), "body": (3, 0, 3), "cielo.s": (1.12,) * 3, "tail1": (8, 0, 0)})])
    acto(m, "spawn", 2.8, [  # baja en espiral desde lo alto, frena con las alas y ruge
        (0, {"body.p": (0, 170, 40), "body": (-46, -500, 24), "cuello": (-10, 0, 0), "head": (20, 0, 0), "jaw": O, **ala(20, -10, -20, -40), "foot_*": (-40, 0, 0), "leg_*": (-30, 0, 0), **rab(-4), "cielo.s": NADA}), (.16, {"body.p": (0, 112, 26), "body": (-46, -340, 24), **ala(16, -10, -20, -40)}), (.32, {"body.p": (0, 54, 12), "body": (-40, -170, 22), **ala(20, -6, -16, -36), "cuello": (-6, 0, 0)}),
        (.44, {"body.p": (0, 16, 4), "body": (-10, -40, 8), **ala(50, 30, 20, 0), "cuello": (0, 0, 0), "head": (10, 0, 0)}), (.52, {"body.p": (0, 1, 0), "body": (28, 0, 0), **ala(-6, -10, -14), "foot_*": (30, 0, 10), "leg_*": (30, 0, 0), **rab(10), "head": (-14, 0, 0)}), (.58, {"body.p": (0, -2, 0), "body": (22, 0, 0), **ala(-34, -28, -22), "cielo.s": NADA, "cuello": (10, 0, 0)}),
        (.68, {"body.p": (0, 4, 3), "body": (26, 0, 0), "cuello": (30, 0, 0), "head": (6, 0, 0), "jaw": (-10, 0, 0), **ala(40, 20, 12, 10), "cielo.s": (1.5,) * 3, "foot_*": (-20, 0, 20), "leg_*": O, **rab(0)}), *[(.74 + i * .04, {"cuello": (32, 4 * (-1) ** i, 0), "head": (20, 5 * (-1) ** i, 6 * (-1) ** i), "jaw": (-52 + 6 * (i % 2), 0, 0), "body": (26, 0, 0), "body.p": (0, 4, 3), **ala(38 - 10 * (i % 2), 18 - 10 * (i % 2), 8, 12), "cielo.s": (1.25,) * 3}) for i in range(4)],
        (.94, {"cuello": (4, 0, 0), "head": O, "jaw": (-6, 0, 0), "body": (6, 0, 0), "body.p": (0, 1, 0), **ala(10, 4, 0), "cielo.s": U})], libre=True)
    up = m.A["leg"]
    acto(m, "death", .98, [  # último rugido, las alas se rinden y cae a plomo
        (.18, {"body": (34, 0, 0), "body.p": (0, 5, 2), "cuello": (30, 0, 0), "head": (24, 0, 0), "jaw": (-54, 0, 0), **ala(50, 30, 20), "cielo.s": (1.4,) * 3, "foot_*": (-30, 0, 20)}), (.42, {"body": (-6, 20, 14), "body.p": (0, -4, 0), "cuello": (-10, 10, 0), "head": (-20, 0, 10), "jaw": (-20, 0, 0), **ala(72, 40, 24, -20), "cielo.s": (.5,) * 3, **rab(-10)}),
        (.64, {"body": (-4, 34, 10), "body.p": (0, -up + 1, 0), "cuello": (-30, 10, 0), "head": (-6, 10, 10), **ala(20, 10, 6, -20), "foot_*": (60, 0, 30), "leg_*": (70, 0, 20), "cielo.s": NADA, **rab(2)}), (.72, {"body.p": (0, -up + 3, 0), **ala(-2, 6, 6, -20)}), (1, {"body": (-2, 36, 6), "body.p": (0, -up + .6, 0), "cuello": (-44, 16, 0), "head": (24, 14, 16), "jaw": (-16, 0, 0), **ala(-14, -4, 0, -20), "foot_*": (70, 0, 34), "leg_*": (80, 0, 24), "cielo.s": NADA, **rab(3, 8)})], hold=True)


def zancadas(m, andando, corriendo):
    m.info["stride"], m.info["run"] = andando * m.scale, corriendo * m.scale
