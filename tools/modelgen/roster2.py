"""Mobs 101 a 180: océano, desierto, vikingos, infierno, hadas, dinosaurios, robots y oriente."""
import math

import nether
from bodies import *
from core import Mat
from creatures import blob, bug, flyer, orbiters, quadruped, serpent
from roster import mob, orc, skel

SILVER = Mat("metal", "#c3cbd8")
COPPER = Mat("metal", "#c07a45")


# =============================================================== 11. OCÉANO Y PIRATAS
@mob("tiburon_aereo", "Tiburón de Tierra", "oceano", 1.05, 62, 9, .33, particle="SPLASH")
def _(m):
    s = Mat("skin", "#6f8799")
    fish(m, s, (11, 12, 18), 15, WHITE, (9, 6, 7), 20, dorsal=9, side=11)
    side_eyes(m, WHITE, y=.55, sz=1.1)
    for sx in (1, -1):
        hd(m, sx * 5.2, 7.4, 0, .6, .8, 5, tone(s, -.5))


@mob("pez_linterna", "Pez Linterna Abisal", "oceano", .95, 48, 8, .27, projectile="GLOWSTONE_DUST", particle="GLOW")
def _(m):
    s = Mat("scale", "#3a3352", "#5a4a7a")
    fish(m, s, (15, 14, 12), 14, tone(s, .25), (14, 6, 4), 11, finm=Mat("slime", "#7a5fc0", alpha=200), dorsal=4, side=7, special="cast", hsize=(15, 13, 8))
    eyes(m, iris=glow("#7dffea"), sz=.8, y=.7)
    y, z, w, h, d = m.A["head"]
    for i in range(5):
        for b, yy, hh in (("head", y + h * .3 - 2.4, 3), ("jaw", y + h * .26, 2.6)):
            m.cbox(b, (i - 2) * 2.7 + (b == "jaw") * 1.2, yy, z - d / 2 - 3.4, .9, hh, .9, TOOTH)
    for i, (dy, dz) in enumerate(((0, 2), (3, .5), (5.4, -2.4), (6, -6), (5.4, -9.6))):
        hd(m, 0, h + dy, dz, 1.3, 3.4 if i < 2 else 1.4, 1.3 if i < 2 else 4, s)
    hd(m, 0, h + 1.6, -11.6, 4, 4, 4, glow("#9dfff0"))


@mob("pulpo_pirata", "Pulpo Pirata", "oceano", .9, 50, 7, .28, projectile="INK_SAC")
def _(m):
    s, u = skin("#c4553f"), skin("#f0a58a")

    def b(m):
        m.cbox("body", 0, 7, 0, 15, 8, 14, s)
        m.cbox("body", 0, 14, 1, 17, 11, 16, s)
        m.cbox("body", 0, 24, 2, 13, 4, 12, tone(s, .08))
        for i, (x, y) in enumerate(((-6, 20), (6, 17), (5, 23))):
            m.cbox("body", x, y, 9, 3, 3, 1, tone(s, -.25))
    radial(m, s, b, 8, 5, 9, (9, 9, 8), 4.4, (14, -58, 42), sucker=u, head=(10, 0, 15, 15, 14))
    m.bone("head", "body", (0, 10, 0))
    y, z, w, h, d = m.A["head"]
    eyes(m, iris=glow("#ffd22e", 6), y=.3, sz=1.05, brow=tone(s, -.4))
    fc(m, 4, 4, 5, 4.6, BLACK, 1.2)
    m.A["head"] = (y, z + 1, 17, 17, 16)
    hat(m, "tricorn")


@mob("medusa_electrica", "Medusa Eléctrica", "oceano", .95, 40, 7, .25, projectile="PRISMARINE_CRYSTALS", particle="ELECTRIC_SPARK")
def _(m):
    a, g = Mat("slime", "#e58ae0", alpha=175), glow("#ffe0ff", 12)

    def b(m):
        m.cbox("body", 0, 22, 0, 18, 4, 18, a)
        m.cbox("body", 0, 25.6, 0, 15, 4, 15, a)
        m.cbox("body", 0, 29, 0, 9, 2.6, 9, a)
        m.cbox("body", 0, 22.6, 0, 8, 5.6, 8, g)
        for i in range(8):
            t = math.pi / 4 * i
            m.cbox("body", 8.4 * math.cos(t), 20.4, 8.4 * math.sin(t), 2.4, 2.4, 2.4, tone(a, .3))
    radial(m, tone(a, -.15), b, 6, 5, 22, (6, 7, 7), 2.4, (-72, -10, -8), tip=glow("#ffb0f8", 10), flying=True, special="cast", amp=14, head=(21, 0, 17, 9, 17), taper=.15)
    m.bone("head", "body", (0, 22, 0))
    eyes(m, "dots", y=.2, sz=1.1)


@mob("cangrejo_ermitano", "Cangrejo Ermitaño", "oceano", .85, 54, 6, .24)
def _(m):
    s, w_ = skin("#e07a4a"), Mat("wood", "#8a5a33")
    bug(m, s, (11, 6, 9), (12, 8, 8), (8, 6, 4), 6, 10, 7, claws=tone(s, .1), attack="claw", special="slam", n_eyes=0)
    m.box("abdomen", -9, 6, 3, 18, 16, 20, w_)
    for z in (4.4, 12, 20):
        m.box("abdomen", -9.6, 5.4, z, 19.2, 17.2, 2, DARKIRON)
    m.box("abdomen", -7, 8, 22.6, 14, 12, 1, tone(w_, -.25))
    m.cbox("abdomen", 4, 21.6, 10, 1.4, 14, 1.4, DARKWOOD)
    m.cbox("abdomen", 4, 28, 13, .8, 7, 7, cloth("#26222e"))
    m.cbox("abdomen", 4, 30.6, 13, 1, 2.6, 3, WHITE)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * 2.4, h - .5, 0, 1.2, 4.4, 1.2, s)
        hd(m, sx * 2.4, h + 3.6, 0, 2.8, 2.8, 2.8, WHITE)
        hd(m, sx * 2.4, h + 4.2, -1.4, 1.4, 1.6, .8, BLACK)


@mob("grumete_esqueleto", "Bucanero Esqueleto", "oceano", .85, 30, 6, .31)
def _(m):
    skel(m, "slash", "leap", eye=glow("#ffb43a"), belt=cloth("#b32f2f"), sleeve=Mat("stripe", "#e8e2d4", "#2f5f8a"), pants=cloth("#4a3a30"), shin=BONE)
    hat(m, "bandana")
    fc(m, 2.3, 4.2, 3.4, 3.2, BLACK, 1.2)
    ts(m, 0, 7, 0, 12.4, 1.4, 7, Mat("stripe", "#e8e2d4", "#2f5f8a"))
    held2(m, "scimitar")
    held2(m, "scimitar", "l", n=.8)
    done(m)


@mob("canon_viviente", "Cañón Viviente", "oceano", .95, 70, 10, .24, projectile="FIRE_CHARGE", particle="SMOKE")
def _(m):
    ir = Mat("metal", "#3d404c")

    def b(m, y):
        m.bone("head", "body", (0, y + 4, 2), (8, 0, 0))
        m.cbox("head", 0, y, 0, 11, 11, 18, ir)
        m.cbox("head", 0, y + 1, -13, 9, 9, 10, ir)
        m.cbox("head", 0, y, -17, 11.4, 11.4, 3, tone(ir, .2))
        m.cbox("head", 0, y + 2, -18.4, 7, 7, 1, BLACK)
        for z in (-7, 3):
            m.cbox("head", 0, y - .4, z, 12, 12, 2, GOLD)
        m.cbox("head", 0, y + 4, 10.4, 4, 4, 4, tone(ir, .1))
        m.cbox("head", 0, y + 11, 6, 1, 4, 1, WOOD)
        m.cbox("head", 0, y + 14.4, 6, 2.2, 2.2, 2.2, glow("#ffb52e"))
        for sx in (1, -1):
            m.cbox("head", sx * 3, y + 10.6, -3, 4, 4, 2, WHITE)
            m.cbox("head", sx * 2.6, y + 11, -4.2, 1.8, 2.6, .8, BLACK)
            m.cbox("head", sx * 3, y + 14, -3.6, 4.6, 1.4, 3, ir, rot=("z", sx * 22.5))
            m.cbox("body", sx * 7, y - 2, 1, 2, 6, 14, WOOD)
        for i in range(4):
            m.cbox("head", (i - 1.5) * 2.4, y + 7.6, -18.8, 1.2, 2, .9, TOOTH)
    rover(m, WOOD, b, (13, 4, 24), 9, DARKWOOD, attack="shoot", special="charge")


@mob("mantarraya", "Mantarraya Fantasma", "oceano", 1.0, 46, 7, .33, particle="BUBBLE_POP")
def _(m):
    s = Mat("skin", "#2f4a78")
    flyer(m, s, (13, 5, 17), (9, 4.4, 5), "dragon", 24, 16, s, tone(s, .25), (0, 0, 0), 0, False, "long", under=WHITE, up=17, attack="sting", special="dive", flap=.8)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * 4.6, .6, -4, 1.6, 2, 6, tone(s, .15))
        hd(m, sx * 4.7, 2, -.6, 1, 2, 2.4, glow("#59ffe0"))
        for i in range(3):
            m.cbox("body", sx * (3 - i * .6), 22, -5 + i * 4, 2.4, .8, 2.4, glow("#59c9ff", 9))
    m.box("tail2", -.6, 18.5, 22, 1.2, 1.2, 9, tone(s, -.3))
    m.box("tail2", -1.2, 18, 30, 2.4, 2.4, 4, GOLD)


@mob("caballito_mar", "Caballito de Mar Real", "oceano", .95, 44, 6, .28, projectile="NAUTILUS_SHELL", particle="SPLASH")
def _(m):
    s, f = Mat("scale", "#e8a03a", "#f5cf6a"), Mat("slime", "#f56a4a", alpha=215)
    m.bone("body", None, (0, 24, 0))
    for i, (y, z, w, h, d) in enumerate(((20, 0, 11, 9, 10), (27, -.6, 9.4, 7, 9), (33, -.4, 7, 6, 7))):
        m.cbox("body", 0, y, z, w, h, d, s)
        m.cbox("body", 0, y + h * .3, z - d / 2 - .1, w * .7, h * .6, 1, tone(s, .35))
        m.cbox("body", 0, y + h * .5, z, w + .8, 1.2, d + .8, tone(s, -.2))
    m.bone("tail1", "body", (0, 21, 1))
    m.cbox("tail1", 0, 14, 1, 7.6, 7.4, 7, s)
    m.bone("tail2", "tail1", (0, 15, 1))
    for y, z, h, d in ((9, 1, 6, 5), (6, -1, 4, 6), (6, -5, 5, 4), (9.6, -4.4, 2.6, 4)):
        m.cbox("tail2", 0, y, z, 5, h, d, tone(s, -.08))
    m.bone("fin0", "body", (0, 21, 4.6))
    for i in range(4):
        m.cbox("fin0", 0, 20 + i * 3.4, 6.6 - i * .3, 1, 3.6, 5 - abs(i - 1), tone(f, .1 * (i % 2)))
    m.bone("head", "body", (0, 38, -1), (-12, 0, 0))
    floating(m, 8, (37, -3, 8, 8, 9), (11, 30, 10))
    m.A["skin"] = s
    m.cbox("head", 0, 37, -3, 8, 8, 9, s)
    m.cbox("head", 0, 38, -10.6, 3.6, 3.6, 7.6, tone(s, .1))
    m.cbox("head", 0, 37.4, -14, 4.6, 4.6, 1.8, tone(s, -.15))
    eyes(m, "dots", y=.5, sz=1.1)
    for i in range(4):
        m.cbox("head", 0, 44.4 + i * .4, -5 + i * 2.4, 1.6, 4 - i * .6, 2, tone(f, .1 * i))
    m.A["head"] = (36.4, -3, 6, 8.6, 6)
    hat(m, "crown")
    for s_, sx in SIDES:
        m.bone("ear_" + s_, "head", (sx * 4, 41, 0))
        m.cbox("ear_" + s_, sx * 6.4, 39, 1, 5, 5, .8, f)
    hover(m, 8, "ram", "cast", 1.8, (4, 0, 0), flap=(("ear_r", 18), ("ear_l", -18)))
    wag(m, "tail2", (12, 0, 0), .2)
    wag(m, "fin0", (0, 14, 0), 0)


@mob("kraken", "Kraken", "oceano", 1.7, 420, 14, .22, boss=True, projectile="INK_SAC", summon="tiburon_aereo", particle="SPLASH")
def _(m):
    s, u = Mat("scale", "#5a3a78", "#7f55a5"), skin("#e8a0c8")

    def b(m):
        m.cbox("body", 0, 8, 0, 16, 8, 15, s)
        m.cbox("body", 0, 15, 2, 18, 13, 17, s)
        m.cbox("body", 0, 27, 4, 15, 8, 14, s)
        m.cbox("body", 0, 34, 6, 10, 6, 9, tone(s, .1))
        m.cbox("body", 0, 39, 7, 5, 4, 5, tone(s, .2))
        for sx in (1, -1):
            m.cbox("body", sx * 10, 30, 7, 7, 9, 2, tone(s, -.15))
            for i in range(3):
                m.cbox("body", sx * 9, 17 + i * 3.4, 4 + i, 1.4, 2.4, 3, tone(s, .35))
        m.cbox("body", 0, 9, -7.6, 8, 5, 1.6, BLACK)
        for i in range(4):
            for y in (9, 12.4):
                m.cbox("body", (i - 1.5) * 2, y, -8.2, 1.3, 1.8, 1, TOOTH)
    radial(m, s, b, 8, 6, 10, (11, 11, 10), 5.4, (26, -72, 50), sucker=u, special="slam", head=(12, 1, 16, 14, 16))
    m.bone("head", "body", (0, 16, 0))
    eyes(m, iris=glow("#ffcf2e"), y=.42, sz=1.2, brow=tone(s, -.4))


# =============================================================== 12. DESIERTO Y FARAONES
NEM = Mat("stripe", "#e9b93a", "#2b5f9c")
TAN = skin("#b5794a")


