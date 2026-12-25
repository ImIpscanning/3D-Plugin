"""Repertorio de los que no tienen cuerpo de persona: cuadrúpedos, dinosaurios, voladores, peces, insectos, serpientes,
gelatinas, tentáculos y máquinas.

Signos: cuerpo, cuello y cabeza con x positivo miran arriba; la mandíbula se abre en negativo; .p avanza en -Z.
En `b` valen «suelo» (tirado en el suelo), «lado», «panza» y «fondo» (enterrado del todo), con las medidas de cada mob.
"""
from vida import C, O, S, Caracter, _tramo, actua, ciclo, cuelga, espejo, hereda, math, p, pulso, recuerda, zancada

O3 = (0, 0, 0)


def _alt(t, a, b=0):
    """a o -a según el paso."""
    return a if t % 2 else -a


def galopa(t0, t1, n, A=44, **k):
    """n poses de galope entre t0 y t1, con lo que se añada."""
    out = []
    for i in range(n):
        s = 1 if i % 2 else -1
        out.append(p(t0 + (t1 - t0) * i / max(1, n - 1), Lfr=A * s, Lfl=A * .8 * s, Lbr=-A * s, Lbl=-A * .8 * s, Sfr=-30 + 26 * s, Sfl=-30 + 26 * s, Sbr=-30 - 26 * s, Sbl=-30 - 26 * s, **k))
    return out


