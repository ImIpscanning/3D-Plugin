"""Mobs 261 a 270: la familia del End."""
import math

from bodies import *
from core import Mat
from creatures import blob, flyer, orbiters, quadruped
from roster import mob

OBS = Mat("stone", "#2a2140")
VOID = Mat("skin", "#191526")
PLATE = Mat("bone", "#e6e3b4")  # placas de piedra del End
PURPUR = Mat("stone", "#a673ad")
CHORUS = Mat("wood", "#7d5590")
BLOOM = Mat("feather", "#e9d5f5", "#c58ae0")
CRYSTAL = Mat("gem", "#c07bff")
MAG = glow("#e65cff")
ROD = glow("#fff2ff")
ROBE = cloth("#33235c", "#e6d27a")


def shard(m, b, x, y, z, w, h, mat=CRYSTAL):
    """Cristal con punta."""
    m.cbox(b, x, y, z, w, h, w, mat)
    m.cbox(b, x, y + h, z, w * .6, h * .4, w * .6, tone(mat, .2))
    m.cbox(b, x, y + h * 1.4, z, w * .3, h * .2, w * .3, MAG)


def elytra(m, mat, trim, ln=22):
    """Dos alas largas de placas, plegadas a la espalda."""
    y, z = m.A["back"]
    for s, sx in SIDES:
        b = m.bone("wing_" + s, "torso", (sx * 2.4, y, z + .6), (-16, 0, sx * 20))
        for i in range(4):
            w, h = 3.2, ln - abs(i - 1) * 3.4
            m.cbox(b, sx * (2 + i * 2.7), y + 1 - h - i * .8, z + 1.4 + i % 2 * .5, w, h, 1, tone(mat, .1 * (i % 2)))
            m.cbox(b, sx * (2 + i * 2.7), y - h - i * .8, z + 1.4 + i % 2 * .5, w * .7, 2.4, 1.3, trim)
        m.cbox(b, sx * 5.6, y - .4, z + 1.6, 11.6, 2.4, 2, trim)


@mob("centinela_end", "Centinela del End", "end", 1.75, 80, 10, .29, particle="PORTAL")
def _(m):
    man(m, VOID, "stab", "charge", face=False, leg=17, lw=4.6, torso=(14, 15, 8), head=(9.4, 10, 9), arm=18, aw=4.6, chest=PLATE, sleeve=VOID, pants=VOID, shin=PLATE, boots=OBS, gloves=OBS, pads=PLATE, bracer=PLATE, belt=OBS, buckle=MAG, skirt=cloth("#4a2f78", "#e65cff"))
    head_box(m, VOID)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        fc(m, sx * 2.5, 4.4, 3.4, 1.5, MAG, 1.2)
        hd(m, sx * (w / 2 + .5), 1, .4, 1.6, h - 1, d + .6, PLATE)
        hd(m, sx * 2.8, h - 3.4, -d / 2 - .6, 4, 1.4, 1.6, PLATE)
        for i in range(3):
            hd(m, sx * (4.6 + i * 1.5), h - 1 + i * 2.6, 1 + i, 2.4 - i * .4, 4, 2.4 - i * .4, tone(PLATE, -.12 * i))
        ts(m, sx * 10.6, 17, 0, 2.4, 6, 2.4, ROD)
    hd(m, 0, h - .8, .4, w + 1.8, 2.6, d + 1.6, PLATE)
    for i in range(4):
        hd(m, 0, h + 1.4, -3.4 + i * 2.6, 1.6, 5 - abs(i - 1), 2.4, CRYSTAL)
    fc(m, 0, 0, 5, 3, PLATE, 1.6)
    ch(m, 0, 6, 4, 4, OBS, 1.4)
    ch(m, 0, 7, 2, 2, MAG, 2)
    for i in range(3):
        ch(m, 0, 1 + i * 1.6, 9 - i, .8, tone(PLATE, -.35), 1.2)
    back(m, "cape", cloth("#33235c", "#e65cff"))
    held(m, "halberd", mat=CRYSTAL, mat2=OBS, n=1.15)
    held(m, "towershield", "l", mat=OBS, mat2=PLATE, n=.85)
    done(m)