@mob("guardia_anubis", "Guardia de Anubis", "desierto", .98, 64, 8, .28, particle="ASH")
def _(m):
    f = skin("#2b2a36")
    man(m, f, "stab", "spin", face=False, leg=16, torso=(15, 15, 8.5), head=(8.6, 9, 8.6), arm=17, aw=5, belt=GOLD, loin=cloth("#e9e2d2", "#f2b92c"), bracer=GOLD, pads=GOLD, claws=True)
    skull(m)
    muzzle(m, 4.6, 3.8, 7)
    eyes(m, "glow", glow("#ffd22e"))
    hat2(m, "nemes")
    for sx in (1, -1):
        hd(m, sx * 2.8, 8.6, .4, 2.8, 5, 1.8, f)
        hd(m, sx * 2.8, 13, .6, 1.6, 3, 1.4, f)
        hd(m, sx * 2.8, 9.4, -.6, 1.4, 4, .6, GOLD)
    ch(m, 0, 11.4, 13, 3, GOLD)
    ch(m, 0, 9.6, 3, 3, Mat("gem", "#2fa8c9"), 1.2)
    held(m, "halberd", mat=GOLD)
    done(m, heavy=True)


@mob("sacerdote_horus", "Sacerdote de Horus", "desierto", .92, 52, 7, .27, projectile="GOLD_NUGGET", particle="WAX_ON")
def _(m):
    man(m, TAN, "slash", "cast", face=False, leg=14, chest=TAN, skirt=cloth("#f0e8d4", "#2b5f9c"), belt=GOLD, bracer=GOLD, head=(9, 9.4, 9))
    f = Mat("feather", "#7a4a2a", "#a8703a")
    m.A["skin"] = f
    skull(m, f)
    fc(m, 0, 1.6, 7.6, 3.4, Mat("feather", "#f0e8d4"))
    hd(m, 0, 3.4, -6, 3, 3, 4.6, GOLD)
    hd(m, 0, 2, -7.8, 2, 2.6, 1.6, tone(GOLD, -.3))
    eyes(m, iris=glow("#ffb43a", 7), brow=BLACK)
    hat2(m, "nemes")
    hd(m, 0, 13.4, 0, 7, 7, 1.6, glow("#ffd75a", 11))
    ch(m, 0, 9.6, 12, 3.4, Mat("stripe", "#2fa8c9", "#f2b92c"))
    back(m, "featherwings", Mat("feather", "#2f8fae", "#f2b92c"))
    held(m, "staff", mat=glow("#ffd75a"), mat2=GOLD)
    done(m)


@mob("guerrero_cobra", "Guerrero Cobra", "desierto", .95, 58, 8, .28, projectile="SLIME_BALL")
def _(m):
    s = Mat("scale", "#c9a03f", "#8a6a28")
    man(m, s, "slash", "bite", face=False, lower="snake", leg=13, torso=(13, 14, 7.5), head=(9, 7, 11), arm=16, chest=Mat("scale", "#2d6f6f", "#f2b92c"), belt=GOLD, bracer=GOLD, sleeve=s, pants=s, claws=True)
    skull(m)
    y, z, w, h, d = m.A["head"]
    for i, (ww, yy, hh) in enumerate(((20, -7, 7), (24, -1, 6), (18, 4.4, 4))):
        hd(m, 0, yy, 4.6 - i * .4, ww, hh, 2, tone(s, .05 * i))
        hd(m, 0, yy + .6, 3.4 - i * .4, ww * .6, hh - 1, 1, tone(s, .4))
    eyes(m, "glow", glow("#ff5a2a"), y=.5)
    for sx in (1, -1):
        fc(m, sx * 2.4, -.6, 1, 3, TOOTH)
    m.cbox("jaw", 0, y + 1, z - d / 2 - 1.6, 1, .5, 5, Mat("flat", "#d6365a"))
    held2(m, "scimitar", mat=GOLD)
    held(m, "roundshield", "l", mat=GOLD, mat2=Mat("gem", "#2fa8c9"), n=.9)
    done(m)


@mob("esfinge", "Esfinge", "desierto", 1.15, 130, 10, .25, projectile="SANDSTONE", particle="ASH")
def _(m):
    s = Mat("stone", "#dcbc7a", "#a8843f")
    quadruped(m, s, (15, 13, 28), 9, 6, (2, 11), (11, 11, 10), (0, 0, 0), tail="thin", attack="bite", special="stomp", mane=None)
    y, z, w, h, d = m.A["head"]
    m.cbox("neck", 0, 18, -14, 12, 9, 6, NEM)
    hat2(m, "nemes")
    eyes(m, "glow", glow("#3fe0c9"))
    fc(m, 0, 3.4, 2, 3, tone(s, .15), 1.6)
    fc(m, 0, 1.8, 5, 1, tone(s, -.5))
    m.cbox("jaw", 0, y - 4.6, z - d / 2 + .4, 2.4, 5, 2.4, GOLD)
    for sx in (1, -1):
        m.cbox("body", sx * 8, 15, 2, 1.4, 9, 16, Mat("feather", "#2b5f9c", "#e9b93a"))


@mob("cactus_boxeador", "Cactus Boxeador", "desierto", .85, 38, 6, .28, projectile="CACTUS")
def _(m):
    g, r = Mat("scale", "#4f8a3f", "#7fb85a"), Mat("leather", "#c9302e")
    man(m, g, "punch", "throw", face=False, leg=7, lw=5.4, torso=(14, 14, 12), head=(14, 11, 12), arm=12, aw=5, belt=GOLD, gloves=r, bend=70)
    y, z, w, h, d = m.A["head"]
    head_box(m, g)
    hd(m, 0, h - .4, 0, 11, 2.4, 9, tone(g, .1))
    hd(m, 3, h + 1.8, 0, 5, 2.6, 5, Mat("flat", "#f06aa8"))
    hd(m, 3, h + 4, 0, 2, 1.4, 2, glow("#ffe14a", 8))
    eyes(m, brow=tone(g, -.5), y=.46)
    fc(m, 0, 2.4, 6, 1.6, BLACK)
    for i in range(3):
        fc(m, (i - 1) * 1.9, 2.8, 1, 1, WHITE, 1.4)
    for i in range(14):
        a = i * 2.4
        ts(m, 7.2 * math.cos(a), 1 + i % 5 * 2.6, 6.2 * math.sin(a), 1.4, .7, 1.4, WHITE)
    for s, sx in SIDES:
        x, hy, _z, _s = m.A["hand_" + s]
        m.cbox("forearm_" + s, x, hy - 4, 0, 8.4, 8, 8.4, r)
        m.cbox("forearm_" + s, x, hy + 3.4, 0, 6.6, 2, 6.6, WHITE)
        m.cbox("forearm_" + s, x - sx * 4, hy - 1, -2, 2.4, 4, 4, tone(r, .15))
    done(m)


@mob("camello_guerra", "Camello de Guerra", "desierto", 1.05, 76, 8, .29, projectile="SLIME_BALL")
def _(m):
    f = Mat("fur", "#c9995a", "#e0b880")
    quadruped(m, f, (12, 12, 26), 17, 4.4, (8, 13), (8, 8, 10), (6, 5, 5), tail="thin", attack="bite", special="charge", claws=False, feet=DARKWOOD, nose=tone(f, -.5))
    for z in (-4, 7):
        m.cbox("body", 0, 28.6, z, 9, 5, 8, f)
        m.cbox("body", 0, 33, z, 6, 2.6, 5, tone(f, .1))
    c = cloth("#a3302a", "#f2b92c")
    m.cbox("body", 0, 18, 1.4, 13.4, 11.4, 4, c)
    m.cbox("body", 0, 27.6, 1.4, 14, 4, 5, GOLD)
    for sx in (1, -1):
        m.cbox("body", sx * 8, 19, 6, 4, 7, 7, LEATHER)
        hd(m, sx * 3.4, 7, 3, 2, 3, 1.4, f)
    eyes(m, "dots", y=.6)
    hd(m, 0, 7.4, -1, 9, 2, 7, c)
    fc(m, 0, 5.6, 2, 2, GOLD)
    m.box("neck", -4.6, 26, -22, 9.2, 2, 8, c)


@mob("bandido_dunas", "Bandido de las Dunas", "desierto", .88, 40, 7, .32)
def _(m):
    man(m, TAN, "slash", "leap", iris="#5a3a22", chest=cloth("#7a2f3a", "#d9b25a"), sleeve=cloth("#e6dcc4"), pants=cloth("#c9b48a"), boots=LEATHER, belt=cloth("#d99a2b"), strap=DARKLEATHER)
    hat2(m, "turban", cloth("#e6dcc4"), Mat("gem", "#2fa8c9"))
    y, z, w, h, d = m.A["head"]
    hd(m, 0, -1, 0, w + 1.4, h * .44, d + 1.4, cloth("#7a2f3a"))
    ts(m, 0, 9, 5, 9, 5, 2, cloth("#7a2f3a"))
    back(m, "cape", cloth("#d9c08a"), ln=16)
    held2(m, "scimitar")
    held(m, "dagger", "l")
    done(m)


@mob("genio_lampara", "Genio de la Lámpara", "desierto", 1.05, 86, 9, .28, projectile="ENDER_EYE", particle="WITCH")
def _(m):
    b = skin("#3f7fd0")
    man(m, b, "punch", "cast", iris="#f2b92c", nz=(2.4, 2.4, 2.2), er="elf", lower="ghost", leg=17, torso=(18, 15, 10), head=(10, 10.4, 9.6), arm=18, aw=6.4, pants=Mat("slime", "#6fb0f0", alpha=210), belt=cloth("#c9302e", "#f2b92c"), bracer=GOLD, brow=BLACK)
    hair(m, cloth("#1f1b2c"), "tail")
    beard(m, cloth("#1f1b2c"), 7, .5)
    for sx in (1, -1):
        hd(m, sx * 5.8, 1.4, .4, 1.2, 2.4, 1.6, GOLD)
    m.cbox("tail2", 0, -2, 1, 11, 4, 7, GOLD)
    m.cbox("tail2", 0, -3.4, 1, 7, 1.8, 5, tone(GOLD, -.2))
    m.cbox("tail2", 0, -.6, -5, 3, 2.4, 7, GOLD)
    m.cbox("tail2", 0, -1.4, 6, 1.6, 4, 4, tone(GOLD, .15))
    done(m, floaty=True)


@mob("gusano_arena", "Gusano de Arena", "desierto", 1.35, 120, 12, .26, particle="ASH")
def _(m):
    s = Mat("scale", "#c98f5a", "#8a5a34")
    serpent(m, s, 6, 13, 8, tone(s, .3), (12, 12, 8), rise=2, attack="bite", special="spin", taper=.55)
    y, z, w, h, d = m.A["head"]
    m.bones["head"]["cubes"].clear()
    m.bones["jaw"]["cubes"].clear()
    cy = y + h * .4
    m.cbox("head", 0, cy - 6, z + 1, 12, 12, 7, s)
    m.cbox("head", 0, cy - 4.6, z - 3, 9.2, 9.2, 1.4, Mat("skin", "#7a1f2f"))
    m.cbox("head", 0, cy - 2.4, z - 3.6, 4.8, 4.8, 1, BLACK)
    for i in range(3):
        for sx in (1, -1):
            m.cbox("head", (i - 1) * 3.4, cy + sx * 4.2 - .8, z - 4.4, 1.2, 1.6, 2.4, TOOTH)
            m.cbox("head", sx * 4.4, cy + (i - 1) * 3.2 - .6, z - 4.4, 1.6, 1.2, 2.4, TOOTH)
    m.cbox("head", 0, cy + 5, z - 5, 9, 3, 8, tone(s, .08))
    m.cbox("head", 0, cy + 6, z - 9.4, 4, 2, 3, tone(s, -.2))
    m.cbox("jaw", 0, cy - 8, z - 5, 9, 3, 8, tone(s, -.05))
    m.cbox("jaw", 0, cy - 7.4, z - 9.4, 4, 2, 3, tone(s, -.2))
    for sx in (1, -1):
        m.cbox("head", sx * 7, cy - 4, z - 5, 3, 8, 8, tone(s, .02))
        m.cbox("head", sx * 7, cy - 1.6, z - 9.4, 2, 3.4, 3, tone(s, -.2))
    for b in [b for b in m.bones if b.startswith("seg") or b == "body"]:
        c = m.bones[b]["cubes"][0]
        ww = c["t"][0] - c["f"][0]
        m.box(b, c["f"][0] - .5, c["f"][1], c["f"][2] + 2, ww + 1, c["t"][1] - c["f"][1] + .8, 2, tone(s, -.3))


@mob("faraon_eterno", "Faraón Eterno", "desierto", 1.2, 380, 13, .25, boss=True, projectile="GOLDEN_APPLE", summon="guardia_anubis", particle="WAX_ON")
def _(m):
    au = Mat("gold", "#e9b93a")
    man(m, au, "slash", "summon", face=False, leg=16, lw=5.4, torso=(17, 17, 9.5), head=(11, 11.4, 10), arm=18, aw=5.6, chest=Mat("cloth", "#d9c9a0"), sleeve=Mat("cloth", "#d9c9a0"), pants=Mat("cloth", "#d9c9a0"), skirt=cloth("#2b5f9c", "#f2b92c"), pads=au, bracer=Mat("gem", "#2fa8c9"), belt=au, buckle=Mat("gem", "#d92b4b"), loin=cloth("#f0e8d4", "#d92b4b"))
    skull(m)
    eyes(m, "glow", glow("#3fe0ff"))
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        fc(m, sx * 4.6, 5.6, 2.4, 1, BLACK, 1.4)
    fc(m, 0, 3.4, 2, 2.6, tone(au, .1), 1.8)
    fc(m, 0, 1.8, 4.6, 1.1, tone(au, -.45), 1.2)
    m.cbox("jaw", 0, y - 7, z - d / 2 + 1, 2.4, 7, 2.4, Mat("stripe", "#2b5f9c", "#e9b93a"))
    hat2(m, "nemes")
    for i, (a, hh) in enumerate(((8, 4), (7, 4), (5.4, 3), (3.4, 2.4))):
        hd(m, 0, h + 1 + i * 3.4, 1 + i * .5, a, hh, a, WHITE if i else cloth("#c9302e"))
    ch(m, 0, 11, 15, 5, Mat("stripe", "#2fa8c9", "#e9b93a"), 1.4)
    ch(m, 0, 8.4, 5, 5, Mat("gem", "#d92b4b"), 1.4)
    back(m, "cape", cloth("#2b5f9c", "#f2b92c"))
    held(m, "staff", mat=glow("#3fe0ff"), mat2=au, n=1.15)
    held(m, "scythe", "l", mat=au, mat2=Mat("stripe", "#2b5f9c", "#e9b93a"), n=.6)
    orbiters(m, lambda m, bn, x, y, z, i: (m.cbox(bn, x, y, z, 5, 2.4, 6, Mat("gem", "#2fa8c9")), m.cbox(bn, x, y + 2, z, 4, 1.4, 5, au)), 4, 20, 26, "hips")
    done(m, heavy=True)