# =============================================================== CUADRÚPEDOS
Q = dict(
    G=dict(
        dentellada=(.8, .54, [p(.24, c=20, b=(0, 0, 4), N=22, H=8, J=-16), p(.42, c=24, b=(0, 0, 6), N=34, H=14, J=-44), p(.54, b=(0, .5, -9), B=5, N=-30, H=14, J=-4, LF=(34, 0, 4), SF=-14, LB=-34, SB=-6), p(.66, b=(0, 0, -8), N=(-28, 8), H=(12, 0, 14), J=-2, LF=30, SF=-14, LB=-30), p(.84, c=6, N=-6, H=4)]),
        sacudon=(1.05, .5, [p(.2, c=22, b=(0, 0, 5), N=26, H=12, J=-40), p(.36, c=26, b=(0, 0, 6), N=30, H=14, J=-46), p(.5, b=(0, 0, -9), N=-32, H=12, J=-2, LF=32, SF=-16, LB=-32), *[p(.58 + .08 * i, b=(0, 0, -7 + i), B=(0, _alt(i, 7), _alt(i, 5)), N=(-22, _alt(i, 26)), H=(8, _alt(i, 16), _alt(i, 18)), J=-3, c=12) for i in range(4)], p(.92, c=4, N=6, H=4)]),
        zarpazo=(.85, .54, [p(.22, c=14, b=(0, 0, 3), B=(4, -10, 0), N=(10, 12), H=(0, 6)), p(.4, c=10, B=(12, -16, -6), b=(0, 1.5, 2), Lfr=(96, 0, 34), Sfr=-30, N=(8, 14), J=-30), p(.54, B=(-2, 16, 6), b=(0, -.5, -7), Lfr=(52, 0, -26), Sfr=-6, Lfl=-10, LB=(-26), N=(-6, -12), H=(4, -8), J=-22), p(.68, B=(-2, 22, 4), b=(0, -.6, -6), Lfr=(20, 0, -36), Sfr=-14, LB=-22, N=(-4, -14)), p(.86, c=6, B=(0, 4, 0))]),
        dos_zarpas=(1.05, .6, [p(.2, c=26, N=-12, H=8), p(.4, e=44, LF=(70, 0, 16), SF=-60, N=-14, H=-8, J=-34), p(.5, e=48, LF=(100, 0, 18), SF=-20, N=-16, H=-8, J=-40), p(.6, c=14, b=(0, 0, -5), B=-6, LF=(20, 0, 4), SF=-34, N=-18, H=12, J=-10), p(.74, c=20, b=(0, 0, -4), B=-5, N=-14, H=8), p(.9, c=4)]),
        cornada=(.9, .54, [p(.22, c=16, b=(0, 0, 4), N=-30, H=-24), p(.4, c=20, b=(0, -.5, 6), B=-6, N=-46, H=-34), p(.54, b=(0, .5, -9), B=8, N=26, H=20, LF=30, SF=-20, LB=-36, SB=-4, J=-16), p(.66, b=(0, 1, -8), B=12, N=36, H=26, LF=24, SF=-30, LB=-34), p(.84, c=8, N=4, H=0)]),
        cornada_lado=(.95, .56, [p(.2, c=14, B=(0, -12, 0), N=(-34, 20), H=(-22, 10, 14)), p(.42, c=18, b=(0, 0, 5), B=(0, -20, 0), N=(-40, 34), H=(-26, 16, 24)), p(.56, b=(0, 0, -8), B=(0, 18, 4), N=(-14, -38), H=(0, -20, -26), LF=28, SF=-18, LB=-32), p(.7, b=(0, 0, -7), B=(0, 24, 4), N=(0, -44), H=(6, -20, -20), LF=22, LB=-28), p(.88, c=6, B=(0, 4, 0), N=(-6, -8))]),
        coz=(1.25, .56, [p(.18, c=16, B=(0, 20, 0), N=(8, -20)), p(.36, B=(0, -120, 0), b=(0, 1, 0), LF=-14, SF=-10, LB=20, SB=-40, N=(6, 40)), p(.46, B=(-14, -176, 0), b=(0, 2, 2), LF=22, SF=-30, LB=50, SB=-90, N=(-10, 30)), p(.56, B=(-24, -180, 0), b=(0, 3, -6), LF=30, SF=-10, LB=-92, SB=-4, N=(-20, 20), J=-24), p(.68, B=(-16, -184, 0), b=(0, 2, -4), LB=-60, SB=-30, LF=20), p(.84, B=(0, -300, 0), b=(0, 1, 0), LB=0, SB=0, LF=0, N=(6, 10)), p(.94, c=8, B=(0, -356, 0)), p(1, B=(0, -360, 0))]),
        coletazo=(1.15, .56, [p(.2, c=16, B=(0, 34, 0), N=(4, -24), t=(6, 26), u=(0, 30)), p(.4, c=10, B=(0, -90, 0), N=(4, 40), t=(10, 40), u=(0, 50)), p(.56, c=14, B=(0, -196, 0), N=(4, 50), t=(8, -44), u=(0, -50), J=-20), p(.68, c=12, B=(0, -226, 0), t=(6, -34), u=(0, -30), N=(4, 30)), p(.86, c=6, B=(0, -346, 0), t=(4, 10), u=(0, 16)), p(1, B=(0, -360, 0))]),
        pisoton=(1.0, .56, [p(.22, c=14, b=(0, 0, 4), N=-10), p(.42, e=24, Lfr=(80, 0, 6), Sfr=-80, Lfl=(-10), Sfl=-20, N=-8, H=-4, J=-24), p(.56, c=16, b=(0, -.4, -4), B=-7, Lfr=30, Sfr=-20, N=-14, H=14), p(.7, c=16, B=-6, b=(0, -.4, -4), Lfr=28, Sfr=-20, N=-12), p(.88, c=4)]),
        tope=(.85, .52, [p(.2, c=18, b=(0, 0, 7), N=-34, H=-36), p(.38, c=24, b=(0, 0, 9), N=-44, H=-44, B=4), p(.52, b=(0, 1.5, -11), B=-6, N=-36, H=-40, LF=40, SF=-24, LB=-44), p(.62, b=(0, 1, -6), B=4, N=-20, H=-20, LF=20, LB=-20), p(.78, c=10, N=(6, 0, 10), H=(8, 0, 14)), p(.88, N=(4, 0, -8), H=(4, 0, -10))]),
        lengua=(.95, .5, [p(.24, c=16, b=(0, 0, 3), N=12, H=6), p(.42, c=20, b=(0, 0, 5), N=20, H=10, J=-16), p(.5, c=6, b=(0, .5, -6), N=-10, H=8, J=-52), p(.62, b=(0, .5, -6), N=-10, H=8, J=-48), p(.72, b=(0, 0, -1), N=8, H=4, J=-4), p(.82, N=4, H=10, J=-14), p(.9, J=-1)]),
    ),
    E=dict(
        presa=(1.05, .72, [p(.22, c=36, b=(0, 0, 6), B=-4, N=-10, H=14, J=-8), p(.38, b=(0, 7, 0), B=22, LF=(66, 0, 6), SF=-50, LB=-56, SB=-10, N=-8, H=0, J=-40), p(.56, b=(0, 7, -3), B=4, LF=(86, 0, 10), SF=-10, LB=-60, SB=-20, N=-10, H=8, J=-50), p(.72, c=26, b=(0, 0, -6), B=-10, N=-22, H=16, J=-4), p(.84, c=24, b=(0, 0, -5), B=-6, N=(-20, 12), H=(12, 0, 12), J=-2), p(.94, c=8)]),
        brinco=(1.0, .72, [p(.24, c=40, b=(0, 0, 3), N=6, H=4), p(.4, b=(0, 12, 0), B=24, LF=(40, 0, 10), SF=-60, LB=-70, SB=-6, N=-10, J=-20), p(.56, b=(0, 13, -2), B=4, LF=(60, 0, 14), SF=-40, LB=-40, SB=-40, N=-6, J=-34), p(.72, c=40, b=(0, 0, -3), B=-6, N=-10, H=10, J=-4), p(.86, c=26), p(.95, c=6)]),
        embiste=(1.25, .62, [p(.08, c=8, N=-24, H=-20, Lfr=46, Sfr=-70), p(.15, c=8, N=-28, H=-22, Lfr=-14, Sfr=-10), p(.21, c=12, N=-32, H=-24, Lfr=44, Sfr=-66, b=(0, 0, 3)), *galopa(.3, .54, 5, 46, b=(0, 1, -4), N=-34, H=-28, B=-3), p(.63, b=(0, 1, -9), B=12, N=22, H=20, LF=36, SF=-30, LB=-40, J=-24), p(.74, b=(0, 0, -6), B=6, N=18, H=10, LF=20, LB=-24), p(.9, c=8)]),
        derriba=(1.35, .64, [p(.16, c=22, N=-14, H=6), p(.34, e=40, LF=(64, 0, 10), SF=-70, N=-6, H=0, J=-30), p(.46, e=56, LF=(96, 0, 16), SF=-40, N=-10, H=-6, J=-46), p(.55, e=58, LF=(106, 0, 18), SF=-24, N=-10, H=-6, J=-48), p(.64, c=26, b=(0, 0, -5), B=-10, N=-26, H=18, J=-10), p(.76, c=24, B=-8, b=(0, 0, -4), N=-22, H=14), p(.92, c=6)]),
        terremoto=(1.4, .66, [*[p(.1 + .1 * i, B=(0, 0, _alt(i, 7)), b=(_alt(i, 1), .5, 0), Lfr=(50 if i % 2 else 0), Sfr=(-60 if i % 2 else 0), Lfl=(0 if i % 2 else 50), Sfl=(0 if i % 2 else -60), N=-6, H=(4, 0, _alt(i, -6))) for i in range(4)], p(.52, e=34, LF=(76, 0, 8), SF=-80, N=-8, H=-4, J=-40), p(.58, e=36, LF=(84, 0, 8), SF=-80, J=-44), p(.67, c=24, B=-8, b=(0, 0, -3), N=-20, H=16, J=-14), p(.8, c=20, B=-6, N=-16, H=12), p(.93, c=5)]),
        aliento=(1.3, .5, [p(.2, c=14, b=(0, 0, 4), B=3, N=26, H=10, J=-8), p(.38, c=18, b=(0, 0, 6), B=4, N=36, H=14, J=-6, s=(1.05, 1.04, 1)), p(.5, b=(0, 0, -4), N=-16, H=14, J=-50, LF=14, LB=-14), p(.62, b=(0, 0, -4), N=(-16, 14), H=(14, 8), J=-46), p(.74, b=(0, 0, -3), N=(-14, -14), H=(12, -8), J=-48), p(.88, c=5, N=4, J=-10)]),
        placaje=(1.2, .6, [p(.16, c=26, B=(0, -16, 0), N=(-10, 14), H=6), *galopa(.27, .5, 4, 44, b=(0, 1, -4), N=(-8, -10), H=8, B=(0, 12, -6)), p(.6, b=(0, 2, -9), B=(4, 40, 14), N=(6, -30), H=(4, -10), LF=(30, 0, 10), SF=-30, LB=-30, J=-34), p(.72, c=18, b=(0, 0, -7), B=(-4, 30, 8), N=(-4, -20)), p(.9, c=6, B=(0, 6, 0))]),
    ),
    R=dict(
        rasca=(2.4, None, [p(.14, c=12, B=(0, 0, 10), N=(0, -10, -20), H=(0, -20, -20), Lbr=(60, 0, 10), Sbr=-40), *[p(.24 + .07 * i, c=12, B=(0, 0, 10), N=(0, -12, -22), H=(0, -22, -22 + _alt(i, 5)), Lbr=(78 + _alt(i, 16), 0, 10), Sbr=-60 + _alt(i, 24), J=-8) for i in range(8)], p(.88, c=2, B=(0, 0, -3), N=6, H=(4, 0, 8))]),
        aulla=(3.0, None, [p(.14, c=14, N=-14, H=-10), p(.34, B=5, N=40, H=36, J=-22, LB=-4, t=-10), p(.5, B=6, N=(44, 4), H=(40, 0, 4), J=-32, t=-14), p(.64, B=6, N=(44, -4), H=(40, 0, -4), J=-26), p(.76, N=36, H=32, J=-30), p(.9, c=6, N=-6, H=(-4, 12), J=-2)]),
        sacude=(1.8, None, [p(.14, c=10, N=-8), *[p(.24 + .065 * i, c=8, B=(0, _alt(i, 4), _alt(i, 11)), N=(-6, 0, _alt(i, -14)), H=(-4, _alt(i, 14), _alt(i, -22)), t=(10, _alt(i, 24)), J=-6) for i in range(8)], p(.86, c=2, N=8, H=6)]),
        olfatea=(2.8, None, [p(.16, c=12, N=-44, H=-10), *[p(.26 + .08 * i, c=12, N=(-46, -16 + 8 * i), H=(-8 + _alt(i, 5), -10 + 5 * i), J=_alt(i, 2) - 2) for i in range(5)], p(.7, N=24, H=(10, -16)), p(.84, N=20, H=(8, 18))]),
        estira=(2.8, None, [p(.2, LF=(46, 0, 4), SF=-8, B=-14, b=(0, -2.6, 2), LB=(10), SB=0, N=24, H=10), p(.42, LF=(56, 0, 5), SF=-6, B=-18, b=(0, -3.4, 3), LB=(14), N=34, H=18, J=-34, t=-20), p(.56, LF=(54, 0, 5), SF=-6, B=-17, b=(0, -3.2, 3), LB=(14), N=32, H=(16, 0, 8), J=-40, t=-24), p(.76, B=8, b=(0, .6, -2), LF=-14, LB=(-34), SB=-4, N=14, H=4), p(.9, N=O3)]),
        sienta=(3.6, None, [p(.16, B=26, b=(0, -.6, 1), LB=(40), SB=-70, LF=-24, SF=0, N=-10, H=-8), p(.3, B=30, b=(0, -.8, 1), LB=(46), SB=-90, LF=-28, N=-8, H=(-10, 0, 0)), p(.44, B=30, b=(0, -.8, 1), LB=(46), SB=-90, LF=-28, N=-8, H=(-10, 28, 8)), p(.6, B=30, b=(0, -.8, 1), LB=(46), SB=-90, LF=-28, N=-8, H=(-10, -28, -8), J=-10), p(.74, B=30, b=(0, -.8, 1), LB=(46), SB=-90, LF=-28, N=-4, H=-10, J=-14), p(.92, c=4)]),
        escarba=(2.0, None, [p(.12, c=8, N=-26, H=-16), *[p(.22 + .1 * i, c=8, N=-28, H=(-16, 0, _alt(i, 5)), Lfr=(48 if i % 2 else -20), Sfr=(-64 if i % 2 else -8), B=(0, 0, 2), J=-6) for i in range(6)], p(.86, N=16, H=(8, 0, 10), J=-20), p(.93, H=(4, 0, -8))]),
        bosteza=(2.8, None, [p(.2, N=-6, H=-6), p(.42, N=20, H=24, J=-50, c=2), p(.58, N=22, H=(26, 0, 8), J=-54), p(.72, N=0, H=0, J=-6), p(.8, H=(-6, 12), J=-12), p(.88, H=(-4, -8), J=0)]),
        cola=(2.6, None, [p(.12, c=10, N=(4, -30), H=(0, -30), B=(0, 10, 4), t=(0, -40), u=(0, -40)), p(.3, c=12, N=(4, -40), H=(0, -34), B=(0, 150, 6), t=(0, -44), u=(0, -44)), p(.48, c=12, N=(4, -40), H=(0, -34), B=(0, 330, 6), t=(0, -44), u=(0, -44)), p(.66, c=12, N=(4, -40), H=(0, -34), B=(0, 520, 6), t=(0, -44), u=(0, -44)), p(.8, c=16, N=(0, 10, 10), H=(0, 0, 14), B=(0, 716, -6)), p(.9, N=(0, 0, -8), H=(0, 0, -10), B=(0, 720, 4)), p(1, B=(0, 720, 0))]),
        pasta=(3.2, None, [p(.14, c=6, N=-58, H=-6), *[p(.26 + .09 * i, c=6, N=(-60, _alt(i // 2, 8)), H=-6 + _alt(i, 6), J=(-16 if i % 2 else 0)) for i in range(5)], p(.74, N=4, H=(0, 10), J=-10), p(.8, J=0, N=4, H=(0, 10, 4)), p(.86, J=-10, N=4, H=(0, 10, -4)), p(.92, J=0)]),
        lame=(2.8, None, [p(.16, B=(2, 0, -4), Lfr=(66, 0, -10), Sfr=-90, N=(-22, -10), H=(-20, 10)), *[p(.28 + .08 * i, B=(2, 0, -4), Lfr=(66, 0, -10), Sfr=-90, N=(-24 + _alt(i, 6), -10), H=(-20 + _alt(i, 12), 10), J=-14) for i in range(6)], p(.86, N=8, H=(6, 14), Lfr=0, Sfr=0)]),
        relincha=(2.4, None, [p(.16, c=16, N=-10, H=-10), p(.34, e=34, LF=(70, 0, 6), SF=-90, N=10, H=16, J=-34), p(.44, e=38, Lfr=(84), Sfr=-60, Lfl=60, Sfl=-100, N=12, H=(18, 0, 8), J=-30), p(.54, e=36, Lfr=60, Sfr=-100, Lfl=84, Sfl=-60, N=12, H=(18, 0, -8), J=-36), p(.68, c=14, N=-10, H=0), p(.8, N=10, H=(6, 0, 12), J=-14), p(.9, N=4, H=(4, 0, -10))]),
        trompa=(3.0, None, [p(.16, N=-6, H=-4, x={"trunk1": (-20, 0, 0), "trunk2": (-30, 0, 0)}), p(.34, N=16, H=12, J=-24, x={"trunk1": (70, 0, 0), "trunk2": (50, 0, 0)}), p(.5, N=18, H=(14, 8), J=-34, x={"trunk1": (84, 0, 0), "trunk2": (70, 0, 0)}, E=(0, 30, 0)), p(.64, N=18, H=(14, -8), J=-30, x={"trunk1": (80, 0, 0), "trunk2": (60, 0, 0)}, E=(0, -10, 0)), p(.8, N=-2, H=-2, x={"trunk1": (10, 20, 0), "trunk2": (-30, 20, 0)}), p(.9, x={"trunk1": (0, -14, 0), "trunk2": (-10, -20, 0)})]),
        croa=(2.0, None, [*[p(.12 + .11 * i, c=(18 if i % 2 else 6), s=((1.07, 1.05, 1.02) if i % 2 else (.99, .99, 1)), N=(6 if i % 2 else 0), H=(8 if i % 2 else 0), J=(-18 if i % 2 else 0)) for i in range(6)], p(.84, H=(0, 26), s=1), p(.92, H=(0, -20))]),
        reina=(3.0, None, [p(.16, N=10, H=(4, 30)), p(.32, N=14, H=(6, 34), Lfr=(40), Sfr=-60, J=-6), p(.48, N=12, H=(6, -34), J=-6), p(.62, B=4, N=22, H=(14, 0), J=-36, W=(0, 0, 10)), p(.74, N=22, H=(16, 6), J=-40), p(.9, N=0, H=0)]),
    ),
    N=dict(
        madriguera=(1.5, [p(0, b="fondo", B=50, LF=(110, 0, 10), SF=-20, LB=0, SB=0, N=0, H=0), p(.28, b="medio", B=54, LF=(120, 0, 14), SF=-30, N=-10, H=0, J=-30), p(.44, b=(0, -5, 0), B=40, LF=(60, 0, 14), SF=-10, LB=-40, N=-20, H=10, J=-10), p(.6, b=(0, 1, 0), B=12, LF=(50), SF=-50, LB=-30, SB=-30, N=0, H=6), p(.74, c=14, B=-4, N=-10, H=6), p(.88, c=2, N=14, H=8, J=-34)]),
        brota=(1.3, [p(0, s=.02, B=(0, 200, 0), N=-40, H=-30, LF=70, SF=-140, LB=70, SB=-140, b=(0, -4, 0)), p(.3, s=(1.2, .5, 1.2), B=(0, 60, 0), N=-40, H=-30, LF=70, SF=-140, LB=70, SB=-140, b=(0, -5, 0)), p(.5, s=(.88, 1.2, .88), B=(0, -10, 0), b=(0, 2, 0), LF=20, SF=-30, LB=-20, SB=-20, N=20, H=10, J=-30), p(.66, s=(1.06, .94, 1.06), B=O3, b=0, c=14), p(.8, s=1, c=2, N=6)]),
        cae=(1.2, [p(0, b="cielo", B=20, LF=(50, 0, 16), SF=-50, LB=(-40, 0, 14), SB=-40, N=-10, H=0), p(.38, b=(0, 6, 0), B=8, LF=(30, 0, 14), SF=-30, LB=(-20, 0, 14), SB=-20, N=-16, H=10, J=-20), p(.46, c=44, B=0, N=-24, H=10), p(.6, c=36, N=-18, H=8), p(.8, c=0, N=16, H=10, J=-34)]),
        salta=(1.2, [p(0, b=(0, 0, 40), s=.02, c=30), p(.12, b=(0, 0, 36), s=1, c=36, N=-6), p(.32, b=(0, 12, 16), B=16, LF=(60, 0, 6), SF=-50, LB=-60, SB=-8, N=-6, J=-20), p(.46, b=(0, 9, 4), B=-6, LF=(74), SF=-10, LB=-40, SB=-30, N=-4, J=-30), p(.58, c=32, b=0, B=-8, N=-16, H=12), p(.74, c=10, N=8), p(.88, N=8, H=(6, 0, 6), J=-16)]),
        levanta=(1.7, [p(0, b="hondo", B=(0, 0, 0), LF=(80, 0, 8), SF=-150, LB=(80, 0, 8), SB=-150, N=-40, H=-10), p(.24, b="panza", LF=(80, 0, 8), SF=-150, LB=(80, 0, 8), SB=-150, N=-40, H=-10), p(.4, b="panza", LF=(80, 0, 8), SF=-150, LB=(80, 0, 8), SB=-150, N=10, H=(8, 20), J=-20), p(.6, B=-12, b=(0, -2, 0), LB=(10), SB=-10, LF=60, SF=-110, N=14, H=0), p(.76, c=6, B=4, N=6), p(.88, c=2, B=(0, 0, 4), N=(4, 0, -8), H=(4, 0, 10))]),
    ),
    M=dict(
        lado=(.95, [p(.16, B=(8, 0, -8), b=(0, 1, 0), N=26, H=10, J=-34), p(.34, c=20, B=(-4, 0, 20), N=(-10, 0, 10)), p(.62, b="lado", B=(0, 0, 87), N=(-14, 0, -8), H=(0, 0, 14), LF=(26, 0, 0), SF=-40, LB=(-10), SB=-30, J=-18), p(.72, b="lado", B=(0, 0, 80), LF=36, LB=0), p(1, b="lado", B=(0, 0, 88), N=(-8, 0, 0), H=(0, 0, 6), LF=(16), SF=-26, LB=(-4), SB=-20, J=-14)]),
        otro_lado=(.95, [p(.16, B=(10, -10, 6), N=(20, 14), H=10, J=-34), p(.34, c=26, B=(-6, 0, -18), N=(-10, 0, -10)), p(.62, b="lado", B=(0, 10, -87), N=(-14, 0, 8), H=(0, 0, -14), LF=(-14), SF=-20, LB=(26), SB=-44, J=-18), p(.72, b="lado", B=(0, 10, -80)), p(1, b="lado", B=(0, 12, -88), N=(-10, 0, 0), H=(0, 0, -6), LF=(-6), SF=-20, LB=(18), SB=-30, J=-14)]),
        patas=(1.0, [p(.14, N=30, H=14, J=-40, B=4), p(.3, c=24, N=-10, B=-6), p(.52, b="panza", LF=(40, 0, 60), SF=-20, LB=(-40, 0, 60), SB=-10, N=-10, H=4, B=0), p(.62, b="panza", B=(-3), LF=(44, 0, 68), LB=(-44, 0, 68), N=6), p(.82, b="panza", B=0, LF=(46, 0, 72), LB=(-46, 0, 72), N=-34, H=(6, 0, 10), J=-20), p(1, b="panza", LF=(46, 0, 72), SF=-10, LB=(-46, 0, 72), SB=-10, N=-38, H=(8, 0, 14), J=-16)]),
        encabrita=(1.0, [p(.18, c=10, N=-10), p(.36, e=46, LF=(80, 0, 10), SF=-60, N=20, H=20, J=-44), p(.5, e=58, B=(58, 0, 20), LF=(60, 0, 10), SF=-90, N=26, H=20), p(.76, b="lado", B=(0, 0, 87), N=(-6, 0, -10), H=(0, 0, 10), LF=30, SF=-50, LB=-20, SB=-20), p(.84, B=(0, 0, 80), b="lado"), p(1, b="lado", B=(0, 0, 88), LF=(18), SF=-30, LB=(-8), SB=-20, N=-6, J=-14)]),
        vuelca=(1.0, [p(.14, N=24, H=14, J=-40), p(.3, c=20, B=(0, 0, 30)), p(.56, b="lado", B=(0, 0, 110), LF=30, SF=-60, LB=30, SB=-60), p(.76, b="espalda", B=(0, 0, 178), LF=(20, 0, 14), SF=-70, LB=(10, 0, 14), SB=-70, N=20, H=20, J=-30), p(.86, b="espalda", B=(0, 0, 170), LF=(10, 0, 20), LB=(20, 0, 20)), p(1, b="espalda", B=(0, 0, 180), LF=(24, 0, 24), SF=-80, LB=(14, 0, 24), SB=-70, N=26, H=24, J=-24)]),
        revienta=(1.0, [p(.14, s=(1.12, 1.1, 1.06), N=14, H=10, J=-20), p(.26, s=.97), p(.38, s=(1.22, 1.2, 1.14), LF=(0, 0, 16), LB=(0, 0, 16)), p(.48, s=1.02), p(.64, s=(1.5, 1.46, 1.4), b=(0, 3, 0), LF=(30, 0, 40), LB=(-30, 0, 40), N=30, H=20, J=-50), p(.76, s=(.3, .3, .3), b=(0, 5, 0), B=(0, 90, 0)), p(1, s=.02, b=(0, 3, 0), B=(0, 180, 0))]),
        esfuma=(1.0, [p(.18, N=34, H=24, J=-36, B=6), p(.45, b=(0, 4, 0), s=(.9, 1.1, .95), N=40, H=26, LF=(-20), SF=-40, LB=(-30), SB=-30), p(.75, b=(0, 9, 0), s=(.4, 1.3, .6), B=(10, 60, 0)), p(1, b=(0, 15, 0), s=(.02, .4, .02), B=(10, 160, 0))]),
        apaga=(1.0, [p(.1, B=(0, 0, 6), H=(0, 30, 0)), p(.18, B=(0, 0, -6), H=(0, -30, 0)), p(.28, N=20, H=(0, 30, 20), J=-40), p(.44, c=30, N=-30, H=-20), p(.66, b="panza", LF=(80, 0, 10), SF=-150, LB=(80, 0, 10), SB=-150, N=-34, H=-10), p(1, b="panza", LF=(80, 0, 10), SF=-150, LB=(80, 0, 10), SB=-150, N=-40, H=(-6, 0, 16), J=-20)]),
    ),
    H=[(.4, None, [p(.25, B=(4, 6, 6), b=(0, .4, 3), N=(16, -10), H=(8, 0, 10), J=-26)]), (.4, None, [p(.22, c=16, B=(-4, -8, -6), b=(0, 0, 3), N=(-12, 16), H=(-6, 10, -10), J=-20)]), (.42, None, [p(.2, c=12, b=(0, 0, 4), N=24, H=14, J=-34), p(.5, B=(0, 0, 4), N=(0, 14), H=(0, 10))])],
)
# porte: ritmo, agachado, cuello, cabeza, cómo mira, cola
PORTES_Q = dict(tranquilo=(3.0, 3, 0, 0, "lento", 12), acecha=(2.2, 18, -22, 18, "tic", 16), alerta=(2.6, 2, 8, -4, "vigila", 10), pesado=(3.6, 5, -6, 2, "lento", 8), jadea=(1.4, 5, 2, 2, "ladeado", 20), rigido=(2.4, 0, 0, 0, "robot", 4), nervioso=(1.5, 12, -4, 4, "tic", 14), cabizbajo=(3.6, 4, -30, 6, "lento", 6))
#          T, A, K, fases (fr fl br bl), cabeceo, bote, abierto
PASOS_Q = dict(paso=(1.0, 26, 40, (0, .5, .75, .25), 1.6, .4, 0), trote=(.72, 34, 58, (0, .5, .5, 0), 1.2, 1.1, 0), pesado=(1.25, 21, 26, (0, .5, .78, .28), 2.2, .5, 0), reptil=(.8, 26, 20, (0, .5, .5, 0), .6, .3, 16), acecha=(1.15, 28, 56, (0, .5, .75, .25), 1.4, .3, 0), rigido=(.8, 24, 4, (0, .5, .5, 0), 0, .6, 0), salto=(.6, 36, 56, (0, .06, .5, .5), 9, 3.2, 0), noble=(1.0, 32, 74, (0, .5, .5, 0), 1, 1, 0))
CARRERAS_Q = dict(galope=(.52, 50, 78, (0, .1, .52, .62), 8, 2.4, 0), brinco=(.5, 48, 80, (0, .02, .48, .5), 14, 5, 0), pesada=(.68, 38, 52, (0, .1, .5, .6), 6, 1.4, 0), reptil=(.46, 38, 30, (0, .5, .5, 0), 1, .6, 22), trote=(.5, 42, 74, (0, .5, .5, 0), 1.6, 1.8, 0), rigido=(.5, 40, 10, (0, .5, .5, 0), 1, 1.2, 0))


def bucles_q(m, k, viejas, porte, andares):
    T, c, cu, ca, mira, col = PORTES_Q[porte]
    from bipedos import _mira
    f, L = k.fase, m.A["leg"]
    baja = L * (1 - math.cos(math.radians(c)))
    n = 3 if porte == "jadea" else 1
    ciclo(m, "idle", round(T * k.ritmo, 2), {
        "body.p": lambda q: (.5 * S(q), -baja + .3 * S(n * q), 0), "body": lambda q: (.6 * S(n * q), 1.2 * S(q + .2), 1.3 * S(q)),
        "neck": lambda q: (cu + 2.6 * S(n * q - .1), 4 * S(q + f), 0), "head": lambda q: tuple(a + b for a, b in zip((ca + 1.5 * S(n * q - .2), 0, 0), _mira(mira, q, f))),
        "jaw": lambda q: ((-13 - 7 * S(3 * q), 0, 0) if n == 3 else (-3 - 3 * S(q), 0, 0)), "tail1": lambda q: (2 * S(q), col * S((2 if col > 14 else 1) * q), 0), "tail2": lambda q: (3 * S(q - .1), 1.3 * col * S((2 if col > 14 else 1) * q - .16), 0),
        "leg_f*": lambda q, sx: (c + .6 * S(n * q), 0, -1.3 * S(q)), "shin_f*": lambda q, sx: (-2 * c - 1.2 * S(n * q), 0, 0), "leg_b*": lambda q, sx: (c + .6 * S(n * q), 0, -1.3 * S(q)), "shin_b*": lambda q, sx: (-2 * c - 1.2 * S(n * q), 0, 0)}, 6 if mira in ("tic", "robot", "vigila") else 3)
    anda, corre = andares.split()
    z = []
    for nombre, estilo, tabla in (("walk", anda, PASOS_Q), ("run", corre, CARRERAS_Q)):
        T, A, K, fases, cab, bote, ancho = tabla[estilo]
        co = nombre == "run"
        lento = max(.8, min(1.5, (L * m.scale / 12) ** .35))
        cr = 14 if estilo == "acecha" else 0
        gal = cab > 5
        pistas = {"body": lambda q, cab=cab, ancho=ancho, gal=gal: (cab * S(q + .2), ancho * .8 * S(q), 0 if gal else 2 * S(q)),
                  "body.p": lambda q, bote=bote, gal=gal, cr=cr, A=A: (0, bote * (S(q) if gal else S(2 * q)) - L * .55 * (1 - math.cos(math.radians(A * .8 + cr))), 0),
                  "neck": lambda q, cab=cab, gal=gal, co=co, cu=cu: (cu * .5 - (12 if co else 0) - 1.1 * cab * S(q + .12) if gal else cu * .6 - (10 if co else 0) + 3.5 * S(2 * q + .1), 0, 0),
                  "head": lambda q, cab=cab, gal=gal, co=co, ancho=ancho, cu=cu: ((8 if co else 0) - cu * .5 + (.6 * cab * S(q) if gal else -2.5 * S(2 * q)), -ancho * .8 * S(q), 0),
                  "jaw": lambda q, co=co: (-8 - 6 * S(2 * q) if co else -3, 0, 0),
                  "tail1": lambda q, co=co, ancho=ancho, col=col: ((8 if co else 2) + 4 * S(2 * q), (col + ancho) * S(q - .1), 0), "tail2": lambda q, ancho=ancho, col=col: (5 * S(2 * q - .15), 1.3 * (col + ancho) * S(q - .25), 0)}
        for w, ph in zip(("fr", "fl", "br", "bl"), fases):
            sx = 1 if w[1] == "r" else -1
            pistas["leg_" + w] = lambda q, ph=ph, A=A, ancho=ancho, sx=sx, cr=cr: (cr + A * S(q + ph), 0, sx * ancho * max(0, C(q + ph)))
            pistas["shin_" + w] = lambda q, ph=ph, K=K, cr=cr: (-2 * cr - K * max(0, C(q + ph)) ** 1.2, 0, 0)
        ciclo(m, nombre, round(T * k.ritmo * lento, 2), {h: v for h, v in pistas.items() if h.split(".")[0] in m.bones}, 4)
        z.append(4 * L * math.sin(math.radians(A)) * (1.9 if gal else 1.25 if co else 1))
    zancada(m, *z)


# =============================================================== DINOSAURIOS Y AVES DE CORRAL
D = dict(
    G=dict(
        bocado=(.85, .52, [p(.22, c=18, b=(0, 0, 4), B=8, N=30, H=6, J=-24), p(.38, c=20, b=(0, 0, 5), B=10, N=38, H=8, J=-46), p(.52, z=30, b=(0, 0, -4), B=-14, N=-32, H=18, J=-3), p(.66, z=28, b=(0, 0, -3), B=-10, N=(-28, 8), H=(14, 0, 14), J=-2), p(.84, c=6, N=6, H=2, J=-8)]),
        bocado_lado=(.95, .54, [p(.2, c=16, B=(4, -16, 0), N=(14, 24), H=(4, 14, 16), J=-20), p(.4, c=18, b=(0, 0, 4), B=(6, -26, 0), N=(18, 38), H=(6, 20, 26), J=-46), p(.54, z=-28, b=(0, 0, -3), B=(-10, 18, 0), N=(-22, -28), H=(12, -10, -24), J=-3), p(.68, z=-26, B=(-8, 24, 0), N=(-16, -34), H=(10, -8, -28), J=-2), p(.86, c=6, B=(0, 6, 0), N=(2, -8))]),
        picoteo=(1.0, .62, [*[p(.12 + .125 * i, c=16, b=(0, 0, (-3 if i % 2 else 2)), B=(-12 if i % 2 else 6), N=(-40 if i % 2 else 24), H=(18 if i % 2 else 0), J=(-2 if i % 2 else -34), A=(0, 0, 14)) for i in range(5)], p(.74, c=12, N=(-20, 0, 8), H=(8, 0, 10)), p(.88, N=10, H=0)]),
        zarpa=(.9, .54, [p(.2, c=20, B=(6, -14, 0), N=(16, 12)), p(.38, B=(20, -10, 0), b=(0, 1, 2), Lr=(70), Sr=-80, Ll=(-4), Sl=-10, N=(2, 8), J=-36, A=(20, 0, 40)), p(.54, B=(14, 8, 0), b=(0, 1, -3), Lr=(96), Sr=-6, Ll=(-22), Sl=-6, N=(-4, -6), J=-40, A=(10, 0, 56)), p(.68, z=22, B=(-6, 4, 0), N=-10, H=8, A=(0, 0, 20)), p(.86, c=8)]),
        coletazo=(1.15, .56, [p(.18, c=16, B=(0, 36, 0), N=(4, -30), t=(4, 26), u=(0, 30)), p(.38, c=12, B=(0, -80, 0), N=(4, 30), t=(8, 40), u=(0, 50)), p(.56, c=18, B=(0, -196, -6), N=(4, 50), t=(4, -44), u=(0, -56), J=-24), p(.7, c=14, B=(0, -236, 0), N=(4, 30), t=(4, -30), u=(0, -30)), p(.88, c=6, B=(0, -350, 0)), p(1, B=(0, -360, 0))]),
        testa=(.95, .54, [p(.2, c=20, b=(0, 0, 5), B=6, N=-20, H=-20), p(.4, c=26, b=(0, 0, 8), B=14, N=-34, H=-40), p(.54, z=38, b=(0, 0, -6), B=-20, N=-34, H=-44), p(.62, z=30, b=(0, 0, -1), B=-6, N=-10, H=-16), p(.76, c=10, N=(4, 0, 10), H=(6, 0, 18)), p(.87, N=(4, 0, -8), H=(4, 0, -14))]),
        pisoton=(1.0, .56, [p(.2, c=10, B=(0, 0, 6), N=10), p(.42, B=(12, 0, 8), b=(-1, 1, 0), Lr=(80), Sr=-90, Ll=0, Sl=-6, N=-6, H=6, J=-36), p(.56, c=20, B=-10, b=(0, 0, -3), N=-16, H=14, J=-10), p(.7, c=18, B=-8, N=-12, H=10), p(.88, c=4)]),
        aletazo=(.95, .56, [p(.2, c=16, B=8, N=10, A=(0, 0, 30)), p(.4, B=18, b=(0, 2, 2), N=12, H=4, A=(10, 0, 110), J=-34), p(.56, z=26, B=-14, b=(0, 0, -5), N=-20, H=14, A=(40, 0, 10), J=-40), p(.68, z=22, B=-8, A=(20, 0, 70), N=-10), p(.8, c=8, A=(20, 0, 20)), p(.9, A=(0, 0, 30))]),
    ),
    E=dict(
        rugido=(1.7, .46, [p(.16, c=22, B=-12, N=-24, H=-10, J=-4), p(.36, c=6, B=16, N=20, H=8, J=-46, t=10, A=(10, 0, 20)), p(.46, B=18, N=24, H=(10, 12), J=-52, t=14, A=(20, 0, 34)), p(.56, B=17, N=22, H=(8, -14), J=-46), p(.66, B=18, N=24, H=(10, 12), J=-52, A=(20, 0, 34)), p(.76, B=12, N=16, H=(6, -6), J=-34, c=6), p(.92, c=6, N=-4)]),
        salto=(1.05, .72, [p(.22, c=40, b=(0, 0, 4), B=-14, N=10, A=(-10, 0, 10)), p(.4, b=(0, 9, 0), B=26, L=(-30), S=-30, N=-10, H=6, J=-36, A=(40, 0, 70)), p(.58, b=(0, 9, -2), B=20, L=(66), S=-40, N=-14, H=8, J=-46, A=(30, 0, 60)), p(.72, c=34, b=(0, 0, -4), B=-10, N=-24, H=18, J=-4, A=(0, 0, 20)), p(.85, c=26, B=-6, N=-16, H=12), p(.95, c=6)]),
        escupe=(1.2, .56, [p(.2, c=14, B=6, N=22, H=6, J=-8, A=(10, 0, 14)), p(.42, c=18, b=(0, 0, 5), B=12, N=42, H=10, J=-10), p(.56, z=24, b=(0, 0, -4), B=-10, N=-22, H=22, J=-54, A=(10, 0, 30)), p(.7, z=22, B=-8, N=-18, H=20, J=-44), p(.88, c=6, N=6, H=(0, 0, 8), J=-6)]),
        remolino=(1.2, .52, [p(.18, c=26, B=(0, 50, 0), N=(0, -40), t=(0, 30), u=(0, 30), A=(0, 0, 20)), p(.36, c=16, B=(0, -120, 0), N=(0, 20), t=(6, 40), u=(0, 50), J=-30), p(.52, c=20, B=(0, -330, -6), t=(6, 44), u=(0, 56), N=(0, 20), J=-40), p(.7, c=16, B=(0, -560, 0), t=(6, 36), u=(0, 44), N=(0, 20)), p(.84, c=14, B=(0, -712, 8), t=(0, -20), u=(0, -26), N=(0, 0, 10)), p(.93, B=(0, -720, -4)), p(1, B=(0, -720, 0))]),
        terremoto=(1.35, .62, [p(.12, B=(4, 0, 8), Lr=(56), Sr=-70, Ll=0, Sl=0, b=(-1, 0, 0)), p(.22, c=10, B=(-4, 0, 0)), p(.32, B=(4, 0, -8), Ll=(56), Sl=-70, Lr=0, Sr=0, b=(1, 0, 0), J=-20), p(.4, c=16, B=-4), p(.52, b=(0, 7, 0), B=14, L=(40), S=-70, N=8, J=-40), p(.62, c=36, B=-14, N=-16, H=16, J=-20), p(.76, c=30, B=-10, N=-12, H=10), p(.92, c=6)]),
        embiste=(1.2, .6, [p(.14, c=24, b=(0, 0, 5), B=-6, N=-40, H=-6), *[p(.26 + .09 * i, Lr=_alt(i, 48), Ll=_alt(i, -48), Sr=-40 + _alt(i, 26), Sl=-40 - _alt(i, 26), b=(0, .6, -3), B=-14, N=-44, H=(-4, _alt(i, 6)), J=-20, A=(0, 0, 50)) for i in range(4)], p(.61, z=40, b=(0, 0, -5), B=-14, N=-30, H=-20, J=-4, A=(0, 0, 70)), p(.72, z=28, B=2, N=6, H=8, A=(0, 0, 40)), p(.9, c=6)]),
    ),
    R=dict(
        olfatea=(2.8, None, [p(.16, c=16, B=-12, N=-40, H=-4), *[p(.27 + .08 * i, c=16, B=-12, N=(-42, -20 + 10 * i), H=(-4 + _alt(i, 6), -10 + 5 * i), J=-3) for i in range(5)], p(.72, B=6, N=20, H=(4, -20)), p(.86, B=6, N=18, H=(4, 20))]),
        picotea=(2.6, None, [p(.12, c=16, B=-18, N=-50, H=-10), *[p(.22 + .07 * i, c=20, B=-22, N=(-64 if i % 2 else -40), H=(-14 if i % 2 else -4), J=(-4 if i % 2 else -20)) for i in range(6)], p(.74, B=4, N=16, H=(6, 24)), p(.82, N=16, H=(6, 24), J=-14), p(.9, N=12, H=(4, -20))]),
        acicala=(2.6, None, [p(.16, B=(0, 0, 4), N=(-6, 50), H=(-20, 40), A=(0, 0, 30)), *[p(.28 + .08 * i, B=(0, 0, 4), N=(-8 + _alt(i, 6), 52), H=(-22 + _alt(i, 8), 40), J=-14, A=(0, 0, 34 + _alt(i, 6))) for i in range(6)], p(.84, B=O3, N=(8, 0), H=(4, 0), A=(0, 0, 60)), p(.92, A=(0, 0, 14))]),
        sacude=(1.9, None, [p(.14, c=14, N=-8), *[p(.24 + .065 * i, c=12, B=(0, _alt(i, 5), _alt(i, 9)), N=(-4, _alt(i, -12), _alt(i, -10)), H=(0, _alt(i, 12), _alt(i, -22)), t=(4, _alt(i, 26)), A=(0, 0, 40 + _alt(i, 20))) for i in range(8)], p(.87, B=6, N=10, H=6)]),
        canta=(2.4, None, [p(.16, c=18, B=-8, N=-20, H=-8, A=(0, 0, 10)), p(.34, B=22, N=22, H=16, J=-40, A=(0, 0, 60), t=20, y=1), p(.46, B=24, N=26, H=(20, 0, 5), J=-48, A=(0, 0, 80), t=26), p(.6, B=24, N=26, H=(20, 0, -5), J=-44, A=(0, 0, 74)), p(.72, B=18, N=18, H=12, J=-20, A=(0, 0, 40)), p(.88, c=6, B=-2, N=-4)]),
        escarba=(2.1, None, [p(.12, B=-10, N=-26, H=-6), *[p(.22 + .1 * i, B=-10, N=(-26, _alt(i, 8)), H=-6, Lr=(40 if i % 2 else -34), Sr=(-60 if i % 2 else -6), Ll=4, Sl=-8, b=(0, -.2, 0), A=(0, 0, 14)) for i in range(6)], p(.86, B=4, N=14, H=(4, 16), J=-20)]),
        bosteza=(2.8, None, [p(.2, c=8, N=-10, H=-6), p(.42, B=6, N=20, H=12, J=-52), p(.6, B=8, N=22, H=(14, 0, 10), J=-56), p(.74, N=0, H=0, J=-4), p(.84, N=(0, 14), H=(0, 10), J=-14), p(.92, J=0)]),
        rasca=(2.4, None, [p(.16, B=(-6, 0, 10), N=(-20, -26), H=(-10, -20, -20), Lr=(70), Sr=-60, Ll=(4), Sl=-10, b=(-1.5, -.3, 0)), *[p(.28 + .07 * i, B=(-6, 0, 10), N=(-22, -28), H=(-10, -20, -22 + _alt(i, 5)), Lr=(80 + _alt(i, 14)), Sr=-70 + _alt(i, 26), Ll=(4), Sl=-10, b=(-1.5, -.3, 0)) for i in range(7)], p(.88, B=O3, N=8, H=(4, 0, 8))]),
        pavonea=(3.0, None, [p(.14, c=4, B=16, N=16, A=(0, 0, 30), t=30), p(.3, B=(18, 60, 0), N=18, H=4, A=(0, 0, 40), t=36, Lr=30, Sr=-60), p(.46, B=(18, 150, 0), N=18, A=(0, 0, 40), t=36, Ll=30, Sl=-60, Lr=0, Sr=0), p(.62, B=(18, 250, 0), N=18, A=(0, 0, 40), t=36, Lr=30, Sr=-60, Ll=0, Sl=0), p(.78, B=(20, 352, 0), N=20, H=(8, 0), J=-36, A=(0, 0, 60), t=40), p(.92, B=(4, 360, 0), t=8), p(1, B=(0, 360, 0))]),
    ),
    N=dict(
        cascaron=(1.5, [p(0, s=.02, b=(0, -5, 0), N=-60, H=-50, L=(90), S=-140, A=O3, t=(-30, 40), u=(0, 50)), p(.26, s=1, b="panza", B=(0, 0, 6), N=-60, H=-50, L=(90), S=-140, t=(-20, 50), u=(0, 50)), p(.36, b="panza", B=(0, 0, -8), N=-60, H=-50, L=(90), S=-140, t=(-20, 50), u=(0, 50)), p(.5, b="panza", B=(0, 0, 0), N=20, H=20, J=-40, L=(90), S=-140, A=(0, 0, 40)), p(.7, c=26, B=-6, N=10, t=0, u=0), p(.86, c=4, B=6, N=14, H=8, J=-40, A=(0, 0, 40))]),
        cae=(1.2, [p(0, b="cielo", B=16, L=(40), S=-60, N=10, A=(0, 0, 70), t=20), p(.38, b=(0, 7, 0), B=10, L=(30), S=-40, N=0, A=(0, 0, 80), J=-30), p(.47, c=44, B=-14, N=-20, H=14, A=(0, 0, 30)), p(.62, c=36, B=-10, N=-14, H=12), p(.82, c=2, B=10, N=14, H=6, J=-40, A=(0, 0, 50))]),
        irrumpe=(1.3, [p(0, s=.02, b=(0, 0, 44)), p(.1, s=1, b=(0, 0, 38), N=-30, B=-12), *[p(.2 + .1 * i, b=(0, 1, 28 - 9 * i), B=-12, N=-28, H=6, Lr=_alt(i, 44), Ll=_alt(i, -44), Sr=-40 + _alt(i, 24), Sl=-40 - _alt(i, 24), A=(0, 0, 30)) for i in range(4)], p(.62, z=30, b=0, B=8, N=10), p(.78, c=8, B=14, N=20, H=8, J=-48, A=(0, 0, 40)), p(.9, B=6, N=10, H=(4, 8), J=-30)]),
        madriguera=(1.5, [p(0, b="fondo", B=40, N=20, H=0, L=(-20), S=0, A=O3), p(.3, b="medio", B=44, N=10, H=-20, J=-40, A=(30, 0, 50)), p(.46, b=(0, -5, 0), B=30, N=-20, H=0, Lr=(80), Sr=-70, Ll=-20, Sl=0, A=(10, 0, 60)), p(.64, c=20, b=(0, 0, 0), B=-8, N=-14, H=10), p(.84, c=2, B=10, N=18, H=8, J=-46)]),
    ),
    M=dict(
        lado=(.95, [p(.16, B=(14, 0, -8), N=30, H=10, J=-40, A=(0, 0, 40)), p(.36, c=24, B=(-6, 0, 24), N=(-10, 0, 10)), p(.64, b="lado", B=(0, 0, 87), N=(-18, 0, -6), H=(0, 0, 12), Lr=(34), Sr=-44, Ll=(-14), Sl=-24, J=-24), p(.74, b="lado", B=(0, 0, 79)), p(1, b="lado", B=(0, 0, 88), N=-14, H=(0, 0, 6), Lr=(24), Sr=-34, Ll=(-8), Sl=-20, J=-18, A=(0, 0, 20))]),
        morro=(1.0, [p(.16, B=16, N=30, H=10, J=-46, A=(0, 0, 50)), p(.34, c=26, B=-6, N=-10), p(.58, b="panza", B=-10, N=-40, H=10, L=(76), S=-140, J=-30), p(.66, b="panza", B=-4, N=-24, H=6), p(.84, b="panza", B=(-6, 0, 8), N=(-50, 14), H=(20, 10, 10), L=(80, 0, 10), S=-150, J=-10, A=(0, 0, 60)), p(1, b="panza", B=(-6, 0, 10), N=(-54, 16), H=(24, 12, 14), J=-14, A=(0, 0, 66))]),
        voltea=(1.0, [p(.14, B=(20, 0, 0), b=(0, 2, 3), N=20, J=-50, A=(0, 0, 80), L=(20), S=-30), p(.36, B=(80, 0, 20), b=(0, 2, 6), N=10, A=(0, 0, 90), L=(40), S=-60), p(.6, b="espalda", B=(170, 0, 0), N=30, H=20, L=(30), S=-90, A=(0, 0, 80)), p(.72, b="espalda", B=(164, 0, 0), L=(50), S=-60), p(.84, b="espalda", B=(176, 0, 0), L=(26), S=-90), p(1, b="espalda", B=(178, 0, 0), N=36, H=20, L=(34), S=-100, A=(0, 0, 84), J=-24)]),
        desinfla=(1.0, [p(.14, s=(1.15, 1.12, 1.1), N=20, J=-40), p(.4, s=(.94, .9, .96), c=20, B=(0, 60, 0), N=(-20, 20)), p(.66, s=(1.1, .5, 1.1), B=(0, 200, 8), b=(0, -3, 0), N=(-40, -20), L=(60), S=-120), p(1, s=(1.3, .08, 1.3), B=(0, 240, 0), b="hundido", N=-20, L=(80), S=-150)]),
    ),
    H=[(.4, None, [p(.25, B=(10, 8, 4), b=(0, 0, 3), N=(18, -12), H=(8, 0, 10), J=-34, A=(0, 0, 40))]), (.42, None, [p(.22, c=16, B=(-6, -8, -4), b=(0, 0, 3), N=(-14, 18), H=(-4, 12, -10), J=-26, A=(0, 0, 30))])],
)
PORTES_D = dict(tranquilo=(3.0, 4, 0, "lento", 0), acecha=(2.2, 18, -14, "tic", 0), rey=(3.8, 5, 4, "lento", 0), ave=(2.0, 6, 6, "tic", 5), nervioso=(1.5, 12, 0, "tic", 6), juguete=(2.0, 0, 0, "robot", 0))
#          T, A, K, bote, vaivén, cabeceo
PASOS_D = dict(paso=(.95, 30, 52, .5, 4, 6), pesado=(1.25, 26, 40, .8, 7, 7), ave=(.7, 32, 60, .5, 5, 20), acecha=(1.0, 28, 60, .3, 2, 5), pato=(.6, 24, 34, .5, 13, 4), rigido=(.8, 26, 4, .8, 6, 0))
CARRERAS_D = dict(sprint=(.5, 50, 90, 2.0, 3, 6), pesada=(.72, 40, 62, 1.8, 7, 9), ave=(.42, 46, 84, 1.8, 7, 14), pato=(.4, 34, 50, 1, 16, 5), rigido=(.5, 40, 8, 1.6, 9, 0))


def bucles_d(m, k, viejas, porte, andares):
    from bipedos import _mira
    T, c, cu, mira, ala = PORTES_D[porte]
    f, L = k.fase, m.A["leg"]
    baja = L * (1 - math.cos(math.radians(c)))
    ciclo(m, "idle", round(T * k.ritmo, 2), {
        "body.p": lambda q: (.6 * S(q), -baja + .3 * S(q), 0), "body": lambda q: (1.6 * S(q - .1), 2 * S(q + .2), 1.8 * S(q)), "neck": lambda q: (cu + 4 * S(q - .15), 7 * S(q + f), 0),
        "head": lambda q: tuple(a + b for a, b in zip((-cu * .7 + 2 * S(q - .25), 0, 0), _mira(mira, q, f))), "jaw": lambda q: (-5 - 4 * S(2 * q), 0, 0), "tail1": lambda q: (2 * S(q), 9 * S(q + .1), 0), "tail2": lambda q: (3 * S(q), 13 * S(q - .08), 0),
        "arm_*": lambda q, sx: (6 * S(2 * q + .1 * sx), 0, sx * (ala + (.4 * ala + 3) * S(q))), "leg_*": lambda q, sx: (c + .8 * S(q), 0, -1.8 * S(q)), "shin_*": lambda q, sx: (-2 * c - 1.6 * S(q), 0, 0)}, 6 if mira in ("tic", "robot") else 3)
    alas = max(abs(v[2]) for v in dict(viejas["walk"][1].get(("arm_r", "rotation"), [(0, O)])).values()) > 14
    z = []
    for nombre, estilo, tabla in zip(("walk", "run"), andares.split(), (PASOS_D, CARRERAS_D)):
        T, A, K, bote, vai, cab = tabla[estilo]
        co = nombre == "run"
        lento = max(.8, min(1.5, (L * m.scale / 14) ** .35))
        inc = -10 if co else 0
        ciclo(m, nombre, round(T * k.ritmo * lento, 2), {
            "body.p": lambda q: (.35 * vai * .3 * S(q), bote * abs(C(q)) * 1.4 - L * .6 * (1 - math.cos(math.radians(A * abs(S(q))))), 0), "body": lambda q: (inc + 1.6 * S(2 * q), vai * .8 * S(q), vai * S(q + .06)),
            "neck": lambda q: (-inc * .2 + cab * S(2 * q + .05), -vai * .5 * S(q), -vai * .5 * S(q)), "head": lambda q: (-inc * .8 - cab * .8 * S(2 * q + .05), -vai * .3 * S(q), -vai * .4 * S(q)), "jaw": lambda q: (-10 - 8 * S(2 * q) if co else -4, 0, 0),
            "tail1": lambda q: ((8 if co else 0) + 3 * S(2 * q), -11 * S(q - .05), 0), "tail2": lambda q: (4 * S(2 * q - .15), -16 * S(q - .2), 0),
            "arm_*": lambda q, sx: ((20 if co and not alas else 0) + 9 * S(q + .25 * sx), 0, sx * ((46 + 30 * S(3 * q)) if co and alas else (10 + 8 * S(2 * q)) if alas else 3 * S(q))),
            "leg_*": lambda q, sx: (A * S(q + (0 if sx > 0 else .5)), 0, 0), "shin_*": lambda q, sx: (-K * max(0, C(q + (0 if sx > 0 else .5))) ** 1.2 - (8 if co else 3), 0, 0)}, 4)
        z.append(4 * L * math.sin(math.radians(A)) * (1.45 if co else 1))
    zancada(m, *z)


# =============================================================== LO QUE FLOTA, REPTA, BOTA O RUEDA: parte de su bucle y le añade carácter
def tesela(m, k, viejas, nombre, vieja, n, T, extra, gana=1.0):
    """Repite `n` veces el bucle de partida (alas, patas, segmentos) y le suma un movimiento lento del cuerpo."""
    L0, pistas = viejas[vieja]
    a = m.anim(nombre, round(T, 2), True)
    pasos = max(16, 8 * n * max(1, round(L0 / .5)))
    for (h, c), ks in pistas.items():
        gira = c == "rotation" and max(abs(u - v) for u, v in zip(ks[0][1], ks[-1][1])) > 300
        g = gana if c != "scale" and not gira else 1
        out = []
        suma = extra.pop((h, c), None)
        for i in range(pasos + 1):
            q = i / pasos
            f = q * n
            v = _tramo(ks, (f % 1) * L0) if f < n or not gira else ks[-1][1]
            if gira:
                v = tuple(u + 360 * math.copysign(1, ks[-1][1][j]) * int(f) * round(abs(ks[-1][1][j]) / 360) if abs(ks[-1][1][j]) > 300 and f < n else u * (n if f >= n and abs(ks[-1][1][j]) > 300 else 1) for j, u in enumerate(v))
            e = suma(q) if suma else (0, 0, 0)
            out.append((q * a.length, tuple(g * u + w for u, w in zip(v, e)) if c != "scale" else tuple(u + w for u, w in zip(v, e))))
        a.keys(h, c, *out)
    for (h, c), f in extra.items():
        if h in m.bones:
            a.fn(h, c, f, 4)


PORTES_X = dict(  # reposo de los que flotan, reptan, botan o ruedan: qué hace el cuerpo mientras lo demás sigue su bucle
    flota=(4, lambda q, f: (2.5 * S(q), 14 * S(q + f), 4 * S(q + .1)), lambda q, f: (1.4 * S(q), .8 * S(2 * q), 0)), acecha=(4, lambda q, f: (-5 + 3 * S(2 * q), 24 * pulso(q, .1, .4) - 24 * pulso(q, .55, .85), 6 * S(q)), lambda q, f: (2 * S(q), .5 * S(2 * q), 1.5 * S(2 * q))),
    curioso=(4, lambda q, f: (6 * S(q), 18 * S(q + f), 14 * pulso(q, .2, .45) - 14 * pulso(q, .6, .9)), lambda q, f: (0, 1.2 * S(q), 0)), nervioso=(5, lambda q, f: (3 * S(3 * q), 16 * pulso(q, .05, .2) - 20 * pulso(q, .4, .55) + 10 * pulso(q, .75, .9), 4 * S(2 * q)), lambda q, f: (1.2 * S(3 * q), .6 * S(4 * q), 0)),
    sereno=(3, lambda q, f: (2 * S(q), 6 * S(q + f), 2 * S(q)), lambda q, f: (0, .6 * S(q), 0)), motor=(4, lambda q, f: (.8 * S(4 * q), 3 * S(q), .8 * S(5 * q)), lambda q, f: (0, .15 * S(6 * q), 0)), baila=(4, lambda q, f: (5 * S(2 * q), 22 * S(q), 10 * S(2 * q)), lambda q, f: (1.6 * S(q), .6 * S(4 * q), 0)))


def bucles_x(m, k, viejas, porte, andares):
    """andares: cuánto acelera y cuánto se inclina al correr, por ejemplo «1.6 14»."""
    n, giro, sube = PORTES_X[porte]
    f = k.fase
    piso = m.A["lower"] in ("blob", "bug", "rover", "radial", "serpent", "mimic")
    g = .45 if piso else 1
    tesela(m, k, viejas, "idle", "idle", n, viejas["idle"][0] * n * k.ritmo, {("body", "rotation"): lambda q: tuple(g * u for u in giro(q, f)), ("body", "position"): lambda q: tuple((g if not piso else .4 * (j != 1)) * u for j, u in enumerate(sube(q, f)))})
    prisa, inclina = map(float, andares.split())
    st = m.info["stride"]
    tesela(m, k, viejas, "walk", "walk", 2, viejas["walk"][0] * 2 * k.ritmo, {("body", "rotation"): lambda q: (0, g * 5 * S(q), g * 4 * S(q + .1))})
    tesela(m, k, viejas, "run", "walk", 2, viejas["walk"][0] * 2 * k.ritmo / prisa, {("body", "rotation"): lambda q: (-inclina, g * 4 * S(q), g * 6 * S(q + .1)), ("head", "rotation"): lambda q: (inclina * .7, 0, 0), ("body", "position"): lambda q: (0, 0 if piso else 1.2 * S(q), 0)}, 1.2 if m.A["lower"] not in ("blob",) else 1.15)
    m.info["stride"], m.info["run"] = st * 2, st * 2 * 1.25


def aletea(m, viejas, nombre, T, golpe=None):
    """Alas batiendo durante una acción que no las usa."""
    L0, pistas = viejas["idle"]
    n = max(1, round(T / L0))
    return [((h, c), [(T * i / (8 * n), tuple(u * min(1, i / 2, (8 * n - i) / 2) for u in _tramo(ks, (i / 8 % 1) * L0))) for i in range(8 * n + 1)]) for (h, c), ks in pistas.items() if h.startswith(("wing", "fin", "punta", "oar"))]


V = dict(  # voladores, peces y todo lo que flota
    G=dict(
        mordisco=(.8, .54, [p(.24, b=(0, 2, 4), B=16, H=10, J=-30), p(.4, b=(0, 2.5, 6), B=22, H=12, J=-46), p(.54, b=(0, -2, -9), B=-18, H=10, J=-3, L=40), p(.66, b=(0, -1.6, -7), B=(-14, 0, 12), H=(8, 0, 10), J=-2), p(.84, b=(0, .5, 0), B=4, J=-8)]),
        garras=(.95, .56, [p(.2, b=(0, 3, 4), B=20, L=20), p(.42, b=(0, 5, 3), B=44, H=-20, L=(70, 0, 10), W=(0, 0, 40), V=(0, 0, 20), J=-30), p(.56, b=(0, -3, -8), B=30, H=-16, L=(96, 0, -6), W=(0, 0, -20), V=(0, 0, -20), J=-36), p(.7, b=(0, 0, -6), B=20, H=-8, L=(70, 0, -10), W=(0, 0, 24)), p(.86, b=(0, 1, 0), B=4, L=10)]),
        aletazo=(1.0, .56, [p(.2, b=(0, 2, 2), B=14, W=(0, 0, 40), V=(0, 0, 20)), p(.42, b=(0, 4, 4), B=26, H=-10, W=(0, 20, 70), V=(0, 0, 40), J=-24), p(.56, b=(0, 0, -4), B=2, H=0, W=(0, 46, -10), V=(0, 30, -20), J=-34), p(.7, b=(0, 0, -3), W=(0, 40, 10), V=(0, 10, 10)), p(.86, B=2, W=(0, 0, 20))]),
        aguijon=(.85, .54, [p(.24, b=(0, 3, 3), B=20, t=-20, u=-30), p(.42, b=(0, 4, 4), B=40, H=-30, t=-60, u=-60, L=30), p(.54, b=(0, -1, -9), B=54, H=-40, t=-80, u=-76, L=50), p(.66, b=(0, 0, -6), B=44, H=-34, t=-60, u=-50), p(.84, b=(0, 1, 0), B=8, H=-4)]),
        coletazo=(1.05, .56, [p(.2, B=(6, 40, 14), t=(0, 30), u=(0, 30), H=(0, -30)), p(.4, b=(0, 1, -2), B=(0, -80, -14), t=(0, 40), u=(0, 50), H=(0, 30)), p(.56, b=(0, 0, -5), B=(0, -196, -20), t=(0, -44), u=(0, -56), H=(0, 40), J=-20), p(.72, B=(0, -250, -8), t=(0, -30), u=(0, -30)), p(.9, B=(0, -352, 4)), p(1, B=(0, -360, 0))]),
        embiste=(.85, .54, [p(.24, b=(0, 1.5, 5), B=22, H=6), p(.42, b=(0, 2, 8), B=28, H=8, J=-24), p(.54, b=(0, -1.5, -11), B=-26, H=-8, J=-6), p(.64, b=(0, 0, -5), B=8, H=6), p(.76, B=(-6, 0, 8), b=(0, .6, -2)), p(.88, B=(3, 0, -5))]),
        embiste_giro=(.95, .56, [p(.22, b=(0, 1.5, 5), B=(14, 0, -30)), p(.4, b=(0, 2, 7), B=(6, 0, -60), J=-20), p(.56, b=(0, -1, -10), B=(-16, 0, 180), J=-30), p(.7, b=(0, 0, -5), B=(-6, 0, 330)), p(.86, B=(0, 0, 366)), p(1, B=(0, 0, 360))]),
        tapazo=(.9, .56, [p(.22, b=(0, 3, 3), B=30, s=(1, 1.06, 1)), p(.42, b=(0, 6, 3), B=50, J=-30), p(.56, b=(0, -3, -7), B=-46, s=(1.06, .92, 1.06), J=-4), p(.68, b=(0, -2.4, -6), B=-36), p(.84, b=(0, 1, 0), B=6)]),
        chispazo=(.95, .54, [p(.2, s=(.94, 1.06, .94), b=(0, 1.5, 2)), p(.42, s=(.86, 1.12, .86), b=(0, 2.4, 4), B=12), p(.54, s=(1.24, .86, 1.24), b=(0, -1, -5), B=-10, J=-40), p(.62, s=(1.04, .98, 1.04), b=(0, 0, -4)), p(.7, s=(1.16, .9, 1.16), b=(0, 0, -4)), p(.86, s=1)]),
        brazada=(.95, .56, [p(.24, B=(6, -30, 0), b=(0, 1, 3), Ar=(60, 0, 80), Al=(10, 0, -20)), p(.42, B=(8, -42, 0), b=(0, 1.4, 4), Ar=(70, 0, 110), J=-24), p(.56, B=(-10, 40, 0), b=(0, -.6, -8), Ar=(100, 40, 0), Al=(-20, 0, -40), J=-36), p(.7, B=(-8, 50, 0), b=(0, 0, -6), Ar=(80, 60, 0)), p(.88, B=(0, 10, 0))]),
    ),
    E=dict(
        picado=(1.15, .66, [p(.2, b=(0, 6, 5), B=36, W=(0, 0, 40), V=(0, 0, 10), H=-14), p(.38, b=(0, 9, 5), B=20, W=(0, 0, 50), H=-10, J=-10), p(.52, b=(0, 5, 0), B=-46, W=(0, -40, 10), V=(0, -20, 0), H=20, L=-30, J=-30), p(.66, b=(0, "bajo", -7), B=-40, W=(0, -50, 6), V=(0, -24, 0), H=20, L=(60), J=-40), p(.78, b=(0, -2, -5), B=26, W=(0, 0, 44), V=(0, 0, 20), H=-10, L=30, J=-6), p(.92, b=(0, 1.5, 0), B=8, W=(0, 0, 10))]),
        aliento=(1.45, .48, [p(.16, b=(0, 2, 4), B=14, H=14, J=-8, s=(1.04, 1.02, 1.02)), p(.36, b=(0, 4, 6), B=26, H=24, J=-6, W=(0, 0, 44), V=(0, 0, 16), s=(1.08, 1.05, 1.02)), p(.48, b=(0, 1, -4), B=-12, H=6, J=-50, W=(0, 0, -10), s=1), p(.58, b=(0, 1, -4), B=(-12, 12), H=(6, 12), J=-46, W=(0, 0, 26)), p(.68, b=(0, 1.5, -4), B=(-12, -12), H=(6, -12), J=-50, W=(0, 0, -8)), p(.78, b=(0, 1, -3), B=-10, H=6, J=-44, W=(0, 0, 24)), p(.92, b=(0, 1, 0), B=2, J=-8)]),
        conjura=(1.4, .62, [p(.18, B=(10, 0, 6), b=(0, 1.5, 2), J=-6), p(.36, B=(16, 0, -8), b=(0, 4, 3), s=(.94, 1.06, .94), J=-10), p(.52, B=(22, 0, 0), b=(0, 6, 4), s=(.88, 1.12, .88), H=16, J=-16), p(.62, B=(-16, 0, 0), b=(0, 2, -6), s=(1.16, .9, 1.16), H=4, J=-46), p(.74, B=(-10, 0, 0), b=(0, 2, -5), s=(1.02, 1, 1.02), J=-40), p(.92, b=(0, .6, 0), s=1)]),
        conjura_giro=(1.4, .62, [p(.16, B=(0, 40, 0), b=(0, 1, 0)), p(.34, B=(6, -120, 0), b=(0, 4, 0), s=(.94, 1.06, .94)), p(.5, B=(10, -300, 0), b=(0, 6, 2), s=(.9, 1.1, .9)), p(.62, B=(-16, -360, 0), b=(0, 2, -6), s=(1.16, .9, 1.16), J=-46), p(.76, B=(-10, -360, 0), b=(0, 1.5, -4), s=1, J=-40), p(.92, B=(2, -360, 0)), p(1, B=(0, -360, 0))]),
        tornado=(1.35, .54, [p(.16, B=(0, 40, 10), b=(0, 2, 0)), p(.3, B=(0, -100, 16), b=(0, 3, -1)), p(.44, B=(0, -330, 18), b=(0, 1, -3), J=-30), p(.58, B=(0, -580, 18), b=(0, 0, -4), J=-30), p(.74, B=(0, -712, 0), b=(0, 1, -2)), p(.86, B=(0, -720, -12)), p(.94, B=(0, -720, 6)), p(1, B=(0, -720, 0))]),
        bombarda=(1.2, .52, [p(.2, b=(0, 3, 3), B=10), p(.4, b=(0, 5, 5), B=22, H=6), p(.52, b=(0, 3, 8), B=30, H=10), p(.6, b=(0, 3, 2), B=4), p(.68, b=(0, 3, 6), B=22), p(.8, b=(0, 2, 1), B=-4), p(.92, b=(0, .5, 0))]),
        arrolla=(1.2, .6, [p(.16, b=(0, 1, 6), B=(16, -14, 0)), p(.34, b=(0, 2, 9), B=(24, 10, 10), J=-20), p(.46, b=(0, 0, -2), B=(-20, 6, -8), J=-34), p(.6, b=(0, -1, -11), B=(-30, 0, 0), J=-44), p(.7, b=(0, 1, -5), B=(16, 0, 10), J=-10), p(.8, b=(0, 1, -2), B=(-6, 0, -10)), p(.91, B=(4, 0, 5))]),
    ),
    R=dict(
        tonel=(2.0, None, [p(.16, b=(0, 1, 0), B=(6, 0, -20)), p(.34, b=(0, 3, 0), B=(4, 0, 90), W=(0, -20, 10)), p(.5, b=(0, 4, 0), B=(4, 0, 230), W=(0, -20, 10)), p(.68, b=(0, 2, 0), B=(4, 0, 350)), p(.82, b=(0, 0, 0), B=(0, 0, 370)), p(1, B=(0, 0, 360))]),
        rizo=(2.4, None, [p(.14, b=(0, -1, -3), B=-14), p(.32, b=(0, 6, -4), B=80), p(.5, b=(0, 12, 0), B=180), p(.68, b=(0, 6, 4), B=280), p(.84, b=(0, 0, 0), B=366), p(1, B=360)]),
        sacude=(1.8, None, [p(.14, B=8), *[p(.24 + .065 * i, B=(4, _alt(i, 12), _alt(i, 14)), H=(0, _alt(i, 16), _alt(i, -14)), t=(0, _alt(i, 20)), J=-8) for i in range(8)], p(.86, B=-4, H=6)]),
        otea=(2.8, None, [p(.16, B=(4, 30, 0), H=(-10, 24)), p(.34, B=(4, 34, 0), H=(-10, 30, 8)), p(.52, B=(4, -30, 0), H=(-10, -24)), p(.7, B=(4, -34, 0), H=(-10, -30, -8)), p(.86, B=(10, 0, 0), H=(10, 0), J=-24, b=(0, 1.5, 0))]),
        planea=(2.8, None, [p(.16, W=(0, 0, 12), V=(0, 0, -4), B=-6), p(.36, W=(0, 0, 14), V=(0, 0, -6), B=(-6, 0, 18), b=(3, -1, 0)), p(.58, W=(0, 0, 14), V=(0, 0, -6), B=(-6, 0, -18), b=(-3, -1.6, 0)), p(.76, W=(0, 0, 12), V=(0, 0, 0), B=(16, 0, 0), b=(0, 0, 0), H=-6), p(.88, W=(0, 0, 40), B=10, b=(0, 1, 0))]),
        rie=(2.0, None, [p(.12, B=8), *[p(.22 + .085 * i, B=(10 + _alt(i, 7), 0, _alt(i // 2, 8)), b=(0, _alt(i, 1), 0), J=(-44 if i % 2 else -16), H=(_alt(i, 6), 0, 0)) for i in range(7)], p(.88, B=-4, J=-6)]),
        parpadea=(2.4, None, [p(.14, s=(1.04, .94, 1.04)), p(.24, s=(.96, 1.06, .96), B=(0, 30, 0)), p(.4, s=1, B=(0, 36, 12)), p(.54, s=(1.04, .94, 1.04), B=(0, -30, 0)), p(.64, s=(.96, 1.06, .96), B=(0, -36, -12)), p(.8, s=(1.1, 1.1, 1.1), B=(10, 0, 0), b=(0, 1.6, 0), J=-30), p(.9, s=(.98, .98, .98))]),
        vueltas=(2.4, None, [p(.16, B=(0, 30, 8)), p(.4, B=(0, -180, -10), b=(0, 3, 0)), p(.64, B=(0, -370, -10), b=(0, 4, 0)), p(.8, B=(0, -356, 8), b=(0, 0, 0)), p(.9, B=(0, -363, -3)), p(1, B=(0, -360, 0))]),
        tiembla=(2.0, None, [p(.1, s=.97), *[p(.18 + .06 * i, b=(_alt(i, .9), .5, 0), B=(0, _alt(i, 5), _alt(i, 6)), s=1 + .01 * i, J=-3 * i) for i in range(9)], p(.76, s=(1.18, 1.18, 1.18), J=-46, b=(0, 2, 0)), p(.88, s=(.97, .97, .97))]),
    ),
    N=dict(
        desciende=(1.6, [p(0, b="cielo", B=-30, W=(0, -40, 10), V=(0, -20, 0)), p(.34, b=(0, 8, 0), B=-30, W=(0, -30, 10), J=-20), p(.46, b=(0, -3, 0), B=30, W=(0, 0, 60), V=(0, 0, 30), L=40, J=-40, H=-10), p(.58, b=(0, 1, 0), B=20, W=(0, 0, -20), V=(0, 0, -10)), p(.7, b=(0, 2, 0), B=12, W=(0, 0, 40), J=-30), p(.86, b=0, B=2, W=(0, 0, 0), J=0)]),
        remolino=(1.5, [p(0, s=(.05, .02, .05), B=(0, 1080, 0), b="medio"), p(.4, s=(.6, 1.2, .6), B=(0, 260, 0), b=(0, 3, 0)), p(.62, s=(1.12, .92, 1.12), B=(0, -14, 0), b=(0, 2, 0), J=-34), p(.78, s=(.97, 1.03, .97), B=(0, 6, 0), b=0), p(.9, s=1, B=O3)]),
        infla=(1.3, [p(0, s=.02, b="medio", B=(-20, 0, 0)), p(.3, s=(1.3, 1.3, 1.3), b=(0, 2, 0), B=(14, 0, 0), J=-30), p(.46, s=(.84, .84, .84), b=(0, 0, 0)), p(.62, s=(1.12, 1.12, 1.12), b=(0, 1, 0)), p(.78, s=(.96, .96, .96)), p(.9, s=1)]),
        emerge=(1.5, [p(0, b="fondo", B=70, J=-10), p(.34, b=(0, 6, 0), B=76, J=-40, H=-10), p(.5, b=(0, 9, 0), B=20, J=-46), p(.66, b=(0, 2, 0), B=-20, J=-10), p(.82, b=(0, -1, 0), B=6), p(.92, b=0)]),
        estrella=(1.4, [p(0, b=(0, 90, 60), B=(-50, 0, 0), s=.6), p(.34, b=(0, 3, 6), B=(-46, 0, 0), s=1, J=-40), p(.44, b=(0, "bajo", 0), B=(-10, 0, 0), s=(1.16, .8, 1.16)), p(.58, b=(0, 3, 0), B=(20, 0, 10), s=(.94, 1.08, .94)), p(.74, b=(0, 0, 0), B=(-4, 0, -6), s=1), p(.88, B=(0, 0, 3))]),
    ),
    M=dict(
        barrena=(.98, [p(.16, b=(0, 2, 0), B=(20, 0, -20), J=-40, W=(0, 0, 50)), p(.4, b=(0, "medio", 0), B=(-40, 200, 30), W=(0, 0, 70), V=(0, 0, 40), J=-30), p(.64, b="suelo", B=(-6, 380, 172), W=(0, 0, -10), V=(0, 0, -10)), p(.74, b=(0, "bajo", 0), B=(0, 390, 160)), p(1, b="suelo", B=(0, 392, 178), W=(0, 0, -14), V=(0, 0, -12), J=-20)]),
        desploma=(.95, [p(.16, b=(0, 2.5, 2), B=30, J=-44, H=16, W=(0, 0, 60), V=(0, 0, 30)), p(.52, b="suelo", B=(-10, 0, 10), W=(0, 0, 30), V=(0, 0, 30), J=-20), p(.62, b=(0, "bajo", 0), B=(4, 0, 6)), p(.78, b="suelo", B=(0, 0, 14), H=(-6, 20, 0), W=(0, 0, -14), V=(0, 0, -4)), p(1, b="suelo", B=(0, 0, 16), H=(-10, 26, 0), W=(0, 0, -16), V=(0, 0, -6), J=-14)]),
        panza_arriba=(1.0, [p(.18, B=(10, 0, 30), J=-36), p(.44, b=(0, 1, 0), B=(0, 30, 172), J=-20), p(.6, b=(0, .5, 0), B=(0, 36, 184)), p(.86, b="suelo", B=(4, 44, 178)), p(1, b="suelo", B=(0, 46, 180), J=-24)]),
        estalla=(1.0, [p(.14, s=1.1, B=(0, 0, 8)), p(.26, s=.96, B=(0, 0, -8)), p(.38, s=1.22, J=-30), p(.48, s=1.0), p(.64, s=1.5, b=(0, 2, 0), J=-50), p(.76, s=.3, B=(0, 90, 0)), p(1, s=.02, B=(0, 200, 0))]),
        apaga=(1.0, [p(.12, B=(0, 0, 14), b=(0, -1, 0)), p(.24, B=(0, 30, -16), b=(0, 1, 0)), p(.38, B=(20, 60, 10), b=(0, 2, 0)), p(.66, b="suelo", B=(26, 130, 24)), p(.76, b=(0, "bajo", 0), B=(14, 150, 18)), p(1, b="suelo", B=(18, 160, 26))]),
        esfuma=(1.0, [p(.18, s=(1.08, 1.08, 1.08), B=(10, 0, 0), J=-40), p(.46, s=(.8, 1.2, .8), b=(0, 4, 0), B=(10, 90, 0)), p(.76, s=(.35, 1.5, .35), b=(0, 9, 0), B=(0, 260, 0)), p(1, s=(.02, .4, .02), b=(0, 15, 0), B=(0, 460, 0))]),
    ),
    H=[(.4, None, [p(.25, b=(0, 1, 3), B=(14, 10, 12), H=(10, 0, 8), J=-30)]), (.4, None, [p(.25, b=(0, -1.4, 3), B=(-10, -14, -14), H=(-8, 0, -8), J=-24)])],
)


# =============================================================== INSECTOS: las patas se cuentan de delante atrás
def patas_i(m, f):
    """f(par, lado) -> rotación de esa pata (con el lado ya puesto a mano)."""
    n = 1 + max(int(b[3]) for b in m.bones if b.startswith("leg") and b[3].isdigit())
    return {f"leg{i}_{s}": f(i, sx) for i in range(n) for s, sx in (("r", 1), ("l", -1))}


def I(m):
    quietas, alza = patas_i(m, lambda i, x: O), patas_i(m, lambda i, x: (0, x * 26, x * 46) if i == 0 else (0, x * 10, -x * 6) if i == 1 else (0, 0, -x * 10))
    clava = patas_i(m, lambda i, x: (0, x * 34, -x * 8) if i == 0 else (0, x * 8, x * 4))
    encoge = patas_i(m, lambda i, x: (0, 0, -x * 22))
    estira = patas_i(m, lambda i, x: (0, x * (18 - 14 * i), x * 26))
    ovillo = patas_i(m, lambda i, x: (0, 0, -x * 52))
    corre = lambda t: patas_i(m, lambda i, x: (0, _alt(i + t + (x > 0), 16), x * (8 if (i + t + (x > 0)) % 2 else 0)))
    frota = lambda t: patas_i(m, lambda i, x: (0, x * (46 + 10 * _alt(t, 1)), x * (12 + _alt(t + (x > 0), 14))) if i == 0 else O)
    return dict(
        G=dict(
            muerde=(.75, .54, [p(.24, b=(0, 1, 4), B=8, H=16, J=16, x=encoge), p(.42, b=(0, 1.5, 6), B=14, H=22, J=24, x=estira), p(.54, b=(0, -.5, -7), B=-10, H=-14, J=-12, x=clava), p(.68, b=(0, -.4, -6), B=(-8, 0, 8), H=(-10, 0, 10), J=-10), p(.86, x=quietas)]),
            patadas=(1.0, .56, [p(.2, b=(0, 0, 3), B=6, x=encoge), p(.4, b=(0, 3, 3), B=30, H=-12, J=20, x=alza), p(.48, b=(0, 3.4, 3), B=34, H=-14, J=24, x=alza), p(.57, b=(0, -1, -6), B=-12, H=8, J=-10, x=clava), p(.7, b=(0, -1, -5), B=-10, H=6, x=clava), p(.88, x=quietas)]),
            pinza=(.9, .54, [p(.22, b=(0, 0, 3), B=(4, -16, 0), Ar=(10, -40, 0), Cr=(0, -34, 0)), p(.4, b=(0, .5, 4), B=(6, -24, 0), Ar=(16, -56, 0), Cr=(0, -44, 0), Al=(0, 20, 0), x=encoge), p(.54, b=(0, 0, -6), B=(-4, 20, 0), Ar=(4, 34, 0), Cr=(0, 26, 0), Al=(0, 30, 0), J=16, x=clava), p(.68, b=(0, 0, -5), B=(-4, 24, 0), Ar=(10, 38, 0), Cr=(0, 30, 0)), p(.86, x=quietas)]),
            dos_pinzas=(1.0, .56, [p(.22, B=6, A=(14, -30, 0), C=(0, -30, 0), x=encoge), p(.42, b=(0, 1.5, 4), B=16, A=(30, -46, 0), C=(0, -44, 0), J=18), p(.56, b=(0, -.5, -7), B=-8, A=(4, 34, 0), C=(0, 30, 0), x=clava), p(.64, b=(0, -.4, -6), A=(8, 20, 0), C=(0, 0, 0)), p(.72, b=(0, -.4, -6), A=(4, 34, 0), C=(0, 30, 0)), p(.88, x=quietas)]),
            guadanas=(.95, .58, [p(.18, b=(0, 1, 3), B=14, A=(50, 0, 10), C=-20, H=(4, 20)), p(.32, b=(0, 1.6, -2), B=(4, 14, 0), Ar=(-20, 0, 0), Cr=60, Al=(70, 0, -14), Cl=-34), p(.44, b=(0, 2, -1), B=16, Ar=(60, 0, 10), Cr=-30, Al=(76, 0, -14), Cl=-36), p(.58, b=(0, -.5, -7), B=-12, A=(-24, 0, -6), C=66, J=-10, x=clava), p(.72, b=(0, -.4, -6), B=-10, A=(-28, 0, -6), C=60), p(.88, x=quietas)]),
            aguijon=(.95, .56, [p(.22, b=(0, .5, 2), B=-4, x={**encoge, "tail1": (14, 0, 0), "tail2": (16, 0, 0), "tail3": (20, 0, 0)}), p(.42, b=(0, 0, 4), B=-8, A=(6, -20, 0), x={**estira, "tail1": (24, 0, 0), "tail2": (28, 0, 0), "tail3": (30, 0, 0)}), p(.56, b=(0, 1, -5), B=-12, A=(6, 10, 0), J=14, x={**clava, "tail1": (-40, 0, 0), "tail2": (-34, 0, 0), "tail3": (-14, 0, 0)}), p(.68, b=(0, 1, -4), B=-10, x={"tail1": (-36, 0, 0), "tail2": (-30, 0, 0), "tail3": (-10, 0, 0)}), p(.88, x=quietas)]),
            topetazo=(.85, .52, [p(.22, b=(0, -1, 4), B=-10, H=-18, x=encoge), p(.4, b=(0, -1.4, 6), B=-14, H=-24, J=14), p(.52, b=(0, 1, -7), B=12, H=26, x=clava, J=-8), p(.66, b=(0, 1, -5), B=16, H=30), p(.84, B=2, x=quietas)]),
        ),
        E=dict(
            salto=(1.05, .72, [p(.22, b=(0, -3, 4), B=-6, H=14, x=estira), p(.4, b=(0, 10, 0), B=26, H=-6, J=24, x=ovillo, A=(30, 0, 0)), p(.56, b=(0, 11, -2), B=6, H=-4, J=26, x=alza, A=(40, -20, 0)), p(.72, b=(0, -2.4, -5), B=-10, H=-8, J=-10, x=estira, A=(-10, 20, 0), C=20), p(.86, b=(0, -1.4, -3), B=-6, x=estira), p(.95, x=quietas)]),
            escupe=(1.15, .56, [p(.2, b=(0, 1, 2), B=8, H=10, x={**encoge, "abdomen": (-10, 0, 0)}), p(.42, b=(0, 2, 5), B=22, H=20, J=10, x={**estira, "abdomen": (-34, 0, 0)}), p(.56, b=(0, 0, -5), B=-10, H=10, J=30, x={**clava, "abdomen": (18, 0, 0)}), p(.7, b=(0, 0, -4), B=-8, H=10, J=24, x={"abdomen": (10, 0, 0)}), p(.88, x=quietas)]),
            aplasta=(1.3, .62, [p(.16, b=(0, -2, 2), x=estira), p(.36, b=(0, 4, 2), B=34, H=-14, J=26, A=(40, -30, 0), C=(0, -30, 0), x=alza), p(.52, b=(0, 5, 2), B=42, H=-18, J=30, A=(54, -36, 0), C=(0, -34, 0), x=alza), p(.62, b=(0, -2.6, -4), B=-12, H=6, J=-10, A=(-6, 20, 0), C=(0, 24, 0), x=estira), p(.76, b=(0, -2, -3), B=-9, x=estira), p(.92, x=quietas)]),
            pincha=(1.2, .58, [p(.14, b=(0, -1, 2), x={**estira, "tail1": (20, 0, 0), "tail2": (20, 0, 0), "tail3": (24, 0, 0)}), *[p(.24 + .1 * i, b=(0, -.5, -2 if i % 2 else 2), B=(-6 if i % 2 else 2, _alt(i, 8), 0), A=(4, _alt(i, 14), 0), x={"tail1": (-30 if i % 2 else 16, 0, 0), "tail2": (-26 if i % 2 else 20, 0, 0), "tail3": (-8 if i % 2 else 26, 0, 0)}) for i in range(3)], p(.58, b=(0, 1.5, -7), B=-16, J=20, x={**clava, "tail1": (-46, 0, 0), "tail2": (-38, 0, 0), "tail3": (-18, 0, 0)}), p(.72, b=(0, 1.4, -6), B=-14, x={"tail1": (-42, 0, 0), "tail2": (-34, 0, 0), "tail3": (-14, 0, 0)}), p(.9, x=quietas)]),
        ),
        R=dict(
            acicala=(2.2, None, [p(.14, b=(0, 1, 1), B=12, H=-8, x=frota(0)), *[p(.24 + .08 * i, b=(0, 1, 1), B=12, H=(-8 + _alt(i, 4), 0, _alt(i, 6)), J=_alt(i, 5), x=frota(i), A=(20, 14 + _alt(i, 10), 0)) for i in range(7)], p(.88, x=quietas)]),
            amenaza=(2.4, None, [p(.16, b=(0, -1, 1), x=encoge), p(.34, b=(0, 3, 1), B=30, H=-12, J=26, A=(50, -36, 0), C=(0, -30, 0), W=(0, 0, 40), x=alza), p(.46, b=(0, 3, 1), B=(32, 8, 0), H=(-12, -10), J=10, A=(56, -30, 0), C=(0, 0, 0), W=(0, 0, 20), x=alza), p(.58, b=(0, 3, 1), B=(30, -8, 0), H=(-12, 10), J=26, A=(50, -36, 0), C=(0, -30, 0), W=(0, 0, 44), x=alza), p(.78, b=(0, -1, -1), B=-6, H=6, x=estira), p(.9, x=quietas)]),
            tamborilea=(2.0, None, [*[p(.1 + .1 * i, b=(0, -.6 + _alt(i, .5), 0), B=(0, _alt(i // 2, 6), 0), H=(6, _alt(i // 2, 14), 0), x=corre(i), J=_alt(i, 8), A=(6, _alt(i, 10), 0)) for i in range(8)], p(.92, x=quietas)]),
            vuelta=(2.2, None, [*[p(.1 + .11 * i, B=(0, 51 * (i + 1), 0), b=(0, .3 * (i % 2), 0), x=corre(i), H=(0, -14, 0)) for i in range(7)], p(.88, B=(0, 360, 0), x=quietas), p(1, B=(0, 360, 0))]),
            alas=(2.0, None, [p(.14, b=(0, -.8, 0), B=6, W=(0, 0, 30), H=6), *[p(.24 + .06 * i, b=(0, .6 + .2 * i, 0), B=8, W=(0, 14, 40 + _alt(i, 26)), H=4, x=encoge if i > 4 else quietas) for i in range(9)], p(.84, b=(0, -1, 0), W=(0, 0, 10), x=estira), p(.93, x=quietas)]),
            otea=(2.2, None, [p(.16, B=(8, 10, 0), H=(6, 40, 20), J=6), p(.3, H=(6, 44, -10), B=(8, 12, 0)), p(.48, B=(8, -10, 0), H=(6, -40, -24), J=6), p(.62, H=(6, -44, 12), B=(8, -12, 0)), p(.76, H=(20, 0, 30), J=16), p(.88, H=(-6, 0, -10))]),
        ),
        N=dict(
            hilo=(1.6, [p(0, b="cielo", B=(70, 0, 0), x=ovillo), p(.4, b=(0, 10, 0), B=(70, 40, 0), x=ovillo), p(.54, b=(0, 8, 0), B=(60, -20, 0), x=alza, J=20), p(.66, b=(0, -3, 0), B=(-6, 0, 0), x=estira), p(.78, b=(0, 1, 0), B=4, x=quietas), p(.9, b=0, J=20)]),
            excava=(1.5, [p(0, b="fondo", B=(50, 0, 0), x=alza, A=(40, 0, 0)), p(.3, b="medio", B=(44, 0, 0), x=alza, J=24, A=(50, -20, 0)), p(.48, b=(0, -3, 0), B=(24, 0, 0), x=clava, A=(0, 20, 0)), p(.64, b=(0, 1.6, 0), B=(-4, 0, 6), x=estira), p(.78, b=(0, 0, 0), B=(0, 0, -6), x=quietas), p(.9, J=20, B=O3)]),
            huevo=(1.3, [p(0, s=.02, x=ovillo, B=(0, 200, 0), b=(0, -4, 0)), p(.3, s=(1, 1, 1), x=ovillo, B=(0, 40, 0), b=(0, -4, 0)), p(.42, s=(1.08, .94, 1.08), x=ovillo, B=(0, 0, 0), b=(0, -4, 0)), p(.56, s=(.94, 1.08, .94), x=estira, b=(0, 3, 0), J=24, W=(0, 0, 50)), p(.72, s=1, b=(0, -1, 0), x=estira), p(.88, b=0, x=quietas)]),
        ),
        M=dict(
            ovillo=(.95, [p(.22, b=(0, 5, 0), B=(0, 0, 50), x=estira, J=26), p(.52, b="espalda", B=(0, 0, 176), x=estira), p(.6, b=(0, "bajo", 0), B=(0, 0, 184)), p(.82, b="espalda", B=(0, 0, 180), x=ovillo), p(.88, b="espalda", x=patas_i(m, lambda i, x: (0, 0, -x * 40)), B=(0, 0, 180)), p(1, b="espalda", B=(0, 0, 180), x=ovillo, J=10)]),
            espatarra=(.95, [p(.18, b=(0, 2, 2), B=20, H=20, J=30, x=alza, A=(40, -30, 0)), p(.44, b="suelo", B=(-4, 0, 0), x=estira), p(.54, b=(0, "bajo", 0), B=(3, 0, 4)), p(.76, b="suelo", B=(0, 0, 5), H=-16, x=patas_i(m, lambda i, x: (0, x * (24 - 18 * i), x * 34)), A=(-6, -30, 0)), p(1, b="suelo", B=(0, 0, 6), H=(-20, 0, 10), x=patas_i(m, lambda i, x: (0, x * (26 - 19 * i), x * 38)), A=(-8, -36, 0), J=14)]),
            revienta=(.95, [p(.14, s=(1.1, 1.1, 1.1), x=encoge), p(.26, s=.96), p(.4, s=(1.26, 1.2, 1.26), x=estira, J=30), p(.5, s=1.04), p(.64, s=1.5, b=(0, 3, 0), x=alza), p(.76, s=.3), p(1, s=.02)]),
        ),
        H=[(.38, None, [p(.25, b=(0, -1, 3), B=(8, 8, 8), H=(10, 0, 10), J=20, x=encoge)]), (.38, None, [p(.25, b=(0, 1, 3), B=(-8, -10, -8), H=(-8, 0, -10), J=20, x=estira)])],
    )


# =============================================================== SERPIENTES Y GUSANOS
def Z(m):
    cu = [b for b in m.bones if b.startswith("neck")]
    seg = [b for b in m.bones if b.startswith("seg")]
    nc = len(cu)
    cuello = lambda v, y=0, z=0: {"neck1": (v * (.45 if v > 0 else .9), y, z)} if nc == 1 else {b: (v * (1.5 if i == 0 else .75) * 1.9 / (nc + .5), y / nc, z / nc) for i, b in enumerate(cu)}
    ola = lambda a, f, x=0: {b: (x, a * math.sin(1.05 * i + f), 0) for i, b in enumerate(seg)}
    rosca = lambda a, x=0: {b: (x, a, 0) for b in seg}
    alza = lambda a: {b: (a * (1 if i % 2 else -1), 0, 0) for i, b in enumerate(seg)}
    y = lambda *d: {k: v for q in d for k, v in q.items()}
    n0 = cuello(0)
    return dict(
        G=dict(
            muerde=(.85, .54, [p(.22, H=10, J=-20, x=y(cuello(16), ola(8, 0))), p(.42, b=(0, 0, 3), H=16, J=-50, x=y(cuello(26), ola(14, 1))), p(.54, b=(0, 0, -6), H=22, J=-4, x=y(cuello(-34), ola(-6, 1))), p(.68, b=(0, 0, -5), H=(20, 0, 14), J=-2, x=y(cuello(-30, 10), ola(-4, 1))), p(.86, H=4, J=-6, x=y(cuello(-4), rosca(0)))]),
            azota=(1.0, .56, [p(.2, H=(6, 20), J=-16, x=y(cuello(8, 30, 10), ola(12, 0))), p(.42, B=(0, -10, 0), H=(8, 30, 10), J=-34, x=y(cuello(12, 56, 16), ola(20, 1))), p(.56, b=(0, 0, -4), B=(0, 10, 0), H=(16, -24, -14), J=-10, x=y(cuello(-24, -50, -10), ola(-16, 1))), p(.7, b=(0, 0, -3), H=(10, -24, -10), x=y(cuello(-16, -60, -10), ola(-12, 2))), p(.88, H=(2, -4), x=y(cuello(0, -10), rosca(0)))]),
            traga=(1.05, .56, [p(.2, H=-10, J=-10, x=y(cuello(22), alza(6))), p(.42, b=(0, 2, 2), H=-20, J=-40, x=y(cuello(38), alza(10))), p(.5, H=-10, J=-60, x=y(cuello(34), alza(10))), p(.57, b=(0, 0, -6), H=14, J=-6, x=y(cuello(-42), alza(-4))), p(.66, H=10, J=-1, x=y(cuello(-30), alza(4))), p(.78, H=24, J=-10, x=y(cuello(12), alza(-5))), p(.9, H=4, J=0, x=y(cuello(2), rosca(0)))]),
        ),
        E=dict(
            escupe=(1.25, .56, [p(.18, H=8, J=-8, x=y(cuello(14), ola(10, 0))), p(.42, b=(0, 0, 4), H=20, J=-14, s=(1.04, 1.04, 1), x=y(cuello(34), ola(18, 1))), p(.56, b=(0, 0, -5), H=26, J=-56, s=1, x=y(cuello(-24), ola(-6, 1))), p(.7, b=(0, 0, -4), H=24, J=-48, x=y(cuello(-20), ola(-4, 2))), p(.88, H=2, J=-6, x=y(n0, rosca(0)))]),
            enrosca=(1.45, .54, [p(.18, B=(0, 30, 0), H=(6, -20), x=y(cuello(6, -20), rosca(16))), p(.34, B=(0, -120, 0), J=-30, x=y(cuello(-10, 20), rosca(40))), p(.54, B=(0, -340, 0), J=-44, H=10, x=y(cuello(-20, 30), rosca(46))), p(.72, B=(0, -600, 0), J=-40, H=8, x=y(cuello(-14, 20), rosca(40))), p(.88, B=(0, -716, 0), x=y(cuello(4, 0), rosca(10))), p(1, B=(0, -720, 0))]),
            maremoto=(1.7, .6, [p(.14, b=(0, -1, 0), H=-10, x=y(cuello(-14), ola(12, 0))), p(.34, b=(0, 2, 3), H=-20, J=-30, x=y(cuello(40), ola(22, 1))), p(.5, b=(0, 3, 5), H=-24, J=-46, x=y(cuello(50), ola(26, 2))), p(.6, b=(0, 0, -7), H=30, J=-58, x=y(cuello(-26), ola(-14, 2))), p(.7, b=(0, 0, -7), H=(28, 14), J=-52, x=y(cuello(-24, 14), ola(-14, 3))), p(.8, b=(0, 0, -6), H=(28, -14), J=-54, x=y(cuello(-24, -14), ola(-10, 4))), p(.93, H=2, J=-6, x=y(n0, rosca(0)))]),
        ),
        R=dict(
            otea=(3.0, None, [p(.16, H=(-10, 20), x=y(cuello(20, 20), ola(8, 0))), p(.34, H=(-14, 26, 8), J=-8, x=y(cuello(24, 36), ola(10, 1))), p(.54, H=(-14, -26, -8), x=y(cuello(24, -36), ola(10, 2))), p(.7, H=(-10, 0), J=-36, x=y(cuello(26), ola(10, 3))), p(.88, H=2, x=y(cuello(4), rosca(0)))]),
            baila=(2.8, None, [*[p(.1 + .1 * i, H=(4, _alt(i // 2, -16), _alt(i // 2, 12)), J=(-14 if i % 2 else -2), x=y(cuello(10 + _alt(i, 8), _alt(i // 2, 30), _alt(i // 2, -14)), ola(16, i * .8))) for i in range(8)], p(.93, x=y(n0, rosca(0)))]),
            traga=(2.6, None, [p(.14, H=20, J=-46, x=y(cuello(10), ola(4, 0))), p(.26, H=24, J=-2, x=cuello(16)), *[p(.34 + .06 * i, H=10, x={**cuello(10), **{b: (0, 0, 0) for b in seg}, **{b + ".s": ((1.22, 1.22, 1) if j == i else (1, 1, 1)) for j, b in enumerate(seg)}}) for i in range(min(8, len(seg)))], p(.92, H=0, J=-20, x={**n0, **{b + ".s": (1, 1, 1) for b in seg}})]),
            esconde=(3.0, None, [p(.14, H=-20, x=y(cuello(-10), rosca(0))), p(.26, b=(0, 0, 3), H=(0, 0, 0), s=(1, .94, 1), x={"neck1": (-14, 0, 0), "neck1.p": (0, .6, 9)}), p(.48, b=(0, 0, 3), H=(0, 0, 0), s=(1, .94, 1), x={"neck1": (-14, 0, 0), "neck1.p": (0, .6, 9)}), p(.6, H=(-10, 24), s=1, x={**cuello(6, 20), "neck1.p": (0, 0, 0)}), p(.74, H=(-10, -24), x=cuello(6, -20)), p(.88, H=6, J=-16, x=cuello(8))]),
        ),
        N=dict(
            surge=(1.7, [p(0, b="fondo", H=-30, x=y(cuello(30), alza(14))), p(.3, b=(0, 4, 0), H=-30, J=-50, x=y(cuello(40), alza(16))), p(.48, b=(0, 3, 0), H=0, J=-54, x=y(cuello(20), alza(10))), p(.62, b=(0, -1, 0), H=20, J=-10, x=y(cuello(-20), alza(-4))), p(.78, b=0, H=4, x=y(cuello(10), ola(10, 1))), p(.9, H=6, J=-36, x=y(cuello(8), rosca(0)))]),
            desenrosca=(1.7, [p(0, s=.02, B=(0, 500, 0), H=-30, x=y(cuello(-30), rosca(58))), p(.24, s=1, B=(0, 240, 0), H=-30, x=y(cuello(-30), rosca(58))), p(.5, B=(0, 40, 0), H=-10, x=y(cuello(-10), rosca(36))), p(.7, B=(0, -6, 0), H=6, J=-40, x=y(cuello(20), ola(16, 1))), p(.88, B=O3, x=y(cuello(4), rosca(0)))]),
            planta=(1.5, [p(0, b="fondo", s=(.4, .4, .4), x=cuello(20), H=-40), p(.36, b=0, s=(.8, 1.3, .8), x=cuello(20), H=-30), p(.52, s=(1.14, .84, 1.14), x=cuello(-16), H=10, J=-50), p(.68, s=(.96, 1.05, .96), x=cuello(12), J=-20), p(.86, s=1, x=n0, H=0, J=-30)]),
        ),
        M=dict(
            retuerce=(1.0, [p(.18, H=20, J=-50, x=y(cuello(34), alza(12))), p(.36, B=(0, 0, 14), H=(-10, 20), J=-30, x=y(cuello(-10, 40), ola(34, 0))), p(.54, B=(0, 0, -14), H=(-10, -20), x=y(cuello(-16, -40), ola(-34, 1))), p(.8, B=(0, 0, 10), b=(0, -.6, 0), H=(20, 0, 30), J=-20, x=y(cuello(-46, 14, 16), ola(38, 1.4))), p(1, B=(0, 0, 8), b=(0, -.8, 0), H=(24, 0, 46), J=-24, x=y(cuello(-50, 16, 18), ola(42, 1.4)))]),
            desploma=(1.0, [p(.2, H=20, J=-54, x=y(cuello(40), ola(10, 0))), p(.32, H=(16, 0, 10), J=-50, x=y(cuello(42, 10), ola(10, 1))), p(.6, H=10, J=-20, x=y(cuello(-52, 6), ola(16, 1))), p(.7, H=20, x=y(cuello(-44, 10), ola(18, 1))), p(1, H=(16, 0, 16), J=-26, x=y(cuello(-54, 16), ola(22, 1)))]),
            hunde=(1.0, [p(.2, b=(0, 3, 0), H=-20, J=-54, x=y(cuello(36), alza(12))), p(.4, b=(0, 0, 0), H=-30, J=-40, x=y(cuello(20, 20), ola(20, 0))), p(1, b="fondo", H=-40, J=-30, x=y(cuello(40, 40), alza(16)))]),
        ),
        H=[(.42, None, [p(.25, H=(16, 10, 10), J=-34, x=y(cuello(20, 16), ola(10, 0)))]), (.42, None, [p(.25, H=(-8, -14, -10), J=-30, x=y(cuello(-14, -20), ola(-10, 0)))])],
    )


# =============================================================== GELATINAS, SETAS Y CAJAS: todo va en estirarse y aplastarse
B = dict(
    G=dict(
        bocado=(.85, .56, [p(.22, s=(1.12, .84, 1.12), J=-14, H=10), p(.42, s=(.9, 1.2, .9), b=(0, 2, 4), B=16, J=-50, H=20, A=(0, 0, 60)), p(.56, s=(1.12, .86, 1.2), b=(0, 0, -8), B=-16, J=-3, H=-6, A=(40, 0, 10)), p(.68, s=(.96, 1.04, .96), b=(0, 0, -6), B=(-10, 0, 6)), p(.84, s=(1.03, .97, 1.03), b=(0, 0, -1))]),
        cabezazo=(.85, .54, [p(.24, s=(1.08, .9, 1.08), b=(0, 0, 4), B=20, H=6), p(.42, s=(.94, 1.1, .94), b=(0, 1, 6), B=30, H=10, A=(-20, 0, 50)), p(.54, s=(1.06, .94, 1.06), b=(0, 1, -8), B=-34, H=-10, A=(-40, 0, 30)), p(.66, b=(0, 0, -4), B=8, s=1), p(.78, B=(-6, 0, 8)), p(.89, B=(3, 0, -5))]),
        plancha=(1.05, .6, [p(.2, s=(1.2, .74, 1.2), A=(0, 0, 10)), p(.42, s=(.84, 1.3, .84), b=(0, 9, 0), B=14, A=(0, 0, 110), x={"foot_*": (30, 0, 0)}, J=-30), p(.52, s=(.9, 1.2, .9), b=(0, 9, -3), B=-6, A=(0, 0, 120)), p(.6, s=(1.34, .62, 1.34), b=(0, 0, -5), B=0, A=(0, 0, 30), J=-6), p(.7, s=(.92, 1.12, .92), b=(0, .5, -4), A=(0, 0, 50)), p(.84, s=(1.05, .95, 1.05), b=(0, 0, 0))]),
        manotazo=(.95, .56, [p(.2, B=(0, -24, 0), Ar=(0, 0, 90), s=(1.06, .94, 1.06)), p(.42, B=(8, -44, -6), Ar=(30, 0, 130), Al=(0, 0, -20), s=(.95, 1.07, .95), J=-24), p(.56, b=(0, 0, -5), B=(-8, 40, 6), Ar=(70, 40, 20), Al=(-20, 0, -60), s=(1.06, .94, 1.06), J=-34), p(.7, b=(0, 0, -4), B=(-6, 52, 4), Ar=(50, 50, 20)), p(.88, B=(0, 8, 0), s=1)]),
        giro=(1.0, .56, [p(.2, B=(0, 50, 0), s=(1.08, .92, 1.08), A=(0, 0, 40)), p(.38, B=(0, -120, 6), s=(.95, 1.06, .95), b=(0, 2, -1), A=(0, 0, 100)), p(.56, B=(0, -330, -6), b=(0, 1, -6), A=(0, 0, 110), J=-30), p(.74, B=(0, -372, 0), b=(0, 0, -3), s=(1.06, .94, 1.06), A=(0, 0, 40)), p(.88, B=(0, -356, 0), s=1), p(1, B=(0, -360, 0))]),
        portazo=(.9, .56, [p(.2, s=(1.05, .95, 1.05), H=14, J=-10), p(.42, B=18, b=(0, 1, 4), H=60, J=-40, x={"tapa": (50, 0, 0), "tongue": (-20, 0, 0)}), p(.56, B=-14, b=(0, 0, -8), H=-6, J=0, s=(1.1, .9, 1.1), x={"tapa": (0, 0, 0), "tongue": (10, 0, 0)}), p(.64, H=24, b=(0, 0, -7), J=-16), p(.74, H=-4, b=(0, 0, -5), J=0, B=-6), p(.88, s=1)]),
    ),
    E=dict(
        bomba=(1.35, .64, [p(.18, s=(1.28, .64, 1.28), A=(0, 0, -10)), p(.36, s=(.78, 1.4, .78), b=(0, 14, 0), A=(0, 0, 120), J=-20, x={"foot_*": (40, 0, 0)}), p(.52, s=(.94, 1.12, .94), b=(0, 19, 0), B=(0, 0, 8), A=(0, 0, 140), J=-34), p(.64, s=(1.5, .5, 1.5), b=(0, 0, -2), B=0, A=(0, 0, 40), J=-4), p(.73, s=(.84, 1.22, .84), b=(0, 2, -1), A=(0, 0, 70)), p(.83, s=(1.12, .88, 1.12), b=0), p(.92, s=(.97, 1.04, .97))]),
        escupe=(1.15, .56, [p(.2, s=(1.1, .9, 1.1), B=6, J=-6), p(.44, s=(1.18, 1.12, 1.18), b=(0, 0, 4), B=16, J=-4, H=10, A=(0, 0, 60)), p(.56, s=(.84, 1.02, 1.2), b=(0, 0, -5), B=-10, J=-54, H=4, A=(-30, 0, 40)), p(.68, s=(1.06, .96, .98), b=(0, 0, -3), J=-40), p(.84, s=(.98, 1.03, .98), J=-8)]),
        campanada=(1.4, .6, [*[p(.1 + .1 * i, B=(0, 0, _alt(i, 12)), b=(_alt(i, 1.4), .4, 0), A=(0, 0, 40 + _alt(i, 30)), J=-10) for i in range(4)], p(.52, s=(.9, 1.14, .9), b=(0, 4, 3), B=18, A=(0, 0, 130), J=-30), p(.6, s=(1.16, .86, 1.16), b=(0, 0, -5), B=-20, A=(60, 0, 20), J=-50), p(.72, s=(.97, 1.03, .97), b=(0, 0, -3), B=-8, J=-40), p(.9, s=1)]),
        salto=(1.05, .72, [p(.22, s=(1.24, .7, 1.24), H=6), p(.4, s=(.84, 1.24, .84), b=(0, 9, 0), B=26, J=-46, H=40, x={"tapa": (30, 0, 0), "foot_*": (30, 0, 0)}), p(.58, s=(.96, 1.06, .96), b=(0, 9, -3), B=-10, J=-54, H=54, x={"tapa": (40, 0, 0)}), p(.72, s=(1.3, .66, 1.3), b=(0, 0, -5), B=-8, J=-3, H=0, x={"tapa": (0, 0, 0)}), p(.84, s=(.93, 1.08, .93), b=(0, 0, -3)), p(.94, s=(1.03, .97, 1.03))]),
    ),
    R=dict(
        botecitos=(2.0, None, [p(.08 + .1 * i, s=((.9, 1.14, .9) if i % 2 else (1.12, .86, 1.12)), b=(0, 3 if i % 2 else 0, 0), B=(0, _alt(i // 2, 16), 0), A=(0, 0, 80 if i % 2 else 10), J=-14 * (i % 2)) for i in range(9)]),
        sacude=(1.8, None, [p(.14, s=(1.08, .9, 1.08)), *[p(.24 + .065 * i, B=(0, _alt(i, 14), _alt(i, 9)), s=(1, 1.03, 1), H=(0, _alt(i, -10), 0), A=(0, 0, 40 + _alt(i, 30)), J=-8) for i in range(8)], p(.86, s=(.97, 1.04, .97))]),
        burbuja=(2.4, None, [p(.2, s=(1.1, .9, 1.1)), p(.36, s=(1.18, 1.16, 1.18), J=-6), p(.46, s=(1.12, 1.12, 1.12)), p(.56, s=(1.26, 1.24, 1.26), J=-10), p(.62, s=(.9, .84, .9), J=-46), p(.72, s=(1.05, 1.06, 1.05), J=-10), p(.86, s=(.98, .98, .98))]),
        mira=(2.6, None, [p(.16, B=(0, 34, 0), s=(1.03, .97, 1.03), H=(6, 14, 0)), p(.34, B=(0, 38, 8), H=(6, 18, 6)), p(.5, B=(0, -34, 0), s=(.97, 1.04, .97), H=(6, -14, 0)), p(.68, B=(0, -38, -8), H=(6, -18, -6)), p(.84, B=(12, 0, 0), J=-30, H=10, A=(0, 0, 60))]),
        rie=(2.0, None, [p(.12, s=(1.04, .96, 1.04)), *[p(.22 + .085 * i, s=((.95, 1.07, .95) if i % 2 else (1.05, .93, 1.05)), B=(8, 0, _alt(i // 2, 7)), J=(-44 if i % 2 else -18), H=(14 if i % 2 else 4), A=(20, 0, 40 + _alt(i, 14))) for i in range(7)], p(.88, s=1, J=-6)]),
        duerme=(3.2, None, [p(.2, s=(1.06, .92, 1.06), B=(0, 0, 4), H=-6, A=(0, 0, -6)), p(.4, s=(1.1, .86, 1.1), B=(-6, 0, 9), H=-12, J=-4), p(.54, s=(1.05, .92, 1.05), B=(-8, 0, 11), H=-14, J=-12), p(.62, s=(.86, 1.22, .86), b=(0, 4, 0), B=(6, 0, 0), H=10, J=-34, A=(0, 0, 110)), p(.72, s=(1.1, .9, 1.1), b=0, B=(0, 20, 0)), p(.84, s=1, B=(0, -20, 0))]),
        sorpresa=(2.6, None, [p(.14, s=(1.05, .95, 1.05), x={"muelle.s": (1, .5, 1)}), p(.3, x={"muelle.s": (1, .4, 1)}, H=-10), p(.4, s=(.96, 1.06, .96), H=6, x={"muelle.s": (1, 1.5, 1), "clown": (0, 0, 14)}), p(.5, x={"muelle.s": (1, .85, 1), "clown": (0, 0, -16)}), p(.6, x={"muelle.s": (1, 1.2, 1), "clown": (0, 30, 12)}, J=-30), p(.7, x={"muelle.s": (1, .92, 1), "clown": (0, -30, -10)}, J=-10), p(.82, x={"muelle.s": (1, 1.06, 1), "clown": (0, 0, 6)}, s=1)]),
        columna=(2.8, None, [p(.14, x={"tot0": (0, 30, 0), "tot1": (0, -30, 0), "tot2": (0, 30, 0)}), p(.32, x={"tot0": (0, 90, 0), "tot1": (0, -90, 0), "tot2": (0, 90, 0)}, J=-10), p(.46, x={"tot0": (0, 90, 0), "tot1": (0, -90, 0), "tot2": (0, 90, 0)}, s=(1.03, .96, 1.03)), p(.66, x={"tot0": (0, 220, 0), "tot1": (0, -220, 0), "tot2": (0, 220, 0)}), p(.86, x={"tot0": (0, 360, 0), "tot1": (0, -360, 0), "tot2": (0, 360, 0)}, s=(.97, 1.04, .97), J=-30), p(1, x={"tot0": (0, 360, 0), "tot1": (0, -360, 0), "tot2": (0, 360, 0)})]),
    ),
    N=dict(
        gotea=(1.4, [p(0, s=(1.7, .03, 1.7)), p(.26, s=(1.5, .22, 1.5), B=(0, 40, 0)), p(.46, s=(.76, 1.36, .76), b=(0, 2, 0), J=-30, A=(0, 0, 110)), p(.6, s=(1.16, .84, 1.16), b=0, A=(0, 0, 20)), p(.74, s=(.94, 1.08, .94)), p(.88, s=(1.02, .98, 1.02), B=O3)]),
        brota=(1.4, [p(0, b="fondo", s=(.6, .6, .6), B=(0, 120, 0)), p(.34, b=(0, 3, 0), s=(.86, 1.24, .86), B=(0, 30, 0), J=-20), p(.48, b=0, s=(1.2, .78, 1.2), B=O3), p(.62, s=(.93, 1.1, .93), A=(0, 0, 90), J=-40), p(.78, s=(1.04, .97, 1.04)), p(.9, s=1)]),
        cae=(1.2, [p(0, b="cielo", s=(.9, 1.16, .9), B=(0, 0, 10)), p(.36, b=(0, 7, 0), s=(.86, 1.24, .86), J=-30, A=(0, 0, 130)), p(.45, b=0, s=(1.5, .46, 1.5), B=0, J=-4), p(.57, b=(0, 4, 0), s=(.82, 1.26, .82)), p(.7, b=0, s=(1.14, .84, 1.14)), p(.84, s=(.97, 1.04, .97))]),
        monta=(1.5, [p(0, s=.02, B=(0, 540, 0)), p(.4, s=(1, .7, 1), B=(0, 90, 0), b=(0, 6, 0), H=60, J=-40), p(.56, s=(1.12, .86, 1.12), B=(0, 0, 0), b=0, H=-6, J=0), p(.68, s=(.95, 1.07, .95), H=30, J=-34), p(.8, s=(1.02, .98, 1.02), H=-4, J=0), p(.9, s=1, H=0)]),
    ),
    M=dict(
        charco=(.95, [p(.16, s=(.8, 1.3, .8), J=-40, A=(0, 0, 90)), p(.44, s=(1.5, .3, 1.5), J=-10, B=(0, 20, 0)), p(.54, s=(1.36, .42, 1.36)), p(.76, s=(1.7, .14, 1.7), B=(0, 40, 0)), p(1, s=(1.9, .05, 1.9), B=(0, 44, 0))]),
        estalla=(.95, [p(.14, s=1.12, J=-10), p(.24, s=.95), p(.36, s=1.26, J=-20, A=(0, 0, 80)), p(.46, s=1.04), p(.62, s=(1.56, 1.5, 1.56), b=(0, 2, 0), J=-54, A=(0, 0, 130), H=40), p(.74, s=.3, B=(0, 90, 0)), p(1, s=.02, B=(0, 200, 0))]),
        vuelca=(.95, [p(.14, B=(0, 0, 12), J=-30, A=(0, 0, 60)), p(.3, B=(0, 0, -16), A=(0, 0, 90)), p(.62, B=(0, 0, 88), b="tumbado", A=(0, 0, 40), J=-20), p(.72, B=(0, 0, 78), b="tumbado"), p(.84, B=(0, 0, 92), b="tumbado"), p(1, B=(0, 0, 89), b="tumbado", J=-24, H=(12, 0, 0), A=(0, 0, 30))]),
        de_espaldas=(.95, [p(.14, B=-10, J=-30), p(.32, B=16, A=(0, 0, 90), J=-44), p(.62, B=88, b="tumbado_atras", A=(0, 0, 70), H=30), p(.72, B=78, b="tumbado_atras", H=10), p(1, B=89, b="tumbado_atras", A=(0, 0, 80), J=-30, H=24)]),
        desmonta=(1.0, [p(.14, B=(0, 0, 8), H=20, J=-30), p(.3, B=(0, 0, -8), H=(0, 0, 10), s=(1.06, .92, 1.06)), p(.54, s=(1.12, .6, 1.12), H=(40, 30, 40), Hp=(6, 4, -4), x={"tot0": (0, 40, 30), "tot1": (0, -50, -30), "tot2": (20, 60, 20), "tapa": (60, 0, 40)}, A=(0, 0, 110)), p(.8, s=(1.2, .36, 1.2), H=(80, 60, 80), Hp=(10, -2, -6), x={"tot0": (0, 60, 50), "tot1": (0, -70, -60), "tot2": (40, 80, 50), "tapa": (100, 0, 70)}, A=(0, 0, 60)), p(1, s=(1.2, .3, 1.2), H=(84, 66, 86), Hp=(11, -3, -6))]),
    ),
    H=[(.4, None, [p(.25, s=(1.14, .84, 1.14), B=(10, 8, 8), b=(0, 0, 3), J=-30, A=(0, 0, 50)), p(.6, s=(.96, 1.05, .96))]), (.4, None, [p(.25, s=(.9, 1.12, .9), B=(12, -10, -8), b=(0, 0, 3), J=-34, A=(0, 0, 60)), p(.6, s=(1.04, .96, 1.04))])],
)


# =============================================================== TENTÁCULOS: f(brazo, tramo, delante) da su rotación
def T(m):
    n, seg = 1 + max(int(b[1:].split("_")[0]) for b in m.bones if b[0] == "t" and "_" in b), 3
    yaw = [m.bones[f"t{i}_0"]["rot"][1] for i in range(n)]
    frente = [math.cos(math.radians(y)) for y in yaw]  # 1 = delante
    alante = sorted(range(n), key=lambda i: -frente[i])
    todo = lambda f: {f"t{i}_{j}": f(i, j) for i in range(n) for j in range(seg)}
    dos = set(alante[:2 if n > 4 else 1])
    nada = todo(lambda i, j: O)
    alza = lambda a, b, resto=0: todo(lambda i, j: ((a, b * .6, b)[j], 0, 0) if i in dos else ((resto, 0, 0)[j], 0, 0))
    abre = lambda a, b, c: todo(lambda i, j: ((a, b, c)[j], 0, 0))
    ola = lambda a, f: todo(lambda i, j: (a * math.sin(f + 2 * math.pi * i / n - .7 * j), .4 * a * math.cos(f + 2 * math.pi * i / n), 0))
    tuerce = lambda a, x=0: todo(lambda i, j: (x, a * (1 if j == 0 else .5), 0))
    return dict(
        G=dict(
            latigo=(.95, .56, [p(.22, B=(6, 0, 0), b=(0, 1, 2), x=alza(30, 10)), p(.42, B=(14, 0, 0), b=(0, 2, 4), H=8, J=-20, x=alza(66, 34, -6)), p(.56, B=(-14, 0, 0), b=(0, -1, -6), H=-6, J=-34, x=alza(-6, -26, 4)), p(.68, B=(-12, 0, 0), b=(0, -1, -5), x=alza(-10, -30, 4)), p(.86, x=nada)]),
            abrazo=(1.05, .58, [p(.22, b=(0, 1.5, 2), x=abre(24, 14, 10)), p(.44, b=(0, 3, 3), B=12, J=-30, x=abre(44, 26, 20)), p(.58, b=(0, -1, -6), B=-12, J=-44, x=abre(-14, -34, -40)), p(.7, b=(0, -.6, -5), B=-8, x=abre(-10, -30, -36)), p(.88, x=nada)]),
            barrido=(1.05, .56, [p(.2, B=(0, 40, 0), x=tuerce(16, 6)), p(.4, B=(0, 60, 4), b=(0, 1, 2), x=tuerce(26, 14)), p(.56, B=(0, -60, -4), b=(0, 0, -5), J=-30, x=tuerce(-28, 16)), p(.72, B=(0, -76, 0), b=(0, 0, -3), x=tuerce(-16, 8)), p(.9, B=(0, -8, 0), x=nada)]),
        ),
        E=dict(
            helice=(1.35, .52, [p(.18, B=(0, 60, 0), b=(0, -1, 0), x=tuerce(20)), p(.34, B=(0, -110, 0), b=(0, 2, 0), x=tuerce(-30, 22)), p(.52, B=(0, -340, 0), b=(0, 3, 0), J=-36, x=tuerce(-34, 30)), p(.7, B=(0, -600, 0), b=(0, 2, 0), x=tuerce(-28, 24)), p(.86, B=(0, -716, 6), b=0, x=tuerce(10)), p(.94, B=(0, -720, -4), x=nada), p(1, B=(0, -720, 0))]),
            machaca=(1.5, .64, [p(.16, b=(0, -1, 0), x=abre(-6, 8, 6)), p(.36, b=(0, 4, 2), B=12, H=10, J=-30, x=alza(70, 30, -8)), p(.54, b=(0, 6, 3), B=18, H=14, J=-46, x=alza(88, 40, -10)), p(.64, b=(0, -2, -5), B=-16, H=-6, J=-20, x=alza(-10, -24, 10)), p(.78, b=(0, -1.6, -4), B=-13, x=alza(-12, -26, 8)), p(.93, x=nada)]),
            conjura=(1.4, .62, [p(.18, b=(0, 1, 0), x=ola(16, 0)), p(.34, b=(0, 3, 1), x=ola(22, 2)), p(.5, b=(0, 5, 3), B=14, s=(.94, 1.06, .94), J=-14, x=abre(36, 22, 18)), p(.62, b=(0, 1, -5), B=-12, s=(1.1, .94, 1.1), J=-50, x=abre(-4, -30, -30)), p(.76, b=(0, 1, -4), s=1, J=-40, x=abre(4, -10, -10)), p(.92, x=nada)]),
        ),
        R=dict(
            ola=(2.8, None, [*[p(.1 + .1 * i, b=(0, .6 * S(i / 4), 0), B=(0, _alt(i // 2, 8), 0), x=ola(26, i * 1.57)) for i in range(8)], p(.93, x=nada)]),
            saluda=(2.4, None, [p(.16, b=(0, .6, 0), B=(6, 14, 0), x=alza(70, 20)), *[p(.28 + .1 * i, B=(6, 14, 0), H=(4, _alt(i, 10), 0), J=-16, x=todo(lambda a, j, i=i: ((70, 24, 10)[j], 0, _alt(i, 22) * j) if a in dos else O)) for i in range(5)], p(.88, x=nada)]),
            infla=(2.4, None, [p(.2, s=(.94, .96, .94), x=abre(-8, 6, 8)), p(.42, s=(1.12, 1.1, 1.12), b=(0, 2, 0), H=10, J=-30, x=abre(20, 8, 4)), p(.56, s=(1.16, 1.14, 1.16), b=(0, 2.4, 0), H=12, J=-40, x=abre(24, 10, 4)), p(.68, s=(.92, .9, .92), b=(0, -.6, 0), x=abre(-10, 8, 10)), p(.84, s=(1.02, 1.02, 1.02), x=nada)]),
            otea=(2.6, None, [p(.16, B=(0, 40, 0), b=(0, 2, 0), x=tuerce(-10)), p(.34, B=(0, 60, 6), b=(0, 3, 0), H=(6, 14)), p(.54, B=(0, -50, 0), b=(0, 3, 0), x=tuerce(10)), p(.7, B=(0, -60, -6), H=(6, -14), b=(0, 3, 0)), p(.88, B=O3, b=0, x=nada)]),
        ),
        N=dict(
            surge=(1.7, [p(0, b="fondo", x=abre(50, 30, 10)), p(.26, b="medio", x=abre(60, 10, -20)), p(.46, b=(0, -4, 0), x=abre(30, -10, -20), J=-30), p(.62, b=(0, 3, 0), x=abre(-6, 8, 10), J=-46), p(.78, b=(0, -1, 0), x=abre(6, 0, 0)), p(.9, b=0, x=nada)]),
            abre=(1.5, [p(0, s=.02, B=(0, 360, 0), x=abre(-50, -30, -40)), p(.3, s=(1, 1, 1), B=(0, 120, 0), x=abre(-46, -30, -40)), p(.5, s=(1.06, 1.06, 1.06), B=(0, 10, 0), b=(0, 3, 0), x=abre(30, 16, 14), J=-40), p(.68, s=1, B=O3, b=(0, -1, 0), x=abre(-6, 0, 0)), p(.86, b=0, x=nada)]),
            cae=(1.3, [p(0, b="cielo", x=abre(40, 30, 30)), p(.4, b=(0, 6, 0), x=abre(44, 30, 30)), p(.5, b=(0, -4, 0), x=abre(20, -10, -14)), p(.66, b=(0, 2, 0), x=abre(-4, 4, 4), J=-40), p(.84, b=0, x=nada)]),
        ),
        M=dict(
            desploma=(1.0, [p(.18, b=(0, 4, 0), B=(10, 0, 10), J=-50, x=abre(40, 24, 20)), p(.36, b=(0, 1, 0), B=(0, 30, -10), x=ola(30, 0)), p(.64, b="suelo", B=(0, 60, 8), x=todo(lambda i, j: (-m.bones[f"t{i}_{j}"]["rot"][0] * (.9 if j else 1) + (4 if j == 0 else 0), _alt(i + j, 13), 0))), p(.72, b=(0, "bajo", 0), B=(0, 66, 10)), p(1, b="suelo", B=(0, 70, 12), J=-24, x=todo(lambda i, j: (-m.bones[f"t{i}_{j}"]["rot"][0] * (.9 if j else 1), _alt(i + j, 15), 0)))]),
            encoge=(1.0, [p(.2, b=(0, 3, 0), J=-40, x=abre(34, 20, 20)), p(.5, b=(0, 1, 0), B=(0, 120, 0), s=(.9, .9, .9), x=abre(-30, -30, -40)), p(.78, B=(0, 260, 0), s=(.5, .5, .5), x=abre(-50, -40, -50)), p(1, B=(0, 400, 0), s=.02, x=abre(-56, -44, -56))]),
        ),
        H=[(.42, None, [p(.25, b=(0, 1.4, 3), B=(12, 8, 10), J=-34, x=abre(14, 10, 10))]), (.42, None, [p(.25, b=(0, -1, 3), B=(-8, -10, -8), J=-26, x=abre(-10, -10, -12))])],
    )


# =============================================================== MÁQUINAS CON RUEDAS
RU = lambda g: {"wheel": g}
X = dict(
    G=dict(
        dispara=(1.0, .54, [p(.2, H=(6, 14, 0), B=(0, 0, 1)), p(.44, B=-3, H=(2, 0, 0), b=(0, -.4, 0)), p(.54, B=12, H=14, b=(0, .4, 4), Hp=(0, 0, 4), x=RU(40)), p(.64, B=-5, H=4, b=(0, 0, 3), Hp=(0, 0, 1)), p(.78, B=2, b=(0, 0, 1), x=RU(0))]),
        doble=(1.15, .64, [p(.16, H=(4, -20, 0)), p(.34, H=(2, -16, 0), B=-2), p(.42, B=(8, 0, 2), H=(12, -16, 0), b=(0, .2, 2.4), Hp=(0, 0, 3)), p(.52, B=-2, H=(2, 10, 0), Hp=0, b=(0, 0, 1)), p(.64, B=(11, 0, -2), H=(14, 10, 0), b=(0, .3, 4), Hp=(0, 0, 4), x=RU(40)), p(.76, B=-4, H=(2, 4, 0), Hp=0, b=(0, 0, 2)), p(.9, x=RU(0))]),
        catapulta=(1.35, .6, [p(.18, B=-3, H=-6), p(.42, B=-8, H=-14, b=(0, -.4, 2)), p(.52, B=-9, H=-16, b=(0, -.5, 2.4)), p(.6, B=14, H=10, b=(0, 1, -3), x=RU(-50)), p(.7, B=-8, H=-4, b=(0, 0, -1)), p(.8, B=4, H=2), p(.9, B=-2, x=RU(0))]),
        embiste=(.95, .56, [p(.2, b=(0, 0, 5), B=-5, x=RU(60)), p(.4, b=(0, 0, 8), B=-8, H=-6, x=RU(90)), p(.56, b=(0, 1, -10), B=10, H=8, x=RU(-90), A=(60, 0, 20)), p(.66, b=(0, 0, -5), B=-10, H=-10, x=RU(-180)), p(.8, b=(0, 0, -2), B=3, x=RU(-280)), p(1, x=RU(-360))]),
        caballito=(1.05, .58, [p(.18, b=(0, 0, 4), B=-6, x=RU(90)), p(.4, b=(0, 3, 3), B=30, H=-10, x=RU(-60)), p(.5, b=(0, 4, 0), B=34, H=-12, x=RU(-160), J=-30), p(.58, b=(0, 0, -7), B=-9, H=10, x=RU(-260)), p(.7, b=(0, .8, -5), B=4, x=RU(-310)), p(.84, B=-2, b=(0, 0, -2), x=RU(-350)), p(1, x=RU(-360))]),
        brazo=(.95, .56, [p(.22, B=(0, -16, 0), Ar=(60, 0, 40), Al=(20, 0, -20), H=(0, 12)), p(.42, B=(6, -26, 4), Ar=(130, 0, 40), Al=(30, 0, -30), H=(0, 20)), p(.56, b=(0, 0, -6), B=(-8, 24, -4), Ar=(60, 20, -10), Al=(-20, 0, -40), H=(4, -20), x=RU(-100)), p(.7, b=(0, 0, -4), B=(-6, 30, 0), Ar=(30, 30, -10)), p(.88, B=(0, 6, 0), x=RU(0))]),
    ),
    E=dict(
        acelera=(1.4, .62, [*[p(.06 + .06 * i, b=(_alt(i, .5), .2, 3), B=(-3, 0, _alt(i, 3)), H=(0, _alt(i, 6), 0), x=RU(-120 * (i + 1))) for i in range(5)], p(.42, b=(0, 1, 2), B=12, H=-6, x=RU(-800)), p(.62, b=(0, 0, -11), B=-3, H=4, x=RU(-1300)), p(.7, b=(0, 1.6, -6), B=-16, H=-14, x=RU(-1340)), p(.84, b=(0, 0, -2), B=(4, 0, 4), x=RU(-1400)), p(1, x=RU(-1440))]),
        trompo=(1.4, .54, [p(.16, B=(0, 40, 4), x=RU(-120)), p(.32, B=(0, -110, -6), b=(0, .4, -1), H=(0, 60, 0), x=RU(-400)), p(.54, B=(0, -400, -7), b=(0, .4, -2), H=(0, 100, 0), A=(0, 0, 70), x=RU(-800)), p(.74, B=(0, -700, -5), H=(0, 40, 0), A=(0, 0, 60), x=RU(-1200)), p(.86, B=(0, -726, 6), x=RU(-1400)), p(.94, B=(0, -718, -3)), p(1, B=(0, -720, 0), x=RU(-1440))]),
        bandazos=(1.4, .6, [p(.12, b=(0, 0, 4), B=(-4, 14, 4), x=RU(60)), p(.26, b=(2.4, .4, 1), B=(2, -16, -8), x=RU(-160)), p(.4, b=(-2.4, .4, -2), B=(2, 16, 8), x=RU(-420)), p(.52, b=(1, 1, -5), B=(8, -6, -4), x=RU(-640)), p(.61, b=(0, 0, -11), B=(-6, 0, 0), H=10, x=RU(-820)), p(.7, b=(0, 1.4, -6), B=(-12, 0, 4), H=-10, x=RU(-880)), p(.86, b=(0, 0, -2), B=(3, 0, -3), x=RU(-1000)), p(1, x=RU(-1080))]),
    ),
    R=dict(
        motor=(2.0, None, [*[p(.08 + .07 * i, b=(0, _alt(i, .4), 0), B=(_alt(i, 1.6), 0, _alt(i // 2, 2.4)), H=(_alt(i, 3), 0, 0), J=-4 * (i % 2)) for i in range(7)], p(.6, B=8, b=(0, .8, 2), H=-6, J=-30, x=RU(-120)), p(.72, B=-5, b=(0, 0, 0), H=4), p(.84, B=2, x=RU(0))]),
        otea=(2.8, None, [p(.16, H=(4, 60, 0), B=(0, 4, 0)), p(.3, H=(-4, 76, 0), B=(0, 6, 0)), p(.5, H=(4, -60, 0), B=(0, -4, 0)), p(.66, H=(-4, -76, 0), B=(0, -6, 0)), p(.82, H=(14, 0, 0), B=2), p(.9, H=(-3, 0, 0))]),
        balanceo=(2.4, None, [p(.1 + .1 * i, B=(_alt(i // 2, 3), 0, _alt(i, 7)), b=(_alt(i, -.8), .4, 0), H=(4, _alt(i // 2, 14), _alt(i, -9)), A=(30, 0, 30 + _alt(i, 26)), J=-14 * (i % 2)) for i in range(8)]),
        silbato=(2.2, None, [p(.14, B=-3, s=(1.03, .95, 1.03)), p(.28, B=5, s=(.96, 1.08, .96), H=(8, 0, 0), Hp=(0, 1.6, 0), J=-40), p(.4, s=(1.02, .97, 1.02), Hp=0), p(.52, B=5, s=(.96, 1.08, .96), H=(8, 0, 0), Hp=(0, 1.6, 0), J=-40), p(.7, s=(.97, 1.06, .97), Hp=(0, 1.2, 0), J=-34), p(.86, s=1, Hp=0)]),
        giro=(2.4, None, [p(.14, B=(0, 30, 3), H=(0, -20, 0)), p(.4, B=(0, -170, -5), H=(0, 30, 0), x=RU(-240)), p(.66, B=(0, -352, -5), H=(0, 20, 0), x=RU(-600)), p(.8, B=(0, -364, 4), H=O3, x=RU(-700)), p(1, B=(0, -360, 0), x=RU(-720))]),
    ),
    N=dict(
        llega=(1.4, [p(0, b=(0, 0, 60), s=.02, x=RU(900)), p(.1, b=(0, 0, 50), s=1, x=RU(760)), p(.46, b=(0, 0, 3), B=2, x=RU(60)), p(.56, b=(0, .6, -2), B=-13, H=-10, x=RU(0)), p(.7, b=(0, 0, 0), B=5, H=4), p(.84, B=-2)]),
        monta=(1.6, [p(0, b=(0, 30, 0), s=(.4, .4, .4), H=(0, 300, 0), Hp=(0, 30, 0)), p(.3, b=(0, 9, 0), s=1, H=(0, 180, 0), Hp=(0, 16, 0)), p(.42, b=(0, -.6, 0), B=(0, 0, 4), H=(0, 120, 0), Hp=(0, 12, 0)), p(.58, b=0, B=O3, H=(0, 0, 0), Hp=(0, -.8, 0)), p(.68, Hp=0, H=(0, 16, 0)), p(.84, H=(0, -12, 0), B=(0, 0, 0))]),
        desentierra=(1.5, [p(0, b="fondo", B=40, x=RU(700)), p(.34, b=(0, -4, 0), B=34, x=RU(260), J=-20), p(.52, b=(0, 3, 0), B=14, x=RU(60)), p(.64, b=0, B=-8, H=-6, x=RU(0)), p(.78, B=4, H=4), p(.9, B=-1)]),
        cae=(1.2, [p(0, b="cielo", B=(10, 0, 8)), p(.38, b=(0, 5, 0), B=(6, 0, 4)), p(.46, b=(0, -1, 0), B=(-3, 0, 0), s=(1.08, .86, 1.08), H=-10), p(.6, b=(0, 2, 0), B=(3, 0, -4), s=1, H=6), p(.74, b=0, B=O3), p(.88, B=(0, 0, 1.5))]),
    ),
    M=dict(
        descuajaringa=(1.0, [p(.14, b=(0, 4, 0), B=(-10, 0, 14), H=(20, 30, 0)), p(.34, b=0, B=(8, 0, -14), H=(10, 50, 20), Hp=(0, 5, 0)), p(.6, b="chasis", B=(3, 0, 8), H=(-30, 80, 50), Hp=(8, 2, -6), x={"ruedas": 50}), p(.7, b="chasis", B=(-2, 0, 4), Hp=(9, -1, -7)), p(1, b="chasis", B=(2, 0, 7), H=(-40, 90, 70), Hp=(10, -3, -8), x={"ruedas": 74}, A=(20, 0, 60))]),
        vuelca=(1.0, [p(.18, B=(0, 20, 16), b=(0, 1, 0)), p(.36, B=(0, 40, 44), b=(0, 3, 0), H=(0, 0, -20)), p(.64, B=(0, 60, 92), b="tumbado", H=(0, 0, 10), x=RU(-150)), p(.74, B=(0, 60, 82), b="tumbado", x=RU(-220)), p(1, B=(0, 62, 89), b="tumbado", H=(0, 20, 14), x=RU(-360), A=(0, 0, 40))]),
        revienta=(1.0, [*[p(.06 + .06 * i, b=(_alt(i, .7), .3 * i, 0), B=(0, 0, _alt(i, 4)), s=1 + .02 * i) for i in range(6)], p(.48, s=1.2, b=(0, 2, 0), H=20), p(.62, s=1.45, b=(0, 4, 0), Hp=(0, 14, 0), H=(40, 90, 0)), p(.76, s=.3), p(1, s=.02)]),
    ),
    H=[(.4, None, [p(.25, B=(8, 6, 8), b=(0, .6, 2), H=(8, 24, 0), J=-20)]), (.4, None, [p(.25, B=(-6, -6, -8), b=(0, .4, 2), H=(-8, -26, 6), J=-20)])],
)

CUERPOS = dict(cuadrupedos=(Q, bucles_q), balancin=(Q, bucles_x), dinosaurios=(D, bucles_d), voladores=(V, bucles_x), insectos=(I, bucles_x), serpientes=(Z, bucles_x), gelatinas=(B, bucles_x), tentaculos=(T, bucles_x), maquinas=(X, bucles_x))


def _mide(m, poses, clase):
    """«suelo», «lado», «fondo»... pasan a unidades de este mob, y las ruedas y los grupos, a sus huesos."""
    L, (w, h, l) = m.A["leg"], m.A["torso"][:3]
    esc = m.A.get("esc") or max(.55, min(1.3, L / 14))
    todo = [c for b in m.bones.values() for c in b["cubes"]]
    top = max(c["t"][1] for c in todo)
    cy = m.bones["body"]["pivot"][1]
    if clase == "gelatinas":
        tronco = m.bones["body"]["cubes"] or todo
        medio, atras = max(c["t"][0] for c in tronco), max(c["t"][2] for c in tronco)
    else:
        medio = atras = w / 2
    base = min((c["f"][1] for c in m.bones["body"]["cubes"]), default=cy)
    dato = dict(fondo=-(top + 8), hondo=-(top + 4), medio=-top * .5 if clase != "voladores" else -L * .45, cielo=95, suelo=-(base - .6), bajo=-(base - .6) * (.86 if clase == "voladores" else .8),
                lado=-(cy - w / 2 - .4), panza=-(base - .5), espalda=-(cy - (top_c(m) - cy)), hundido=-cy * .7, tumbado=medio - cy, tumbado_atras=atras - cy, chasis=-max(0, base - 2))
    num = lambda v: dato[v] / esc if isinstance(v, str) else v
    out = []
    for t, q, pose in poses:
        n = {}
        for k, v in pose.items():
            if k == "wheel":
                n.update({b: (v[0], 0, 0) for b in m.bones if b.startswith("wheel")})
            elif k == "ruedas":
                n.update({b: (0, 0, (v[0] if i % 2 else -v[0])) for i, b in enumerate(b for b in m.bones if b.startswith("wheel"))})
            elif k == "body.p":
                n[k] = tuple(num(u) for u in v)
            else:
                n[k] = v
        for k in [k for k in n if k in ("arm_*", "claw_*") and k[:-1] + "l" not in m.bones and k[:-1] + "r" in m.bones]:
            n[k[:-1] + "r"] = n.pop(k)  # el que solo tiene un brazo
        out.append((t, q, n))
    return out


def top_c(m):
    return max((c["t"][1] for c in m.bones["body"]["cubes"]), default=m.bones["body"]["pivot"][1])


CUERPO = {"body", "head", "neck", "jaw", "tail1", "tail2", "tail3", "abdomen"}


def bestia(m, clase, porte, andares, golpes, especial, gesto, entra, muere, ritmo=1.0, fuerza=1.0):
    k = Caracter(m, ritmo, fuerza)
    rep, bucles = CUERPOS[clase]
    rep = rep(m) if callable(rep) else rep
    viejas, tocaban = recuerda(m)
    bucles(m, k, viejas, porte, andares)
    propios = {b for b in m.bones if b in CUERPO or b.startswith(("leg", "shin", "neck", "seg", "t0", "t1", "t2", "t3", "t4", "t5", "t6", "t7", "wing", "fin", "arm_", "claw", "foot", "wheel"))} - {"tail3"}
    if clase not in ("cuadrupedos", "dinosaurios"):  # sin patas de las que tirar, manda el tamaño del cuerpo
        m.A["esc"] = max(.6, min(1.5, max(m.A["torso"][:3]) / 16))
    vuela = any(b.startswith(("wing2", "fin_", "oar")) for b in m.bones) or m.id == "libro_maldito"

    def hace(nombre, accion, **o):
        T0, g, poses = accion
        actua(m, k, nombre, (T0, g, _mide(m, poses, clase)), **o)
        a = m.anims[nombre]
        if vuela and nombre not in ("death", "spawn", "hurt"):
            for (h, c), ks in aletea(m, viejas, nombre, a.length):
                if (h, c) not in a.poses:
                    a.keys(h, c, *ks)

    elige = lambda t, n: espejo(t[n[1:]]) if n[0] == "-" else t[n]
    g1, g2 = golpes.split()
    hace("attack", elige(rep["G"], g1))
    m.info["attack2"] = dict(m.info["attack"])
    hace("attack2", elige(rep["G"], g2))
    hace("special", elige(rep["E"], especial))
    hace("idle2", elige(rep["R"], gesto))
    hace("hurt", k.r.choice(rep["H"]), ritmo=1)
    T0, poses = rep["N"][entra]
    hace("spawn", (T0, None, poses), libre=True)
    T0, poses = elige(rep["M"], muere) if muere[0] != "-" else rep["M"][muere[1:]]
    hace("death", (T0, None, poses), hold=True, ritmo=1)
    giran = hereda(m, viejas, tocaban, propios)
    L0, reposo = viejas["idle"]
    for n in ("idle2", "spawn", "hurt"):  # hélices y anillos no se paran nunca
        a = m.anims[n]
        for h in giran:
            if (h, "rotation") not in a.tracks() and not h.startswith("wheel"):
                fin = reposo[(h, "rotation")][-1][1]
                a.keys(h, "rotation", (0, O), (a.length, tuple((360 * max(1, round(abs(u) * a.length / L0 / 360)) * math.copysign(1, u) if u else 0) for u in fin)))
    for n in m.anims:
        cuelga(m, n)