@mob("acechador_end", "Acechador Cuadrumano", "end", 1.75, 64, 10, .34, particle="REVERSE_PORTAL", effect="blink")
def _(m):
    s = Mat("skin", "#2c2247")
    man(m, s, "claw", "leap", face=False, leg=24, lw=3.4, torso=(11, 17, 6.5), head=(9, 9, 9), arm=25, aw=3, claws=True, hunch=8, head_fwd=2, belt=None)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, 3.4, 0, w, h - 3.4, d, s)
    hd(m, 0, h - .4, .6, w * .7, 1.4, d * .7, tone(s, .12))
    fc(m, 0, 2, w - 1.4, 2.4, MAG, .8)
    for i in range(5):
        fc(m, (i - 2) * 1.7, 2.3, .9, 1.7, TOOTH, 1.4)
    for sx in (1, -1):
        fc(m, sx * 2.5, 4.8, 3.2, 1.3, MAG, 1.2)
        fc(m, sx * 1.4, 7, 1.4, .9, MAG, 1.2)
        # mandíbula partida en dos
        q = m.bone("quijada_" + ("r" if sx > 0 else "l"), "head", (sx * 3.6, y + 3, z), (0, 0, sx * 8))
        m.cbox(q, sx * 2.4, y - 1, z - .6, 4.4, 3.4, d - .6, s)
        m.cbox(q, sx * 2.4, y + 1.6, z - d / 2 - .4, .9, 2, .9, TOOTH)
        for i in range(3):
            hd(m, sx * (2 + i * 1.2), h + i * 2, 2 + i * 1.6, 1.8 - i * .3, 3, 1.8 - i * .3, OBS)
    for i in range(4):
        ts(m, 0, 3 + i * 3.6, 4, 2, 2.2, 2.4, CRYSTAL)
        ch(m, 0, 2.4 + i * 2.6, 7 - abs(i - 2), 1, tone(s, .22), .8)
        for sx in (1, -1):
            ch(m, sx * 3.4, 2 + i * 2.7, 3, 1.3, tone(PLATE, -.1), 1.4)
    ch(m, 0, 12.4, 3, 3, MAG, 1.6)
    for s_, sx in SIDES:  # placas y grietas de luz en brazos y piernas
        arm(m, s_, 6, 4, 6, tone(PLATE, -.1))
        arm(m, s_, 2, 3.7, 1.2, MAG)
        px, py, _z = m.bones["shin_" + s_]["pivot"]
        m.cbox("shin_" + s_, px, py - 3, -.2, 4.4, 3.6, 4.4, tone(PLATE, -.1))
        m.cbox("shin_" + s_, px, py - 6, 0, 3.9, 1, 3.9, MAG)
    y0 = m.A["y0"]
    for s_, sx in SIDES:
        b = m.bone("arm2_" + s_, "torso", (sx * 5, y0 + 9, 0), (22, 0, sx * 34))
        m.cbox(b, sx * 6, y0 - 3, 0, 2.8, 13, 2.8, s)
        c = m.bone("mano2_" + s_, b, (sx * 6, y0 - 3, 0), (52, 0, 0))
        m.cbox(c, sx * 6, y0 - 14, 0, 2.4, 11, 2.4, tone(s, .06))
        for i in range(3):
            m.cbox(c, sx * 6 + (i - 1) * 1.1, y0 - 17, -.4, .8, 3.4, .8, TOOTH)
        m.cbox(c, sx * 6, y0 - 5, 0, 3.2, 1.4, 3.2, MAG)
    done(m)
    for s_, sx in SIDES:
        wag(m, "arm2_" + s_, (9, 0, sx * 6), .35)
        wag(m, "quijada_" + s_, (0, 0, sx * 7), .1)
        for an, T in (("attack", m.anims["attack"].length), ("special", m.anims["special"].length)):
            m.anims[an].keys("arm2_" + s_, "rotation", (0, (0, 0, 0)), (T * .35, (-30, 0, sx * 40)), (T * .62, (76, 0, -sx * 18)), (T, (0, 0, 0)))
            m.anims[an].keys("quijada_" + s_, "rotation", (0, (0, 0, 0)), (T * .5, (0, 0, sx * 34)), (T, (0, 0, 0)))
    # se deshace en el aire y reaparece justo antes del golpe
    T = m.anims["special"].length
    m.anims["special"].keys("hips", "scale", (0, (1, 1, 1)), (T * .3, (1.05, .9, 1.05)), (T * .48, (.06, 1.1, .06)), (T * .56, (.06, 1.1, .06)), (T * .7, (1, 1, 1)), (T, (1, 1, 1)))