# =============================================================== 13. VIKINGOS Y HIELOS
FAIR = "#e8b896"
FROST = Mat("gem", "#9ed8f2")


@mob("vikingo_hachero", "Vikingo Hachero", "vikingos", .92, 58, 8, .28)
def _(m):
    man(m, FAIR, "slash", "roar", iris="#3a86c8", leg=13, lw=5.4, torso=(16, 14, 9), belly=2, arm=16, aw=5.6, chest=Mat("scale", "#8b93a0", "#5b6270"), sleeve=cloth("#5a6f8c"), pants=cloth("#6b4f38"), shin=Mat("fur", "#8a6a4a"), boots=LEATHER, bracer=LEATHER, pads=Mat("fur", "#7a5a40"), brow=cloth("#c9702e"))
    beard(m, cloth("#c9702e"), 11)
    hat(m, "viking")
    held(m, "axe", n=1.2)
    held(m, "roundshield", "l", mat=cloth("#2f6d9c", "#e8e2d2"))
    done(m)


@mob("valquiria", "Valquiria", "vikingos", .95, 72, 9, .32, projectile="TRIDENT", particle="END_ROD")
def _(m):
    man(m, FAIR, "stab", "throw", iris="#3a86c8", leg=15, torso=(12.5, 14, 7.5), chest=Mat("metal", "#d9b45a"), sleeve=cloth("#eef0f4"), pants=cloth("#eef0f4"), shin=SILVER, boots=SILVER, gloves=SILVER, bracer=GOLD, pads=SILVER, skirt=cloth("#3f6fb0", "#f2b92c"), hr=cloth("#e8c25a"), style="long")
    hat(m, "helmet", SILVER, GOLD)
    for sx in (1, -1):
        for i in range(3):
            hd(m, sx * (6 + i * .9), 7 + i * 2, 1 + i * 1.2, 1, 5 - i, 3, Mat("feather", "#f3f0e8"))
    back(m, "featherwings")
    held(m, "spear", mat=GOLD)
    held(m, "roundshield", "l", mat=SILVER, mat2=GOLD, n=.9)
    done(m)


@mob("ulfhednar", "Guerrero Piel de Oso", "vikingos", .98, 80, 10, .31)
def _(m):
    f = Mat("fur", "#5b3f2c", "#7d5a40")
    man(m, "#d9a27c", "claw", "roar", iris="#d9302a", leg=13, lw=6, torso=(18, 15, 10), arm=18, aw=6.4, pants=f, boots=f, bracer=f, pads=f, loin=f, strap=LEATHER, hunch=8, brow=BLACK)
    beard(m, cloth("#3a2a20"), 8)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, h - 1.4, .4, w + 3, 5, d + 3, f)
    hd(m, 0, h - 1, -7, 6.4, 4, 5, tone(f, .15))
    hd(m, 0, h + 1.6, -9.6, 3, 1.8, 1, BLACK)
    for sx in (1, -1):
        hd(m, sx * 5, h + 3, 1, 3.4, 3, 2, f)
        hd(m, sx * 3.4, h + 2.2, -6, 1.4, 1.4, 1, BLACK)
        hd(m, sx * 2.4, h - 2.6, -9, 1, 2.2, 1, TOOTH)
        hd(m, sx * (w / 2 + .9), -2, 1, 1.8, h + 1, d * .8, f)
    back(m, "cape", f)
    ch(m, 0, 8, 9, 1.4, Mat("flat", "#3f6fd0"))
    ch(m, 3, 5, 1.4, 6, Mat("flat", "#3f6fd0"))
    held(m, "axe")
    held(m, "axe", "l")
    done(m, heavy=True)


@mob("escaldo", "Escaldo Tormentoso", "vikingos", .88, 42, 6, .28, projectile="NOTE_BLOCK", particle="NOTE")
def _(m):
    man(m, FAIR, "slash", "cast", iris="#4a9a5a", chest=cloth("#3f7a5a", "#f2b92c"), sleeve=cloth("#d9c9a0"), pants=cloth("#4a3a5a"), boots=LEATHER, skirt=cloth("#3f7a5a"), hr=cloth("#a8562a"), style="long")
    beard(m, cloth("#a8562a"), 6)
    hat(m, "feathers")
    back(m, "cape", cloth("#8c2f3a"), ln=15)
    held2(m, "lute")
    done(m)


@mob("mamut", "Mamut Lanudo", "vikingos", 1.35, 170, 13, .24)
def _(m):
    f = Mat("fur", "#6b4530", "#8f6247")
    quadruped(m, f, (20, 18, 26), 12, 7.4, (2, 5), (15, 15, 12), (0, 0, 0), tail="thin", attack="gore", special="stomp", fat=2, claws=False, feet=tone(f, -.3), swing=24)
    y, z, w, h, d = m.A["head"]
    m.bone("trunk1", "head", (0, y + 5, z - d / 2), (-6, 0, 0))
    m.cbox("trunk1", 0, y - 5, z - d / 2 - 2.4, 5.4, 11, 5.4, tone(f, .1))
    m.bone("trunk2", "trunk1", (0, y - 4, z - d / 2 - 2.4), (14, 0, 0))
    m.cbox("trunk2", 0, y - 13, z - d / 2 - 2.4, 4.2, 10, 4.2, tone(f, .05))
    m.cbox("trunk2", 0, y - 15, z - d / 2 - 4, 3.6, 3, 6, f)
    for sx in (1, -1):
        for i, (dx, dy, dz, l) in enumerate(((5, 0, -2, 6), (6, -3, -6, 5), (6, -4.6, -10.4, 5), (5, -3, -14, 4))):
            hd(m, sx * dx, dy, -d / 2 + dz + 1, 2.8 - i * .4, 4 if i < 3 else 5, l, tone(BONE, .06 * i))
        hd(m, sx * 9.4, 3, 2, 5, 9, 1.8, f)
    hd(m, 0, h - 1, 0, 12, 4, 10, tone(f, .12))
    hd(m, 0, h + 2, 0, 7, 2.6, 6, tone(f, .2))
    eyes(m, "dots", y=.5, sz=.8)
    for i in range(5):
        for sx in (1, -1):
            m.cbox("body", sx * 10, 8 + (i % 2), -10 + i * 5, 2, 7, 5, tone(f, .1 * (i % 2)))
    wag(m, "trunk1", (9, 0, 5), .1)
    wag(m, "trunk2", (14, 0, 8), .3)
    m.anims["special"].keys("trunk1", "rotation", (0, (0, 0, 0)), (.4, (75, 0, 0)), (.64, (10, 0, 0)), (1, (0, 0, 0)))


@mob("morsa_colmillos", "Morsa Colmilluda", "vikingos", 1.05, 90, 9, .21, projectile="COD")
def _(m):
    s = skin("#8a6250")
    quadruped(m, s, (18, 14, 26), 4, 6, (3, 6), (12, 11, 11), (10, 6, 4), tail="short", fat=4, attack="bite", special="stomp", claws=False, snout_mat=tone(s, .3), nose=tone(s, -.5), feet=tone(s, -.2), swing=20)
    eyes(m, "dots", y=.8)
    for sx in (1, -1):
        hd(m, sx * 2.8, -7, -8.6, 1.8, 9, 1.8, TOOTH)
        for i in range(3):
            hd(m, sx * (5.6 + i * .3), 3 + i * 1.2, -8, 4, .5, .5, WHITE)
        m.cbox("shin_f" + ("r" if sx > 0 else "l"), sx * 10, 0, -10, 7, 1.6, 6, tone(s, -.2))
    m.box("tail1", -7, 9, 14, 14, 1.8, 8, tone(s, -.2))


@mob("gigante_escarcha", "Gigante de Escarcha", "vikingos", 1.45, 200, 14, .21, projectile="ICE", particle="SNOWFLAKE")
def _(m):
    b = skin("#6f9cc9")
    man(m, b, "smash", "slam", gl="#e8fbff", nz=(3, 2.4, 2.4), er="elf", leg=15, lw=7, torso=(21, 18, 12), head=(11, 11, 10), arm=21, aw=7.4, hunch=8, pants=Mat("fur", "#e9eff5"), shin=b, belt=DARKLEATHER, loin=Mat("fur", "#c3d3e2"), bracer=FROST)
    beard(m, FROST, 13)
    for sx in (1, -1):
        for i in range(3):
            ts(m, sx * (6 + i * 3), 17, 1, 3, 7 - i * 1.4, 3, tone(FROST, .12 * i))
    y, z, w, h, d = m.A["head"]
    for i in range(5):
        hd(m, (i - 2) * 2.4, h - .6, 0, 2.2, 6 - abs(i - 2) * 1.4, 2.4, tone(FROST, .1 * (i % 2)))
    held(m, "club", mat=FROST, n=1.35)
    done(m, heavy=True, swing=26)


@mob("draugr", "Draugr", "vikingos", .95, 66, 9, .25, particle="SOUL")
def _(m):
    s = skin("#6f8a94")
    man(m, s, "slash", "charge", gl="#7dd8ff", nz=None, er="round", leg=14, torso=(15, 14, 8), arm=16, aw=5, chest=Mat("scale", "#4f5866", "#8a5a3a"), pants=cloth("#3f3a3a"), pads=DARKIRON, belt=LEATHER, skirt=Mat("leather", "#3f3230"), bend=40)
    teeth(m, mat=tone(TOOTH, -.2))
    beard(m, cloth("#b9c4c9"), 9, .8)
    hat(m, "viking", DARKIRON)
    ch(m, -4, 4, 4, 4, Mat("flat", "#2a2024"))
    for i in range(2):
        ch(m, -4, 4.7 + i * 1.7, 3.6, .8, BONE, 1.3)
    held(m, "greatsword", mat=Mat("metal", "#7f95a5"))
    done(m, heavy=True)


@mob("drakkar_maldito", "Drakkar Maldito", "vikingos", 1.15, 110, 10, .27, projectile="FIRE_CHARGE", particle="SNOWFLAKE")
def _(m):
    w_ = Mat("wood", "#7a4f30")
    up = 12
    m.bone("body", None, (0, up + 5, 0))
    for i, (w, h, l) in enumerate(((7, 3, 26), (12, 3, 32), (15, 3, 36))):
        m.cbox("body", 0, up + i * 2.8, 0, w, h, l, tone(w_, .07 * i))
    m.cbox("body", 0, up + 8.4, 0, 12, .8, 32, tone(w_, .25))
    for sx in (1, -1):
        for i in range(4):
            c = [cloth("#b32f2f"), cloth("#e6dcc4"), cloth("#2f6d9c"), cloth("#d99a2b")][i]
            m.cbox("body", sx * 8.4, up + 4.4, -10 + i * 7, 1.4, 6, 6, c)
            m.cbox("body", sx * 9, up + 6.4, -10 + i * 7, 1.2, 2, 2, IRON)
        b = m.bone("oar_" + ("r" if sx > 0 else "l"), "body", (sx * 8, up + 4, 0))
        for i in range(3):
            m.cbox(b, sx * 15, up + 2.4, -8 + i * 8, 14, 1, 1, WOOD)
            m.cbox(b, sx * 22, up + 2, -8 + i * 8, 4, 1.6, 2.6, w_)
    m.cbox("body", 0, up + 8, 1, 2, 28, 2, DARKWOOD)
    m.cbox("body", 0, up + 34, 1, 20, 1.6, 1.6, DARKWOOD)
    m.bone("sail", "body", (0, up + 34, 0))
    for i in range(4):
        m.cbox("sail", 0, up + 14 + i * 5, -1.4 - (1.5 - abs(i - 1.5)) * 1.2, 19, 5.1, 1, Mat("stripe", "#b32f2f", "#efe6d2"))
    m.cbox("body", 0, up + 6, 18, 5, 9, 5, w_)
    m.cbox("body", 0, up + 14, 20, 3.4, 6, 3.4, w_)
    m.bone("head", "body", (0, up + 8, -17))
    m.cbox("head", 0, up + 6, -19, 5, 10, 5, w_)
    m.cbox("head", 0, up + 14, -21, 5, 8, 5, w_)
    floating(m, up, (up + 20, -23, 7, 7, 8), (16, 16, 30))
    m.A["skin"] = w_
    skull(m)
    hd(m, 0, 2.4, -6.4, 5, 3.4, 6, tone(w_, .1))
    m.cbox("jaw", 0, up + 20, -29.4, 4.4, 1.6, 5, w_)
    eyes(m, "glow", glow("#ff7b2e"))
    horns(m, BONE, "up", .7)
    hover(m, up, "ram", "cast", 1.8, (3, 0, 3), flap=(("oar_r", 16), ("oar_l", -16)))
    wag(m, "sail", (4, 0, 0))


@mob("serpiente_mundo", "Serpiente del Fin del Mundo", "vikingos", 1.9, 460, 15, .25, boss=True, projectile="SNOWBALL", summon="draugr", particle="SNOWFLAKE")
def _(m):
    s = Mat("scale", "#3f7f94", "#bfe8f2")
    serpent(m, s, 8, 12, 9, Mat("scale", "#d9f0f2"), (13, 9, 14), rise=3, spikes=FROST, fin=FROST, attack="bite", special="spit", taper=.75)
    m.bones["neck1"]["rot"], m.bones["head"]["rot"] = (66, 0, 0), (-78, 0, 0)
    eyes(m, "glow", glow("#ffe14a"))
    horns(m, FROST, "side", .9)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, 2.4, -d / 2 - 2, 9, 4, 5, tone(s, .1))
    for sx in (1, -1):
        for i in range(3):
            hd(m, sx * (3.8), -.6, -d / 2 - 3.6 + i * 2.4, 1, 2.4, 1, TOOTH)
            hd(m, sx * (w / 2 + 1 + i), 1 + i * 2.4, 4 + i * 1.4, 1.6, 2.4, 5, FROST)
    m.cbox("jaw", 0, y - 5, z - 4, 2, 5, 2, FROST)


# =============================================================== 14. INFIERNO
RED = skin("#c23a2e")