@mob("golem_purpur", "Gólem de Purpur", "end", 2.3, 170, 14, .22, projectile="PURPUR_BLOCK", particle="END_ROD")
def _(m):
    p, q = PURPUR, tone(PURPUR, .16)
    humanoid(m, p, leg=11, lw=7.4, torso=(22, 17, 13), head=(10, 9, 10), arm=20, aw=8, hunch=10, head_fwd=3, belt=None, sleeve=p, pants=p, shin=PLATE, boots=OBS, gloves=PLATE)
    m._atk = ("smash", "slam")
    head_box(m, q)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, h - 1, 0, w + 2, 2.4, d + 2, PLATE)
    fc(m, 0, 2.6, 8.4, 3, OBS, 1)
    for sx in (1, -1):
        fc(m, sx * 2.2, 3, 2.4, 2, MAG, 1.6)
        ts(m, sx * 7, 1, -5.4, 5, 5, 4, q)
        ts(m, sx * 7.4, 12, 1, 8.4, 6.4, 14, PLATE)
        for i in range(2):  # varas del End en los hombros
            ts(m, sx * (6 + i * 5), 18, 3 - i * 3, 3, 1.4, 3, PLATE)
            ts(m, sx * (6 + i * 5), 19, 3 - i * 3, 1.4, 9 - i * 2, 1.4, ROD)
    # núcleo de cristal dentro de un marco
    ch(m, 0, 3, 11, 11, OBS, 1.4)
    ch(m, 0, 5, 7, 7, CRYSTAL, 2.2)
    ch(m, 0, 6.8, 3.4, 3.4, MAG, 3)
    for sx in (1, -1):
        ch(m, sx * 5.4, 2.4, 1.8, 12, PLATE, 2.4)
    for i in range(3):
        ts(m, (i - 1) * 6, 16, 5, 4, 3 + i % 2 * 2, 4, q)
    for s, sx in SIDES:
        arm(m, s, 5.4, 10, 3, PLATE)
        arm(m, s, -4.6, 10.6, 6.4, q)
        arm(m, s, -2.2, 11, 1.4, MAG)
        x, ay, *_r = m.A["shoulder_" + s]
        m.cbox("arm_" + s, x, ay - 6, 0, 9.4, 2, 9.4, OBS)
    done(m, heavy=True)


@mob("bestia_chorus", "Bestia de Chorus", "end", 2.1, 120, 12, .27, projectile="CHORUS_FRUIT", particle="WITCH")
def _(m):
    f = Mat("skin", "#5b3d72")
    quadruped(m, f, (16, 14, 26), 11, 6, (6, 2), (12, 10, 11), (9, 6, 7), tail="thin", attack="gore", special="stomp", fat=2, under=Mat("skin", "#c9a6d6"), feet=OBS, snout_mat=tone(f, .18), swing=26)
    side_eyes(m, MAG, y=.5, sz=1.1)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):  # cuernos de rama de chorus
        for i, (x, dy, a, b) in enumerate(((5, h - 2, 5, 3), (8, h - .4, 3, 6), (10.4, h + 3.6, 5, 3), (6.6, h + 4, 3, 4))):
            hd(m, sx * x, dy, 1, a, b, 3, tone(CHORUS, .08 * i))
        hd(m, sx * 12.4, h + 5.6, 1, 4.4, 4, 4.4, BLOOM)
        hd(m, sx * 6.6, h + 7.6, 1, 4, 3.6, 4, BLOOM)
        m.cbox("jaw", sx * 3.4, y + 1.6, z - 10, 1.6, 4, 1.6, TOOTH)
    # el jardín que lleva encima
    for x, zz, ht in ((0, -5, 12), (-5, 2, 8), (5, 4, 10), (0, 9, 6)):
        m.cbox("body", x, 24, zz, 3.4, ht, 3.4, CHORUS)
        m.cbox("body", x, 24 + ht * .5, zz, 4.4, 1.4, 4.4, tone(CHORUS, .2))
        k = 1 if x >= 0 else -1
        m.cbox("body", x + k * 3.4, 24 + ht * .55, zz, 4, 2.6, 2.6, CHORUS)
        m.cbox("body", x + k * 5.4, 24 + ht * .55, zz, 2.8, 4.4, 2.8, CHORUS)
        m.cbox("body", x + k * 5.4, 28 + ht * .55, zz, 4.4, 4, 4.4, BLOOM)
        m.cbox("body", x, 24 + ht, zz, 5, 4.6, 5, BLOOM)
        m.cbox("body", x, 28.2 + ht, zz, 2.4, 1.4, 2.4, MAG)
    m.cbox("body", 0, 23.4, 1, 14, 2, 22, Mat("stone", "#dfdf9e"))
    for sx in (1, -1):
        for i in range(3):
            m.cbox("body", sx * 8.2, 15 + i % 2 * 3, -7 + i * 7, 1.6, 4, 4, Mat("stone", "#dfdf9e"))
    m.cbox("tail2", 0, 19, 28, 5, 5, 5, BLOOM)


@mob("polilla_end", "Polilla del Vacío", "end", 1.9, 34, 7, .36, particle="REVERSE_PORTAL")
def _(m):
    f = Mat("fur", "#3a2b5c", "#5d4590")
    flyer(m, f, (8, 8, 10), (8, 7.4, 7), "insect", 20, 16, Mat("slime", "#7a4fc9", alpha=235), PLATE, (0, 0, 0), 1, True, "abdomen", up=18, attack="bite", special="breath", stripes=PLATE, under=PLATE, flap=1.3)
    y, z, w, h, d = m.A["head"]
    for s, sx in SIDES:
        a, b = "wing_" + s, "wing2_" + s
        wy = 18 + 8 * .82
        # dibujo de ojos en las alas
        m.cbox(a, sx * 8.6, wy + .7, 1, 7, .5, 7, Mat("flat", "#e9d5f5"))
        m.cbox(a, sx * 8.6, wy + 1, 1, 4.6, .5, 4.6, MAG)
        m.cbox(a, sx * 8.6, wy + 1.3, 1, 2, .5, 2, BLACK)
        m.cbox(b, sx * 17, wy + .7, 1, 4, .5, 4, MAG)
        m.cbox(a, sx * 7, wy - .2, 9, 8, .4, 9, Mat("slime", "#a56be0", alpha=235))
        m.cbox(a, sx * 7, wy, 13, 3.4, .5, 3.4, MAG)
        hd(m, sx * 2.8, 2, -3.2, 3.4, 3.8, 2.4, MAG)
        hd(m, sx * 3, 3.6, -4.2, 1, 1.4, .8, WHITE)
        for i in range(4):  # antenas plumosas
            hd(m, sx * (1.8 + i * 1.3), h - .6 + i * 1.9, -1.6 - i * .5, 1, 2.6, 1, PLATE)
            hd(m, sx * (1.8 + i * 1.3), h + .4 + i * 1.9, -1.6 - i * .5, 3.4 - i * .5, .8, .8, PLATE)
    hd(m, 0, 0, -3.6, 1, 2.6, 1.6, OBS)
    m.cbox("body", 0, 20.4, -4.6, 10.4, 7, 5, Mat("fur", "#e9e2c9", "#cfc4a0"))
    m.cbox("tail2", 0, 18.6, 11.4, 3, 3, 3, MAG)