@mob("diablillo", "Diablillo", "infierno", .6, 20, 4, .34, projectile="FIRE_CHARGE", particle="FLAME")
def _(m):
    man(m, RED, "stab", "throw", gl="#ffe14a", nz=(1.6, 1.6, 2.2), er="elf", leg=9, lw=4, torso=(9, 9, 6), head=(12, 10.4, 10), arm=11, aw=3.4, belt=None, loin=cloth("#2b2027"), claws=True, belly=2)
    horns(m, BLACK, "up", .9)
    teeth(m, 1)
    fc(m, 0, 2.4, 6, 1.2, BLACK, .8)
    back(m, "batwings", Mat("leather", "#7a2230"))
    m.bone("tailx", "hips", (0, 9, 3), (-30, 0, 0))
    m.cbox("tailx", 0, 8, 8, 1.4, 1.4, 11, RED)
    m.cbox("tailx", 0, 7, 14.4, 4, 3.4, 3, tone(RED, -.3))
    held(m, "trident", mat=glow("#ff9a2e"), mat2=BLACK, n=.8)
    done(m)
    nether.diablillo(m)
    nether.zancadas(m, 1.3, 3.0)


@mob("cerbero", "Cerbero", "infierno", 1.2, 150, 12, .30, particle="FLAME", projectile="FIRE_CHARGE")
def _(m):
    f = Mat("fur", "#3a2a30", "#5f3a38")
    quadruped(m, f, (17, 14, 26), 12, 5.6, (5, 5), (9.6, 9, 9), (5.4, 4.4, 6), tail="thin", mane=tone(f, -.2), spikes=glow("#ff7a1f", 11), attack="bite", special="breath", feet=tone(f, -.3))
    eyes(m, "glow", glow("#ffb52e"))
    ears(m, "wolf", f)
    m.cbox("neck", 0, 24, -16, 9, 3, 7, DARKIRON)
    clone(m, "head", "2", 11, (0, -26, 0), 2)
    clone(m, "head", "3", -11, (0, 26, 0), 2)
    for k, sx in (("2", 1), ("3", -1)):
        m.cbox("neck", sx * 7, 19, -13, 7, 8, 8, f)
        wag(m, "head" + k, (3, 8, 0), .4 if sx > 0 else .7)
        wag(m, "jaw" + k, (-8, 0, 0), .3 if sx > 0 else .6)
        m.anims["attack"].keys("head" + k, "rotation", (0, (0, 0, 0)), (.18, (16, 0, 0)), (.3, (-6, sx * 14, 0)), (.6, (0, 0, 0)))
        m.anims["attack"].keys("jaw" + k, "rotation", (0, (0, 0, 0)), (.18, (-38, 0, 0)), (.3, (0, 0, 0)), (.6, (0, 0, 0)))
    nether.cerbero(m)
    nether.zancadas(m, 1.9, 4.6)


@mob("verdugo_infernal", "Verdugo Infernal", "infierno", 1.08, 110, 12, .24)
def _(m):
    man(m, "#8f4a3f", "smash", "spin", gl="#ff7a2b", nz=None, er=None, leg=14, lw=6.4, torso=(20, 16, 11), belly=3, arm=19, aw=7, hunch=8, pants=DARKLEATHER, boots=DARKLEATHER, bracer=DARKIRON, strap=DARKLEATHER, loin=cloth("#7a1f24"), buckle=glow("#ff8b2b"))
    y, z, w, h, d = m.A["head"]
    k = cloth("#26212a")
    head_box(m, k, 1)
    for i in range(4):
        hd(m, 0, h + i * 2.2 - .4, i * .4, w * (.86 - i * .2), 2.6, d * (.86 - i * .2), k)
    hd(m, 0, -2, 0, w + 4, 3, d + 4, k)
    for sx in (1, -1):
        fc(m, sx * 2.4, 4.6, 2.6, 1.8, glow("#ff7a2b"), 1.4)
        ts(m, sx * 10, 14.6, 0, 6, 4, 8, Mat("metal", "#5a2a2a"))
        ts(m, sx * 11, 18, 0, 1.6, 4, 1.6, IRON)
    held(m, "greataxe", mat=Mat("metal", "#6a3a3a"), n=1.4)
    done(m, heavy=True)
    nether.verdugo(m)
    nether.zancadas(m, 1.5, 2.6)


@mob("calavera_ardiente", "Calavera Ardiente", "infierno", .95, 34, 7, .33, projectile="FIRE_CHARGE", particle="FLAME")
def _(m):
    a, b, c = glow("#ff7a1f"), glow("#ffb52e"), glow("#ffe98a")
    up = 18
    m.bone("body", None, (0, up + 6, 0))
    m.bone("head", "body", (0, up + 6, 0))
    floating(m, up, (up, 0, 13, 13, 13))
    m.A["skin"] = BONE
    skull(m)
    eyes(m, "glow", a, 1.2)
    fc(m, 0, 4.6, 2.4, 2.4, BLACK)
    for i in range(5):
        fc(m, (i - 2) * 2.2, 1.6, 1.4, 2, TOOTH)
        m.cbox("jaw", (i - 2) * 2, up + 2.6, -6, 1.3, 1.6, 1, TOOTH)
    m.bone("fire", "body", (0, up + 10, 2))
    for i in range(9):
        x, zz = (i % 3 - 1) * 4.4, (i // 3 - .6) * 4.6
        m.cbox("fire", x, up + 11, zz, 4, 5 + (i * 5 % 4) * 1.4, 4, [a, b, a][i % 3])
        m.cbox("fire", x, up + 15 + (i * 5 % 4) * 1.4, zz, 2, 3, 2, c)
    for i in range(3):
        m.cbox("fire", (i - 1) * 4, up + 4 + i % 2 * 2, 8.4 + (i % 2) * 2, 3.4, 5, 5, [b, a, b][i])
    hover(m, up, "bite", "cast", 1.8)
    m.anims["idle"].fn("fire", "scale", lambda p: (0, .16 * math.sin(6.283 * p), 0), 3)
    m.anims["walk"].fn("fire", "scale", lambda p: (0, .22 * math.sin(6.283 * p), .1), 3)
    nether.calavera(m)
    nether.zancadas(m, 2.6, 2.6)


@mob("gargola", "Gárgola", "infierno", 1.0, 90, 10, .28, projectile="COBBLESTONE")
def _(m):
    s = Mat("stone", "#6d7079", "#4b4e57")
    man(m, s, "claw", "leap", gl="#ff4a3a", nz=(2.4, 2, 2), er="elf", leg=12, lw=5.6, torso=(16, 14, 10), arm=18, aw=5.6, hunch=22, head_fwd=4, claws=True, belt=None)
    teeth(m, 2.4)
    horns(m, tone(s, -.2), "ram", .8)
    back(m, "batwings", tone(s, -.1), tone(s, -.35))
    for i, x in enumerate((-5, 4)):
        ts(m, x, 13.4, 3, 5, 1.6, 4, Mat("fur", "#5d8a45", "#7aa85a"))
    m.bone("tailx", "hips", (0, 12, 4), (-20, 0, 0))
    m.cbox("tailx", 0, 9, 10, 2.6, 2.6, 13, s)
    m.cbox("tailx", 0, 8, 17, 5, 4, 3, tone(s, -.2))
    done(m, heavy=True)
    nether.gargola(m)
    nether.zancadas(m, 1.6, 3.4)


@mob("corcel_pesadilla", "Corcel de Pesadilla", "infierno", 1.08, 84, 9, .36, particle="FLAME")
def _(m):
    f, a, b = Mat("fur", "#26222e", "#3d3548"), glow("#ff6a1f"), glow("#ffc04a")
    quadruped(m, f, (12, 12, 26), 17, 4.2, (7, 11), (7.4, 8, 10), (5.6, 5, 5.4), tail="fur", attack="gore", special="charge", claws=False, feet=a, nose=None, swing=38)
    y, z, w, h, d = m.A["head"]
    side_eyes(m, glow("#ff3322"), y=.45)
    for i in range(5):
        m.cbox("neck", 0, 27 + i * 2.6, -9 - i * 2.4, 2.6, 6, 4, [a, b][i % 2])
    for i in range(3):
        hd(m, 0, h - .6 + i * .5, -2 + i * 2.6, 2, 5 - i, 2.6, [b, a, b][i])
        m.cbox("tail1", 0, 27 - i, 15 + i * 3, 4.4, 5, 4, [a, b, a][i])
        m.cbox("tail2", 0, 26 - i, 23 + i * 3, 5 - i, 5 - i, 4, [b, a, b][i])
    for sx in (1, -1):
        hd(m, sx * 2.4, h, 3, 1.8, 3.4, 1.4, f)
        fc(m, sx * 1.6, 1, .8, .8, a, 10)
    m.cbox("body", 0, 28, 0, 12.6, 2, 9, DARKLEATHER)
    nether.corcel(m)
    nether.zancadas(m, 2.6, 6.0)


@mob("jaula_almas", "Jaula de Almas", "infierno", .95, 56, 7, .25, projectile="ENDER_PEARL", particle="SOUL")
def _(m):
    up, g = 14, glow("#59ffe0")
    m.bone("body", None, (0, up + 12, 0))
    for y in (up, up + 22):
        m.cbox("body", 0, y, 0, 15, 2.4, 15, DARKIRON)
    m.cbox("body", 0, up + 24, 0, 10, 3, 10, DARKIRON)
    m.cbox("body", 0, up + 27, 0, 5, 3, 5, tone(DARKIRON, .15))
    for i in range(4):
        m.cbox("body", 0, up + 30 + i * 2.6, 0, 3.4 if i % 2 else 1.4, 2.8, 1.4 if i % 2 else 3.4, IRON)
    for a in (-6.4, -2.2, 2.2, 6.4):
        for q in (-6.4, 6.4):
            m.cbox("body", a, up + 2, q, 1.4, 20.4, 1.4, IRON)
            if abs(a) < 6:
                m.cbox("body", q, up + 2, a, 1.4, 20.4, 1.4, IRON)
    for sx in (1, -1):
        for q in (6.4, -6.4):
            m.cbox("body", sx * 6.4, up - 3, q, 1.8, 3.4, 1.8, IRON)
    m.bone("head", "body", (0, up + 12, 0))
    floating(m, up, (up + 8, 0, 8, 8, 7), (15, 26, 15))
    m.cbox("head", 0, up + 8, 0, 8, 8.4, 7, Mat("slime", "#aef5ea", alpha=215))
    m.cbox("head", 0, up + 5, .4, 6, 3.4, 5, Mat("slime", "#7fe0d4", alpha=200))
    m.cbox("head", 0, up + 16, 0, 5, 2.6, 5, g)
    eyes(m, "dots", y=.45, sz=1.2)
    fc(m, 0, 1, 2.6, 2.4, BLACK)
    for s, sx in SIDES:
        m.bone("arm_" + s, "head", (sx * 4, up + 10, 0), (20, 0, 0))
        m.cbox("arm_" + s, sx * 5, up + 9, -5, 2, 2, 9, Mat("slime", "#aef5ea", alpha=215))
    hover(m, up, "ram", "cast", 1.6, (4, 0, 6))
    m.anims["idle"].wave("head", "position", (0, 1.6, 0), .4).wave("head", "rotation", (0, 24, 0))
    m.anims["walk"].wave("head", "position", (0, 1.6, 0), .4)
    nether.jaula(m)
    nether.zancadas(m, 2.4, 2.6)


@mob("demonio_gloton", "Demonio Glotón", "infierno", 1.15, 140, 11, .22, projectile="MAGMA_CREAM")
def _(m):
    s = skin("#a8553f")
    man(m, s, "smash", "bite", iris="#ffd22e", nz=(3, 2, 1.6), er="elf", leg=9, lw=8, torso=(22, 18, 15), belly=9, head=(11, 8, 10), arm=17, aw=7, claws=True, belt=None, loin=DARKLEATHER)
    teeth(m, 3)
    horns(m, BONE, "side", .7)
    z = -15.2
    r = Mat("skin", "#5c1424")
    m.cbox("torso", 0, 13, z, 15, 8.6, 1.4, BLACK)
    m.cbox("torso", 0, 13.4, z - .5, 11, 3.4, 1.4, r)
    for i in range(6):
        m.cbox("torso", (i - 2.5) * 2.5, 18.6, z - .8, 1.8, 3.6, 1.8, TOOTH)
        m.cbox("torso", (i - 2.5) * 2.5 + 1.1 * (-1 if i > 2 else 1), 12.6, z - .8, 1.7, 3, 1.8, TOOTH)
    m.bone("tongue", "torso", (0, 14.4, z), (24, 0, 0))
    m.cbox("tongue", 0, 13.6, z - 4.6, 5, 1.4, 9, skin("#e0506e"))
    m.cbox("tongue", 0, 9.4, z - 8.6, 5, 5.4, 1.4, skin("#e0506e"))
    held2(m, "drumstick", "l", n=1.1)
    done(m, heavy=True, swing=24)
    wag(m, "tongue", (8, 8, 0), .2)
    nether.gloton(m)
    nether.zancadas(m, 1.1, 1.9)


@mob("rueda_infernal", "Rueda Infernal", "infierno", 1.0, 66, 9, .35, particle="FLAME")
def _(m):
    k, a, b = Mat("stone", "#33282e", "#ff7a1f"), glow("#ff7a1f"), glow("#ffc04a")
    R, up = 13, 4
    m.bone("body", None, (0, up + R, 0))
    m.bone("wheel", "body", (0, up + R, 0))
    for i in range(12):
        t = math.pi * i / 6
        yy, zz = up + R + R * math.cos(t), R * math.sin(t)
        m.cbox("wheel", 0, yy - 3.6, zz, 7, 7.2, 7.2, k)
        yy, zz = up + R + (R + 4.6) * math.cos(t), (R + 4.6) * math.sin(t)
        m.cbox("wheel", 0, yy - 1.8, zz, 3.6, 3.6, 3.6, [a, b][i % 2])
    for i in range(4):
        m.box("wheel", -.9, up + R - 1, -R, 1.8, 2, 2 * R, DARKIRON, rot=("x", [0, 45, -45, 22.5][i]) if i else None)
    m.bone("head", "body", (0, up + R, 0))
    floating(m, up, (up + R - 6, 0, 12, 12, 11), (12, 34, 34))
    m.A["skin"] = BONE
    for sx in (1, -1):
        m.cbox("head", sx * 5, up + R - 6, 0, 4, 12, 11, BONE)
        m.cbox("head", sx * 7.2, up + R - .6, -2.4, 1, 4, 4, BLACK)
        m.cbox("head", sx * 7.5, up + R, -2.6, 1, 2.6, 2.6, glow("#ffe14a"))
        m.cbox("head", sx * 7.2, up + R - 4.6, -2, .9, 2, 6, BLACK)
        for i in range(3):
            m.cbox("head", sx * 7.5, up + R - 4.6, -4 + i * 2, .8, 2, 1, TOOTH)
    m.cbox("head", 0, up + R - 6, -6, 12, 12, 3, BONE)
    eyes(m, "glow", glow("#ffe14a"), 1)
    m.A["head"] = (up + R - 6, 0, 12, 12, 15)
    eyes(m, "glow", glow("#ffe14a"), 1.1)
    for i in range(5):
        fc(m, (i - 2) * 2, 1.4, 1.2, 2, TOOTH)
    hover(m, up, "ram", "dive", .8, (0, 0, 5))
    for a_, n_ in (("idle", 1), ("walk", 2)):
        m.anims[a_].fn("wheel", "rotation", lambda p, n_=n_: (-360 * n_ * p, 0, 0), n_)
    nether.rueda(m)


@mob("carnero_infernal", "Archiduque de las Llamas", "infierno", 1.4, 450, 15, .27, boss=True, projectile="FIRE_CHARGE", summon="diablillo", particle="FLAME")
def _(m):
    f = Mat("fur", "#2f2630", "#57404a")
    man(m, skin("#7a3a44"), "slash", "summon", face=False, leg=18, lw=6.6, torso=(20, 18, 11), head=(10.4, 11, 11), arm=21, aw=6.6, hunch=8, head_fwd=2, pants=f, shin=f, boots=BLACK, pads=Mat("bone", "#d9cbb0"), bracer=GOLD, belt=GOLD, buckle=glow("#ff8b2b"), loin=cloth("#5a1420", "#f2b92c"), claws=True)
    m.A["skin"] = f
    skull(m)
    muzzle(m, 6, 5, 6, tone(f, .25), fangs=False)
    eyes(m, "glow", glow("#ffcf2e"))
    beard(m, f, 9, .4)
    horns(m, Mat("bone", "#b59a70"), "ram", 1.7)
    hat(m, "crown", mat2=glow("#ff5a2a"))
    for i in range(4):
        hd(m, 0, 14.4 + i * 2, 0, 5 - i, 2.6, 5 - i, [glow("#ff7a1f"), glow("#ffb52e")][i % 2])
    ch(m, 0, 9, 6, 1.6, glow("#ff8b2b"))
    ch(m, 0, 5, 1.6, 9, glow("#ff8b2b"))
    back(m, "batwings", Mat("leather", "#5a1a28"), BLACK)
    held(m, "scythe", mat=glow("#ff9a2e"), mat2=BLACK, n=1.35)
    done(m, heavy=True)
    nether.archiduque(m)
    nether.zancadas(m, 2.0, 4.0)


# =============================================================== 15. BOSQUE DE HADAS
LEAF, LEAF2 = Mat("fur", "#4f8a3a", "#7fbe55"), Mat("fur", "#6aa544", "#8fce5e")


@mob("hada", "Hada Traviesa", "hadas", .55, 14, 4, .36, projectile="GLOWSTONE_DUST", particle="END_ROD")
def _(m):
    man(m, "#f5c9a8", "slash", "cast", iris="#a83ac9", er="elf", nz=(1.4, 1.4, 1.2), leg=15, lw=3, torso=(8, 9, 5), head=(12, 11, 10.4), arm=11, aw=2.8, chest=cloth("#e86aa8", "#ffe14a"), skirt=cloth("#f59ac9"), belt=None, hr=cloth("#f2c94a"), style="tail")
    back(m, "fairywings")
    hd(m, 0, 9.4, 0, 13, 1.4, 11.4, Mat("fur", "#6aa544", "#f06aa8"))
    held(m, "staff", mat=glow("#ffe14a"), mat2=WHITE, n=.6)
    done(m, floaty=True)


@mob("fauno", "Fauno Bailarín", "hadas", .85, 40, 6, .33, projectile="NOTE_BLOCK", particle="NOTE")
def _(m):
    f = Mat("fur", "#8a5a38", "#a87a55")
    man(m, "#d9a27c", "punch", "leap", iris="#6fa83a", er="elf", leg=13, pants=f, shin=f, boots=DARKWOOD, belt=Mat("fur", "#4f8a3a"), buckle=None, hr=cloth("#7a3f22"))
    horns(m, BONE, "ram", .7)
    beard(m, cloth("#7a3f22"), 6, .5)
    ts(m, 0, 11.6, 0, 13.4, 2, 8, LEAF)
    x, y, z, sx = m.A["hand_r"]
    for i in range(5):
        m.cbox("forearm_r", x, y - 1 + i * .3, z - 5 - i * 1.5, 1.4, 7 - i, 1.3, Mat("wood", "#d8b25a"))
    m.cbox("forearm_r", x, y + 1.6, z - 8, 1.9, 1.2, 8.4, LEATHER)
    done(m)


@mob("unicornio", "Unicornio Lunar", "hadas", 1.0, 70, 8, .36, particle="END_ROD")
def _(m):
    f = Mat("fur", "#f3f1f7", "#dcd6ec")
    quadruped(m, f, (12, 12, 25), 16, 4, (7, 10), (7.4, 8, 9), (5.4, 4.6, 5), tail="fur", attack="gore", special="charge", claws=False, feet=GOLD, nose=skin("#e8b0c0"), swing=36)
    eyes(m, iris=Mat("flat", "#8a5ad0"), y=.5)
    y, z, w, h, d = m.A["head"]
    cs = [cloth(c) for c in ("#f06aa8", "#a86ae8", "#59b9f0")]
    for i in range(6):
        m.cbox("neck", 0, 24 + i * 2.7, -7 - i * 2, 2.8, 6, 4, cs[i % 3])
    for i in range(3):
        hd(m, 0, h - .4, -1 + i * 2, 2.4, 2.6, 2.2, cs[i])
        m.cbox("tail1", (i - 1) * 1.4, 22 - i % 2, 16, 1.6, 5, 8, cs[i])
        m.cbox("tail2", (i - 1) * 1.6, 21 - i % 2, 24, 1.8, 5, 9, cs[i])
    for i in range(4):
        hd(m, 0, h - .4 + i * 2.6, -3.4 - i * .9, 2.4 - i * .5, 2.8, 2.4 - i * .5, tone(GOLD, .12 * (i % 2)) if i < 3 else glow("#fff2a8"))
    for sx in (1, -1):
        hd(m, sx * 2.6, h, 2.6, 1.8, 3, 1.2, f)


@mob("driade", "Dríade", "hadas", .92, 52, 7, .29, projectile="SPORE_BLOSSOM", particle="CHERRY_LEAVES")
def _(m):
    s = skin("#9ab56a")
    man(m, s, "claw", "cast", iris="#e86a9a", er="elf", leg=15, lw=4, torso=(11, 13, 6.5), arm=16, aw=3.8, chest=Mat("wood", "#6b4a32"), pants=s, shin=Mat("wood", "#6b4a32"), skirt=LEAF, belt=Mat("flat", "#f06aa8"), buckle=None, bracer=Mat("wood", "#6b4a32"))
    y, z, w, h, d = m.A["head"]
    p, p2 = Mat("fur", "#f0a0c0", "#f8c8da"), Mat("fur", "#e880a8", "#f8c8da")
    hd(m, 0, h - 1.4, 1, 14, 5, 13, p)
    hd(m, 0, h + 3, 1, 9, 3, 9, p2)
    for sx in (1, -1):
        hd(m, sx * 6.4, -4, 2.4, 3.6, 11, 7, p2)
        hd(m, sx * 4, h + 3, 0, 1.4, 7, 1.4, Mat("wood", "#6b4a32"))
        hd(m, sx * 5.4, h + 8, 0, 4, 1.4, 1.4, Mat("wood", "#6b4a32"))
        m.cbox("arm_r" if sx > 0 else "arm_l", sx * 8, m.A["y0"] + 11.4, 0, 6, 3, 6, LEAF2)
    hd(m, 0, -7, 4.6, 11, 12, 3, p)
    done(m)


@mob("ciervo_espiritu", "Ciervo Espíritu", "hadas", 1.05, 66, 7, .34, particle="GLOW")
def _(m):
    f, g = Mat("fur", "#3f6f80", "#5f9aa8"), glow("#8dfff0")
    quadruped(m, f, (11, 11, 23), 17, 3.6, (5, 11), (8, 8, 9), (5, 4, 5), tail="short", attack="gore", special="leap", claws=False, feet=g, under=tone(f, .4))
    eyes(m, "glow", g)
    horns(m, g, "antler", 1)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * (w * .3 + 6), h * .9 + 8, 0, 1.2, 6, 1.2, g)
        hd(m, sx * (w * .3 + 5), h * .9 + 7.6, 0, 3.4, 1.2, 1.2, g)
        for i in range(4):
            m.cbox("body", sx * 5.5, 21 + (i % 2) * 3, -8 + i * 5, .8, 2, 2, g)
    m.cbox("neck", 0, 23, -14, 9, 5, 7, tone(f, .5))
    for i in range(3):
        m.cbox("body", (i - 1) * 3, 28.6, -4 + i * 5, 4, 1.6, 4, LEAF2)