@mob("caparazon_andante", "Caparazón Andante", "end", 1.9, 70, 7, .24, projectile="SHULKER_SHELL", particle="END_ROD", levitate=True)
def _(m):
    def top(m, b, y):
        m.bones[b]["cubes"] = []
        for sx in (1, -1):  # base de la concha
            for zz in (-7, 7):
                m.cbox(b, sx * 7, 2, zz, 4, 9, 4, tone(PURPUR, -.12))
                m.cbox(b, sx * 7, 1.4, zz, 5, 2.4, 5, PLATE)
        m.cbox(b, 0, 2, 0, 16, 7, 16, PURPUR)
        m.cbox(b, 0, 2.6, 0, 17, 1.6, 17, OBS)
        # el bicho de dentro
        m.cbox(b, 0, 8, 0, 10, 8.4, 10, Mat("skin", "#e8dfa8"))
        for sx in (1, -1):
            m.cbox(b, sx * 2.6, 10.6, -5.2, 3, 3, 1, BLACK)
            m.cbox(b, sx * 2.6, 11.2, -5.6, 1.6, 1.8, .8, MAG)
            m.cbox(b, sx * 2.6, 13.6, -5.4, 3.8, 1, 1.2, tone(PURPUR, -.3), rot=("z", sx * 22.5))
        m.cbox(b, 0, 8.6, -5.2, 4.4, 1.2, 1, BLACK)
        # tapa que se abre
        t = m.bone("tapa", b, (0, 15, 8), (10, 0, 0))
        m.cbox(t, 0, 14.6, 0, 17, 5, 17, PURPUR)
        m.cbox(t, 0, 19.4, 0, 14, 3.4, 14, tone(PURPUR, .1))
        m.cbox(t, 0, 22.6, 0, 9, 2, 9, tone(PURPUR, .2))
        m.cbox(t, 0, 14, 0, 18, 1.4, 18, PLATE)
        for sx in (1, -1):
            for zz in (-1, 1):
                m.cbox(t, sx * 8, 14.4, zz * 8, 3, 6.4, 3, PLATE)
                shard(m, t, sx * 4.6, 21, zz * 4.6, 2.4, 4)
        shard(m, t, 0, 24, 0, 3.4, 6)
    blob(m, PURPUR, PURPUR, (17, 24, 17), None, False, top, None, "solid", "cast", "slam", OBS)
    wag(m, "tapa", (7, 0, 0), .1, 1.5)
    for an, k in (("attack", .52), ("special", .62)):
        T = m.anims[an].length
        m.anims[an].keys("tapa", "rotation", (0, (0, 0, 0)), (T * k * .5, (-6, 0, 0)), (T * k, (62, 0, 0)), (T * .82, (50, 0, 0)), (T, (0, 0, 0)))


@mob("ojo_portal", "Ojo del Portal", "end", 2.0, 72, 9, .28, projectile="ENDER_EYE", particle="PORTAL")
def _(m):
    up = 14
    m.bone("body", None, (0, up + 13, 0))
    m.bone("head", "body", (0, up + 13, 0))
    floating(m, up, (up + 6, 0, 14, 14, 13), (18, 26, 14))
    e = Mat("gem", "#1f8f78")
    m.cbox("head", 0, up + 6, 0, 13, 14, 13, e)
    for a, b, c in ((15, 10, 10), (10, 16, 10), (10, 10, 15)):
        m.cbox("head", 0, up + 13 - b / 2, 0, a, b, c, tone(e, .08))
    m.cbox("head", 0, up + 8.4, -7.6, 9, 9.4, 1.2, glow("#b8ffd9", 11))
    m.cbox("head", 0, up + 9.4, -8.2, 5, 7.4, 1, MAG)
    m.cbox("head", 0, up + 9, -8.8, 1.8, 8.2, .9, BLACK)
    m.cbox("head", 2.6, up + 14.6, -8.8, 1.4, 1.4, .8, WHITE)
    for sx, yy in ((1, 18.4), (-1, 18.4)):  # párpado
        m.cbox("head", sx * 3, up + yy, -7.4, 6.6, 2.4, 2.6, OBS, rot=("z", sx * 22.5))
    # marco del portal, girando
    m.bone("marco", "body", (0, up + 13, 0), (0, 0, 0))
    R = 15.5
    for i in range(12):
        t = math.pi * i / 6
        x, yy = R * math.cos(t), up + 13 + R * math.sin(t)
        m.cbox("marco", x, yy - 3.4, 0, 6.8, 6.8, 6.4, tone(PLATE, -.05 * (i % 2)))
        m.cbox("marco", x, yy - 1.8, -3.4, 3.6, 3.6, 1.4, OBS if i % 3 else MAG)
        if i % 3 == 0:
            m.cbox("marco", x * 1.24, up + 13 + (yy - up - 13) * 1.24 - 1.4, 0, 2.8, 2.8, 2.8, CRYSTAL)
    m.bone("anillo", "body", (0, up + 13, 0), (18, 0, 24))
    for i in range(6):
        t = math.pi * i / 3
        m.cbox("anillo", 23 * math.cos(t), up + 12, 23 * math.sin(t), 2.6, 5, 2.6, CRYSTAL)
        m.cbox("anillo", 23 * math.cos(t), up + 10.4, 23 * math.sin(t), 1.4, 1.8, 1.4, MAG)
    hover(m, up, "cast", "breath", 1.8, (3, 0, 0), {"anillo": 1})
    for a in ("idle", "walk"):
        m.anims[a].fn("marco", "rotation", lambda p: (0, 0, 360 * p), 1)
    wag(m, "head", (5, 14, 0), .1)
    for an in ("attack", "special"):
        T = m.anims[an].length
        m.anims[an].keys("marco", "scale", (0, (1, 1, 1)), (T * .35, (.82, .82, 1)), (T * .52, (1.22, 1.22, 1)), (T, (1, 1, 1)))
        m.anims[an].keys("head", "scale", (0, (1, 1, 1)), (T * .35, (.86, .86, .86)), (T * .52, (1.2, 1.2, 1.2)), (T, (1, 1, 1)))


@mob("caballero_elytra", "Caballero de Élitros", "end", 1.75, 76, 10, .33, particle="END_ROD")
def _(m):
    a, k = Mat("metal", "#7a6bb0"), Mat("metal", "#3a3358")
    man(m, VOID, "slash", "leap", face=False, leg=15, lw=4.8, torso=(13.5, 14, 8), head=(9.4, 9.6, 9), arm=16, aw=4.6, chest=a, sleeve=k, pants=k, shin=a, boots=k, gloves=k, pads=PLATE, bracer=a, belt=PLATE, buckle=CRYSTAL, skirt=cloth("#c9b8e8", "#e65cff"))
    head_box(m, k)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, 1, 0, w + 1.2, h - .6, d + 1.2, a)
    hd(m, 0, h, .6, w - 1, 1.8, d - 1, tone(a, .15))
    fc(m, 0, 4.8, 8, 1.6, MAG, 1.4)
    fc(m, 0, .4, 1.4, 4.4, PLATE, 1.6)
    for sx in (1, -1):  # casco con alitas
        for i in range(3):
            hd(m, sx * (w / 2 + 1.2), 4 + i * 2, 1.6 + i * 2.2, 1.2, 3.4, 5 - i, tone(PLATE, -.08 * i))
    for i in range(4):
        hd(m, 0, h + 1.2, -2.6 + i * 2.4, 1.4, 3 + i * .8, 2.4, BLOOM)
    ch(m, 0, 4, 3, 8, PLATE, 1.2)
    ch(m, 0, 7.4, 7, 2.4, PLATE, 1.2)
    ch(m, 0, 7, 3, 3, MAG, 2)
    elytra(m, Mat("feather", "#8f7fc4", "#5d4f94"), PLATE)
    held(m, "sword", mat=CRYSTAL, n=1.12)
    held(m, "sword", "l", mat=CRYSTAL, n=1.0)
    done(m)
    for s, sx in SIDES:
        wag(m, "wing_" + s, (4, 0, sx * 7), .1)
        T = m.anims["special"].length
        m.anims["special"].keys("wing_" + s, "rotation", (0, (0, 0, 0)), (T * .2, (-10, 0, -sx * 8)), (T * .42, (-16, 0, sx * 70)), (T * .66, (-10, 0, sx * 62)), (T, (0, 0, 0)))
        T = m.anims["attack"].length
        m.anims["attack"].keys("wing_" + s, "rotation", (0, (0, 0, 0)), (T * .5, (-14, 0, sx * 26)), (T, (0, 0, 0)))