@mob("gnomo_jardin", "Gnomo de Jardín", "hadas", .55, 26, 5, .29, projectile="POTATO")
def _(m):
    man(m, "#e8a585", "smash", "throw", iris="#3a6fb0", nz=(3.2, 3, 3), leg=6, lw=5, torso=(12, 10, 9), belly=3, head=(12, 10, 10.4), arm=10, aw=4.4, chest=cloth("#2f5fa8"), sleeve=cloth("#2f5fa8"), pants=cloth("#7a5a3a"), boots=DARKLEATHER, gloves=LEATHER, brow=WHITE)
    beard(m, WHITE, 11, 1)
    hat2(m, "cone", cloth("#d0342e"))
    held(m, "hammer", mat=Mat("skin", "#d13a32"), mat2=Mat("skin", "#f0dfc4"), n=.72)
    done(m)


@mob("tocon_viviente", "Tocón Refunfuñón", "hadas", .85, 48, 6, .22, projectile="OAK_SAPLING")
def _(m):
    w_ = Mat("wood", "#6b4a32")

    def top(m, b, y):
        m.cbox(b, 0, y - .2, 0, 14, .8, 14, Mat("wood", "#d8b880"))
        m.cbox(b, 0, y, 0, 8, .9, 8, Mat("wood", "#b8905a"))
        m.cbox(b, 5, y - 1, -4, 3, 8, 3, w_)
        m.cbox(b, 5, y + 6, -4, 8, 5, 8, LEAF)
        for sx in (1, -1):
            m.cbox(b, sx * 8, 0, 4, 5, 3.4, 5, tone(w_, -.1))
            m.cbox(b, sx * 7, y * .6, -8, 5, 2, 3, Mat("skin", "#e0a04a"))
        m.cbox(b, 0, y * .74, -8.6, 13, 2, 2, LEAF2)
    blob(m, w_, w_, (17, 17, 16), glow("#ffd75a", 8), True, top, w_, "solid", "bite", "slam", tone(w_, -.2))


@mob("buho_sabio", "Búho Sabio", "hadas", .9, 42, 6, .30, projectile="FEATHER", particle="ENCHANT")
def _(m):
    f = Mat("feather", "#8a6440", "#c9a070")
    flyer(m, f, (12, 14, 11), (13, 11, 10), "feather", 18, 12, f, tone(f, -.25), (2.4, 3, 2.6), 0, True, "fan", under=Mat("feather", "#efe2c4"), up=17, beak=GOLD, attack="bite", special="cast", flap=.9)
    m.bones["head"]["pivot"] = (0, 29, -2)
    for c in m.bones["head"]["cubes"] + m.bones["jaw"]["cubes"]:
        for k in ("f", "t", "org"):
            c[k] = (c[k][0], c[k][1] + 7, c[k][2] + 5)
    y, z, w, h, d = m.A["head"]
    m.A["head"] = (y + 7, z + 5, w, h, d)
    for sx in (1, -1):
        fc(m, sx * 3.1, 3, 6, 6.4, Mat("feather", "#efe2c4"))
        fc(m, sx * 3.1, 4, 4, 4.4, glow("#ffb43a", 7), 1.8)
        fc(m, sx * 2.8, 4.8, 1.8, 2.6, BLACK, 2.4)
        fc(m, sx * 3.1, 8.6, 5, 1, GOLD, 2.4)
        fc(m, sx * 3.1, 2.8, 5, .8, GOLD, 2.4)
        hd(m, sx * 5, h - .6, 0, 3, 4.6, 2, f)
    hat(m, "witch", cloth("#3a4a8c"), GOLD)