@mob("astrologo_end", "Astrólogo del End", "end", 1.7, 66, 9, .26, projectile="ENDER_PEARL", particle="ENCHANT", summon="polilla_end", levitate=True)
def _(m):
    man(m, VOID, "cast", "summon", face=False, leg=15, torso=(12.5, 15, 8), head=(9.4, 10, 9), arm=17, aw=4.6, chest=ROBE, sleeve=ROBE, pants=ROBE, skirt=ROBE, boots=OBS, belt=GOLD, buckle=MAG, hunch=5)
    head_box(m, VOID)
    y, z, w, h, d = m.A["head"]
    hat(m, "hood", ROBE)
    for sx in (1, -1):
        fc(m, sx * 2.2, 4.6, 2.6, 1.8, MAG, 1.4)
    fc(m, 0, 7.4, 2, 2, ROD, 1.4)
    # sol y luna sobre la capucha
    for i in range(7):
        t = math.radians(-30 + i * 40)
        hd(m, 9 * math.cos(t), 6 + 9 * math.sin(t), 4, 3.4, 3.4, 1.4, GOLD)
        if i % 2 == 0:
            hd(m, 12 * math.cos(t), 6.6 + 12 * math.sin(t), 4, 2, 2, 1.2, ROD)
    beard(m, Mat("fur", "#d9cdf0", "#b9a5e0"), 13, .8)
    ts(m, 0, 12.4, 0, 16, 3.4, 11, GOLD)
    for i in range(5):
        ch(m, (-1) ** i * 3, 1 + i * 2.2, 1, 1, ROD, 1.2)
    back(m, "cape", ROBE)
    held(m, "staff", mat=MAG, mat2=OBS, n=1.15)
    held(m, "book", "l", mat=Mat("leather", "#2f8f7a"), mat2=MAG)
    done(m)
    cs = [Mat("stone", c) for c in ("#e0b45a", "#4fa8a0", "#c9608f", "#e6e3b4", "#6a5ad0")]

    def planet(m, b, x, y, z, i):
        r = 5.4 - i % 3 * 1.1
        m.cbox(b, x, y, z, r, r, r, cs[i])
        m.cbox(b, x, y + r * .2, z, r * 1.16, r * .6, r * .7, tone(cs[i], .12))
        if i == 1 or i == 3:
            m.cbox(b, x, y + r * .4, z, r * 2, .7, r * 2, GOLD)
    orbiters(m, planet, 5, 19, 27, "hips")