@mob("caracol_gigante", "Caracol Fortaleza", "hadas", 1.1, 110, 7, .18, projectile="SLIME_BALL", particle="ITEM_SLIME")
def _(m):
    s, c = skin("#d9b98a"), Mat("skin", "#c0563f")
    serpent(m, s, 3, 10, 7, tone(s, .3), (9, 8, 9), rise=1, attack="bite", special="spit", taper=.8)
    m.bones["neck1"]["rot"] = (52, 0, 0)
    m.bones["head"]["rot"] = (-52, 0, 0)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * 2.6, h * .8, -1, 1.6, 7, 1.6, s)
        hd(m, sx * 2.6, h * .8 + 6.4, -1, 3.4, 3.4, 3.4, WHITE)
        hd(m, sx * 2.6, h * .8 + 7, -2.6, 1.6, 2, .8, BLACK)
    m.cbox("body", 0, 7, 3, 13, 18, 20, c)
    m.cbox("body", 0, 10, 3, 15, 12, 14, tone(c, .12))
    m.cbox("body", 0, 24.6, 3, 11, 3, 13, tone(c, .1))
    for sx in (1, -1):
        m.cbox("body", sx * 7.8, 12, 3, 1.4, 8, 9, tone(c, .35))
        m.cbox("body", sx * 8.4, 14, 3, 1.2, 4, 4.6, tone(c, -.3))
    m.cbox("body", 0, 27, 3, 9, 5, 9, STONE)
    for i in range(4):
        m.cbox("body", (i % 2 - .5) * 6.6, 32, 3 + (i // 2 - .5) * 6.6, 2.6, 2.6, 2.6, STONE)
    m.cbox("body", 0, 28, -1.8, 3, 3.4, .8, BLACK)
    m.cbox("body", 0, 31, 3, 1, 9, 1, WOOD)
    m.cbox("body", 0, 36, 5.4, .8, 4, 5, cloth("#3f6fd0"))


@mob("reina_hadas", "Reina de las Hadas", "hadas", 1.15, 340, 12, .31, boss=True, projectile="AMETHYST_SHARD", summon="hada", particle="END_ROD")
def _(m):
    man(m, "#f5d3b8", "slash", "summon", iris="#3fb06a", er="elf", nz=(1.5, 1.8, 1.4), lower="ghost", leg=18, torso=(11.5, 14, 7), arm=16, aw=3.8, chest=cloth("#3f9a6a", "#ffe14a"), pants=Mat("cloth", "#5fc08a"), belt=GOLD, buckle=Mat("gem", "#f06aa8"), bracer=GOLD, hr=cloth("#e8f0f5"), style="long", sleeve=cloth("#bfeed0"))
    hat(m, "crown", Mat("gold", "#ffe08a"), Mat("gem", "#3fe0a0"))
    for i in range(4):
        m.cbox("hips", (i - 1.5) * 4, 13 - i % 2, -4.4, 4, 5, 1.2, LEAF2 if i % 2 else Mat("fur", "#f0a0c0", "#f8c8da"))
    a = Mat("slime", "#b0f5d8", alpha=180)
    y, z = m.A["back"]
    for s, sx in SIDES:
        w = m.bone("wing_" + s, "torso", (sx * 1.5, y - 2, z), (0, -sx * 22, 0))
        for dx, dy, ww, hh, c in ((8, 2, 13, 13, a), (14, 12, 8, 8, tone(a, .2)), (7, -11, 10, 12, tone(a, .1)), (10, -17, 5, 7, tone(a, .3))):
            m.cbox(w, sx * dx, y + dy - 4, z + 1, ww, hh, .5, c)
        m.cbox(w, sx * 11, y + 4, z + 1, 5, 5, .9, glow("#ffe98a", 10))
    held(m, "staff", mat=glow("#ff9ad0"), mat2=GOLD, n=1.05)
    done(m, floaty=True)
    orbiters(m, lambda m, bn, x, y, z, i: m.cbox(bn, x, y, z, 2.6, 2.6, 2.6, glow(["#ffe98a", "#ff9ad0", "#8dffc0"][i % 3])), 6, 18, 24, "hips")


# =============================================================== 16. DINOSAURIOS
@mob("tiranosaurio", "Tiranosaurio Rey", "dinosaurios", 1.75, 420, 16, .29, boss=True, summon="dilofosaurio")
def _(m):
    s = Mat("scale", "#8a4a34", "#5f3226")
    theropod(m, s, (15, 15, 22), 16, 7.4, (4, 7), (12, 11, 11), (9, 7, 10), "claw", 26, under=Mat("scale", "#e0b888"), bands=tone(s, -.3), spikes=tone(s, -.4), attack="bite", special="roar", swing=28)
    side_eyes(m, glow("#ffcf2e", 9), sz=1.2)


@mob("triceratops", "Triceratops", "dinosaurios", 1.25, 150, 12, .26)
def _(m):
    s = Mat("scale", "#6d8a5a", "#8fae74")
    quadruped(m, s, (18, 16, 27), 10, 7, (2, 1), (12, 11, 11), (8, 6, 5), tail="croc", attack="gore", special="charge", claws=False, nose=None, snout_mat=Mat("bone", "#c9b48a"), under=Mat("scale", "#d9cf9a"), swing=26)
    y, z, w, h, d = m.A["head"]
    fr = Mat("scale", "#c9693f", "#f0b04a")
    for i, (ww, yy, hh) in enumerate(((22, 1, 7), (25, 6, 8), (18, 13, 5))):
        hd(m, 0, yy, 6 + i * .8, ww, hh, 2.4, tone(fr, .06 * i))
        hd(m, 0, yy + .8, 4.8 + i * .8, ww * .7, hh - 1, 1, tone(fr, .3))
    for i in range(5):
        hd(m, (i - 2) * 4.6, 17 - abs(i - 2) * 1.8, 7.6, 2, 3, 2, BONE)
    for sx in (1, -1):
        for i in range(4):
            hd(m, sx * 3.6, 9.4 + i * 1.5, -3 - i * 3, 2.8 - i * .5, 2.8 - i * .5, 4, tone(BONE, .07 * i))
    hd(m, 0, 6, -9.4, 2.4, 4.4, 2.4, BONE)
    side_eyes(m, glow("#ffb42e", 6))


@mob("estegosaurio", "Estegosaurio", "dinosaurios", 1.25, 140, 10, .23)
def _(m):
    s, p = Mat("scale", "#5a7a8a", "#7f9fae"), Mat("scale", "#e07a3a", "#f5c04a")
    quadruped(m, s, (16, 15, 30), 9, 6.4, (6, -4), (7, 6.6, 8), (4.6, 3.6, 4), tail="croc", attack="bite", special="stomp", claws=False, nose=None, under=Mat("scale", "#d9cf9a"), swing=26)
    side_eyes(m, WHITE)
    for i in range(6):
        hh = 12 - abs(i - 2.5) * 2.6
        for k in (1, -1):
            zz = -12 + i * 4.8 + (k > 0) * 2.2
            m.cbox("body", k * 2.6, 23.6, zz, 1.4, hh * .7, 4.8, p)
            m.cbox("body", k * 2.6, 23.6 + hh * .68, zz, 1.2, hh * .35, 2.8, tone(p, .15))
    for i in range(2):
        for sx in (1, -1):
            m.cbox("tail2", sx * 3.4, 15, 31 + i * 5, 6, 1.6, 1.6, BONE)
            m.cbox("tail2", sx * 6.6, 15.2, 32 + i * 5, 2.4, 1.2, 1.2, tone(BONE, .2))


@mob("anquilosaurio", "Anquilosaurio", "dinosaurios", 1.15, 170, 11, .21)
def _(m):
    s, a = Mat("scale", "#9a7a4a", "#7a5c34"), Mat("stone", "#6b5a44", "#4a3c2c")
    quadruped(m, s, (22, 11, 28), 6, 6.4, (3, -1), (11, 8, 9), (8, 4.6, 3.4), tail="thin", attack="bite", special="stomp", claws=False, nose=None, under=tone(s, .3), swing=22)
    side_eyes(m, glow("#ffb42e", 6), y=.4)
    m.cbox("body", 0, 13, 0, 24, 4, 27, a)
    m.cbox("body", 0, 16.6, 0, 19, 3, 23, tone(a, .1))
    for i in range(4):
        for j in range(4):
            m.cbox("body", (j - 1.5) * 5.4, 18.4, -9 + i * 6, 2.8, 3.4, 2.8, tone(BONE, -.1))
        for sx in (1, -1):
            m.cbox("body", sx * 13, 13, -9 + i * 6, 5, 2.6, 2.8, BONE)
    hd(m, 0, 7.4, 0, 12, 2.4, 8, a)
    for sx in (1, -1):
        hd(m, sx * 6.4, 6, 3, 4, 2.4, 2.4, BONE)
    m.cbox("tail1", 0, 12.4, 17, 5, 5, 10, s)
    m.cbox("tail2", 0, 12, 24, 4, 4, 9, s)
    m.cbox("tail2", 0, 9.4, 31, 12, 9, 8, a)
    m.cbox("tail2", 0, 11, 31, 14, 5, 5, tone(a, .1))


@mob("braquiosaurio", "Braquiosaurio", "dinosaurios", 1.7, 220, 13, .20)
def _(m):
    s = Mat("scale", "#5f8f9a", "#87b5b9")
    quadruped(m, s, (17, 15, 26), 14, 6.8, (4, 4), (8, 7, 9), (6.4, 4, 4), tail="croc", attack="bite", special="stomp", claws=False, nose=None, under=Mat("scale", "#d9e0c4"), swing=20)
    y, z, w, h, d = m.A["head"]
    lift, fwd = 20, -7
    for b in ("head", "jaw"):
        q = m.bones[b]
        q["pivot"] = (q["pivot"][0], q["pivot"][1] + lift, q["pivot"][2] + fwd)
        for c in q["cubes"]:
            for k in ("f", "t", "org"):
                c[k] = (c[k][0], c[k][1] + lift, c[k][2] + fwd)
    m.A["head"] = (y + lift, z + fwd, w, h, d)
    for i in range(5):
        m.cbox("neck", 0, 22 + i * 5, -14 - i * 2.1, 9.4 - i * .7, 6.4, 9 - i * .7, tone(s, .03 * i))
    side_eyes(m, WHITE, y=.45)
    hd(m, 0, h - .6, .4, 5, 2.6, 5, tone(s, .12))
    for i in range(4):
        m.cbox("body", (-1) ** i * 4, 28.6, -8 + i * 5, 5, 1.2, 4, tone(s, -.25))


@mob("pterodactilo", "Pterodáctilo", "dinosaurios", 1.05, 48, 8, .34)
def _(m):
    s = Mat("scale", "#a8693f", "#d09a5a")
    flyer(m, s, (8, 8, 13), (6.4, 6.4, 8), "bat", 26, 14, Mat("leather", "#c98a4a"), tone(s, -.3), (3.4, 2.6, 9), 5, True, "none", up=20, beak=Mat("bone", "#e8c46a"), attack="bite", special="dive", flap=.9)
    eyes(m, iris=glow("#ff5a2a", 7), y=.5)
    for i in range(4):
        hd(m, 0, 4.4 + i * 1.5, 3 + i * 2.6, 1.8, 3, 3.4, Mat("scale", "#d8433a", "#f0a04a"))


@mob("dilofosaurio", "Dilofosaurio Escupidor", "dinosaurios", 1.0, 52, 7, .33, projectile="SLIME_BALL", particle="ITEM_SLIME")
def _(m):
    s, f = Mat("scale", "#3f7a4a", "#6aa85a"), Mat("skin", "#f0953a")
    theropod(m, s, (9, 9, 16), 14, 4.4, (3, 8), (7.4, 7.4, 8), (5, 3.8, 6), "claw", 20, bands=tone(s, -.35), attack="bite", special="spit")
    side_eyes(m, glow("#ffe14a", 8))
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        for i in range(3):
            hd(m, sx * 2, h - .4 + i * 1.5, -3 + i * 2, 1, 2.4, 4, Mat("skin", "#d8433a"))
            hd(m, sx * (4.8 + i * 2.6), -1.4 + i * .5, 2.4, 2.8, 9 - i * 1.6, .9, [f, tone(f, .25), Mat("skin", "#d8433a")][i])
    hd(m, 0, -5, 2.4, 8, 5, .9, f)


@mob("paquicefalosaurio", "Paquicefalosaurio", "dinosaurios", 1.0, 64, 9, .33)
def _(m):
    s = Mat("scale", "#7a5a9a", "#9f80bf")
    theropod(m, s, (10, 10, 16), 13, 5, (3, 6), (9, 8, 8.6), (6, 4, 3.6), "claw", 18, under=Mat("scale", "#e6d9b8"), attack="charge", special="stomp")
    y, z, w, h, d = m.A["head"]
    b = Mat("bone", "#d9a86a")
    hd(m, 0, h - .4, .4, 9, 3.4, 8.4, b)
    hd(m, 0, h + 2.8, .6, 6.4, 2.2, 6, tone(b, .12))
    for i in range(6):
        t = math.pi * i / 5
        hd(m, 5 * math.cos(t), h - .4, 1 + 4.6 * math.sin(t), 1.6, 1.6, 1.6, BONE)
    side_eyes(m, glow("#ffb42e", 7), y=.48)


@mob("espinosaurio", "Espinosaurio", "dinosaurios", 1.4, 180, 13, .27, projectile="COD")
def _(m):
    s, v = Mat("scale", "#4a6a7f", "#6f93a5"), Mat("skin", "#c9503a")
    theropod(m, s, (13, 13, 24), 13, 6.4, (6, 5), (8.4, 8, 10), (6, 4.4, 13), "claw", 26, under=Mat("scale", "#d9d0a8"), attack="bite", special="spin", swing=28)
    side_eyes(m, glow("#ffcf2e", 8))
    for i in range(8):
        hh = 15 - abs(i - 3.4) * 2.8
        m.cbox("body", 0, 26, -10 + i * 3, 1, hh, 3.1, v if i % 2 else tone(v, .12))
        m.cbox("body", 0, 26, -11.4 + i * 3, 1.5, hh + 1, .7, tone(s, -.3))


@mob("parasaurolofo", "Parasaurolofo", "dinosaurios", 1.25, 96, 8, .30, projectile="NOTE_BLOCK", particle="NOTE")
def _(m):
    s, c = Mat("scale", "#d0a03f", "#a87a2c"), Mat("scale", "#2f8f9a", "#59c0c0")
    theropod(m, s, (12, 13, 20), 15, 6, (4, 9), (7.6, 8, 9), (6, 4, 6), "claw", 24, under=Mat("scale", "#f0e2b8"), beak=Mat("bone", "#8a6a3f"), bands=c, attack="stomp", special="roar", feet=tone(s, -.25))
    side_eyes(m, WHITE)
    for i in range(5):
        hd(m, 0, 6 + i * 1.9, 3 + i * 2.8, 2.8 - i * .2, 3, 3.6, tone(c, .06 * i))


# =============================================================== 17. ROBOTS
CY, OR = glow("#59e0ff"), glow("#ffa02e")


def screen(m, c=CY, mouth=True):
    """Cara de pantalla."""
    y, z, w, h, d = m.A["head"]
    fc(m, 0, h * .2, w * .84, h * .62, BLACK, 1)
    for sx in (1, -1):
        fc(m, sx * w * .2, h * .46, w * .18, h * .22, c, 1.6)
    if mouth:
        fc(m, 0, h * .29, w * .36, h * .08, c, 1.6)


@mob("androide_soldado", "Androide Soldado", "robots", .92, 56, 8, .29, projectile="FIREWORK_ROCKET", particle="ELECTRIC_SPARK")
def _(m):
    a, b = Mat("metal", "#d5dbe5"), Mat("metal", "#3a6fb0")
    man(m, a, "shoot", "charge", face=False, leg=14, lw=5, torso=(14, 14, 8.5), head=(9.4, 9, 9), arm=15, aw=4.6, chest=b, pads=b, gloves=DARKIRON, boots=b, belt=DARKIRON, buckle=OR)
    head_box(m, a)
    screen(m)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, h - .2, 0, 7, 1.6, 7, b)
    for sx in (1, -1):
        hd(m, sx * 5.2, 3, 0, 1.6, 4, 4, b)
        hd(m, sx * 5.4, 6.4, 1, .8, 7 if sx > 0 else 4, .8, DARKIRON)
    ch(m, 0, 7, 5, 5, a)
    ch(m, 0, 8, 3, 3, CY, 1.4)
    held2(m, "blaster", "l")
    held2(m, "blaster")
    done(m)


@mob("dron_vigilante", "Dron Vigilante", "robots", .85, 28, 5, .33, projectile="FIREWORK_ROCKET", particle="ELECTRIC_SPARK")
def _(m):
    a, up = Mat("metal", "#4b5468"), 20
    m.bone("body", None, (0, up + 5, 0))
    m.cbox("body", 0, up, 0, 13, 9, 13, a)
    m.cbox("body", 0, up + 8.6, 0, 9, 2.4, 9, tone(a, .2))
    m.cbox("body", 0, up - 2, 0, 8, 2.4, 8, tone(a, -.2))
    m.bone("head", "body", (0, up + 4, -5))
    floating(m, up, (up, 0, 13, 9, 13))
    m.cbox("head", 0, up + 1, -7, 8.6, 7.4, 2, DARKIRON)
    m.cbox("head", 0, up + 2, -8, 5.4, 5.4, 1.4, glow("#ff3b30"))
    m.cbox("head", 0, up + 3.2, -8.8, 2.4, 2.8, 1, WHITE)
    spin = {}
    for i, (x, z) in enumerate(((12, -10), (-12, -10), (12, 10), (-12, 10))):
        m.box("body", min(x, 0), up + 6, z - 1, abs(x), 1.8, 2, DARKIRON)
        m.cbox("body", x, up + 5, z, 4, 4.4, 4, a)
        m.cbox("body", x, up + 4, z, 2, 1.4, 2, glow("#59ff9a", 9))
        b = m.bone(f"rotor{i}", "body", (x, up + 10, z))
        m.cbox(b, x, up + 9.6, z, 15, .7, 1.8, Mat("metal", "#cfd8e3"))
        m.cbox(b, x, up + 9.6, z, 1.8, .7, 15, Mat("metal", "#cfd8e3"))
        spin[b] = 2 if i in (0, 3) else -2
    for sx in (1, -1):
        m.cbox("body", sx * 5, up - 4, -4, 2.4, 2.4, 9, tone(a, -.3))
        m.cbox("body", sx * 5, up - 3.6, -8.8, 1.4, 1.4, 1, OR)
    hover(m, up, "ram", "shoot", .9, (3, 0, 4), spin)


@mob("tanque_bot", "Tanque Autónomo", "robots", 1.1, 140, 12, .23, projectile="FIRE_CHARGE", particle="SMOKE")
def _(m):
    g = Mat("metal", "#5f7048")

    def b(m, y):
        m.cbox("body", 0, y - .4, 0, 17, 2, 25, tone(g, .1))
        for sx in (1, -1):
            m.cbox("body", sx * 11, 6.6, 0, 6.6, 2.4, 30, tone(g, -.1))
            m.cbox("body", sx * 7, y - 4, -13.6, 3, 3, 1.4, glow("#fff2a8"))
        m.bone("head", "body", (0, y + 1, 2))
        m.cbox("head", 0, y + 1, 2, 14, 8, 15, g)
        m.cbox("head", 0, y + 8.6, 4, 8, 2.4, 8, tone(g, .15))
        m.cbox("head", 0, y + 3, -7, 6, 5, 4, tone(g, -.2))
        m.cbox("head", 0, y + 4, -17, 3.4, 3.4, 18, DARKIRON)
        m.cbox("head", 0, y + 3.2, -26, 5, 5, 4, DARKIRON)
        for sx in (1, -1):
            m.cbox("head", sx * 4.6, y + 5, -5.8, 3, 2.4, 1, glow("#ff5a2a"))
            m.cbox("head", sx * 7.6, y + 2, 4, 1.4, 5, 7, tone(g, -.25))
        m.cbox("head", 5, y + 9, 7, .8, 11, .8, DARKIRON)
        m.cbox("head", 5, y + 19, 7, 1.6, 1.6, 1.6, glow("#ff3b30"))
    rover(m, g, b, (16, 6, 26), 8, n=4, hub=IRON)


@mob("robot_sierra", "Robot Sierra", "robots", 1.0, 84, 11, .27, particle="ELECTRIC_SPARK")
def _(m):
    a = Mat("metal", "#d98a2b")
    man(m, a, "slash", "spin", face=False, leg=12, lw=6, torso=(18, 14, 11), head=(11, 7, 9), arm=16, aw=5.4, pants=DARKIRON, sleeve=DARKIRON, boots=a, belt=BLACK, buckle=None, bend=12)
    head_box(m, a)
    fc(m, 0, 2.4, 9.4, 3, BLACK)
    fc(m, 0, 3.1, 3, 1.6, glow("#ff3b30"), 1.6)
    hd(m, 0, 7, 0, 3, 3, 3, glow("#ff5a2a"))
    for i in range(4):
        ch(m, (i - 1.5) * 4, 1.4, 2.4, 3, BLACK if i % 2 else Mat("flat", "#f2c92e"))
    ch(m, 0, 7, 8, 5, DARKIRON)
    for i in range(3):
        ch(m, (i - 1) * 2.4, 8, 1.4, 2.6, [glow("#ff3b30"), OR, glow("#59ff9a")][i], 1.5)
    for sx in (1, -1):
        ts(m, sx * 5, 10, 7, 3.4, 8, 3.4, DARKIRON)
    held2(m, "saw")
    held2(m, "saw", "l")
    done(m, heavy=True)


@mob("arana_mecanica", "Araña Mecánica", "robots", .95, 60, 8, .31, projectile="FIREWORK_ROCKET", particle="ELECTRIC_SPARK")
def _(m):
    s = Mat("metal", "#8a93a5")
    bug(m, s, (12, 6, 12), (13, 9, 12), (9, 7, 6), 6, 12, 10, accent=Mat("metal", "#b03a3a"), n_eyes=6, eye=glow("#ff3b30"), special="spit", mand=True)
    m.cbox("abdomen", 0, 18, 12, 6, 5, 6, DARKIRON)
    m.cbox("abdomen", 0, 20, 4, 2.6, 2.6, 14, DARKIRON)
    m.cbox("abdomen", 0, 20.4, -3.6, 1.8, 1.8, 1.4, OR)
    m.box("abdomen", -4, 9.4, 19.6, 8, 6, 1.4, CY)
    for sx in (1, -1):
        m.cbox("abdomen", sx * 5, 17, 15, 2, 6, 2, COPPER)


@mob("perro_robot", "Sabueso Mecánico", "robots", .85, 44, 7, .36, particle="ELECTRIC_SPARK")
def _(m):
    a, b = Mat("metal", "#c3cbd8"), Mat("metal", "#e0a52b")
    quadruped(m, a, (10, 9, 20), 11, 3.6, (4, 5), (9, 8, 8), (6, 4, 5), tail="up", attack="bite", special="leap", claws=False, feet=b, nose=DARKIRON, under=DARKIRON, snout_mat=DARKIRON)
    y, z, w, h, d = m.A["head"]
    fc(m, 0, 4.4, 8, 2.8, BLACK)
    for sx in (1, -1):
        fc(m, sx * 2, 4.9, 2.4, 1.6, CY, 1.6)
        hd(m, sx * 3, h, 1.4, 2, 4, 1.4, b)
        m.cbox("body", sx * 5, 13, 0, 1.4, 5, 13, b)
        m.cbox("body", sx * 5.4, 14.6, 0, 1.2, 1.6, 9, CY)
    m.cbox("body", 0, 20, 4, 5, 3, 7, DARKIRON)


@mob("tostadora_asesina", "Tostadora Asesina", "robots", .8, 40, 6, .30, projectile="BREAD", particle="SMOKE")
def _(m):
    a = Mat("metal", "#d5dbe5")

    def top(m, b, y):
        for z in (-3, 3):
            m.cbox(b, 0, y - .6, z, 13, 1, 3, BLACK)
            m.cbox(b, 0, y - 2, z, 10.6, 9, 2, Mat("skin", "#d9a05a"))
            m.cbox(b, 0, y - 1, z, 8.4, 6.6, 2.4, Mat("skin", "#f0d8a0"))
        m.cbox(b, 9.2, y * .4, 0, 1.4, 5, 3, DARKIRON)
        m.cbox(b, 9.6, y * .66, -4, 3, 2, 3.4, Mat("flat", "#c9302e"))
        m.cbox(b, 0, 1, 0, 18, 2.4, 14.4, DARKIRON)
    blob(m, a, a, (17, 13, 13), glow("#ff5a2a"), True, top, DARKIRON, "solid", "bite", "spit", DARKIRON)


@mob("mecha_minero", "Mecha Minero", "robots", 1.2, 160, 13, .21, projectile="COBBLESTONE")
def _(m):
    a = Mat("metal", "#e0a52b")
    man(m, a, "stab", "slam", face=False, leg=12, lw=7.4, torso=(22, 16, 14), head=(9, 8, 8), arm=19, aw=7, pants=DARKIRON, shin=a, boots=DARKIRON, sleeve=DARKIRON, belt=DARKIRON, pads=a, bend=30, head_fwd=2)
    head_box(m, Mat("slime", "#9ed8f2", alpha=95), 1)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, .6, .6, 6, 6, 6, skin("#e0a57c"))
    hd(m, 0, 5.4, .6, 7, 2, 7, Mat("metal", "#c9302e"))
    for sx in (1, -1):
        hd(m, sx * 1.6, 3, -2.8, 1.4, 1.6, .6, BLACK)
        hd(m, sx * 7, h - 2, 0, 5, 4, 4, DARKIRON)
        hd(m, sx * 7, h - 1.6, -2.4, 3.4, 3.2, 1, glow("#fff2a8"))
        ts(m, sx * 6, 12, 8.4, 3.6, 10, 3.6, DARKIRON)
    ts(m, 0, 3, 8.4, 13, 9, 5, DARKIRON)
    x, hy, hz, sx = m.A["hand_r"]
    for i in range(5):
        s_ = 10 - i * 2
        m.cbox("forearm_r", x, hy - s_ / 2 + 1, -4 - i * 3.4, s_, s_, 3.6, tone(IRON, .1 * (i % 2)))
    x, hy, hz, sx = m.A["hand_l"]
    for k in (-1, 1):
        m.cbox("forearm_l", x + k * 3.4, hy - 2, -8, 2.4, 6, 10, IRON)
        m.cbox("forearm_l", x + k * 2.2, hy - 2, -13, 2, 6, 3, tone(IRON, .2))
    done(m, heavy=True, swing=22)