@mob("dragon_end", "Emperador Dragón del End", "end", 3.6, 600, 16, .33, boss=True, summon="centinela_end", particle="REVERSE_PORTAL", second="summon", projectile="DRAGON_BREATH", hitbox=(4.4, 4.8), ground=2.0)
def _(m):
    s, membrane = Mat("scale", "#2b2145", "#4a3a78"), Mat("leather", "#8a3fc0")
    up = 17
    flyer(m, s, (14, 13, 25), (11, 9, 12), "dragon", 44, 28, membrane, PLATE, (8, 5, 9), 9, True, "long", up=up, spikes=CRYSTAL, under=PLATE, chest=PLATE, special="breath", flap=.62)
    y, z, w, h, d = m.A["head"]
    fz = z - d / 2
    side_eyes(m, MAG, y=.5, sz=1.25, brow=PLATE)
    # corona de cuernos
    for sx in (1, -1):
        for i in range(4):
            hd(m, sx * (3.6 + i * 1.5), h - 1 + i * 2.2, 3 + i * 2.6, 3.4 - i * .6, 4.4, 4 - i * .6, tone(PLATE, -.1 * i))
        for i in range(3):
            hd(m, sx * (w / 2 + .8 + i * 1.3), 1 + i * 2, 3 + i * 1.8, 2, 2.4, 5, PLATE)
        hd(m, sx * 3.4, h * .78, -d / 2 - .4, 5, 1.8, 3, PLATE)
        for i in range(4):
            hd(m, sx * 3.5, .4, -d / 2 - 1.6 - i * 2, .9, 1.9, .9, TOOTH)
            m.cbox("jaw", sx * 3, y + 1.2, fz - .8 - i * 1.9, .8, 1.7, .8, TOOTH)
    shard(m, "head", 0, y + h - .4, z - 2, 2.8, 5)
    hd(m, 0, h - .4, 1, 5, 1.8, 9, PLATE)
    hd(m, 0, 4.8, -d / 2 - 4.6, 5, 1.6, 8, PLATE)
    # placas del cuello y del pecho
    for i in range(4):
        m.cbox("head", 0, up + 7 + i * 3, -13.6 - i * 1.9, 5.4, 3.4, 5.4, tone(PLATE, -.06 * (i % 2)))
        m.cbox("head", 0, up + 16 + i * 2, -10 - i * 2.6, 1.8, 4, 2.4, CRYSTAL)
    m.cbox("body", 0, up + 3, -13.2, 6, 6, 2, OBS)
    m.cbox("body", 0, up + 4, -13.8, 4, 4, 2, MAG)
    for i in range(4):
        for sx in (1, -1):
            m.cbox("body", sx * 7.2, up + 2 + i % 2, -8 + i * 5.4, 1.8, 8, 4, tone(PLATE, -.08 * (i % 2)))
            m.cbox("body", sx * 7.4, up + 5, -5.4 + i * 5.4, 1, 1.6, 1.4, MAG)
        shard(m, "body", 0, up + 14, -9 + i * 6, 3.4 - i * .3, 6 - i * .8)
    # patas delanteras y garras
    for t, sx in SIDES:
        b = m.bone("foot_" + t, "body", (sx * 5.6, up + 3, -8), (24, 0, sx * 8))
        m.cbox(b, sx * 6.4, up - 5, -8, 4, 9, 4.4, s)
        m.cbox(b, sx * 6.4, up - 2, -9, 5, 5, 3.6, PLATE)
        m.cbox(b, sx * 6.4, up - 6.4, -9.4, 5, 2.4, 6, OBS)
        for i in (-1, 0, 1):
            m.cbox(b, sx * 6.4 + i * 1.7, up - 6.6, -13, 1.1, 1.6, 2.4, TOOTH)
        m.cbox("leg_" + t, sx * 14 * .28, up - 3, 25 * .2, 4.6, 6.6, 5, s)
        for k, wn in enumerate(("wing_" + t, "wing2_" + t)):  # cristales en el borde del ala
            x = 14 * .42 + 22 * (k + .98 * (1 if k == 0 else 1.2))
            shard(m, wn, sx * x, up + 13 * .82 + 1, -28 * .42, 2.6, 4)
            m.cbox(wn, sx * (14 * .42 + 22 * k + 10), up + 13 * .82 + .4, -1, 3, .5, 9, MAG)
    # cola larga con maza de cristal
    ty, tz = up + 13 * .42, 25 / 2 + 1.6
    m.bone("tail3", "tail2", (0, ty, tz + 14))
    m.cbox("tail3", 0, ty - 1.6, tz + 19, 3.2, 3.2, 12, s)
    for i in range(3):
        m.cbox("tail1" if i < 1 else "tail2", 0, ty + 1.6, tz + 2 + i * 5, 1.6, 3.4 - i * .5, 3, CRYSTAL)
    for a, b in ((8, 4), (4, 8)):
        m.cbox("tail3", 0, ty - b / 2, tz + 27, a, b, 7, CRYSTAL)
    m.cbox("tail3", 0, ty - 1.4, tz + 31, 2.8, 2.8, 5, MAG)
    for a in ("idle", "walk"):
        m.anims[a].wave("tail3", "rotation", (15, 9, 0), 0)
        for t, sx in SIDES:
            m.anims[a].wave("foot_" + t, "rotation", (8, 0, 0), .3 if sx > 0 else .5)
    for an in ("attack", "special"):
        T = m.anims[an].length
        for t, sx in SIDES:
            m.anims[an].keys("foot_" + t, "rotation", (0, (0, 0, 0)), (T * .3, (-30, 0, 0)), (T * .55, (52, 0, 0)), (T, (0, 0, 0)))
        m.anims[an].keys("tail3", "rotation", (0, (0, 0, 0)), (T * .3, (30, 0, 0)), (T * .55, (-30, 0, 0)), (T, (0, 0, 0)))

    def crystal(m, b, x, y, z, i):
        m.cbox(b, x, y, z, 4, 7, 4, CRYSTAL)
        m.cbox(b, x, y + 7, z, 2.2, 3, 2.2, MAG)
        m.cbox(b, x, y - 3, z, 2.2, 3, 2.2, MAG)
    orbiters(m, crystal, 6, 27, up + 24, "body")
    m.anims["death"].keys("orbit", "scale", (0, (1, 1, 1)), (.3, (1.3, 1.3, 1.3)), (.6, (.04, .04, .04)), (.9, (.04, .04, .04)))
    # El centro del cuerpo queda atrás: así la cabeza llega al jugador sin pasarle por encima.
    for b in m.bones.values():
        b["pivot"] = (b["pivot"][0], b["pivot"][1], b["pivot"][2] + 10)
        for c in b["cubes"]:
            for k in ("f", "t", "org"):
                c[k] = (c[k][0], c[k][1], c[k][2] + 10)