@mob("monorrueda", "Monorrueda Bot", "robots", .9, 46, 7, .36)
def _(m):
    a = Mat("metal", "#3fae8a")

    def b(m, y):
        m.bones["body"]["cubes"].clear()
        m.cbox("body", 0, 9, 0, 10, 3, 8, DARKIRON)
        for sx in (1, -1):
            m.cbox("body", sx * 4.4, 5, 0, 1.6, 6, 3, DARKIRON)
        m.cbox("body", 0, 12, 0, 13, 11, 10, a)
        m.cbox("body", 0, 14, -5.2, 7, 6, 1, DARKIRON)
        m.cbox("body", 0, 15.4, -5.8, 3, 3, 1, OR)
        m.bone("head", "body", (0, 23, 0))
        m.cbox("head", 0, 22.6, 0, 3, 2.4, 3, DARKIRON)
        m.A["head"] = (24.6, 0, 11, 8, 9)
        head_box(m, a)
        screen(m, glow("#59ff9a"))
        hd(m, 0, 8, 0, 1, 4, 1, DARKIRON)
        hd(m, 0, 11.6, 0, 2.6, 2.6, 2.6, glow("#ff5a2a"))
        for s, sx in SIDES:
            m.bone("arm_" + s, "body", (sx * 7.4, 21, 0), (14, 0, sx * 8))
            m.cbox("arm_" + s, sx * 8, 12, 0, 2.8, 10, 2.8, DARKIRON)
            m.cbox("arm_" + s, sx * 8, 9, -1, 5, 4, 5, a)
            for k in (-1, 1):
                m.cbox("arm_" + s, sx * 8 + k * 1.8, 6, -1.4, 1.4, 4, 3, IRON)
    rover(m, a, b, (2, 3, 4), 11, n=1, attack="ram", special="spin", y=5)
    bn = m.bones
    for s, sx in SIDES:
        for c in bn["wheel0_" + s]["cubes"]:
            for k in ("f", "t", "org"):
                c[k] = (c[k][0] - sx * 1.2, *c[k][1:])


@mob("titan_mecanico", "Titán Mecánico", "robots", 1.6, 480, 16, .22, boss=True, projectile="FIREWORK_ROCKET", summon="dron_vigilante", particle="ELECTRIC_SPARK")
def _(m):
    a, r = Mat("metal", "#8f98ab"), Mat("metal", "#b03030")
    man(m, a, "smash", "throw", face=False, leg=15, lw=8, torso=(24, 18, 14), head=(10, 9, 9.6), arm=21, aw=7.6, pants=DARKIRON, shin=r, boots=DARKIRON, sleeve=DARKIRON, gloves=r, belt=DARKIRON, buckle=OR, chest=r, bend=20, head_fwd=2)
    head_box(m, a)
    fc(m, 0, 4, 8.6, 2.6, glow("#59e0ff"), 1.6)
    fc(m, 0, 0, 5, 3, DARKIRON, 2)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, h - .4, 0, 2, 5, 9, GOLD)
    for sx in (1, -1):
        hd(m, sx * 5.8, 3, 0, 2, 7, 4, GOLD)
        # lanzamisiles en los hombros
        ts(m, sx * 14, 18, 1, 11, 9, 13, a)
        for i in range(4):
            ts(m, sx * 14 + (i % 2 - .5) * 4.6, 19.2 + (i // 2) * 3.6, -5.8, 2.8, 2.8, 1.4, glow("#ff7a2b"))
        ts(m, sx * 7, 4, 9, 5, 12, 5, DARKIRON)
        ts(m, sx * 7, 2, 9, 4, 2.4, 4, glow("#59e0ff"))
        s = "r" if sx > 0 else "l"
        arm(m, s, 2, 10.6, 8, a)
        arm(m, s, 5, 11, 1.4, glow("#59e0ff"))
    ch(m, 0, 7, 9, 9, DARKIRON, 1.6)
    ch(m, 0, 8.6, 6, 6, glow("#59e0ff"), 2.4)
    for sx in (1, -1):
        ch(m, sx * 8, 11, 5, 3, GOLD, 1.4)
    done(m, heavy=True, swing=24)


# =============================================================== 18. ORIENTE
@mob("samurai", "Samurái Errante", "oriente", .95, 62, 9, .29)
def _(m):
    r = Mat("scale", "#8f2430", "#c9a24a")
    man(m, "#e0b088", "slash", "charge", iris="#3a2a22", chest=r, sleeve=cloth("#2b2f45"), pants=cloth("#2b2f45"), shin=DARKIRON, boots=DARKLEATHER, gloves=DARKLEATHER, skirt=r, pads=r, belt=cloth("#e8dcc0"), buckle=None, leg=14)
    hat(m, "kabuto")
    held(m, "katana", mat2=cloth("#2b2f45"), n=1.1)
    m.box("hips", -9, 10, -4, 1.6, 1.8, 16, cloth("#2b2f45"))
    ts(m, -4, 4, 6, 1, 24, 1, DARKWOOD)
    ts(m, 0, 20, 6, 8, 8, .8, cloth("#e8dcc0", "#8f2430"))
    done(m)


@mob("ninja_sombra", "Ninja de las Sombras", "oriente", .85, 34, 8, .38, projectile="FLINT", particle="SMOKE")
def _(m):
    k = cloth("#2a2d3d")
    man(m, "#e0b088", "stab", "throw", iris="#d9302a", **suit(k), boots=k, gloves=k, bracer=DARKIRON, belt=cloth("#b32638"), buckle=None, torso=(11.5, 13, 6.5), nz=None, er=None)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, -.6, 0, w + 1.2, h * .5, d + 1.2, k)
    hd(m, 0, h * .82, 0, w + 1.2, h * .32, d + 1.2, k)
    hd(m, 0, h * .3, d * .4, w + 1.2, h * .6, d * .3, k)
    fc(m, 0, h * .84, 6, 2, IRON, 2.4)
    m.bone("cape", "torso", (0, y, 4), (-20, 0, 0))
    for sx in (1, -1):
        m.cbox("cape", sx * 2, y - 12, 5, 2.4, 12, .8, cloth("#b32638"))
    ts(m, 0, 11, 0, 10, 3, 8, cloth("#b32638"))
    m.box("torso", -1, m.A["y0"] + 1, 4.4, 2, 17, 2, DARKWOOD, rot=("z", 45), org=(0, m.A["y0"] + 8, 5))
    held(m, "katana", n=.85)
    held(m, "dagger", "l")
    done(m)


@mob("oni", "Oni Rojo", "oriente", 1.2, 140, 13, .25)
def _(m):
    man(m, "#c9382e", "smash", "roar", gl="#ffe14a", nz=(3.4, 2.4, 2.4), er="elf", leg=14, lw=7, torso=(21, 17, 12), belly=3, head=(12, 11, 11), arm=20, aw=7.4, hunch=8, loin=Mat("stripe", "#e8a02e", "#2a2024"), pants=Mat("stripe", "#e8a02e", "#2a2024"), shin=skin("#c9382e"), belt=cloth("#e8dcc0"), bracer=GOLD, claws=True)
    teeth(m, 3)
    horns(m, BONE, "up", 1.2)
    hair(m, cloth("#f0ece4"), "long")
    for i in range(5):
        t = i - 2
        ch(m, t * 4, 13 - (2 - abs(t)) * 1.3, 2.6, 2.6, Mat("wood", "#5a3a26"), 1.6)
    held(m, "club", mat=DARKIRON, mat2=cloth("#e8dcc0"), n=1.45)
    done(m, heavy=True)


@mob("kitsune", "Kitsune de Nueve Colas", "oriente", .95, 70, 8, .35, projectile="FIRE_CHARGE", particle="SOUL_FIRE_FLAME")
def _(m):
    f, t = Mat("fur", "#f3efe8", "#e0d6c8"), glow("#7dd8ff", 11)
    quadruped(m, f, (10, 10, 21), 12, 3.4, (4, 6), (9, 8.4, 8.4), (4, 3, 5), tail="none", attack="bite", special="leap", feet=Mat("fur", "#c9382e"), nose=BLACK, swing=34)
    m.bones["tail1"]["cubes"].clear()
    m.bones["tail2"]["cubes"].clear()
    eyes(m, iris=glow("#ff5a2a", 8), y=.5)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * 3, h - .4, .6, 3, 5, 1.6, f)
        hd(m, sx * 3.2, h + 4, .8, 1.6, 2.4, 1.2, Mat("fur", "#c9382e"))
        fc(m, sx * 3.4, 2, 1.6, 1, Mat("flat", "#c9382e"), 1.2)
    fc(m, 0, 6.6, 1.6, 2.6, Mat("flat", "#c9382e"), 1.2)
    for i in range(9):
        a = (i - 4) * 21
        b = m.bone(f"cola{i}", "body", (0, 19, 9), (-34 + abs(i - 4) * 4, 0, a))
        for k, (yy, s) in enumerate(((19, 2.4), (24, 3.4), (29, 4.2), (34, 3.4))):
            m.cbox(b, 0, yy, 11, s, 5.4, s, f if k < 3 else t)
        wag(m, b, (6, 0, 4), i / 9)


@mob("dragon_oriental", "Dragón de Jade", "oriente", 1.15, 140, 11, .29, projectile="EMERALD", particle="HAPPY_VILLAGER")
def _(m):
    s = Mat("scale", "#2f9a6a", "#a8e0a0")
    serpent(m, s, 8, 9, 8, Mat("scale", "#f0d890"), (10, 8, 11), rise=3, spikes=Mat("feather", "#e8543a"), fin=Mat("feather", "#e8543a"), attack="bite", special="spit", taper=.6)
    m.bones["neck1"]["rot"], m.bones["head"]["rot"] = (64, 0, 0), (-76, 0, 0)
    eyes(m, iris=glow("#ffd22e", 9), brow=GOLD)
    horns(m, GOLD, "antler", 1)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, 2.6, -d / 2 - 2.6, 7, 4, 6, tone(s, .15))
    hd(m, 0, 6, -d / 2 - 4.6, 4, 1.6, 2, GOLD)
    for sx in (1, -1):
        for i in range(3):
            hd(m, sx * (4.4 + i * 1.8), 4 + i * 1.6, -d / 2 - 4 + i * 2.6, 2.4, .8, 3.4, GOLD)
            hd(m, sx * (w / 2 + 1), 1 + i * 2.6, 3 + i, 2, 3, 5, Mat("feather", "#e8543a"))
        hd(m, sx * 2.6, .6, -d / 2 - 4.6, 1, 2.2, 1, TOOTH)
        for b, zz in (("body", 0), ("seg4", 36)):
            m.cbox(b, sx * 6.4, 0, zz, 4, 4, 4, tone(s, -.1))
            m.cbox(b, sx * 7, 0, zz - 3, 4, 1.6, 4, GOLD)
    m.cbox("jaw", 0, y - 5, z - d / 2 + 1, 4, 5, 2, Mat("feather", "#f3efe8"))


@mob("kappa", "Kappa", "oriente", .82, 46, 7, .28, projectile="WATER_BUCKET", particle="SPLASH")
def _(m):
    s, y_ = Mat("skin", "#5f9a5a"), Mat("skin", "#d9cf7a")
    man(m, s, "claw", "throw", gl=None, iris="#e0a02e", nz=None, er=None, leg=10, lw=5, torso=(14, 12, 9), belly=2, bellymat=y_, head=(12, 9, 11), arm=14, aw=4.4, claws=True, belt=None, hunch=10)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, 2, -6.6, 6, 3.4, 4, GOLD)
    for i in range(10):
        t = math.pi * 2 * i / 10
        hd(m, 6.2 * math.cos(t), h - 2.4, 5.6 * math.sin(t), 2.6, 3.4, 2.4, cloth("#2a2024"))
    hd(m, 0, h - .2, 0, 9, 1.4, 8, tone(s, .3))
    hd(m, 0, h + .6, 0, 7, 1, 6, Mat("slime", "#59b9f0", alpha=210))
    c = Mat("scale", "#7a5a34", "#4f3a22")
    ts(m, 0, 0, 7.4, 16, 14, 6, c)
    ts(m, 0, 2, 10.6, 12, 10, 2.4, tone(c, .12))
    held2(m, "fan", mat=Mat("cloth", "#6aa544"))
    done(m)


@mob("panda_monje", "Panda Maestro", "oriente", 1.0, 96, 10, .27)
def _(m):
    w_, k = Mat("fur", "#f1efe8", "#dcd8cc"), Mat("fur", "#2a2830", "#3f3c48")
    man(m, w_, "punch", "spin", face=False, leg=10, lw=7, torso=(18, 15, 13), belly=5, head=(14, 12, 11.4), arm=16, aw=6.4, chest=cloth("#d98a2b", "#8f2430"), sleeve=k, gloves=k, pants=cloth("#d98a2b"), shin=k, boots=k, belt=cloth("#8f2430"), buckle=None, bend=50)
    skull(m)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * 5.6, h - 1, .6, 4.6, 4.6, 2.6, k)
        fc(m, sx * 3.4, 4.6, 4.4, 4.4, k)
        fc(m, sx * 3, 5.6, 1.8, 2, WHITE, 1.8)
        fc(m, sx * 2.8, 5.8, 1, 1.4, BLACK, 2.2)
    fc(m, 0, 1.8, 6, 4, w_, 3)
    fc(m, 0, 4.4, 2.6, 1.6, k, 4)
    hat2(m, "conical")
    held(m, "spear", mat=Mat("wood", "#7fae4a"), mat2=Mat("wood", "#7fae4a"), n=.95)
    done(m, heavy=True)


@mob("tengu", "Tengu del Viento", "oriente", .98, 78, 9, .32, projectile="WIND_CHARGE", particle="CLOUD")
def _(m):
    man(m, "#c9382e", "slash", "cast", gl="#ffe14a", nz=(2, 2, 8), er="elf", leg=15, chest=cloth("#f0ece4", "#c98a2b"), sleeve=cloth("#f0ece4"), pants=cloth("#3a4a7a"), shin=cloth("#f0ece4"), boots=DARKWOOD, belt=cloth("#c98a2b"), buckle=None, brow=WHITE)
    beard(m, WHITE, 9, .7)
    hair(m, WHITE, "long")
    y, z, w, h, d = m.A["head"]
    hd(m, 0, h - .2, -2, 4, 3.4, 4, BLACK)
    for sx in (1, -1):
        ch(m, sx * 3.4, 6, 2.4, 2.4, cloth("#d98a2b"), 1.4)
    back(m, "featherwings", Mat("feather", "#2f2c38", "#57506a"))
    held2(m, "fan", mat=Mat("feather", "#4f8a3a"), n=1.15)
    held(m, "staff", "l", mat=GOLD, n=.8)
    done(m)


@mob("farolillo", "Farolillo Burlón", "oriente", .85, 26, 5, .30, projectile="FIRE_CHARGE", particle="FLAME")
def _(m):
    up, r = 16, Mat("cloth", "#d8432e")
    g = glow("#ff8b4a", 9)
    m.bone("body", None, (0, up + 9, 0))
    m.cbox("body", 0, up - 1, 0, 8, 2.4, 8, BLACK)
    for i, w in enumerate((11, 14, 15.4, 15.4, 14, 11)):
        m.cbox("body", 0, up + 1 + i * 3, 0, w, 3.1, w, g if i % 2 else r)
    m.cbox("body", 0, up + 18.6, 0, 8, 2.4, 8, BLACK)
    m.cbox("body", 0, up + 21, 0, 1.4, 5, 1.4, GOLD)
    m.bone("head", "body", (0, up + 9, 0))
    floating(m, up, (up + 1, 0, 15, 17, 16))
    eyes(m, iris=BLACK, sz=1.25, y=.52, brow=BLACK)
    fc(m, 0, 3, 9, 4.6, BLACK)
    m.bone("tongue", "body", (0, up + 6, -7.6), (20, 0, 0))
    m.cbox("tongue", 0, up + 4.6, -11, 4.6, 1.4, 8, skin("#f06a8a"))
    m.cbox("tongue", 0, up - 2, -14.6, 4.6, 7.6, 1.4, skin("#f06a8a"))
    for i in range(3):
        m.cbox("body", (i - 1) * 2, up - 6 - i % 2 * 2, 0, 1.2, 6 + i % 2 * 2, 1.2, GOLD)
    hover(m, up, "ram", "cast", 2, (5, 0, 6))
    wag(m, "tongue", (10, 14, 0), .2)


@mob("shogun_dragon", "Shogun del Dragón", "oriente", 1.25, 430, 14, .27, boss=True, projectile="FIRE_CHARGE", summon="ninja_sombra", particle="CHERRY_LEAVES")
def _(m):
    k, r = Mat("scale", "#26242e", "#c9a24a"), Mat("metal", "#a32a30")
    man(m, "#c9a088", "slash", "spin", gl="#ff4a2e", nz=None, er=None, leg=17, lw=6, torso=(19, 17, 10.5), head=(10.6, 11, 10), arm=18, aw=6, chest=k, sleeve=k, pants=k, shin=r, boots=r, gloves=r, pads=r, skirt=Mat("scale", "#a32a30", "#c9a24a"), belt=GOLD, bracer=r)
    hat(m, "kabuto", Mat("metal", "#26242e"), Mat("metal", "#a32a30"))
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        for i in range(4):
            hd(m, sx * (4 + i * 2), h + 1 + i * 2.8, -2, 2.4, 3.4, 1.6, tone(GOLD, .08 * i))
        fc(m, sx * 2.6, .6, 1.4, 3, TOOTH, 2.6)
        for i in range(3):
            ts(m, sx * (11 + i * 2), 15 - i * 2.6, 0, 4, 3, 10, tone(r, -.1 * i))
    ch(m, 0, 8, 10, 7, GOLD, 1.2)
    ch(m, 0, 9.4, 5, 4, Mat("gem", "#2f9a6a"), 1.8)
    back(m, "cape", cloth("#a32a30", "#f2b92c"))
    for sx in (1, -1):
        ts(m, sx * 7, 6, 8, 1, 26, 1, DARKWOOD)
        ts(m, sx * 7, 22, 8, 7, 10, .8, cloth("#26242e", "#f2b92c"))
    held(m, "katana", mat=glow("#ffb04a", 10), n=1.3)
    held(m, "katana", "l", mat=glow("#ffb04a", 10), n=1.3)
    done(m, heavy=True)
