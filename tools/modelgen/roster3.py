"""Mobs 181 a 260: reino, espacio, granja, circo, comida, selva, vacío y juguetes."""
import math

from bodies import *
from core import Mat
from creatures import blob, bug, flyer, orbiters, quadruped, serpent
from roster import mob
from roster2 import CY, LEAF, LEAF2, OR, SILVER, COPPER, screen

BLUE = cloth("#2f5fa8", "#f2b92c")


def trunk(m, mt, w=5, ln=22):
    """Trompa de dos tramos colgada de la cara."""
    y, z, _w, h, d = m.A["head"]
    f = z - d / 2
    m.bone("trunk1", "head", (0, y + h * .4, f), (-6, 0, 0))
    m.cbox("trunk1", 0, y + h * .4 - ln * .5, f - w * .4, w, ln * .5, w, tone(mt, .1))
    m.bone("trunk2", "trunk1", (0, y + h * .4 - ln * .48, f - w * .4), (16, 0, 0))
    m.cbox("trunk2", 0, y + h * .4 - ln * .94, f - w * .4, w * .78, ln * .48, w * .78, tone(mt, .05))
    m.cbox("trunk2", 0, y + h * .4 - ln, f - w * .8, w * .66, 3, w * 1.1, mt)


# =============================================================== 19. REINO
@mob("caballero_real", "Caballero Real", "reino", .95, 70, 8, .27)
def _(m):
    man(m, SILVER, "slash", "charge", face=False, leg=14, lw=5.2, torso=(14.5, 14, 8.5), arm=15, aw=5, chest=BLUE, sleeve=SILVER, pants=SILVER, boots=SILVER, gloves=SILVER, pads=SILVER, skirt=BLUE, belt=LEATHER)
    skull(m, SILVER, jaw=False)
    hat(m, "knight", SILVER, cloth("#2f5fa8"))
    fc(m, 0, 4.6, 7.4, 1.4, BLACK, 2.6)
    ch(m, 0, 8, 2, 5, GOLD)
    ch(m, 0, 9.6, 5, 2, GOLD)
    held(m, "sword", n=1.1)
    held(m, "shield", "l", mat=BLUE, mat2=GOLD)
    done(m)


@mob("ballestero", "Ballestero del Muro", "reino", .9, 42, 7, .28, projectile="ARROW")
def _(m):
    man(m, "#e0a884", "shoot", "leap", iris="#5a7a3a", chest=Mat("leather", "#6b4a2f"), sleeve=cloth("#7a2f33"), pants=cloth("#4a4038"), boots=DARKLEATHER, gloves=LEATHER, skirt=cloth("#7a2f33"), hr=cloth("#4a3022"))
    y, z, w, h, d = m.A["head"]
    hd(m, 0, h - 3, 0, w + 1.4, 3.6, d + 1.4, IRON)
    hd(m, 0, h - 3.4, 0, w + 6, 1, d + 6, IRON)
    hd(m, 0, h + .4, 0, w * .7, 2, d * .7, tone(IRON, .15))
    back(m, "quiver")
    held(m, "crossbow", "l", n=1.05)
    done(m)


@mob("portaestandarte", "Portaestandarte", "reino", .92, 48, 7, .29)
def _(m):
    r = cloth("#a32a30", "#f2b92c")
    man(m, "#c98f68", "stab", "roar", iris="#5a3a22", chest=r, sleeve=Mat("scale", "#9aa2ad", "#6b7280"), pants=Mat("stripe", "#a32a30", "#e8dcc0"), boots=DARKLEATHER, skirt=r, pads=IRON, belt=GOLD, hr=cloth("#2a1f1c"), leg=14)
    hat(m, "spartan", IRON, r)
    held(m, "banner", mat=r, n=1.12)
    held(m, "roundshield", "l", mat=r, mat2=GOLD, n=.8)
    done(m)


@mob("archimago", "Archimago Real", "reino", .95, 54, 8, .26, projectile="END_CRYSTAL", particle="ENCHANT")
def _(m):
    b = cloth("#3a3f9a", "#f2d94a")
    man(m, "#e8b896", "slash", "cast", iris="#59b9f0", brow=WHITE, nz=(2, 2.2, 3), leg=14, chest=b, sleeve=b, pants=b, skirt=b, boots=DARKLEATHER, belt=GOLD, hunch=6)
    beard(m, WHITE, 15, .95)
    hat(m, "witch", b, GOLD)
    back(m, "cape", b)
    held(m, "staff", mat=glow("#ffe14a"))
    held(m, "book", "l", mat=Mat("leather", "#8f2430"), mat2=glow("#59e0ff"))
    done(m)
    orbiters(m, lambda m, bn, x, y, z, i: m.cbox(bn, x, y, z, 2.6, 2.6, 2.6, glow(["#ffe14a", "#59e0ff", "#ff7ad0"][i])), 3, 16, 26, "hips")


@mob("bufon", "Bufón Siniestro", "reino", .88, 38, 7, .35, projectile="FIREWORK_ROCKET", particle="WITCH")
def _(m):
    a, b = cloth("#b32f5a", "#f2b92c"), cloth("#3a4fa8", "#f2b92c")
    man(m, "#efe6e0", "stab", "throw", iris="#c9302e", brow=BLACK, nz=(2, 2, 3.4), chest=a, sleeve=b, pants=a, shin=b, boots=a, skirt=b, belt=GOLD, torso=(11, 13, 6.5), leg=14)
    hat2(m, "jester")
    y, z, w, h, d = m.A["head"]
    for i in range(5):
        fc(m, (i - 2) * 1.5, 1 + abs(i - 2) * .6, 1.5, 1, Mat("flat", "#b3203a"), 1.4)
    for sx in (1, -1):
        fc(m, sx * 2.4, 2.8, 1.2, 1.6, Mat("flat", "#b3203a"), 1.2)
        ts(m, sx * 5, 11, 0, 5, 2.6, 9, b if sx > 0 else a)
    held(m, "dagger")
    held2(m, "lolly", "l", mat=Mat("stripe", "#b32f5a", "#3a4fa8"), n=.7)
    done(m)


@mob("paladin", "Paladín del Alba", "reino", 1.05, 120, 11, .25, projectile="GLOWSTONE_DUST", particle="END_ROD")
def _(m):
    a = Mat("metal", "#f0ead8")
    man(m, "#c98f68", "smash", "cast", iris="#e8a02e", leg=15, lw=6, torso=(18, 16, 10), arm=17, aw=6, chest=a, sleeve=a, pants=a, boots=GOLD, gloves=GOLD, pads=GOLD, bracer=GOLD, skirt=cloth("#f3efe2", "#f2b92c"), belt=GOLD, hr=cloth("#5a3a22"))
    beard(m, cloth("#5a3a22"), 5)
    hat(m, "halo")
    ch(m, 0, 5, 3, 9, glow("#ffe27a", 10))
    ch(m, 0, 9, 8, 2.6, glow("#ffe27a", 10))
    back(m, "cape", cloth("#f3efe2", "#f2b92c"))
    held(m, "hammer", mat=a, mat2=DARKWOOD, n=1.15)
    done(m, heavy=True)


@mob("catapulta", "Catapulta Viviente", "reino", 1.1, 90, 12, .21, projectile="COBBLESTONE")
def _(m):
    w_ = Mat("wood", "#8a5f38")

    def b(m, y):
        for sx in (1, -1):
            m.cbox("body", sx * 6, y, 0, 3, 12, 3, w_)
            m.box("body", sx * 6 - 1, y, 0, 2, 2, 13, DARKWOOD, rot=("x", 45), org=(sx * 6, y, 0))
            m.cbox("body", sx * 3.8, y - 3.6, -12.4, 3.6, 3.6, 1.4, WHITE)
            m.cbox("body", sx * 3.4, y - 3, -13, 1.6, 2.2, 1, BLACK)
            m.cbox("body", sx * 4, y, -12.6, 5, 1.4, 2.4, DARKWOOD, rot=("z", sx * 22.5))
        m.cbox("body", 0, y + 10, 0, 15, 2.6, 2.6, DARKIRON)
        for i in range(5):
            m.cbox("body", (i - 2) * 2.6, y - 6.8, -12.6, 1.6, 2, 1.2, TOOTH)
        m.bone("head", "body", (0, y + 9, 0), (42, 0, 0))
        m.cbox("head", 0, y + 4, 0, 2.6, 24, 2.6, w_)
        m.cbox("head", 0, y + 27, 0, 9, 2, 9, DARKIRON)
        m.cbox("head", 0, y + 28, 0, 7, 6, 7, STONE)
        m.cbox("head", 0, y + 1, 0, 6, 5, 5, STONE)
    rover(m, w_, b, (13, 5, 24), 10, WOOD, attack="throw", special="charge", hub=IRON)
    for a, T in (("attack", .9),):
        m.anims[a].keys("head", "rotation", (0, (0, 0, 0)), (.25, (16, 0, 0)), (.45, (-88, 0, 0)), (.6, (-80, 0, 0)), (T, (0, 0, 0)))


@mob("jinete_real", "Lancero a Caballo", "reino", 1.0, 110, 11, .35)
def _(m):
    f, c = Mat("fur", "#6b4a34", "#8a6448"), cloth("#2f5fa8", "#f2b92c")
    quadruped(m, f, (12, 12, 25), 16, 4.4, (6, 9), (7.6, 8, 10), (6, 5, 5), tail="fur", attack="gore", special="charge", claws=False, feet=DARKWOOD, nose=None, mane=None, swing=36)
    side_eyes(m, WHITE, y=.45, sz=.9)
    m.cbox("body", 0, 15, 1, 13.4, 13.6, 22, c)
    hd(m, 0, 2.4, -1, 8.6, 7, 6, SILVER)
    hd(m, 0, 8, 1, 2, 4, 8, cloth("#2f5fa8"))
    m.bone("rider", "body", (0, 28, 1))
    m.cbox("rider", 0, 28, 1, 9, 10, 7, SILVER)
    m.cbox("rider", 0, 29, -2.6, 6, 7, 1, c)
    m.cbox("rider", 0, 38, 1, 8, 8, 8, SILVER)
    m.cbox("rider", 0, 41, -3.2, 6, 1.2, 1, BLACK)
    m.cbox("rider", 0, 45.6, 2, 1.6, 4, 7, cloth("#c9302e"))
    for sx in (1, -1):
        m.cbox("body", sx * 7.6, 17, -1, 3.4, 12, 4, SILVER)
        m.cbox("body", sx * 7.6, 15, -2, 3.6, 2.4, 6, DARKIRON)
        m.cbox("rider", sx * 6.4, 34, 1, 4, 4, 5, SILVER)
        m.cbox("rider", sx * 6.6, 28, -2, 3, 6, 6, SILVER)
    m.cbox("rider", 7, 29, -14, 1.8, 1.8, 42, Mat("stripe", "#c9302e", "#f0ead8"))
    m.cbox("rider", 7, 28.4, -8, 4.4, 4.4, 2, GOLD)
    m.cbox("rider", 7, 29.2, -37, 1.4, 1.4, 5, STEEL)
    m.cbox("rider", -8.6, 27, -3, 1.4, 9, 7, c)
    wag(m, "rider", (2, 0, 0), .1, 1.6, 2)
    m.anims["special"].keys("rider", "rotation", (0, (0, 0, 0)), (.3, (-14, 0, 0)), (.75, (-14, 0, 0)), (1, (0, 0, 0)))


@mob("armadura_hechizada", "Armadura Hechizada", "reino", .98, 80, 9, .25, particle="SOUL")
def _(m):
    a, g = Mat("metal", "#5f6a80"), glow("#59b9ff")
    humanoid(m, a, leg=14, lw=5.4, torso=(15, 14, 9), head=(10, 10, 9.6), arm=16, aw=5.4, chest=a, pants=a, sleeve=a, boots=a, gloves=a, pads=tone(a, .2), belt=None)
    m._atk = ("slash", "spin")
    y, z, w, h, d = m.A["head"]
    hd(m, 0, 2, 1, 7, 5, 6, g)
    hat(m, "helmet", a)
    for sx in (1, -1):
        hd(m, sx * 5, 0, 1, 1.4, 7, 8, a)
    hd(m, 0, 0, 5, 10, 8, 1.4, a)
    ch(m, 0, 4, 1.4, 8, g)
    ch(m, 0, 11.4, 5, 1.2, g)
    for s in "rl":
        arm(m, s, -.6, 4.6, 1.4, g)
        px, py, _z = m.bones["shin_" + s]["pivot"]
        m.cbox("shin_" + s, px, py - .4, 0, 4.4, 1.4, 4.4, g)
    held(m, "greatsword", mat=Mat("metal", "#8fa5c9"))
    done(m, heavy=True)


@mob("rey_tirano", "Rey Tirano", "reino", 1.25, 440, 14, .25, boss=True, projectile="GOLD_NUGGET", summon="caballero_real")
def _(m):
    k, f = Mat("metal", "#3a3d4c"), Mat("fur", "#f1efe8", "#2a2830")
    man(m, "#d9a58a", "slash", "summon", iris="#c9302e", nz=(2.4, 2.6, 3), leg=16, lw=6.2, torso=(20, 17, 12), belly=3, head=(11, 11, 10.4), arm=18, aw=6.4, chest=k, sleeve=k, pants=k, boots=GOLD, gloves=GOLD, pads=GOLD, bracer=GOLD, skirt=cloth("#5a2a7a", "#f2b92c"), belt=GOLD, buckle=Mat("gem", "#d92b4b"), hr=cloth("#5f5a5a"), style="long")
    beard(m, cloth("#5f5a5a"), 9)
    hat(m, "crown")
    back(m, "cape", cloth("#5a2a7a", "#f2b92c"), f)
    ts(m, 0, 13.4, 0, 22, 4, 15, f)
    ch(m, 0, 7, 6, 6, GOLD, 1.4)
    ch(m, 0, 8.4, 3, 3, Mat("gem", "#a83ad9"), 2)
    held(m, "greatsword", mat=Mat("metal", "#e8c46a"), n=1.3)
    held(m, "towershield", "l", mat=k, mat2=GOLD, n=.95)
    done(m, heavy=True)


# =============================================================== 20. ESPACIO
GREY = skin("#a8b8a0")


@mob("marciano", "Marciano Invasor", "espacio", .75, 26, 6, .32, projectile="SLIME_BALL", particle="ELECTRIC_SPARK")
def _(m):
    s = skin("#7fc95a")
    man(m, s, "shoot", "leap", face=False, leg=10, lw=3.4, torso=(8.5, 9, 6), head=(14, 12, 12), arm=12, aw=2.8, chest=Mat("metal", "#8a5ad0"), pants=Mat("metal", "#8a5ad0"), boots=DARKIRON, gloves=DARKIRON, belt=GOLD, buckle=CY)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, 3, 0, 14, 8, 12, s)
    hd(m, 0, 10, .6, 11, 3, 10, tone(s, .1))
    hd(m, 0, 0, -1, 8, 3.4, 8, s)
    for sx in (1, -1):
        fc(m, sx * 3.6, 4, 4.4, 4.6, BLACK, 1.2)
        fc(m, sx * 4.4, 6.6, 1.2, 1.2, WHITE, 1.8)
        hd(m, sx * 3, 12.6, 0, 1, 5, 1, s)
        hd(m, sx * 3, 17, 0, 2.6, 2.6, 2.6, glow("#ffe14a"))
    fc(m, 0, 1.6, 3, .8, BLACK, 3)
    held2(m, "blaster", "l")
    done(m)


@mob("platillo_volador", "Platillo Volador", "espacio", 1.05, 70, 8, .31, projectile="SLIME_BALL", particle="ELECTRIC_SPARK")
def _(m):
    up, a = 20, Mat("metal", "#a5aec0")
    m.bone("body", None, (0, up + 4, 0))
    m.bone("disc", "body", (0, up + 3, 0))
    for i, (r, h, yy) in enumerate(((13, 2, 0), (20, 2.4, 1.8), (24, 2, 4), (18, 2, 5.8))):
        m.cbox("disc", 0, up + yy, 0, r * 1.3, h, r * .74, tone(a, .05 * i))
        m.cbox("disc", 0, up + yy, 0, r * .74, h, r * 1.3, tone(a, .05 * i))
        m.cbox("disc", 0, up + yy, 0, r * 1.06, h, r * 1.06, tone(a, .05 * i))
    for i in range(8):
        t = math.pi / 4 * i
        rr = 15.6 if i % 2 == 0 else 13.4 * 1.0
        m.cbox("disc", rr * math.cos(t), up + 3.4, rr * math.sin(t), 2.6, 2.6, 2.6, glow(["#ff5a5a", "#ffe14a", "#59ff9a", "#59b9ff"][i % 4]))
    m.cbox("body", 0, up - 2.4, 0, 8, 2.6, 8, glow("#b8ff7a", 12))
    m.bone("head", "body", (0, up + 8, 0))
    floating(m, up, (up + 8, 0, 8, 7, 7), (18, 16, 18))
    s = skin("#7fc95a")
    m.cbox("head", 0, up + 7.4, 0, 8, 7.6, 7, s)
    eyes(m, "dots", y=.4, sz=1.4)
    m.cbox("body", 0, up + 7.6, 0, 13, 9, 13, Mat("slime", "#bfe8f7", alpha=95))
    m.cbox("body", 0, up + 16.4, 0, 8, 1.6, 8, Mat("slime", "#bfe8f7", alpha=95))
    hover(m, up, "ram", "cast", 1.6, (4, 0, 5), {"disc": 1})
    wag(m, "head", (0, 20, 0))


@mob("astronauta_zombi", "Astronauta Perdido", "espacio", .95, 52, 7, .23, particle="ASH")
def _(m):
    w_, o = cloth("#e6e8ee"), Mat("flat", "#e0702b")
    man(m, "#7d9a6c", "claw", "leap", iris="#c23a2e", nz=(1.6, 1.6, 1.2), er=None, leg=12, lw=6, torso=(15, 13, 10), arm=15, aw=6, chest=w_, sleeve=w_, pants=w_, boots=DARKIRON, gloves=DARKIRON, belt=DARKIRON, buckle=o, bend=60, hunch=6)
    hat2(m, "bubble", mat2=o)
    ts(m, 0, 1, 7.6, 12, 14, 6, Mat("metal", "#c3cbd8"))
    for sx in (1, -1):
        ts(m, sx * 3, 3, 11, 3.4, 9, 2, DARKIRON)
        arm(m, "r" if sx > 0 else "l", 1, 7, 1.6, o)
    ch(m, 0, 6, 8, 4, DARKIRON)
    for i in range(3):
        ch(m, (i - 1) * 2.4, 7, 1.4, 1.8, [glow("#ff3b30"), glow("#59ff9a"), CY][i], 1.6)
    m.cbox("hips", 5, 5, -4, 2, 6, 2, Mat("cloth", "#8a8f9c"))
    done(m)


@mob("cerebro_flotante", "Cerebro en Frasco", "espacio", .9, 44, 8, .27, projectile="ENDER_EYE", particle="WITCH")
def _(m):
    up, p = 16, skin("#f09ab0")
    m.bone("body", None, (0, up + 9, 0))
    m.cbox("body", 0, up, 0, 16, 4, 14, DARKIRON)
    m.cbox("body", 0, up - 2.4, 0, 11, 2.6, 10, tone(DARKIRON, -.2))
    m.cbox("body", 0, up + 18.6, 0, 16, 3, 14, DARKIRON)
    m.bone("head", "body", (0, up + 11, 0))
    floating(m, up, (up + 5, 0, 12, 11, 11), (16, 22, 14))
    for sx in (1, -1):
        for i in range(3):
            for j in range(3):
                m.cbox("head", sx * 3, up + 6 + j * 3, (i - 1) * 3.4, 5.4 - abs(j - 1) * .6, 3, 3.4, tone(p, .08 * ((i + j) % 2)))
    m.cbox("head", 0, up + 4, 1, 3, 3, 3, tone(p, -.2))
    for sx in (1, -1):
        m.cbox("head", sx * 2.8, up + 7.4, -5.6, 3.4, 3.4, 1.6, WHITE)
        m.cbox("head", sx * 2.6, up + 8, -6.4, 1.8, 2, .8, glow("#8a3ad0"))
    m.cbox("body", 0, up + 3.8, 0, 14.6, 15, 12.6, Mat("slime", "#a8f0c0", alpha=85))
    for i in range(5):
        m.bone(f"cable{i}", "body", ((i - 2) * 3, up - 2, 0))
        m.cbox(f"cable{i}", (i - 2) * 3, up - 10 - i % 2 * 3, (i % 2) * 3 - 1, 1.4, 8.4 + i % 2 * 3, 1.4, [Mat("flat", "#c9302e"), DARKIRON][i % 2])
        m.cbox(f"cable{i}", (i - 2) * 3, up - 11.6 - i % 2 * 3, (i % 2) * 3 - 1, 2.4, 2.4, 2.4, CY)
    for sx in (1, -1):
        m.cbox("body", sx * 5, up + 21, 0, 1.2, 5, 1.2, IRON)
        m.cbox("body", sx * 5, up + 25.6, 0, 2.6, 2.6, 2.6, glow("#ff7ad0"))
    hover(m, up, "ram", "cast", 1.8, (4, 0, 4))
    for i in range(5):
        wag(m, f"cable{i}", (12, 0, 5), i * .2)


@mob("cazador_xeno", "Cazador Xeno", "espacio", 1.05, 78, 10, .35, particle="ITEM_SLIME", projectile="SLIME_BALL")
def _(m):
    s, g = Mat("scale", "#3a4a6a", "#59759f"), glow("#b8ff4a", 11)
    theropod(m, s, (9, 9, 16), 15, 4.4, (5, 8), (8, 7, 11), (6, 3.6, 5), "claw", 24, under=tone(s, -.3), spikes=g, attack="bite", special="spit", swing=38)
    for sx in (1, -1):
        for i in range(3):
            hd(m, sx * 4.2, 3 + i * 1.2, -3.6 + i * 2.6, .9, 1.6, 1.8, g)
    hd(m, 0, 5, 7, 6, 4, 9, tone(s, .1))
    hd(m, 0, 6, 13, 4, 2.6, 6, tone(s, .2))
    m.cbox("tail2", 0, 18, 31, 1.4, 6, 7, tone(BONE, -.2))


@mob("tripode_marciano", "Trípode de Guerra", "espacio", 1.3, 130, 12, .27, projectile="FIRE_CHARGE", particle="ELECTRIC_SPARK")
def _(m):
    a = Mat("metal", "#7d5a5f")

    def b(m):
        m.cbox("body", 0, 21, 0, 18, 5, 18, a)
        m.cbox("body", 0, 25.6, 0, 22, 4, 16, tone(a, .1))
        m.cbox("body", 0, 25.6, 0, 16, 4, 22, tone(a, .1))
        m.cbox("body", 0, 29.4, 0, 14, 4, 14, tone(a, .2))
        m.cbox("body", 0, 33, 0, 7, 2, 7, DARKIRON)
        m.cbox("body", 0, 24, -9.6, 9, 6, 2, DARKIRON)
        m.cbox("body", 0, 25, -10.6, 5.4, 4, 1.4, glow("#ff3b30"))
        m.cbox("body", 0, 17.4, -4, 3.4, 4, 3.4, DARKIRON)
        m.cbox("body", 0, 16.4, -7, 2.6, 2.6, 8, IRON)
        m.cbox("body", 0, 16.4, -11, 3.4, 3.4, 1.4, glow("#59ff9a"))
    radial(m, a, b, 3, 7, 22, (10, 15, 10), 3, (34, -104, -6), tip=DARKIRON, attack="slap", special="cast", amp=13, off=0, head=(23, 0, 16, 10, 18), taper=.12)


@mob("rover_lunar", "Rover Rebelde", "espacio", 1.0, 64, 7, .30, projectile="FIREWORK_ROCKET", particle="ELECTRIC_SPARK")
def _(m):
    a = Mat("metal", "#e6e8ee")

    def b(m, y):
        m.cbox("body", 0, y, 3, 11, 5, 14, Mat("gold", "#e0b04a"))
        m.cbox("body", 0, y + 11, 6, 26, 1, 13, Mat("gem", "#2f4fa0"))
        m.cbox("body", 0, y + 10.6, 6, 27, .8, 1.2, IRON)
        m.cbox("body", 0, y + 5, 6, 3, 6, 3, IRON)
        m.bone("head", "body", (0, y, -8))
        m.cbox("head", 0, y, -8, 2.4, 11, 2.4, IRON)
        m.A["head"] = (y + 10, -8.6, 12, 6.4, 6)
        head_box(m, a)
        for sx in (1, -1):
            fc(m, sx * 3, 1.4, 4, 4, DARKIRON, 2)
            fc(m, sx * 3, 2.2, 2.4, 2.4, glow("#59b9ff"), 2.8)
        m.bone("arm_r", "body", (5, y - 1, -10), (30, 0, 0))
        m.cbox("arm_r", 5, y - 2, -15, 2, 2, 11, IRON)
        for k in (-1, 1):
            m.cbox("arm_r", 5 + k * 1.6, y - 2.4, -21.6, 1.2, 2.8, 4, DARKIRON)
        m.cbox("body", -5, y + 5, 0, 1, 14, 1, IRON)
        m.cbox("body", -5, y + 17, -1.4, 8, 6, 1, a)
        m.cbox("body", -5, y + 19, -3, 2, 2, 3, OR)
    rover(m, a, b, (13, 4, 24), 8, DARKIRON, n=3, hub=IRON, attack="shoot", special="ram", y=6)


@mob("devorador_estelar", "Devorador Estelar", "espacio", 1.2, 96, 10, .32, projectile="ENDER_PEARL", particle="PORTAL")
def _(m):
    s = Mat("skin", "#2a2352")
    fish(m, s, (14, 13, 20), 18, glow("#8a5af0", 8), (12, 8, 6), 22, finm=Mat("slime", "#6a4ad0", alpha=200), dorsal=5, side=15, hsize=(14, 12, 9), special="dive")
    side_eyes(m, glow("#59ffe0"), y=.62, sz=.9)
    for i in range(16):
        a, b = (i * 7 % 13 - 6), (i * 5 % 19 - 9)
        sx = 1 if i % 2 else -1
        m.cbox("body", sx * 7.1, 20 + (i * 3 % 9), b, .6, 1, 1, glow(["#ffffff", "#ffe98a", "#8df0ff"][i % 3]))
        m.cbox("body", a * .5, 31.4, b * .8, 1, .9, 1, glow(["#ffffff", "#ffe98a", "#8df0ff"][i % 3]))


@mob("planta_alien", "Brote Alienígena", "espacio", .9, 48, 7, .22, projectile="CHORUS_FRUIT", particle="WITCH")
def _(m):
    s, g = skin("#5a3a8a"), glow("#b8ff4a", 10)

    def b(m):
        m.cbox("body", 0, 6, 0, 9, 9, 9, s)
        m.cbox("body", 0, 14, 0, 6, 8, 6, tone(s, .1))
        for i in range(6):
            t = math.pi / 3 * i
            m.cbox("body", 8 * math.cos(t), 20 + i % 2, 8 * math.sin(t), 7, 2, 7, [Mat("skin", "#e05aa0"), Mat("skin", "#f08ac0")][i % 2])
        m.cbox("body", 0, 21, 0, 13, 10, 12, tone(s, .25))
        m.cbox("body", 0, 30, 0, 9, 3, 9, tone(s, .35))
        for i in range(4):
            m.cbox("body", (i - 1.5) * 3, 32 + i % 2, (i % 2) * 3 - 1, 1, 6, 1, s)
            m.cbox("body", (i - 1.5) * 3, 37 + i % 2, (i % 2) * 3 - 1, 2.6, 2.6, 2.6, g)
    radial(m, tone(s, -.1), b, 6, 4, 7, (8, 8, 6), 3.4, (20, -58, 34), tip=g, special="cast", head=(21, 0, 13, 10, 12))
    m.bone("head", "body", (0, 21, 0))
    eyes(m, iris=g, one=True, sz=1.8, y=.36)
    fc(m, 0, 1, 7, 1.8, BLACK)
    for i in range(3):
        fc(m, (i - 1) * 2.2, 1.6, 1, 1.4, TOOTH, 1.6)


@mob("emperador_galactico", "Emperador Galáctico", "espacio", 1.25, 460, 14, .27, boss=True, projectile="ENDER_PEARL", summon="marciano", particle="PORTAL")
def _(m):
    s, k = skin("#5f8fc9"), Mat("metal", "#2f2a4a")
    man(m, s, "slash", "summon", face=False, leg=17, lw=5, torso=(15, 17, 9), head=(12, 10, 11), arm=18, aw=5, chest=k, sleeve=cloth("#6a2f9a"), pants=k, boots=GOLD, gloves=GOLD, pads=GOLD, belt=GOLD, buckle=glow("#59ffe0"), skirt=cloth("#6a2f9a", "#f2b92c"), bracer=GOLD)
    skull(m)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, h - 1, 1.6, 15, 9, 14, tone(s, .08))
    hd(m, 0, h + 7, 2, 11, 3, 10, tone(s, .16))
    for i in range(4):
        hd(m, (i - 1.5) * 3.4, h + 1 + i % 2 * 2, -5.8, 2, 1, .8, tone(s, -.3))
    for sx in (1, -1):
        fc(m, sx * 3, 4.4, 4, 2.6, glow("#ff4ad0"), 1.4)
    fc(m, 0, 2, 4, .9, BLACK, 1.6)
    hd(m, 0, h - 1.6, 1.4, 16, 2, 15, GOLD)
    hd(m, 0, h - .4, -6.4, 3, 4, 1.4, Mat("gem", "#59ffe0"))
    for sx in (1, -1):
        ts(m, sx * 6, 15, 3, 3, 13, 8, cloth("#6a2f9a", "#f2b92c"))
    ts(m, 0, 15, 6.4, 13, 14, 2, cloth("#6a2f9a", "#f2b92c"))
    back(m, "cape", cloth("#2f2a4a", "#59ffe0"))
    held(m, "staff", mat=glow("#ff4ad0"), mat2=GOLD, n=1.15)
    done(m)
    orbiters(m, lambda m, bn, x, y, z, i: (m.cbox(bn, x, y, z, 5 - i % 2 * 1.4, 5 - i % 2 * 1.4, 5 - i % 2 * 1.4, Mat("stone", ["#c9693f", "#4f8fd0", "#d9b45a", "#7a5ad0"][i])), m.cbox(bn, x, y + 2, z, 8, .8, 8, GOLD) if i == 2 else None), 4, 21, 26, "hips")


# =============================================================== 21. GRANJA
@mob("gallo_pelea", "Gallo de Pelea", "granja", .7, 26, 5, .36, projectile="EGG")
def _(m):
    f, r = Mat("feather", "#c9682e", "#f0a84a"), Mat("skin", "#d8302e")
    theropod(m, f, (10, 10, 12), 9, 3.4, (2, 8), (7, 7, 7), (3, 2.6, 4), "wing", 16, feet=Mat("skin", "#f0b52e"), beak=GOLD, plume=Mat("feather", "#1f5a4a", "#3f9a7a"), wingm=Mat("feather", "#7a2f24"), legm=f, attack="bite", special="leap", under=Mat("feather", "#7a2f24"))
    eyes(m, iris=glow("#ffb42e", 6), brow=BLACK, y=.5)
    for i in range(4):
        hd(m, 0, 6.4, -3 + i * 2, 1.4, 4 - abs(i - 1.4) * .6, 1.9, r)
    m.cbox("jaw", 0, m.A["head"][0] - 2.6, m.A["head"][1] - 3.6, 2, 3.6, 1.4, r)
    m.cbox("neck", 0, 14, -7, 9, 5, 7, Mat("feather", "#f0b04a"))
    hat(m, "bandana", cloth("#2f5fa8"))


@mob("vaca_loca", "Vaca Boxeadora", "granja", 1.0, 80, 9, .29, projectile="MILK_BUCKET")
def _(m):
    w_, b = Mat("fur", "#f0ece4", "#dcd6ca"), Mat("fur", "#3a3236")
    man(m, w_, "punch", "charge", face=False, leg=12, lw=6, torso=(18, 15, 12), belly=4, bellymat=skin("#f0a8a8"), head=(10, 10, 9.6), arm=15, aw=6, boots=DARKWOOD, belt=None, gloves=Mat("leather", "#2f6fc9"), pants=cloth("#2f5fa8"), shin=w_)
    skull(m)
    muzzle(m, 8, 5, 4, skin("#f0a8a8"), None, False)
    eyes(m, iris=Mat("flat", "#c9302e"), brow=b)
    horns(m, BONE, "up", .8)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * 6.4, 6, 1, 4.4, 2.6, 2, b)
        hd(m, sx * 2, 4.4, -8.6, 1.4, 1.2, .8, BLACK)
        x, hy, _z, _s = m.A["hand_" + ("r" if sx > 0 else "l")]
        m.cbox("forearm_" + ("r" if sx > 0 else "l"), x, hy - 3.6, 0, 8, 7, 8, Mat("leather", "#2f6fc9"))
    for x, y0, zz, a in ((-6, 9, 5.4, 6), (5, 4, 6, 5), (6, 10, -5, 5)):
        ts(m, x, y0, zz, a, 5, 3, b)
    hd(m, 3, h - 1, 0, 4, 1.8, 6, b)
    done(m, heavy=True)


@mob("cerdo_mosquetero", "Cerdo Mosquetero", "granja", .85, 44, 7, .30, projectile="CARROT")
def _(m):
    s = skin("#f0a0a0")
    man(m, s, "stab", "leap", iris="#3a6fb0", nz=None, er=None, leg=9, lw=5, torso=(14, 12, 10), belly=5, head=(11, 10, 10), arm=12, aw=4.6, chest=cloth("#2f4f9a", "#f2b92c"), sleeve=cloth("#f0ece4"), pants=cloth("#7a5a3a"), boots=DARKLEATHER, gloves=LEATHER, brow=cloth("#7a4a2a"))
    fc(m, 0, 2.6, 5.4, 4, tone(s, .15), 4)
    for sx in (1, -1):
        fc(m, sx * 1.2, 4, 1, 1.6, tone(s, -.5), 4.6)
        hd(m, sx * 4, 9.4, -2, 3.4, 3, 1.6, s)
        fc(m, sx * 2, 2, 3.4, 1, cloth("#7a4a2a"), 3)
    hat2(m, "cowboy", cloth("#2f4f9a"), GOLD)
    hd(m, -5, 11, 3, 2, 6, 6, Mat("feather", "#f0ece4"))
    back(m, "cape", cloth("#2f4f9a", "#f2b92c"), ln=14)
    held(m, "sword", n=.9)
    done(m)


@mob("oveja_explosiva", "Oveja Explosiva", "granja", .85, 28, 6, .31, projectile="TNT", fuse=True, particle="SMOKE")
def _(m):
    w_, k = Mat("fur", "#f3f0e8", "#dcd6ca"), Mat("skin", "#3a3236")
    quadruped(m, k, (10, 9, 18), 8, 3.6, (2, 4), (7.4, 8, 8), (5, 4, 3), tail="short", attack="gore", special="charge", claws=False, feet=BLACK, nose=skin("#c98a8a"))
    eyes(m, iris=glow("#ff3b30", 8), sz=1.2, y=.5)
    for i, (x, y, z, w, h, d) in enumerate(((0, 8, 0, 16, 12, 20), (0, 18, 0, 13, 4, 17), (0, 10, -8, 13, 11, 6), (0, 10, 9, 13, 9, 5))):
        m.cbox("body", x, y, z, w, h, d, tone(w_, .04 * (i % 2)))
    hd(m, 0, 6.6, .6, 8.6, 4, 8, w_)
    for sx in (1, -1):
        hd(m, sx * 5.4, 4, 1.4, 4, 2, 2.4, k)
        m.cbox("body", sx * 9, 11, -3, 3, 3, 9, Mat("flat", "#d0342e"))
    for i in range(3):
        m.cbox("body", (i - 1) * 4, 22, 0, 3.6, 3.6, 12, Mat("flat", "#d0342e"))
        m.cbox("body", (i - 1) * 4, 23, -6.6, 1, 1, 2, WHITE)
        m.cbox("body", (i - 1) * 4, 23.4, -8, 1.6, 1.6, 1.4, glow("#ffb52e"))
    m.cbox("body", 0, 21.6, 0, 13, 4.6, 2, DARKLEATHER)


@mob("ganso_furioso", "Ganso Furioso", "granja", .8, 30, 6, .35)
def _(m):
    f, o = Mat("feather", "#f5f3ee"), Mat("skin", "#f0902e")
    theropod(m, f, (11, 10, 16), 6, 3.6, (4, 18), (6.4, 6.4, 7.4), (4, 3, 5.4), "wing", 7, feet=o, beak=o, wingm=Mat("feather", "#dcd8d0"), attack="bite", special="charge", under=f)
    for i in range(4):
        m.cbox("neck", 0, 11 + i * 4.6, -9 - i * .9, 5 - i * .3, 5, 5 - i * .3, f)
    eyes(m, brow=BLACK, iris=BLACK, y=.5, sz=1.1)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + 1.6, z - 9, 12, 1, 2, STEEL)
    m.cbox("head", 7, y + 1.4, z - 9, 5, 1.4, 1.6, DARKWOOD)


@mob("cabra_montesa", "Cabra Kamikaze", "granja", .95, 56, 9, .35)
def _(m):
    f = Mat("fur", "#b5a898", "#8f8272")
    quadruped(m, f, (11, 11, 20), 12, 4, (4, 5), (8, 8, 9), (5.6, 4.4, 5), tail="up", attack="gore", special="charge", claws=False, feet=DARKWOOD, nose=skin("#c98a8a"), under=WHITE)
    side_eyes(m, glow("#ffe14a", 6), y=.5)
    horns(m, Mat("bone", "#8c7a5c"), "ram", 1.25)
    beard(m, WHITE, 7, .35)
    hat(m, "goggles", mat=COPPER)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, h - 2, .6, w + 1, 3, d - 1, LEATHER)
    m.cbox("neck", 0, 20, -13, 9, 4, 7, cloth("#c9302e"))
    m.cbox("body", 0, 23, 3, 8, 7, 8, WOOD)
    m.cbox("body", 0, 30, 3, 3, 4, 3, DARKIRON)


@mob("granjero_furioso", "Granjero Furioso", "granja", .92, 56, 8, .28, projectile="POTATO")
def _(m):
    j = cloth("#3f62a0")
    man(m, "#e8b08a", "stab", "throw", iris="#5a7a3a", nz=(2.6, 2.4, 2.6), torso=(15, 13, 9), belly=4, chest=cloth("#c9402e", "#f0e2c8"), sleeve=cloth("#c9402e", "#f0e2c8"), pants=j, boots=Mat("leather", "#5a7a3a"), hr=cloth("#b98a4a"))
    beard(m, cloth("#b98a4a"), 6)
    hat(m, "straw")
    ch(m, 0, 1, 11, 7, j, 1.2, 2)
    for sx in (1, -1):
        ch(m, sx * 4.4, 7, 2, 7, j, 1.4, .6)
        ch(m, sx * 4.4, 7, 1.4, 1.4, GOLD, 1.2, 2.8)
    hd(m, 3, 2, -8, .8, .8, 6, Mat("wood", "#e0c04a"))
    held(m, "trident", mat=IRON, n=1.05)
    done(m)


@mob("conejo_asesino", "Conejo Asesino", "granja", .7, 30, 8, .38)
def _(m):
    f = Mat("fur", "#ece6dc", "#d0c6b8")
    quadruped(m, f, (11, 10, 15), 6, 4, (1, 5), (10, 9, 9), (5, 3.6, 2), tail="short", attack="bite", special="leap", nose=skin("#f08aa0"), feet=tone(f, .1), fat=1)
    eyes(m, iris=glow("#ff2a2a", 9), brow=tone(f, -.5), y=.48)
    y, z, w, h, d = m.A["head"]
    for s, sx in SIDES:
        b = m.bone("ear_" + s, "head", (sx * 2.6, y + h, z + 1), (-14, 0, -sx * 8))
        m.cbox(b, sx * 2.6, y + h - .6, z + 1, 3.4, 12, 1.8, f)
        m.cbox(b, sx * 2.6, y + h + .6, z, 1.8, 9.6, .8, skin("#f0a0b0"))
        wag(m, b, (9, 0, 5), .2 if sx > 0 else .5)
        hd(m, sx * .9, -1.6, -6, 1.5, 3.6, 1, WHITE)
        for i in range(2):
            hd(m, sx * 5, 1.4 + i * 1.6, -5.4, 5, .5, .5, WHITE)
    m.cbox("body", 0, 12, 7.6, 6, 6, 5, WHITE)
    fc(m, 3, 0, 3, 1.4, Mat("flat", "#b3203a"), 2.6)


@mob("tractor_poseido", "Tractor Poseído", "granja", 1.15, 130, 12, .29, projectile="FIRE_CHARGE", particle="SMOKE")
def _(m):
    a = Mat("metal", "#3f8a3a")

    def b(m, y):
        m.cbox("body", 0, y - 1, -7, 11, 9, 13, a)
        m.cbox("body", 0, y + 7.6, -7, 9, 1.4, 12, tone(a, .15))
        m.cbox("body", 0, y - 1, -14, 10, 8, 1.4, DARKIRON)
        for sx in (1, -1):
            m.cbox("body", sx * 3, y + 3, -14.8, 3.4, 3.4, 1.2, glow("#ffcf3a"))
            m.cbox("body", sx * 3, y + 6.2, -14.8, 4.6, 1.2, 1.8, a, rot=("z", sx * 22.5))
            m.cbox("body", sx * 9.4, 13.4, 7, 5, 1.6, 14, a)
            for zz in (0, 11):
                m.cbox("body", sx * 6, y + 3, zz, 1.2, 14, 1.2, a)
            # ruedas traseras grandes por encima de las normales
            q = f"wheel1_{'r' if sx > 0 else 'l'}"
            m.bones[q]["cubes"].clear()
            m.bones[q]["pivot"] = (sx * 9.4, 7.4, 7)
            for r in (0, 45):
                m.box(q, sx * 9.4 - 2.4, 1.2, .8, 4.8, 12.4, 12.4, tone(Mat("leather", "#2c2a30"), r / 450), rot=("x", r) if r else None, org=(sx * 9.4, 7.4, 7))
            m.cbox(q, sx * 10.8, 4.4, 7, 2.6, 6, 6, Mat("flat", "#f2c92e"))
        for i in range(5):
            m.cbox("body", (i - 2) * 1.9, y - 1 + i % 2, -15, 1.2, 2.6, 1, TOOTH)
        m.cbox("body", 0, y - .6, 7, 9, 3, 8, LEATHER)
        m.cbox("body", 0, y + 2, 10.4, 9, 7, 2, LEATHER)
        m.cbox("body", 0, y + 16.6, 5.6, 15, 1.6, 15, a)
        m.cbox("body", 3, y + 8, -10, 1.8, 10, 1.8, DARKIRON)
        m.cbox("body", 3, y + 17.6, -10, 2.6, 1.4, 2.6, glow("#ff7a2b"))
        m.bone("head", "body", (0, y + 4, 0))
        m.cbox("head", 0, y + 6, 1.4, 6, 6, 1.4, DARKIRON)
    rover(m, tone(a, -.2), b, (11, 5, 26), 8, hub=Mat("flat", "#f2c92e"), attack="ram", special="charge", y=6)


@mob("pavo_rey", "Rey Pavo", "granja", 1.6, 360, 12, .28, boss=True, projectile="EGG", summon="gallo_pelea")
def _(m):
    f, p = Mat("feather", "#5a3526", "#8a5a3a"), Mat("feather", "#8a3f24", "#e0a04a")
    theropod(m, f, (15, 14, 15), 11, 4.6, (3, 9), (8, 8, 8), (3.6, 3, 5), "wing", 24, feet=Mat("skin", "#e0902e"), beak=GOLD, plume=p, wingm=Mat("feather", "#3f2a22", "#e0a04a"), legm=f, attack="bite", special="roar", under=tone(f, .15), hm=skin("#5f8fc9"))
    for i in range(9):
        t = math.radians(20 + i * 17.5)
        for k, (r, w, c) in enumerate(((10, 4, p), (15, 4.6, Mat("feather", "#e0a04a")), (19, 4.4, p), (22.4, 3.6, Mat("feather", "#f0ead8")))):
            m.cbox("tail1", r * math.cos(t), 14 + r * math.sin(t), 9 + k * .4, w, 5.4, 1.2, c)
    eyes(m, iris=glow("#ffcf2e", 7), brow=BLACK, y=.5)
    y, z, w, h, d = m.A["head"]
    m.cbox("jaw", 0, y - 5, z - 4, 2.4, 6.4, 2, skin("#d8302e"))
    hd(m, 1.6, 2, -6, 1.6, 5, 1.6, skin("#d8302e"))
    hat(m, "crown")
    m.cbox("neck", 0, 18, -9, 11, 5, 8, Mat("fur", "#f1efe8", "#2a2830"))


# =============================================================== 22. CIRCO
@mob("payaso", "Payaso Macabro", "circo", .9, 46, 7, .31, projectile="FIREWORK_ROCKET", particle="NOTE")
def _(m):
    a = cloth("#f0d94a", "#d0342e")
    man(m, "#f5f1ec", "smash", "throw", iris="#d0342e", brow=BLACK, er=None, nz=(3.2, 3, 3), torso=(14, 13, 9), belly=2, chest=a, sleeve=a, pants=cloth("#3f6fd0", "#f0d94a"), boots=Mat("leather", "#d0342e"), gloves=WHITE, belt=None)
    r = Mat("fur", "#d0342e", "#f06a4a")
    fc(m, 0, 3.4, 3.4, 3.4, Mat("flat", "#e8302e"), 4)
    for i in range(6):
        fc(m, (i - 2.5) * 1.4, 1 + abs(i - 2.5) * .7, 1.5, 1.4, Mat("flat", "#d0342e"), 1.2)
    for sx in (1, -1):
        hd(m, sx * 6.6, 4, 1, 5, 7, 8, r)
        fc(m, sx * 2.4, 7.8, 1, 2, Mat("flat", "#3f6fd0"), 1.2)
        px = m.bones["shin_" + ("r" if sx > 0 else "l")]["pivot"][0]
        m.cbox("shin_" + ("r" if sx > 0 else "l"), px, 0, -5, 5.6, 2.8, 6, Mat("leather", "#d0342e"))
    hd(m, 2, 9.6, -1, 5, 5, 5, Mat("cloth", "#3f6fd0"))
    hd(m, 2, 9.4, -1, 8, 1, 8, Mat("cloth", "#3f6fd0"))
    ts(m, 0, 11, 0, 16, 2.4, 13, WHITE)
    for i in range(3):
        ch(m, 0, 1.4 + i * 3.4, 2.4, 2.4, Mat("fur", "#d0342e"), 1.8, 1.4)
    held(m, "hammer", mat=Mat("skin", "#f06aa8"), mat2=Mat("stripe", "#f0d94a", "#3f6fd0"), n=1.1)
    done(m)


@mob("forzudo", "Forzudo del Circo", "circo", 1.05, 110, 12, .25)
def _(m):
    st = Mat("stripe", "#c9302e", "#f3efe6")
    man(m, "#d9a27c", "smash", "slam", iris="#4a3022", nz=(2.4, 2.2, 2.4), leg=13, lw=6.6, torso=(21, 16, 11), arm=18, aw=7.4, chest=st, pants=st, shin=skin("#d9a27c"), boots=DARKLEATHER, bracer=GOLD, belt=DARKLEATHER, brow=BLACK)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        for i in range(3):
            fc(m, sx * (1.4 + i * 1.8), 2.2 + i * .7, 2, 1.2, BLACK, 1.6)
        ts(m, sx * 6, 14.4, 0, 6, 2.4, 9, skin("#d9a27c"))
    x, hy, hz, sx = m.A["hand_r"]
    b = "forearm_r"
    m.box(b, x - 13, hy - .9, hz - 1, 26, 1.8, 1.8, IRON)
    for k in (-1, 1):
        for i, r in enumerate((9, 7)):
            m.cbox(b, x + k * (10.4 + i * 2.4), hy - r / 2, hz, 2.2, r, r, DARKIRON)
    done(m, heavy=True)


@mob("malabarista", "Malabarista", "circo", .88, 34, 6, .32, projectile="FIRE_CHARGE", particle="FLAME")
def _(m):
    a, b = cloth("#2fa88f", "#f2b92c"), cloth("#7a2f8a", "#f2b92c")
    man(m, "#c98f68", "punch", "throw", iris="#2f7f6a", chest=a, sleeve=b, pants=b, shin=a, boots=b, belt=GOLD, hr=cloth("#2a1f1c"), style="tail", torso=(11.5, 13, 6.5), leg=14)
    hat(m, "bandana", b)
    held(m, "torch", n=.8)
    held(m, "torch", "l", n=.8)
    done(m)
    y0 = m.A["y0"] + 30
    m.bone("aro", "torso", (0, y0, -6))
    for i in range(5):
        t = 2 * math.pi * i / 5
        m.cbox("aro", 10 * math.cos(t), y0 + 7 * math.sin(t), -6, 3.2, 3.2, 3.2, [Mat("flat", c) for c in ("#d0342e", "#f2c92e", "#3f6fd0", "#3fae5a", "#e86aa8")][i])
    for a_ in ("idle", "walk"):
        m.anims[a_].fn("aro", "rotation", lambda p: (0, 0, 360 * p), 1)


@mob("elefante_circo", "Elefante de Circo", "circo", 1.3, 170, 13, .24)
def _(m):
    s, c = skin("#8f95a5"), cloth("#a32a50", "#f2b92c")
    quadruped(m, s, (19, 17, 25), 11, 7, (2, 5), (14, 14, 11), (0, 0, 0), tail="thin", attack="gore", special="stomp", fat=2, claws=False, feet=tone(s, -.2), swing=24)
    y, z, w, h, d = m.A["head"]
    trunk(m, s, 5, 23)
    for s_, sx in SIDES:
        b = m.bone("ear_" + s_, "head", (sx * 6.6, y + 8, z + 2), (0, sx * 20, 0))
        m.cbox(b, sx * 11.6, y - 1, z + 2, 10, 13, 1.6, s)
        m.cbox(b, sx * 11.6, y + .6, z + 1, 7.4, 9.6, .8, skin("#d99aa5"))
        wag(m, b, (0, sx * 16, 0), .1)
        hd(m, sx * 4.6, 0, -7, 2, 2.4, 6, TOOTH)
        m.cbox("shin_f" + s_, m.bones["shin_f" + s_]["pivot"][0], 4, -7, 9, 2, 10, GOLD)
    eyes(m, "dots", y=.55, sz=.8)
    m.cbox("body", 0, 15, 1, 20.4, 14, 13, c)
    m.cbox("body", 0, 28, 1, 14, 2, 14, GOLD)
    hd(m, 0, h - 1, -1, 11, 2, 10, c)
    hd(m, 0, h + 1, -1, 5, 3, 5, GOLD)
    hd(m, 0, h + 4, -1, 2, 7, 2, Mat("feather", "#f3f0e8"))
    wag(m, "trunk1", (9, 0, 6), .1)
    wag(m, "trunk2", (14, 0, 9), .3)
    m.anims["special"].keys("trunk1", "rotation", (0, (0, 0, 0)), (.4, (80, 0, 0)), (.64, (10, 0, 0)), (1, (0, 0, 0)))


@mob("mono_platillos", "Mono de los Platillos", "circo", .7, 28, 5, .33, projectile="NOTE_BLOCK", particle="NOTE")
def _(m):
    f, r, k = Mat("fur", "#7a4f34", "#9a6c4a"), cloth("#c9302e", "#f2b92c"), skin("#e8bf98")
    man(m, f, "claw", "roar", face=False, leg=7, lw=4.4, torso=(11, 10, 8), head=(12, 11, 10), arm=14, aw=3.8, chest=r, sleeve=r, pants=Mat("stripe", "#f2c92e", "#c9302e"), shin=f, belt=GOLD, bend=60)
    skull(m, f)
    fc(m, 0, 1, 8, 4, k, 2.4)
    fc(m, 0, 4.6, 9, 4, k, 1)
    for sx in (1, -1):
        fc(m, sx * 2.4, 5, 3, 3, WHITE, 1.6)
        fc(m, sx * 2.2, 5.4, 1.4, 2, Mat("flat", "#c9302e"), 2.2)
        hd(m, sx * 7, 4, 1, 3, 5, 2, k)
    for i in range(5):
        fc(m, (i - 2) * 1.4, 1.6, 1.1, 1.6, TOOTH, 3)
    hd(m, 0, 10.8, 0, 6, 4, 6, r)
    hd(m, 0, 14.4, 0, 2, 1.4, 2, GOLD)
    for s, sx in SIDES:
        x, hy, _z, _s = m.A["hand_" + s]
        for a, b in ((10, 7), (7, 10)):
            m.cbox("forearm_" + s, x - sx * 3, hy - a / 2 + .6, 0, 1, a, b, GOLD)
        m.cbox("forearm_" + s, x - sx * 3.6, hy - 1, 0, 1.4, 3, 3, tone(GOLD, -.2))
    m.bone("tailx", "hips", (0, 7, 4), (-40, 0, 0))
    m.cbox("tailx", 0, 6, 9, 1.8, 1.8, 11, f)
    m.cbox("tailx", 0, 6, 14, 1.8, 6, 1.8, f)
    done(m)
    for s, sx in SIDES:
        m.anims["idle"].wave("arm_" + s, "rotation", (0, 0, sx * 24), 0, 2, (46, 0, -sx * 8))


@mob("mimo", "Mimo Silencioso", "circo", .9, 36, 7, .29, particle="CLOUD", projectile="GLASS_PANE")
def _(m):
    k = cloth("#23212b")
    man(m, "#f7f4ef", "punch", "cast", iris="#23212b", brow=BLACK, nz=(1.6, 1.8, 1.4), er="round", chest=Mat("stripe", "#f3efe6", "#23212b"), sleeve=Mat("stripe", "#f3efe6", "#23212b"), pants=k, boots=k, gloves=WHITE, belt=cloth("#c9302e"), buckle=None, hr=k, bend=80, torso=(11.5, 13, 6.5), leg=14)
    y, z, w, h, d = m.A["head"]
    hd(m, 1, h + .2, .4, 12, 2.4, 11, cloth("#c9302e"))
    hd(m, 1, h + 2.4, .4, 2, 1.4, 2, cloth("#c9302e"))
    fc(m, 0, 1.4, 3, 1.2, Mat("flat", "#c9302e"), 1.2)
    for sx in (1, -1):
        fc(m, sx * 2.4, 3, 1, 2, BLACK, 1.2)
        ch(m, sx * 4, 2, 1.8, 11, cloth("#c9302e"))
    done(m)
    m.bone("cubo", "torso", (0, m.A["y0"] + 8, -11))
    m.box("cubo", -9, m.A["y0"] - 2, -13, 18, 20, 1, Mat("slime", "#cfeaf5", alpha=55))
    for x in (-9, 8):
        m.box("cubo", x, m.A["y0"] - 2, -13.2, 1, 20, 1.4, Mat("slime", "#eefaff", alpha=170))
    for yy in (-2, 17):
        m.box("cubo", -9, m.A["y0"] + yy, -13.2, 18, 1, 1.4, Mat("slime", "#eefaff", alpha=170))
    m.anims["death"].keys("cubo", "scale", (0, (1, 1, 1)), (.2, (1.3, 1.3, 1)), (.5, (.05, .05, .05)), (.9, (.05, .05, .05)))
    for s, sx in SIDES:
        m.anims["idle"].wave("arm_" + s, "rotation", (6, 0, sx * 10), .25 if sx > 0 else .75, 1, (34, 0, 0))


@mob("leon_aros", "León del Aro de Fuego", "circo", 1.05, 90, 10, .34, particle="FLAME")
def _(m):
    f, n = Mat("fur", "#d9a04a", "#efc47a"), Mat("fur", "#8a4a24", "#b5683a")
    quadruped(m, f, (13, 12, 24), 11, 5, (4, 4), (11, 10, 9), (6.4, 4.6, 4.4), tail="thin", attack="bite", special="leap", snout_mat=Mat("fur", "#f3e2c0"), under=Mat("fur", "#f3e2c0"), swing=34)
    eyes(m, iris=glow("#ffcf2e", 7), brow=n, y=.55)
    y, z, w, h, d = m.A["head"]
    for x, dy, zz, a, b, c in ((0, h - 1, 2.4, 17, 6, 7), (0, -4, 2.4, 17, 5, 7), (7.4, 0, 2.4, 5, 12, 7), (-7.4, 0, 2.4, 5, 12, 7), (0, -2, 6.4, 20, 16, 5)):
        hd(m, x, dy, zz, a, b, c, tone(n, .06 * (x > 0)))
    for sx in (1, -1):
        hd(m, sx * 4, h + 3.4, -.6, 3, 3, 1.6, f)
    m.cbox("tail2", 0, 18, 27, 4.4, 4.4, 5, n)
    m.bone("aro", "body", (0, 18, 2))
    R = 16
    for i in range(12):
        t = math.pi * i / 6
        m.cbox("aro", R * math.cos(t), 18 + R * math.sin(t) - 2, 2, 8.4, 4, 2, GOLD if i % 2 else DARKIRON)
        m.cbox("aro", (R + 3) * math.cos(t), 18 + (R + 3) * math.sin(t) - 1.4, 2, 3.6, 3.6, 3, glow(["#ff7a1f", "#ffc04a"][i % 2]))
    for a_ in ("idle", "walk"):
        m.anims[a_].fn("aro", "rotation", lambda p: (0, 0, 360 * p), 1)


@mob("mago_chistera", "Mago de la Chistera", "circo", .92, 48, 7, .28, projectile="RABBIT_FOOT", particle="WITCH")
def _(m):
    k = cloth("#25232f")
    man(m, "#e8bf9e", "slash", "cast", iris="#6a2f9a", chest=k, sleeve=k, pants=k, boots=BLACK, gloves=WHITE, belt=cloth("#a32a30"), buckle=None, hr=BLACK, leg=14, nz=(1.8, 2, 2.4))
    hat(m, "top", k, cloth("#a32a30"))
    ch(m, 0, 2, 5, 11, WHITE)
    ch(m, 0, 11, 5, 2, cloth("#a32a30"), 1.6)
    for sx in (1, -1):
        for i in range(2):
            fc(m, sx * (1.2 + i * 1.5), 2 + i * .8, 1.7, .9, BLACK, 1.4)
    back(m, "cape", cloth("#25232f", "#a32a30"), cloth("#a32a30"))
    x, y, z, sx = m.A["hand_r"]
    m.box("forearm_r", x - .7, y - .7, z - 13, 1.4, 1.4, 14, BLACK)
    m.box("forearm_r", x - .8, y - .8, z - 15, 1.6, 1.6, 3, WHITE)
    x, y, z, sx = m.A["hand_l"]
    m.cbox("forearm_l", x, y - 6, -4, 8, 8, 8, k)
    m.cbox("forearm_l", x, y + 1.6, -4, 11, 1, 11, k)
    m.cbox("forearm_l", x, y + 2, -4, 5, 4.4, 5, WHITE)
    for q in (-1, 1):
        m.cbox("forearm_l", x + q * 1.4, y + 6, -4, 1.4, 5, 1, WHITE)
        m.cbox("forearm_l", x + q * 1.3, y + 4, -6.6, .9, 1, .5, Mat("flat", "#d0342e"))
    done(m)


@mob("caja_sorpresa", "Caja Sorpresa", "circo", .9, 40, 8, .27, projectile="FIREWORK_ROCKET", particle="NOTE")
def _(m):
    a, b = Mat("flat", "#d0342e"), Mat("flat", "#f2c92e")
    w = 15

    def top(m, bn, y):
        for sx in (1, -1):
            for q in (1, -1):
                m.cbox(bn, sx * 7, 0, q * 7, 2.4, 13.4, 2.4, b)
        m.box(bn, -7.5, 13, 6.4, 15, 14, 1.4, a, rot=("x", 22.5), org=(0, 13, 7))
        m.cbox(bn, 8.4, 6, 0, 2, 2, 2, IRON)
        m.cbox(bn, 10, 6, 2, 1.4, 1.4, 5, IRON)
        m.bone("muelle", bn, (0, 13, 0))
        for i in range(4):
            m.cbox("muelle", i % 2 * 1.4 - .7, 13 + i * 2.4, 0, 5.4, 1.4, 5.4, IRON)
        m.bone("clown", "muelle", (0, 22, 0))
        m.cbox("clown", 0, 22, 0, 9, 8.4, 8.6, WHITE)
        m.cbox("clown", 0, 20.6, 0, 13, 2, 12, Mat("cloth", "#3f6fd0"))
        sv = m.A
        m.A = dict(head=(22, 0, 9, 8.4, 8.6), skin=WHITE)
        for sx in (1, -1):
            m.cbox("clown", sx * 2.2, 26, -4.6, 2.2, 2.4, .9, glow("#ffd34a"))
            m.cbox("clown", sx * 2.2, 26.4, -5, .9, 1.6, .8, BLACK)
            m.cbox("clown", sx * 5.6, 25, .6, 4, 5, 6, Mat("fur", "#3fae5a"))
        m.cbox("clown", 0, 24.8, -5, 2.4, 2.4, 2, a)
        m.cbox("clown", 0, 22.8, -4.6, 6, 1.6, .9, BLACK)
        for i in range(3):
            m.cbox("clown", (i - 1) * 1.8, 23.2, -4.9, 1, 1.2, .8, TOOTH)
            m.cbox("clown", 0, 30 + i * 2.4, 0, 6 - i * 2, 2.6, 6 - i * 2, [Mat("cloth", "#3f6fd0"), Mat("cloth", "#f2c92e")][i % 2])
        m.A = sv
    blob(m, a, a, (w, 13.4, 15), glow("#ffd34a"), True, top, None, "solid", "bite", "slam")
    wag(m, "muelle", (6, 0, 12), 0, 1.4)
    for an, T, up in (("attack", .6, 10), ("special", 1.1, 14)):
        m.anims[an].keys("clown", "position", (0, (0, 0, 0)), (T * .3, (0, -5, 0)), (T * .55, (0, up * .4, -up)), (T, (0, 0, 0)))


@mob("maestro_ceremonias", "Maestro de Ceremonias", "circo", 1.2, 380, 13, .28, boss=True, projectile="FIREWORK_ROCKET", summon="payaso", particle="FLAME")
def _(m):
    r, k = cloth("#b3202e", "#f2b92c"), cloth("#23212b")
    man(m, "#e0b8a0", "slash", "summon", gl="#ffcf2e", nz=(2, 2.4, 3), leg=17, lw=5, torso=(15, 16, 9), belly=2, arm=18, aw=5, chest=r, sleeve=r, pants=WHITE, shin=k, boots=k, gloves=WHITE, pads=GOLD, belt=GOLD, skirt=r, hr=k)
    hat(m, "top", k, r)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        for i in range(4):
            fc(m, sx * (1.2 + i * 1.7), 2.4 + i * i * .35, 1.9, 1.2, BLACK, 1.8)
    for i in range(3):
        for sx in (1, -1):
            ch(m, sx * 2.6, 3 + i * 3.6, 1.6, 1.6, GOLD, 1.6, 1)
        ch(m, 0, 3.4 + i * 3.6, 6, .8, GOLD, 1.2, 1)
    ch(m, 0, 13, 6, 3, WHITE, 1.6)
    back(m, "cape", cloth("#23212b", "#b3202e"), GOLD)
    held(m, "whip", mat=glow("#ff9a2e"), n=1.2)
    held(m, "staff", "l", mat=glow("#ffcf2e"), mat2=k, n=.75)
    done(m)
    orbiters(m, lambda m, bn, x, y, z, i: (m.cbox(bn, x, y, z, 5, 6, 5, Mat("skin", ["#d0342e", "#f2c92e", "#3f6fd0", "#3fae5a"][i])), m.cbox(bn, x, y - 5, z, .5, 5, .5, WHITE)), 4, 20, 34, "hips")


# =============================================================== 23. COMIDA
BUN = Mat("skin", "#d9964a")


@mob("hamburguesa", "Hamburguesa Voraz", "comida", .85, 40, 7, .29, projectile="COOKED_BEEF")
def _(m):
    def top(m, b, y):
        q = m.bones[b]["cubes"]
        q.clear()
        m.cbox(b, 0, 2, 0, 17, 5, 17, BUN)
        m.cbox(b, 0, 6.6, 0, 18.6, 1.6, 18.6, Mat("cloth", "#6ab53a"))
        m.cbox(b, 0, 8, 0, 17.6, 3.4, 17.6, Mat("skin", "#6b3a24"))
        m.cbox(b, 0, 11.2, 0, 18, 1, 18, Mat("flat", "#f5b82e"))
        for sx in (1, -1):
            m.cbox(b, sx * 6, 9.4, -8.8, 4, 2.4, .8, Mat("flat", "#f5b82e"))
        m.bone("tapa", b, (0, 12, 8), (6, 0, 0))
        m.cbox("tapa", 0, 12, 0, 18, 4, 18, BUN)
        m.cbox("tapa", 0, 15.6, 0, 15, 3, 15, tone(BUN, .05))
        m.cbox("tapa", 0, 18.4, 0, 10, 1.6, 10, tone(BUN, .1))
        for i in range(10):
            a = i * 2.4
            m.cbox("tapa", 5.6 * math.cos(a), 18.2 if i % 2 else 18.4, 5.6 * math.sin(a), 1.2, .8, 1.8, WHITE)
        for sx in (1, -1):
            m.cbox("tapa", sx * 4, 13.4, -9.2, 4, 4, 1.2, WHITE)
            m.cbox("tapa", sx * 3.6, 13.8, -9.8, 2, 2.8, .8, BLACK)
            m.cbox("tapa", sx * 4, 17, -9.4, 5, 1.4, 1.6, tone(BUN, -.4), rot=("z", sx * 22.5))
        for i in range(6):
            m.cbox("tapa", (i - 2.5) * 2.7, 10.4, -8.6, 1.3, 2.2, 1.2, TOOTH)
        m.cbox(b, 1, 5, -12, 5, 1, 8, skin("#e0506e"))
    blob(m, BUN, BUN, (18, 18, 17), None, False, top, None, "solid", "bite", "slam", Mat("skin", "#c9803a"))
    wag(m, "tapa", (7, 0, 0), 0, 1.6)
    for a, T in (("attack", .6), ("special", 1.1)):
        m.anims[a].keys("tapa", "rotation", (0, (0, 0, 0)), (T * .33, (46, 0, 0)), (T * .55, (-6, 0, 0)), (T, (0, 0, 0)))


@mob("pizza_mutante", "Pizza Mutante", "comida", .9, 34, 6, .33, projectile="REDSTONE", particle="FLAME")
def _(m):
    c, q, p = Mat("skin", "#c98a4a"), Mat("skin", "#f5c84a"), Mat("skin", "#c0392b")
    humanoid(m, q, leg=9, lw=3.4, torso=(15, 5, 4), head=(8, 8, 4), arm=11, aw=3, belt=None, sleeve=tone(q, -.1), pants=tone(q, -.1), gloves=WHITE, boots=Mat("leather", "#c0392b"))
    y0 = m.A["y0"]
    for i, (w, h) in enumerate(((5, 5), (10, 5), (15, 5), (20, 5), (24, 4))):
        ts(m, 0, -2 + i * 4.8, 0, w, h + .4, 4, q)
    ts(m, 0, 21.6, .4, 27, 4.6, 6, c)
    for x, dy in ((-3, 5), (5, 17.4), (-7, 16.6)):
        ts(m, x, dy, -2.2, 4.6, 4.6, 1.2, p)
    ts(m, 4, 5.6, -2.2, 2, 3, 1, Mat("flat", "#4f8a3a"))
    m.A["head"] = (y0 + 9, 0, 13, 8, 4)
    eyes(m, brow=c, y=.36, sz=1.1)
    m.cbox("torso", 0, y0 + 7.4, -2.4, 7, 2.6, 1, BLACK)
    for i in range(4):
        m.cbox("torso", (i - 1.5) * 1.7, y0 + 8.6, -2.9, 1, 1.4, .8, TOOTH)
    # la cara va en el torso
    for cc in m.bones["head"]["cubes"][:]:
        m.bones["torso"]["cubes"].append(cc)
    m.bones["head"]["cubes"].clear()
    for i, x in enumerate((-9, -2, 8)):
        ts(m, x, 17 - i % 2 * 5, 0, 2, 4, 4.4, q)
    m._atk = ("claw", "throw")
    done(m)


@mob("perrito_caliente", "Perrito Caliente", "comida", .85, 38, 6, .32, projectile="DRIED_KELP")
def _(m):
    s, y_ = Mat("skin", "#c05a34"), Mat("flat", "#f2c92e")
    humanoid(m, s, leg=8, lw=3.6, torso=(9, 14, 9), head=(9, 9, 9), arm=11, aw=3, belt=None, gloves=WHITE, boots=Mat("leather", "#c9302e"), pants=s, sleeve=s)
    m._atk = ("punch", "leap")
    y, z, w, h, d = m.A["head"]
    hd(m, 0, -1, 0, 9, 9, 9, s)
    hd(m, 0, 7.6, 0, 7, 2.4, 7, tone(s, .08))
    m.bone("jaw", "head", (0, y + 2, 0))
    eyes(m, brow=tone(s, -.5))
    fc(m, 0, 1.4, 4.6, 1.8, BLACK)
    fc(m, 0, 2.2, 3.4, .9, TOOTH, 1.6)
    for sx in (1, -1):
        ts(m, sx * 6.4, -3, 1, 5, 19, 12, BUN)
        ts(m, sx * 6.4, 15.6, 1, 4, 2, 10, tone(BUN, .1))
    ts(m, 0, -3, 6, 12, 19, 4, BUN)
    for i in range(6):
        ch(m, (1 if i % 2 else -1) * 1.8, .6 + i * 2.2, 4, 1.6, y_, 1.2, .2)
    for i in range(3):
        hd(m, (1 if i % 2 else -1) * 1.4, 9.6, -2 + i * 2, 4, 1, 1.4, y_)
    held(m, "trident", mat=STEEL, mat2=STEEL, n=.7)
    done(m)


@mob("dona_glaseada", "Dona Glaseada", "comida", .85, 30, 5, .33, projectile="SUGAR", particle="NOTE")
def _(m):
    up, g, p = 12, Mat("skin", "#d99a54"), Mat("skin", "#f07ab0")
    m.bone("body", None, (0, up + 11, 0))
    m.bone("ring", "body", (0, up + 11, 0))
    R = 8.4
    for i in range(8):
        t = math.pi / 4 * i
        x, y = R * math.cos(t), up + 11 + R * math.sin(t)
        m.box("ring", x - 4, y - 4, -3.4, 8, 8, 7.4, g)
        m.box("ring", x - 3.7, y - 3.7, -4.6, 7.4, 7.4, 2, p)
        m.box("ring", x - .5 + (i % 3 - 1) * 2, y + (i % 2) * 2 - 1, -5, 2.2 if i % 2 else .9, .9 if i % 2 else 2.2, .8, [WHITE, Mat("flat", "#59c9f0"), Mat("flat", "#f2e04a"), Mat("flat", "#6ad07a")][i % 4])
    m.bone("head", "body", (0, up + 11, 0))
    floating(m, up, (up + 14, -1, 14, 8, 8.4), (20, 24, 8))
    eyes(m, "normal", iris=Mat("flat", "#6a2f9a"), brow=tone(p, -.4), sz=1.2, y=.3)
    m.cbox("body", 0, up + 1.4, -5, 7, 3, 1.2, BLACK)
    for i in range(4):
        m.cbox("body", (i - 1.5) * 1.7, up + 3, -5.4, 1.1, 1.5, .8, TOOTH)
    for s, sx in SIDES:
        m.bone("arm_" + s, "body", (sx * 12, up + 10, 0), (0, 0, sx * 20))
        m.cbox("arm_" + s, sx * 13, up + 3, 0, 2, 7.6, 2, BLACK)
        m.cbox("arm_" + s, sx * 13, up, 0, 4, 4, 4, WHITE)
    hover(m, up, "ram", "spin", 2, (3, 0, 8), flap=(("arm_r", 24), ("arm_l", -24)))


@mob("helado_gigante", "Helado Derretido", "comida", .95, 44, 6, .26, projectile="SNOWBALL", particle="SNOWFLAKE")
def _(m):
    c = Mat("wood", "#d9a054")
    pk, vn, ch_ = Mat("slime", "#f59ac0", alpha=255), Mat("skin", "#f5ead0"), Mat("skin", "#6b4028")
    humanoid(m, c, leg=8, lw=3.4, torso=(13, 13, 11), head=(15, 11, 14), arm=12, aw=3, belt=None, gloves=WHITE, boots=DARKLEATHER, sleeve=c)
    m._atk = ("claw", "throw")
    y, z, w, h, d = m.A["head"]
    for i in range(3):
        ts(m, 0, 2 + i * 4, 0, 13.6 + i, 1, 11.6 + i, tone(c, -.3))
    head_box(m, pk)
    hd(m, 0, -2, 0, 17, 4, 16, pk)
    for i in range(6):
        t = i * 1.05
        hd(m, 7.6 * math.cos(t), -5 - i % 2 * 2, 7 * math.sin(t), 3, 5 + i % 2 * 2, 3, pk)
    hd(m, 1, 10.4, 0, 12.6, 8, 12, vn)
    hd(m, 1, 9.6, 0, 14, 2, 13.4, vn)
    hd(m, 1.6, 17.6, 0, 9, 3, 9, ch_)
    hd(m, 1.6, 20, 0, 3.4, 3.4, 3.4, Mat("skin", "#d8302e"))
    hd(m, -6, 15, 2, 2.4, 12, 2.4, Mat("stripe", "#c98a4a", "#7a4a24"))
    eyes(m, brow=tone(pk, -.4), iris=Mat("flat", "#8a2f5a"), y=.42)
    m.bone("jaw", "head", (0, y + 3, z))
    fc(m, 0, 1, 7, 3, BLACK)
    for i in range(4):
        fc(m, (i - 1.5) * 1.8, 2.6, 1.1, 1.5, TOOTH, 1.6)
    done(m)


@mob("zanahoria_lancera", "Zanahoria Lancera", "comida", .72, 24, 5, .34)
def _(m):
    o = Mat("skin", "#ee7f2a")
    humanoid(m, o, leg=8, lw=3.4, torso=(8, 9, 7), head=(12, 13, 11), arm=11, aw=2.8, belt=None, gloves=LEAF2, boots=LEAF2, chest=o)
    m._atk = ("stab", "leap")
    y, z, w, h, d = m.A["head"]
    skull(m, o)
    for i in range(4):
        hd(m, (-1) ** i * (4.4 - i % 2), 2 + i * 2.6, -5.6, 3.4, .8, .7, tone(o, -.35))
    eyes(m, brow=tone(o, -.5), y=.44)
    teeth(m)
    for i in range(5):
        t = i - 2
        hd(m, t * 2.2, h - .6, (i % 2) * 2 - 1, 2, 9 - abs(t) * 1.6, 2, [LEAF, LEAF2][i % 2])
        hd(m, t * 3, h + 6 - abs(t) * 1.6, (i % 2) * 2 - 1, 3.6, 3, 3, [LEAF2, LEAF][i % 2])
    hat(m, "bandana", cloth("#c9302e"))
    held(m, "spear", mat=STEEL, n=.8)
    done(m)


@mob("taco_escorpion", "Taco Escorpión", "comida", .85, 42, 7, .30, projectile="BLAZE_POWDER", particle="FLAME")
def _(m):
    t = Mat("skin", "#e8b84a")
    bug(m, tone(t, -.15), (12, 8, 14), (10, 7, 7), (8, 6, 4), 6, 9, 8, claws=Mat("skin", "#d8433a"), stinger=Mat("skin", "#4f9a3a"), accent=Mat("skin", "#c9302e"), attack="claw", special="sting", n_eyes=0)
    for sx in (1, -1):
        m.cbox("body", sx * 7, 7, 0, 2, 16, 20, t)
        m.cbox("body", sx * 7, 22, 0, 2, 3, 14, t)
        m.cbox("body", sx * 7.4, 13, -3 + sx, 2, 3, 3, tone(t, -.25))
        hd(m, sx * 2.2, 3.4, -2.2, 2.8, 3, 1, WHITE)
        hd(m, sx * 2, 3.8, -2.7, 1.4, 1.8, .8, BLACK)
    for i in range(6):
        z = -7.4 + i * 3
        m.cbox("body", (i % 2 - .5) * 4, 20 + i % 3, z, 6, 4, 4, [Mat("cloth", "#6ab53a"), Mat("skin", "#7a4024"), Mat("skin", "#d8302e")][i % 3])
        m.cbox("body", (.5 - i % 2) * 5, 21, z, 4, 3, 3, Mat("flat", "#f5d44a"))


@mob("sushi_ronin", "Sushi Ronin", "comida", .8, 38, 8, .32, projectile="SALMON")
def _(m):
    r, sm = Mat("fur", "#f5f2ea", "#e6e0d2"), Mat("stripe", "#f07a4a", "#f8b08a")
    humanoid(m, r, leg=7, lw=3.6, torso=(9, 5, 8), head=(16, 10, 13), arm=12, aw=3, belt=None, boots=DARKWOOD, gloves=WHITE, pants=cloth("#2b2f45"), chest=cloth("#2b2f45"), sleeve=cloth("#2b2f45"))
    m._atk = ("slash", "leap")
    y, z, w, h, d = m.A["head"]
    skull(m, r)
    hd(m, 0, h - .6, 0, 18, 4, 15, sm)
    hd(m, 0, h + 3, 0, 15, 1.6, 12, tone(sm, .1))
    for sx in (1, -1):
        hd(m, sx * 9, h - 3, 0, 1.6, 5, 11, sm)
    hd(m, 0, -.4, 0, 4.6, h + 5.6, 15.8, Mat("cloth", "#23362e"))
    for sx in (1, -1):
        fc(m, sx * 5, 4, 3, 2.6, WHITE, 1.4)
        fc(m, sx * 4.6, 4.2, 1.5, 2.2, BLACK, 2)
        fc(m, sx * 5, 6.8, 4, 1, BLACK, 1.8)
    held(m, "katana", n=.9)
    ts(m, 0, 0, 5, 1, 14, 1, DARKWOOD)
    done(m)


@mob("brocoli_bruto", "Brócoli Bruto", "comida", 1.05, 96, 10, .24)
def _(m):
    s, t = Mat("skin", "#9ac95a"), Mat("fur", "#3f8a34", "#5faa4a")
    man(m, s, "smash", "slam", iris="#c9302e", nz=(3, 2.4, 2), er=None, leg=9, lw=6.4, torso=(18, 15, 12), head=(11, 9, 10), arm=17, aw=7, belt=None, brow=t, belly=1)
    teeth(m, 2)
    for x, dy, zz, a in ((0, 8, 0, 14), (-7, 7, 1, 9), (7, 7, 1, 9), (0, 7, 6, 11), (0, 14, 0, 10), (-4, 13, 3, 7), (5, 13, -2, 7)):
        hd(m, x, dy, zz, a, a * .62, a, tone(t, .07 * (a % 2)))
    for q, sx in SIDES:
        x, sy, *_r = m.A["shoulder_" + q]
        m.cbox("arm_" + q, x + sx, sy - 1, 0, 11, 6, 11, t)
        m.cbox("arm_" + q, x + sx * 2, sy + 4, 0, 7, 4, 7, tone(t, .08))
        x, hy, *_r = m.A["hand_" + q]
        m.cbox("forearm_" + q, x, hy - 4, 0, 9.4, 7.4, 9.4, t)
    done(m, heavy=True)


@mob("rey_pastel", "Rey Pastel", "comida", 1.5, 400, 13, .23, boss=True, projectile="CAKE", summon="zanahoria_lancera", particle="FLAME")
def _(m):
    a, p, c = Mat("skin", "#f7ead6"), Mat("skin", "#f08ab5"), Mat("skin", "#8a4f2f")

    def top(m, b, y):
        for i, (w, y0, h) in enumerate(((24, 1, 8), (18, 10, 7), (12, 18, 6))):
            m.cbox(b, 0, y0, 0, w, h, w, [c, a, c][i])
            m.cbox(b, 0, y0 + h - 1, 0, w + 1.4, 2.4, w + 1.4, [p, Mat("skin", "#8fd0e8"), p][i])
            n = 5 - i
            for k in range(n):
                u = (k - (n - 1) / 2) * w / n
                hh = 2 + (k * 3 % 4)
                for q in (-1, 1):
                    m.cbox(b, u, y0 + h - 1 - hh, q * (w / 2 + .3), w / n * .6, hh + 1, 1.2, [p, Mat("skin", "#8fd0e8"), p][i])
                    m.cbox(b, q * (w / 2 + .3), y0 + h - 1 - hh, u, 1.2, hh + 1, w / n * .6, [p, Mat("skin", "#8fd0e8"), p][i])
        for i in range(5):
            t = 2 * math.pi * i / 5
            x, zz = 3.6 * math.cos(t), 3.6 * math.sin(t)
            m.cbox(b, x, 25, zz, 1.6, 6, 1.6, Mat("stripe", "#d0342e", "#f6f1ea"))
            m.cbox(b, x, 31, zz, 1.4, 2.6, 1.4, glow("#ffc04a"))
        m.cbox(b, 0, 25, 0, 4, 4, 4, Mat("skin", "#d8302e"))
        for sx in (1, -1):
            m.cbox(b, sx * 4, 11.6, -9.4, 4.4, 4.4, 1.4, WHITE)
            m.cbox(b, sx * 3.6, 12, -10.2, 2.2, 3, .8, glow("#ff3b30"))
            m.cbox(b, sx * 4, 15.8, -10, 5.6, 1.6, 2, c, rot=("z", sx * 22.5))
            m.cbox(b, sx * 9.4, 9.4, -9.4, 3, 3, 3, Mat("skin", "#d8302e"))
        m.cbox(b, 0, 2, -12.4, 13, 5, 1.4, BLACK)
        for i in range(6):
            m.cbox(b, (i - 2.5) * 2.2, 5, -13, 1.4, 2.4, 1.2, TOOTH)
            m.cbox(b, (i - 2.5) * 2.2, 1.8, -13, 1.4, 2, 1.2, TOOTH)
    blob(m, c, c, (24, 22, 24), None, False, top, c, "solid", "bite", "slam", c)
    m.bones["body"]["cubes"] = m.bones["body"]["cubes"][9:]
    m.A["torso"] = (24, 24, 24)


# =============================================================== 24. SELVA
@mob("guerrero_mascara", "Guerrero de la Máscara", "selva", .88, 40, 7, .32, projectile="ARROW")
def _(m):
    man(m, "#8a5638", "stab", "throw", face=False, leg=13, torso=(13, 13, 7), belt=LEATHER, loin=cloth("#c9682e", "#f2d94a"), skirt=Mat("wood", "#d8b25a"), bracer=Mat("feather", "#d8433a"))
    k = Mat("wood", "#7a4a2a")
    y, z, w, h, d = m.A["head"]
    head_box(m, skin("#8a5638"))
    fc(m, 0, -3, 12, 17, k, 1.8)
    for sx in (1, -1):
        fc(m, sx * 3, 5, 3.4, 2, BLACK, 2.4)
        fc(m, sx * 3, 5.4, 1.4, 1.2, glow("#ffcf3a"), 3)
        fc(m, sx * 3, 8.4, 4.4, 1.4, Mat("flat", "#d8433a"), 2.6)
        fc(m, sx * 4.4, 1, 1.4, 3.4, WHITE, 2.4)
    fc(m, 0, 2.4, 2, 5, tone(k, .25), 3)
    fc(m, 0, -1.6, 6, 2.6, BLACK, 2.4)
    for i in range(4):
        fc(m, (i - 1.5) * 1.5, -.6, .9, 1.6, TOOTH, 3)
    for i in range(7):
        t = i - 3
        hd(m, t * 2.2, h + 2 - abs(t) * 1.4, -4.6, 2, 9 - abs(t), 1, Mat("feather", ["#d8433a", "#f2c92e", "#3f9a5a", "#3a86c8"][i % 4], "#2a2430"))
    held(m, "spear", mat=STONE)
    held(m, "shield", "l", mat=Mat("wood", "#c9682e"), mat2=Mat("flat", "#f2d94a"))
    done(m)


@mob("chaman_jaguar", "Guerrero Jaguar", "selva", .95, 68, 9, .33)
def _(m):
    f = Mat("scale", "#e0a03f", "#3a2a1c")
    man(m, "#a8683f", "slash", "leap", iris="#3a2a1c", nz=(2, 2, 2), er=None, leg=14, lw=5, torso=(15, 14, 8), arm=16, aw=5, chest=f, sleeve=f, pants=f, shin=skin("#a8683f"), claws=True, belt=GOLD, loin=cloth("#2f8f7a", "#f2b92c"), bracer=GOLD)
    y, z, w, h, d = m.A["head"]
    hd(m, 0, h - 1.6, .4, w + 2.6, 5.4, d + 2.6, f)
    hd(m, 0, h - 1.4, -7, 7, 4.4, 5, tone(f, .2))
    hd(m, 0, h + 1.6, -9.6, 2.6, 1.4, .8, BLACK)
    for sx in (1, -1):
        hd(m, sx * 5, -1, 1, 2, h, d * .8, f)
        hd(m, sx * 4, h + 3.4, 1, 3, 3, 1.8, f)
        hd(m, sx * 3.4, h + 2.4, -5, 2, 1.4, 1, glow("#b8ff4a"))
        for i in range(2):
            hd(m, sx * (1.4 + i * 1.6), h - 3.2, -8.6, .9, 2.2, .9, TOOTH)
    for i in range(3):
        hd(m, (i - 1) * 3, h + 3, 4, 2, 9 - abs(i - 1) * 2, 1, Mat("feather", "#2f8f7a", "#d8433a"))
    x, hy, hz, sx = m.A["hand_r"]
    m.box("forearm_r", x - .8, hy - .8, hz - 6, 1.6, 1.6, 10, DARKWOOD)
    m.box("forearm_r", x - .7, hy - 2.4, hz - 21, 1.4, 4.8, 16, WOOD)
    for i in range(4):
        for q in (-1, 1):
            m.box("forearm_r", x - .5, hy + (2 if q > 0 else -4), hz - 20 + i * 4, 1, 2, 2.8, Mat("gem", "#2a2838"))
    held(m, "roundshield", "l", mat=f, mat2=GOLD, n=.85)
    done(m)


@mob("mono_ladron", "Mono Ladrón", "selva", .7, 24, 5, .38, projectile="COCOA_BEANS")
def _(m):
    f, k = Mat("fur", "#a8763f", "#c9965a"), skin("#f0c9a0")
    man(m, f, "claw", "throw", face=False, leg=9, lw=4, torso=(10, 10, 7), head=(12, 10.4, 10), arm=16, aw=3.4, hunch=16, head_fwd=2, belt=None, bellymat=k, strap=LEATHER)
    skull(m)
    fc(m, 0, .8, 7.4, 4, k, 2.6)
    for sx in (1, -1):
        fc(m, sx * 2.4, 4.4, 4, 4, k, 1)
        fc(m, sx * 2.2, 5, 2, 2.4, WHITE, 1.6)
        fc(m, sx * 2, 5.2, 1.1, 1.8, BLACK, 2.2)
        hd(m, sx * 7, 3.6, 1, 3, 5, 2, k)
    for i in range(3):
        hd(m, 0, 10, -3 + i * 2.4, 3, 3 - i * .5, 2.2, tone(f, -.3))
    hat(m, "bandana", cloth("#2f6d9c"))
    ts(m, 0, -1, 6.4, 9, 10, 6, Mat("cloth", "#b98d55"))
    ts(m, 0, 8, 6, 5, 2, 5, GOLD)
    m.bone("tailx", "hips", (0, 9, 3), (-30, 0, 0))
    m.cbox("tailx", 0, 8, 9, 1.8, 1.8, 13, f)
    m.cbox("tailx", 0, 8, 15, 1.8, 8, 1.8, f)
    m.cbox("tailx", 0, 14.4, 12.6, 1.8, 1.8, 5, f)
    x, hy, hz, sx = m.A["hand_l"]
    for i in range(3):
        m.cbox("forearm_l", x + (i - 1) * 1.4, hy - 3 + abs(i - 1), -4, 1.7, 2, 8, Mat("skin", "#f5d43a"))
    done(m)


@mob("guacamayo", "Guacamayo Escarlata", "selva", .8, 24, 5, .35, projectile="FEATHER")
def _(m):
    f, w_ = Mat("feather", "#d8302e", "#f0603a"), Mat("feather", "#f2c92e", "#2f6fc9")
    flyer(m, f, (8, 9, 11), (8, 8, 8), "feather", 20, 12, w_, Mat("feather", "#2f6fc9", "#3f9ae0"), (4, 4.6, 4), 2, True, "plume", up=20, beak=Mat("bone", "#2a2830"), special="dive", stripes=Mat("feather", "#2f6fc9"), flap=1.1)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * 3.9, 2, -1.4, .9, 4.6, 4, WHITE)
        hd(m, sx * 4.3, 3.4, -1.8, .7, 1.9, 1.9, BLACK)
    for i in range(3):
        hd(m, 0, h - .4, -2 + i * 2, 1.8, 4 - i, 1.9, [Mat("feather", "#f2c92e"), f, Mat("feather", "#2f6fc9")][i])


@mob("pirana_voladora", "Piraña Voladora", "selva", .75, 22, 6, .37)
def _(m):
    s = Mat("scale", "#3f6a8a", "#d8433a")
    fish(m, s, (7, 14, 13), 14, Mat("scale", "#d8433a"), (6.4, 5, 3), 9, finm=Mat("skin", "#d8433a"), dorsal=5, side=6, hsize=(7.4, 13, 7))
    side_eyes(m, glow("#ffcf2e", 8), y=.6, sz=1.2, brow=BLACK)
    y, z, w, h, d = m.A["head"]
    m.cbox("jaw", 0, y - 1, z - 1.4, 7, 4, 9, Mat("scale", "#d8433a"))
    for i in range(3):
        m.cbox("jaw", (i - 1) * 2.2, y + 2.6, z - 6, 1.2, 2.6, 1.2, TOOTH)
        m.cbox("head", (i - 1) * 2.2 + 1, y + 2.6, z - 6.4, 1.2, 2.4, 1.2, TOOTH)


@mob("rana_venenosa", "Rana Venenosa", "selva", .85, 34, 7, .32, projectile="SLIME_BALL", particle="ITEM_SLIME")
def _(m):
    s, k = Mat("skin", "#2f6fe0"), Mat("flat", "#1f2030")
    quadruped(m, s, (15, 9, 15), 5, 4.6, (0, 4), (15, 8, 10), (13, 3, 2), tail="none", attack="bite", special="leap", under=Mat("skin", "#f2c92e"), nose=None, feet=Mat("skin", "#f2902e"), claws=False, swing=34, snout_mat=s)
    m.bones["tail1"]["cubes"].clear()
    m.bones["tail2"]["cubes"].clear()
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * 5, h - 1.4, 0, 5, 5, 5, s)
        hd(m, sx * 5, h - .6, -2.6, 3.6, 3.4, .8, glow("#ff7a2b", 9))
        hd(m, sx * 5, h - .2, -3, 1.2, 2.8, .6, BLACK)
        for i in range(3):
            m.cbox("body", sx * (4 - i % 2 * 2), 14, -5 + i * 5, 3.4, 1.6, 3, k)
            m.cbox("body", sx * 7.6, 7 + i % 2 * 3, -4 + i * 4, .8, 3, 3, k)
        for q in "fb":
            b = "shin_" + q + ("r" if sx > 0 else "l")
            px, _y, pz = m.bones[b]["pivot"]
            m.cbox(b, px + sx, 0, pz - 3.4, 6.4, 1.2, 4, Mat("skin", "#f2902e"))
    m.cbox("jaw", 0, y + 1, z - 7, 3.4, 1, 6, skin("#e0506e"))


@mob("camaleon", "Camaleón Tirador", "selva", .95, 44, 7, .25, projectile="SLIME_BALL")
def _(m):
    s = Mat("scale", "#5fb54a", "#2fb5a0")
    quadruped(m, s, (9, 12, 20), 9, 3.4, (2, 3), (9, 9, 10), (6.4, 4.4, 5), tail="none", attack="bite", special="breath", spikes=Mat("scale", "#f2902e"), stripes=Mat("scale", "#f2c92e"), under=tone(s, .4), nose=None, swing=22)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * 5, 4, -2, 4, 5, 5, tone(s, .15))
        hd(m, sx * 7, 5.2, -2.4, 1.2, 2.6, 2.6, BLACK)
        hd(m, sx * 7.4, 5.8, -2.6, .8, 1.2, 1.2, glow("#ffe14a"))
    for i in range(3):
        hd(m, 0, h - .6 + i * 2, 2 + i * 1.4, 3 - i * .4, 3, 5 - i, tone(s, -.1))
    m.cbox("jaw", 0, y + 2, z - 13, 1.8, 1.6, 9, skin("#f06a8a"))
    m.cbox("jaw", 0, y + 1, z - 18, 3.4, 3.4, 3.4, skin("#f06a8a"))
    for b in ("tail1", "tail2"):
        m.bones[b]["cubes"].clear()
        m.bones[b]["rot"] = (0, 0, 0)
    for i, (yy, zz, h_, d_) in enumerate(((16, 13, 5, 8), (13, 18.6, 8, 5), (6, 18.6, 8, 4.4), (4, 14.6, 4, 8), (6, 11.6, 6, 3.6), (9, 13.6, 3, 5))):
        m.cbox("tail1" if i < 1 else "tail2", 0, yy, zz, 4 - i * .4, h_, d_, tone(s, .06 * i))


@mob("hipopotamo", "Hipopótamo Territorial", "selva", 1.2, 150, 13, .26)
def _(m):
    s = skin("#8a7280")
    quadruped(m, s, (20, 16, 27), 7, 7, (2, 0), (14, 11, 9), (15, 8, 9), tail="short", fat=3, attack="bite", special="charge", claws=False, nose=None, under=skin("#d9a5a5"), feet=tone(s, -.2), snout_mat=tone(s, .1), swing=24)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        hd(m, sx * 4.4, h - .4, 0, 4, 3, 4, s)
        hd(m, sx * 4.4, h + .2, -2.2, 2.6, 2, .8, WHITE)
        hd(m, sx * 4.4, h + .2, -2.7, 1.2, 1.8, .6, BLACK)
        hd(m, sx * 6, h - .4, 3.4, 3, 3, 1.6, s)
        hd(m, sx * 4, 9.6, -12, 3.4, 2, 3, s)
        hd(m, sx * 4, 10.4, -13.4, 1.4, 1, .8, BLACK)
        m.cbox("jaw", sx * 5, y + 1.4, z - 11.6, 2, 6, 2, TOOTH)
        m.cbox("jaw", sx * 2, y + 1.4, z - 12, 1.6, 3.4, 1.6, TOOTH)
    m.cbox("body", 0, 23, 2, 9, 1.4, 11, LEAF2)
    m.cbox("body", 2, 24, 0, 4, 3, 4, Mat("feather", "#f3f0e8"))
    m.cbox("body", 2, 26, -2.6, 2.6, 2.6, 2.6, Mat("feather", "#f3f0e8"))
    m.cbox("body", 2, 26.6, -4.6, 1, 1, 2.4, GOLD)


@mob("totem_viviente", "Tótem Viviente", "selva", 1.05, 110, 10, .23, projectile="COBBLESTONE", particle="HAPPY_VILLAGER")
def _(m):
    cs = [Mat("wood", "#a8562a"), Mat("wood", "#3f7a6a"), Mat("wood", "#c99a3a")]

    def top(m, b, y):
        m.bones[b]["cubes"] = []
        prev = b
        for i in range(3):
            q = m.bone(f"tot{i}", prev, (0, i * 12 + 1, 0))
            prev = q
            y0 = 1 + i * 12
            m.cbox(q, 0, y0, 0, 14 - i * .6, 11.6, 13 - i * .6, cs[i])
            m.cbox(q, 0, y0 + 10.4, 0, 15.6 - i * .6, 1.6, 14.6 - i * .6, tone(cs[i], -.3))
            for sx in (1, -1):
                m.cbox(q, sx * 3.4, y0 + 5.4, -6.6, 4, 3.4, 1.2, WHITE if i % 2 else BLACK)
                m.cbox(q, sx * 3.2, y0 + 5.8, -7.2, 2, 2.4, .8, glow(["#ff7a2b", "#59ffb0", "#ffe14a"][i]))
                if i == 1:
                    m.cbox(q, sx * 11, y0 + 3, 0, 9, 5, 2.4, Mat("feather", "#d8433a", "#f2c92e"))
                    m.cbox(q, sx * 16, y0 + 5, 0, 4, 6, 2, Mat("feather", "#f2c92e", "#d8433a"))
                if i == 2:
                    m.cbox(q, sx * 5.4, y0 + 11.4, 0, 3, 6, 3, cs[0])
            m.cbox(q, 0, y0 + 1.4, -6.6, 8, 2.8, 1.2, BLACK)
            for k in range(4):
                m.cbox(q, (k - 1.5) * 2, y0 + 1.6 + (k % 2), -7.1, 1.2, 1.8, .9, TOOTH)
            m.cbox(q, 0, y0 + 4.2, -7.4, 2.6, 2.6, 3, tone(cs[i], .2) if i != 2 else GOLD)
    blob(m, cs[0], cs[0], (14, 36, 13), None, False, top, None, "solid", "bite", "slam")
    for i in range(1, 3):
        wag(m, f"tot{i}", (0, 12 * (-1) ** i, 2), .2 * i)
        for a, T in (("attack", .6), ("special", 1.1)):
            m.anims[a].keys(f"tot{i}", "rotation", (0, (0, 0, 0)), (T * .33, (10, 30 * (-1) ** i, 0)), (T * .55, (-14, 0, 0)), (T, (0, 0, 0)))
        m.anims["death"].keys(f"tot{i}", "rotation", (0, (0, 0, 0)), (.3, (0, 0, 20 * (-1) ** i)), (.9, (0, 40, 60 * (-1) ** i)))
    m.anims["death"].keys("body", "scale", (0, (1, 1, 1)), (.9, (1, 1, 1)))
    m.anims["death"].keys("body", "rotation", (0, (0, 0, 0)), (.25, (0, 0, -8)), (.7, (0, 0, 84)), (.9, (0, 0, 88)))
    m.anims["death"].keys("body", "position", (0, (0, 0, 0)), (.7, (0, 6, 0)), (.9, (0, 6, 0)))


@mob("serpiente_emplumada", "Serpiente Emplumada", "selva", 1.8, 430, 14, .28, boss=True, projectile="FEATHER", summon="chaman_jaguar", particle="HAPPY_VILLAGER")
def _(m):
    s = Mat("scale", "#1f8f6a", "#f2c92e")
    r, b, g = Mat("feather", "#d8302e", "#f0903a"), Mat("feather", "#2f6fc9", "#59c0e0"), Mat("feather", "#f2c92e", "#f0903a")
    serpent(m, s, 8, 10, 8, Mat("scale", "#e8d890"), (12, 9, 13), rise=3, spikes=r, attack="bite", special="spit", taper=.7)
    m.bones["neck1"]["rot"], m.bones["head"]["rot"] = (66, 0, 0), (-78, 0, 0)
    eyes(m, "glow", glow("#ffcf2e"))
    y, z, w, h, d = m.A["head"]
    hd(m, 0, 2.4, -d / 2 - 2, 8, 3.6, 5, tone(s, .1))
    hd(m, 0, 5.6, -d / 2 - 3, 4, 2, 3, GOLD)
    for i in range(9):
        t = math.radians(-20 + i * 27.5)
        for k, (R, c) in enumerate(((8, r), (12, g), (15, b))):
            hd(m, R * math.cos(t), 4 + R * math.sin(t) - 2, 4 + k * .8, 4.4, 4.6, 1.4, c)
    for i, bn in enumerate(("body", "seg2", "seg4")):
        q = m.bones[bn]["cubes"][0]
        zz = (q["f"][2] + q["t"][2]) / 2
        for sx in (1, -1):
            for k in range(3):
                m.cbox(bn, sx * (5 + k * 3.4), 6 - k * .6, zz + k * 1.4, 4, 1, 7 - k, [r, g, b][k])


# =============================================================== 25. VACÍO
VO = glow("#c65bff")
DK = Mat("skin", "#1d1a2b")


@mob("sombra", "Sombra Acechante", "vacio", .98, 40, 8, .33, particle="SMOKE")
def _(m):
    k = Mat("slime", "#1a1726", alpha=225)
    man(m, k, "claw", "leap", face=False, leg=17, lw=3.4, torso=(11, 15, 6), head=(9, 10, 8.4), arm=22, aw=3, hunch=14, head_fwd=2, claws=True, belt=None)
    head_box(m, k)
    for sx in (1, -1):
        fc(m, sx * 2.2, 5.4, 2.8, 2, glow("#f4ecff"), 1.2)
        for i in range(3):
            hd(m, sx * (1.5 + i), 9.6 + i * 1.6, 1 + i, 2, 3, 2, k)
    fc(m, 0, 1.4, 5.6, 1.4, glow("#f4ecff"), 1.2)
    for i in range(4):
        fc(m, (i - 1.5) * 1.4, 1.4, .5, 1.5, BLACK, 1.6)
    for i in range(4):
        ts(m, (-1) ** i * 4, 1 + i * 3.4, 4, 2.4, 5, 3, k)
    done(m)


@mob("cultista", "Cultista del Vacío", "vacio", .9, 44, 7, .28, projectile="ENDER_PEARL", particle="PORTAL")
def _(m):
    r = cloth("#3a2352", "#c65bff")
    man(m, "#b8a5b0", "stab", "cast", face=False, chest=r, sleeve=r, pants=r, skirt=r, boots=DARKLEATHER, belt=cloth("#c9a24a"), buckle=None, leg=13, hunch=6)
    head_box(m, DK)
    hat(m, "hood", r)
    fc(m, 0, 3.4, 4, 4, WHITE, 1.4)
    fc(m, 0, 4, 2.4, 2.8, VO, 2)
    fc(m, 0, 4.4, 1, 2, BLACK, 2.6)
    ch(m, 0, 6, 4, 4, GOLD)
    ch(m, 0, 7, 2, 2, VO, 1.6)
    back(m, "cape", r)
    held(m, "dagger", mat=Mat("gem", "#8a3ad0"), n=1.2)
    held(m, "book", "l", mat=Mat("leather", "#2a1f38"), mat2=VO)
    done(m)


@mob("sabio_tentaculos", "Sabio de los Tentáculos", "vacio", 1.0, 82, 9, .27, projectile="ENDER_EYE", particle="WITCH")
def _(m):
    s, r = skin("#6a8f8a"), cloth("#2f2747", "#59ffe0")
    man(m, s, "claw", "cast", gl="#f2ffd0", nz=None, er=None, leg=15, torso=(13, 15, 8), head=(11, 11, 11), arm=17, aw=4.6, chest=r, sleeve=r, pants=r, skirt=r, belt=GOLD, claws=True, pads=Mat("bone", "#a5c9b8"), brow=tone(s, -.4))
    y, z, w, h, d = m.A["head"]
    hd(m, 0, h - 1, 2, 9, 5, 10, tone(s, .1))
    hd(m, 0, h - 2, 7, 6, 4, 5, tone(s, .05))
    done(m)
    for i in range(5):
        x = (i - 2) * 2.2
        b = m.bone(f"bigote{i}", "head", (x, y + 3, z - d / 2), (6, 0, (i - 2) * 4))
        ln = 9 - abs(i - 2)
        m.cbox(b, x, y + 3 - ln * .55, z - d / 2 - .6, 2, ln * .6, 2, tone(s, .12 * (i % 2)))
        m.cbox(b, x, y + 3 - ln, z - d / 2 - 1, 1.5, ln * .5, 1.5, tone(s, .2))
        wag(m, b, (14, 0, 6), i * .2)
    held(m, "staff", mat=glow("#59ffe0"), mat2=Mat("bone", "#a5c9b8"))


@mob("libro_maldito", "Libro Maldito", "vacio", .85, 30, 7, .30, projectile="PAPER", particle="ENCHANT")
def _(m):
    up, l, p = 18, Mat("leather", "#5a2433"), Mat("cloth", "#efe4c8")
    m.bone("body", None, (0, up + 8, 0))
    m.cbox("body", 0, up, 3, 4, 18, 2, l)
    for s, sx in SIDES:
        b = m.bone("wing_" + s, "body", (sx * 1, up + 8, 3), (0, sx * 28, 0))
        m.cbox(b, sx * 8, up, 3, 14, 18, 1.4, l)
        m.cbox(b, sx * 7.4, up + 1, 1.2, 12.4, 16, 2.8, p)
        for k in (0, 1):
            m.cbox(b, sx * 13.6, up + k * 15.2, 2.8, 3.4, 3, 2.4, GOLD)
        for i in range(4):
            m.cbox(b, sx * 7.4, up + 2 + i * 1.8, -.4, 8 - i % 2 * 2, .7, .6, Mat("flat", "#4a3a3a"))
        m.cbox(b, sx * 6.4, up + 10, -.8, 5, 4.4, 1.2, WHITE)
        m.cbox(b, sx * 6, up + 10.4, -1.5, 2.6, 3.4, .9, VO)
        m.cbox(b, sx * 6, up + 10.8, -2, 1, 2.6, .7, BLACK)
        for i in range(3):
            m.cbox(b, sx * (3 + i * 3.4), up + 7.4, -.8, 1.4, 2.4, 1.2, TOOTH)
    m.bone("jaw", "body", (0, up + 6, 1))
    m.cbox("jaw", 0, up - 5, -1, 4, 12, 1, Mat("cloth", "#b3203a"))
    floating(m, up, (up + 6, 0, 12, 10, 5), (18, 18, 8))
    m.bone("head", "body", (0, up + 14, 2))
    hover(m, up, "bite", "cast", 1.8, (5, 0, 5))
    for s, sx in SIDES:
        m.anims["idle"].wave("wing_" + s, "rotation", (0, sx * 12, 0))
        m.anims["walk"].wave("wing_" + s, "rotation", (0, sx * 26, 0), 0, 2)
        for a, T in (("attack", .65), ("special", 1.0)):
            m.anims[a].keys("wing_" + s, "rotation", (0, (0, 0, 0)), (T * .3, (0, -sx * 26, 0)), (T * .52, (0, sx * 50, 0)), (T, (0, 0, 0)))


@mob("espejo_embrujado", "Espejo Embrujado", "vacio", .95, 48, 7, .26, projectile="GLASS", particle="END_ROD")
def _(m):
    up = 8
    m.bone("body", None, (0, up + 14, 0))
    m.cbox("body", 0, up + 2, .6, 15, 25, 1.6, Mat("gem", "#8fb5d9"))
    m.cbox("body", 0, up + 4, 2, 17, 21, 1.6, DARKWOOD)
    for sx in (1, -1):
        m.cbox("body", sx * 8.4, up + 2, 0, 3, 24, 3.4, GOLD)
        m.cbox("body", sx * 9.4, up + 10, 0, 3, 7, 2.6, tone(GOLD, -.15))
        m.cbox("body", sx * 7, up + 26, 0, 5, 4, 3, GOLD)
        m.cbox("body", sx * 7, up, 0, 5, 4, 3, GOLD)
    m.cbox("body", 0, up + 26.4, 0, 13, 3, 3.4, GOLD)
    m.cbox("body", 0, up + 29, 0, 7, 4, 3, GOLD)
    m.cbox("body", 0, up + 30, -1.8, 3, 3, 1, Mat("gem", "#d92b4b"))
    m.cbox("body", 0, up, 0, 13, 3, 3.4, GOLD)
    m.bone("head", "body", (0, up + 14, 0))
    floating(m, up, (up + 12, -1, 9, 11, 4), (18, 32, 6))
    g = Mat("slime", "#dfe9f7", alpha=210)
    m.cbox("head", 0, up + 12, -1, 9, 11, 2.4, g)
    m.cbox("head", 0, up + 5, -.6, 12, 7, 2, tone(g, -.15))
    for sx in (1, -1):
        m.cbox("head", sx * 2.2, up + 17.4, -2.4, 2.4, 3, .9, BLACK)
        m.cbox("head", sx * 2.2, up + 18, -2.8, 1, 1.4, .6, glow("#ff3b50"))
    m.bone("jaw", "head", (0, up + 14, -1))
    m.cbox("head", 0, up + 13, -2.4, 3.6, 3.4, .9, BLACK)
    for s, sx in SIDES:
        m.bone("arm_" + s, "body", (sx * 4, up + 9, -1), (26, 0, 0))
        m.cbox("arm_" + s, sx * 5, up + 8, -7, 2.6, 2.6, 12, g)
        m.cbox("arm_" + s, sx * 5, up + 7.4, -13, 4, 3.4, 3.4, g)
    hover(m, up, "ram", "cast", 1.4, (3, 0, 4), wide=[("arm_r", (40, 0, 0)), ("arm_l", (40, 0, 0))])
    wag(m, "head", (0, 0, 6))


@mob("cristal_vacio", "Cristal del Vacío", "vacio", .95, 52, 8, .27, projectile="AMETHYST_SHARD", particle="PORTAL")
def _(m):
    up, c = 12, Mat("gem", "#7a3ad0")
    m.bone("body", None, (0, up + 13, 0))
    for i, (w, h, y) in enumerate(((3.4, 4, 0), (7, 4, 3.6), (11, 12, 7.4), (8, 5, 19), (4.6, 4, 23.6), (2, 3, 27.4))):
        m.cbox("body", 0, up + y, 0, w, h, w, tone(c, .06 * i))
    m.bone("head", "body", (0, up + 13, 0))
    floating(m, up, (up + 8, 0, 11, 11, 11), (13, 28, 13))
    m.cbox("head", 0, up + 9.6, -5.6, 8, 7, 1.2, BLACK)
    m.cbox("head", 0, up + 10.6, -6.2, 5, 5, 1, glow("#ff7ae8"))
    m.cbox("head", 0, up + 10.6, -6.8, 1.6, 5, .9, BLACK)
    hover(m, up, "ram", "cast", 2, (0, 0, 3))
    for k, (r, n, yy, sp) in enumerate(((13, 5, 8, 1), (10, 4, 20, -1))):
        b = m.bone(f"anillo{k}", "body", (0, up + yy, 0), ((-1) ** k * 14, 0, 8))
        for i in range(n):
            t = 2 * math.pi * i / n
            m.cbox(b, r * math.cos(t), up + yy - 3, r * math.sin(t), 3, 7, 3, tone(c, .2 * (i % 2)))
            m.cbox(b, r * math.cos(t), up + yy + 3.6, r * math.sin(t), 1.6, 2, 1.6, VO)
        for a in ("idle", "walk"):
            m.anims[a].fn(b, "rotation", lambda p, sp=sp: (0, 360 * sp * p, 0), 1)


@mob("sabueso_vacio", "Sabueso del Vacío", "vacio", 1.0, 64, 9, .37, particle="PORTAL")
def _(m):
    k, b = DK, Mat("bone", "#cfc6dc")
    quadruped(m, k, (10, 10, 23), 13, 3.6, (5, 5), (9, 8, 9), (6, 4, 7), tail="thin", attack="bite", special="leap", spikes=VO, under=VO, feet=b, crocjaw=True, snout_mat=b, head_mat=b, nose=None, swing=36)
    eyes(m, "glow", VO, 1.1)
    for i in range(4):
        for sx in (1, -1):
            m.cbox("body", sx * 5.2, 14, -7 + i * 4, 1.2, 8, 1.6, b)
    for sx in (1, -1):
        for i in range(3):
            hd(m, sx * (3 + i * .8), 6.4 + i * 1.6, 2 + i * 2.4, 2 - i * .3, 2, 4, tone(b, -.2))
    m.cbox("tail2", 0, 21, 27, 4, 4, 4, VO)


@mob("reloj_maldito", "Reloj Maldito", "vacio", 1.05, 72, 9, .25, projectile="CLOCK", particle="ENCHANT")
def _(m):
    w_ = Mat("wood", "#4f2f2a")

    def top(m, b, y):
        m.bones[b]["cubes"] = []
        m.cbox(b, 0, 2, 0, 16, 5, 11, w_)
        m.cbox(b, 0, 7, 0, 12, 17, 9, w_)
        m.cbox(b, 0, 8.4, -4.4, 8, 14, 1, BLACK)
        m.bone("pendulo", b, (0, 22, -4.8))
        m.cbox("pendulo", 0, 13, -5.2, 1, 9, .8, GOLD)
        m.cbox("pendulo", 0, 10, -5.4, 4.6, 4.6, 1, GOLD)
        m.cbox("pendulo", 0, 11, -6, 2.6, 2.6, .8, VO)
        m.cbox(b, 0, 23.6, 0, 17, 15, 11, w_)
        m.cbox(b, 0, 38, 0, 19, 2.4, 13, tone(w_, .15))
        m.cbox(b, 0, 40, 0, 11, 3.4, 9, w_)
        m.cbox(b, 0, 43, 0, 3, 4, 3, GOLD)
        m.cbox(b, 0, 25, -5.6, 13, 13, 1.2, Mat("flat", "#efe4c8"))
        for i in range(12):
            t = math.pi * i / 6
            m.cbox(b, 5.4 * math.cos(t), 30.8 + 5.4 * math.sin(t), -6.3, 1.2, 1.2, .6, BLACK)
        for sx in (1, -1):
            m.cbox(b, sx * 3, 32, -6.6, 3.4, 2.6, .9, BLACK)
            m.cbox(b, sx * 3, 32.4, -7, 1.6, 1.6, .7, glow("#ff3b50"))
        m.cbox(b, 0, 27, -6.6, 6, 2, .9, BLACK)
        for i in range(3):
            m.cbox(b, (i - 1) * 1.9, 27.8, -7, 1, 1.3, .7, TOOTH)
        for i, (nme, ln) in enumerate((("aguja1", 5.4), ("aguja2", 4))):
            m.bone(nme, b, (0, 31.4, -7.4))
            m.cbox(nme, 0, 31.4, -7.4 - i * .4, 1, ln, .5, DARKIRON)
    blob(m, w_, w_, (14, 40, 11), None, False, top, w_, "solid", "bite", "spit", tone(w_, -.2))
    for s, sx in SIDES:
        q = m.bones["arm_" + s]
        q["pivot"] = (sx * 7, 22, 0)
        for c in q["cubes"]:
            for k in ("f", "t", "org"):
                c[k] = (c[k][0], c[k][1] + 4, c[k][2])
    for a in ("idle", "walk"):
        m.anims[a].wave("pendulo", "rotation", (0, 0, 20))
        m.anims[a].fn("aguja1", "rotation", lambda p: (0, 0, -360 * p), 1)
        m.anims[a].fn("aguja2", "rotation", lambda p: (0, 0, 360 * p), 1)
    m.anims["death"].keys("body", "scale", (0, (1, 1, 1)), (.9, (1, 1, 1)))
    m.anims["death"].keys("body", "rotation", (0, (0, 0, 0)), (.25, (0, 0, -10)), (.7, (-84, 0, 0)), (.9, (-88, 0, 0)))
    m.anims["death"].keys("body", "position", (0, (0, 0, 0)), (.7, (0, 5, 0)), (.9, (0, 5, 0)))


@mob("horror_reptante", "Horror Reptante", "vacio", 1.15, 120, 11, .27, projectile="ENDER_EYE", particle="WITCH")
def _(m):
    s, p = skin("#4a2f4f"), skin("#c97a9a")

    def b(m):
        m.cbox("body", 0, 6, 0, 19, 11, 18, s)
        m.cbox("body", -1, 16, 0, 15, 7, 14, tone(s, .08))
        m.cbox("body", 2, 22, 1, 9, 4, 9, tone(s, .16))
        for i, (x, y, z, r) in enumerate(((-5, 12, -9, 5), (4, 14, -8.6, 4), (0, 18.6, -7, 4.4), (7, 9, -9, 3), (-7, 18, -6, 3), (9.6, 13, 0, 3.6), (-9.8, 12, 2, 4), (4, 24, -3.6, 3))):
            side = abs(x) > 9
            m.cbox("body", x, y, z, 1.6 if side else r, r, r if side else 1.6, WHITE)
            q = r * .55
            m.cbox("body", x + (.7 if x > 0 else -.7) * side, y + r * .2, z - (0 if side else .7), 1.2 if side else q, q, q if side else 1.2, glow(["#ffcf2e", "#59ff9a", "#ff4a5a"][i % 3]))
            m.cbox("body", x + (1.1 if x > 0 else -1.1) * side, y + r * .25, z - (0 if side else 1.1), 1 if side else q * .35, q * .8, q * .35 if side else 1, BLACK)
        m.cbox("body", -1, 7, -9.2, 11, 3.6, 1.4, BLACK)
        for i in range(5):
            m.cbox("body", (i - 2) * 2.2 - 1, 9.4, -9.7, 1.3, 2, 1.1, TOOTH)
            m.cbox("body", (i - 2) * 2.2, 6.6, -9.7, 1.3, 2, 1.1, TOOTH)
    radial(m, s, b, 8, 7, 8, (9, 10, 9), 4, (32, -84, 50), tip=p, sucker=p, special="cast", head=(8, 0, 18, 14, 18))
    m.bone("head", "body", (0, 10, 0))


@mob("heraldo_vacio", "Heraldo del Vacío", "vacio", 1.4, 480, 16, .27, boss=True, projectile="ENDER_PEARL", summon="sombra", particle="PORTAL")
def _(m):
    k, a = cloth("#241c38", "#c65bff"), Mat("metal", "#4a3f6a")
    man(m, DK, "slash", "summon", face=False, lower="ghost", leg=19, torso=(17, 17, 10), head=(10, 11, 10), arm=19, aw=5.4, chest=a, sleeve=k, pants=k, pads=a, bracer=a, belt=GOLD, buckle=VO, claws=True)
    head_box(m, DK)
    hat(m, "hood", k)
    for sx in (1, -1):
        fc(m, sx * 2.4, 5.4, 2.6, 1.6, VO, 1.4)
        fc(m, sx * 1.4, 2.6, 1.6, 1.2, VO, 1.4)
    horns(m, Mat("bone", "#6a5f8a"), "antler", 1.2)
    ch(m, 0, 6, 6, 8, BLACK, 1.4)
    ch(m, 0, 7, 4, 6, VO, 2)
    # segundo par de brazos
    y0 = m.A["y0"]
    for s, sx in SIDES:
        b = m.bone("arm2_" + s, "torso", (sx * 7, y0 + 8, 2), (30, 0, sx * 42))
        m.cbox(b, sx * 8.6, y0 - 4, 2, 4, 12, 4, k)
        c = m.bone("mano2_" + s, b, (sx * 8.6, y0 - 4, 2), (58, 0, 0))
        m.cbox(c, sx * 8.6, y0 - 14, 2, 3.6, 10, 3.6, DK)
        m.cbox(c, sx * 8.6, y0 - 17, 2, 5, 3.4, 5, a)
        m.cbox(c, sx * 8.6, y0 - 22, 2, 4, 4, 4, VO)
    back(m, "cape", k)
    held(m, "scythe", mat=VO, mat2=DARKIRON, n=1.35)
    done(m, heavy=True, floaty=True)
    for s, sx in SIDES:
        wag(m, "arm2_" + s, (8, 0, sx * 6), .3)
        for an, T in (("attack", .84), ("special", 1.8)):
            m.anims[an].keys("arm2_" + s, "rotation", (0, (0, 0, 0)), (T * .4, (70, 0, sx * 20)), (T * .6, (-10, 0, 0)), (T, (0, 0, 0)))
    orbiters(m, lambda m, bn, x, y, z, i: (m.cbox(bn, x, y, z, 4, 6, 4, Mat("gem", "#7a3ad0")), m.cbox(bn, x, y + 5.6, z, 2, 2.4, 2, VO), m.cbox(bn, x, y - 2, z, 2, 2.4, 2, VO)), 6, 22, 30, "hips")


# =============================================================== 26. JUGUETES
@mob("soldado_plomo", "Soldadito de Plomo", "juguetes", .8, 32, 6, .29, projectile="IRON_NUGGET")
def _(m):
    g = Mat("metal", "#5a8f4a")
    man(m, g, "shoot", "charge", face=False, leg=12, lw=4.6, torso=(12, 12, 8), head=(9, 8, 8.6), arm=13, aw=4.2, belt=tone(g, -.25), buckle=tone(g, .2), boots=tone(g, -.15), gloves=g)
    head_box(m, g)
    for sx in (1, -1):
        fc(m, sx * 2, 3.4, 2, 1.4, tone(g, -.5))
    fc(m, 0, 1, 3.4, .8, tone(g, -.5))
    hd(m, 0, 5.4, 0, 12, 1.2, 12, tone(g, -.1))
    hd(m, 0, 6, 0, 10.4, 4, 10, g)
    back(m, "pack", tone(g, -.15), tone(g, .1))
    x, y, z, sx = m.A["hand_l"]
    m.box("forearm_l", x - 1.2, y - 1, z - 20, 2, 2.6, 24, tone(g, -.2))
    m.box("forearm_l", x - 1.6, y - 3.4, z - 5, 2.8, 4, 3, tone(g, -.3))
    m.box("forearm_l", x - .7, y - .2, z - 25, 1, 1, 6, tone(g, .2))
    for s in "rl":
        px = m.bones["shin_" + s]["pivot"][0]
        m.cbox("shin_" + s, px, 0, 0, 7, 1, 9, tone(g, .1))
    done(m)


@mob("muneca_trapo", "Muñeca de Trapo", "juguetes", .82, 34, 7, .31, particle="SMOKE")
def _(m):
    c = cloth("#f0d3b0")
    man(m, c, "stab", "roar", face=False, leg=12, lw=3.4, torso=(10, 11, 6), head=(13, 11.4, 11), arm=14, aw=3, chest=cloth("#7a3fa8", "#f0d94a"), skirt=cloth("#7a3fa8", "#f0d94a"), pants=Mat("stripe", "#c9302e", "#f3efe6"), boots=BLACK, belt=WHITE, buckle=None, bend=16)
    head_box(m, c)
    for sx, k in ((1, BLACK), (-1, Mat("flat", "#c9302e"))):
        fc(m, sx * 3, 5, 3.6, 3.6, k, 1.2)
        fc(m, sx * 3, 6.4, .8, .8, WHITE, 1.8)
        fc(m, sx * 4.4, 2.6, 2, 1.6, Mat("flat", "#f08a9a"), 1)
    for i in range(6):
        fc(m, (i - 2.5) * 1.5, 1.8, .7, 1.8, BLACK, 1.2)
    fc(m, 0, 2.4, 8.6, .7, BLACK, 1.1)
    fc(m, 0, 4, 1.6, 1.4, Mat("flat", "#e8703a"), 1.8)
    hr = Mat("fur", "#d8542e", "#f07a4a")
    hair(m, hr, "short")
    y, z, w, h, d = m.A["head"]
    for s, sx in SIDES:
        b = m.bone("coleta_" + s, "head", (sx * 7, y + 7, z), (0, 0, sx * 18))
        for i in range(3):
            m.cbox(b, sx * 8.4, y + 2 - i * 4.4, z, 4 - i * .4, 4.6, 4 - i * .4, tone(hr, .1 * (i % 2)))
        m.cbox(b, sx * 8, y + 6, z, 4.6, 2, 4.6, cloth("#7a3fa8"))
    ch(m, 2, 3, 4, 4, cloth("#3f9a6a"), 1.2)
    # aguja gigante con hilo
    x, hy, hz, sx = m.A["hand_r"]
    m.box("forearm_r", x - .6, hy - .6, hz - 20, 1.2, 1.2, 24, STEEL)
    m.box("forearm_r", x - 1, hy - 1.2, hz + 2, 2, 2.4, 3, STEEL)
    m.box("forearm_r", x - .4, hy - 8, hz + 4, .8, 8, .8, Mat("flat", "#c9302e"))
    done(m)
    for s, sx in SIDES:
        wag(m, "coleta_" + s, (6, 0, sx * 8), .2)


@mob("robot_cuerda", "Robot de Cuerda", "juguetes", .82, 40, 7, .26, projectile="REDSTONE", particle="ELECTRIC_SPARK")
def _(m):
    a, r = Mat("metal", "#4fa8c9"), Mat("metal", "#d0342e")
    man(m, a, "punch", "spin", face=False, leg=8, lw=5.4, torso=(14, 12, 10), head=(11, 9, 9.4), arm=12, aw=4, sleeve=IRON, pants=IRON, boots=r, gloves=r, belt=None, bend=70)
    head_box(m, a)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        fc(m, sx * 2.6, 4, 3.6, 3.6, glow("#ffe14a"), 1.4)
        fc(m, sx * 2.6, 5, 1.4, 1.4, BLACK, 2)
        hd(m, sx * 6, 3, 0, 1.6, 4, 4, r)
    for i in range(5):
        fc(m, (i - 2) * 1.7, 1, 1.1, 1.8, DARKIRON, 1.2)
    hd(m, 0, h, 0, 1.4, 3, 1.4, IRON)
    hd(m, 0, h + 2.6, 0, 3, 3, 3, r)
    ch(m, 0, 6, 8, 4, WHITE)
    ch(m, 2, 6.4, .8, 3.4, Mat("flat", "#d0342e"), 1.6)
    for i in range(3):
        ch(m, (i - 1) * 3, 2, 2, 2, Mat("flat", ["#d0342e", "#f2c92e", "#3fae5a"][i]), 1.4)
    m.bone("llave", "torso", (0, m.A["y0"] + 7, 6))
    m.cbox("llave", 0, m.A["y0"] + 6.4, 7.4, 1.6, 1.6, 5, GOLD)
    for sx in (1, -1):
        m.cbox("llave", sx * 3.4, m.A["y0"] + 4.8, 10, 4.4, 5, 1.4, GOLD)
    done(m)
    for an, k in (("idle", 1), ("walk", 2)):
        m.anims[an].fn("llave", "rotation", lambda p, k=k: (0, 0, 360 * k * p), k)


@mob("tren_juguete", "Tren Descarrilado", "juguetes", 1.0, 84, 10, .33, particle="SMOKE", projectile="COAL")
def _(m):
    r, b_, y_ = Mat("metal", "#c9302e"), Mat("metal", "#2f5fa8"), Mat("flat", "#f2c92e")

    def b(m, y):
        m.cbox("body", 0, y, -5, 10, 10, 17, b_)
        m.cbox("body", 0, y + .8, -5, 11.6, 8.4, 17, b_)
        for z in (-11, -3):
            m.cbox("body", 0, y - .2, z, 12.2, 10.6, 1.6, y_)
        m.cbox("body", 0, y - 1, 8, 14, 16, 10, r)
        m.cbox("body", 0, y + 15, 8, 17, 2, 13, tone(r, -.25))
        for sx in (1, -1):
            m.cbox("body", sx * 7, y + 8, 8, 1, 5, 6, CY)
            m.cbox("body", sx * 2.6, y + 5, -14, 3.6, 3.6, 1.4, WHITE)
            m.cbox("body", sx * 2.4, y + 5.4, -14.8, 1.8, 2.2, .8, BLACK)
            m.cbox("body", sx * 2.6, y + 8.6, -14.2, 4.6, 1.2, 1.8, r, rot=("z", sx * 22.5))
        m.cbox("body", 0, y + 1.4, -14, 7, 2.6, 1.2, BLACK)
        for i in range(4):
            m.cbox("body", (i - 1.5) * 1.8, y + 2.6, -14.5, 1.1, 1.6, .9, TOOTH)
        m.bone("head", "body", (0, y + 10, -9))
        m.cbox("head", 0, y + 9, -9, 4, 6, 4, DARKIRON)
        m.cbox("head", 0, y + 14, -9, 6.4, 3, 6.4, y_)
        m.cbox("head", 0, y + 16.6, -9, 4.4, 1, 4.4, glow("#ff8b2b"))
        m.cbox("body", 0, y + 9.4, -1, 3.4, 4, 3.4, GOLD)
        for i in range(3):
            m.cbox("body", 0, 1 + i * 1.6, -17 + i, 14 - i * 1.4, 1.8, 4 - i, r)
    rover(m, DARKIRON, b, (11, 3, 28), 7, r, y_, n=3, attack="ram", special="charge", y=4)


@mob("dino_goma", "Dinosaurio de Goma", "juguetes", .9, 46, 7, .31, projectile="LIME_DYE")
def _(m):
    s = Mat("flat", "#7ad05a")
    theropod(m, s, (11, 12, 13), 8, 6, (2, 9), (12, 11, 10), (9, 5, 4), "claw", 13, under=Mat("flat", "#f5e88a"), spikes=Mat("flat", "#f08a3a"), attack="bite", special="spin", swing=30)
    y, z, w, h, d = m.A["head"]
    eyes(m, "dots", y=.6, sz=1.3)
    for sx in (1, -1):
        hd(m, sx * 5, 3.4, -4.6, 2.4, 2, 1, Mat("flat", "#f59ab0"))
    m.cbox("body", 6.2, 13, 4, 1.4, 3, 3, Mat("flat", "#e8e2d2"))
    for i in range(3):
        hd(m, 0, h - .4, -2 + i * 3, 1.8, 3.4, 2.4, Mat("flat", "#f08a3a"))


@mob("caballito_balancin", "Caballito Balancín", "juguetes", .95, 58, 8, .31, particle="NOTE")
def _(m):
    w_ = Mat("wood", "#c98a4a")
    m.bone("body", None, (0, 1, 0))
    m.cbox("body", 0, 13, 1, 9, 9, 18, w_)
    for sx in (1, -1):
        for z in (-6, 8):
            m.cbox("body", sx * 4, 3, z, 3, 11, 3.4, tone(w_, -.1))
        for i in range(7):
            t = i - 3
            m.cbox("body", sx * 4.6, .2 + abs(t) ** 2 * .42, 1 + t * 4.4, 2.4, 2.2, 5, Mat("flat", "#c9302e"))
        m.cbox("body", sx * 5, 14, 1, 1.4, 6, 8, cloth("#2f5fa8", "#f2b92c"))
    for z in (-6, 8):
        m.cbox("body", 0, 3.6, z, 10, 1.6, 1.6, w_)
    m.cbox("body", 0, 21.4, 1, 8, 2.4, 9, cloth("#2f5fa8", "#f2b92c"))
    m.bone("neck", "body", (0, 18, -6), (-14, 0, 0))
    m.cbox("neck", 0, 18, -8, 6, 13, 7, w_)
    m.bone("head", "neck", (0, 29, -8))
    m.A = dict(head=(28, -10, 7, 7.4, 9), skin=w_, leg=8, torso=(10, 20, 18), back=(22, 4), lower="rocking", belly=0)
    head_box(m, w_)
    hd(m, 0, .6, -7, 5.4, 5, 6, tone(w_, .12))
    m.bone("jaw", "head", (0, 29, -10))
    m.cbox("jaw", 0, 27, -16, 4.6, 1.8, 7, tone(w_, .1))
    side_eyes(m, WHITE, y=.45, sz=1.1, brow=Mat("flat", "#c9302e"))
    mn = Mat("fur", "#f0d94a", "#f5e88a")
    for i in range(5):
        m.cbox("neck", 0, 18 + i * 3, -3.6 - i * .5, 2.4, 4, 4, mn)
    for sx in (1, -1):
        hd(m, sx * 2.4, 7, 2.6, 1.6, 3.4, 1.4, w_)
        hd(m, sx * 4.4, 4, -1, 7, 1.4, 1.4, Mat("flat", "#c9302e"))
    m.bone("tail1", "body", (0, 20, 10), (-24, 0, 0))
    m.cbox("tail1", 0, 9, 12, 3, 12, 3, mn)
    O = (0, 0, 0)
    a = m.anim("idle", 1.8, True)
    a.wave("body", "rotation", (7, 0, 0)).wave("head", "rotation", (4, 0, 0), .3).wave("tail1", "rotation", (9, 0, 6), .4)
    a = m.anim("walk", .8, True)
    a.wave("body", "rotation", (15, 0, 0)).wave("body", "position", (0, .6, 0), .1, 2).wave("head", "rotation", (7, 0, 0), .3).wave("tail1", "rotation", (20, 0, 8), .4)
    m.info["stride"] = 1.7
    a = m.anim("attack", .7)
    a.keys("body", "rotation", (0, O), (.24, (24, 0, 0)), (.38, (-24, 0, 0)), (.7, O))
    a.keys("neck", "rotation", (0, O), (.24, (12, 0, 0)), (.38, (-26, 0, 0)), (.7, O))
    a.keys("jaw", "rotation", (0, O), (.24, (-30, 0, 0)), (.38, O), (.7, O))
    m.info["attack"] = dict(kind="gore", hit=.38)
    a = m.anim("special", 1.0)
    a.keys("body", "rotation", (0, O), (.2, (28, 0, 0)), (.36, (-16, 0, 0)), (.52, (22, 0, 0)), (.68, (-26, 0, 0)), (1, O))
    a.keys("body", "position", (0, O), (.36, (0, 2, 0)), (.52, (0, 0, 0)), (.68, (0, 3, -3)), (1, O))
    m.info["special"] = dict(kind="charge", hit=.68)
    a = m.anim("death", .9)
    a.keys("body", "rotation", (0, O), (.2, (18, 0, -12)), (.6, (0, 0, 84)), (.72, (0, 0, 78)), (.9, (0, 0, 86)))
    a.keys("body", "position", (0, O), (.6, (0, 4, 0)), (.9, (0, 4, 0)))
    a.keys("neck", "rotation", (0, O), (.6, (-20, 0, 0)), (.9, (-14, 0, 0)))


@mob("marioneta", "Marioneta Endemoniada", "juguetes", .88, 42, 8, .30, particle="SOUL")
def _(m):
    w_ = Mat("wood", "#d9ae78")
    man(m, w_, "claw", "leap", face=False, leg=13, lw=3.8, torso=(11.5, 12, 7), head=(10, 10, 9.4), arm=14, aw=3.4, chest=cloth("#c9302e", "#f2b92c"), sleeve=cloth("#f3efe6"), pants=cloth("#2f5fa8"), shin=w_, boots=DARKLEATHER, belt=DARKLEATHER, bend=44)
    skull(m, w_)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        fc(m, sx * 2.4, 5, 3, 3.2, BLACK, 1.2)
        fc(m, sx * 2.4, 5.8, 1.4, 1.6, glow("#ff3b30"), 1.8)
        m.cbox("jaw", sx * 2.6, y - .4, z - d / 2, .7, 3.2, .8, BLACK)
        fc(m, sx * 3.8, 3.4, 1.8, 1.6, Mat("flat", "#e8705a"), 1)
    fc(m, 0, 4, 2, 2, w_, 5)
    for i in range(4):
        m.cbox("jaw", (i - 1.5) * 1.2, y + 2, z - d / 2 - .2, 1, 1.4, .9, WHITE)
    hair(m, cloth("#4a3022"), "short")
    hd(m, 0, h + .6, 0, 9, 3, 9, cloth("#2f8a4a"))
    hd(m, 4, h + 1, 1, 1, 7, 2, Mat("feather", "#d8433a"))
    done(m)
    Y = m.A["y0"] + 34
    m.bone("cruceta", "torso", (0, Y, 0))
    m.cbox("cruceta", 0, Y, 0, 26, 1.6, 2.4, DARKWOOD)
    m.cbox("cruceta", 0, Y, 0, 2.4, 1.6, 16, DARKWOOD)
    for x, ln, zz in ((12, 16, 0), (-12, 16, 0), (0, 10, 5), (0, 9, -5)):
        m.cbox("cruceta", x, Y - ln, zz, .5, ln, .5, WHITE)
    for a in ("idle", "walk"):
        m.anims[a].wave("cruceta", "rotation", (4, 0, 9), .1).wave("cruceta", "position", (0, 1.2, 0), .3)
    m.anims["death"].keys("cruceta", "position", (0, (0, 0, 0)), (.3, (0, 6, 0)), (.7, (0, -8, 0)), (.9, (0, -8, 0)))


@mob("monstruo_bloques", "Monstruo de Bloques", "juguetes", 1.0, 90, 10, .24, projectile="BRICK")
def _(m):
    cs = [Mat("flat", c) for c in ("#d0342e", "#2f6fd0", "#f2c92e", "#3fae5a", "#f08a2e")]
    humanoid(m, cs[1], leg=11, lw=6.4, torso=(17, 14, 11), head=(11, 9, 10), arm=17, aw=6.4, belt=None, pants=cs[3], shin=cs[4], sleeve=cs[2], chest=cs[1], gloves=cs[0], boots=None, bend=14)
    m._atk = ("smash", "slam")
    y, z, w, h, d = m.A["head"]
    head_box(m, cs[0])
    for i in range(4):
        hd(m, (i % 2 - .5) * 5.4, h, (i // 2 - .5) * 5, 3.4, 1.6, 3.4, tone(cs[0], .08))
    for sx in (1, -1):
        fc(m, sx * 2.6, 4.4, 3, 3, WHITE, 1.2)
        fc(m, sx * 2.4, 4.8, 1.5, 2, BLACK, 1.8)
        fc(m, sx * 2.6, 7.4, 4, 1.2, BLACK, 1.6)
        ts(m, sx * 11.6, 14.6, 0, 8, 5, 8, cs[4] if sx > 0 else cs[3])
        ts(m, sx * 11.6, 19.4, 0, 3.4, 1.6, 3.4, cs[4] if sx > 0 else cs[3])
    fc(m, 0, 1.2, 6, 1.8, BLACK, 1.2)
    for i in range(6):
        ch(m, (i % 3 - 1) * 5.4, 7 + (i // 3) * 4.4, 3, 3, tone([cs[2], cs[0], cs[3]][(i + i // 3) % 3], .05), 1.6)
    ts(m, 0, 2, 0, 18, 4, 12, cs[2])
    for s, sx in SIDES:
        x, hy, *_r = m.A["hand_" + s]
        m.cbox("forearm_" + s, x, hy - 4, 0, 9, 7, 9, cs[0] if sx > 0 else cs[1])
        px, py, _z = m.bones["shin_" + s]["pivot"]
        m.cbox("shin_" + s, px, 0, -1, 8, 3, 10, cs[0] if sx < 0 else cs[1])
    done(m, heavy=True)


@mob("patito_goma", "Patito de Goma Gigante", "juguetes", .95, 50, 6, .27, projectile="WATER_BUCKET", particle="BUBBLE_POP")
def _(m):
    y_, o = Mat("flat", "#f7d02e"), Mat("flat", "#f07a2e")

    def top(m, b, yy):
        m.bones[b]["cubes"] = []
        m.cbox(b, 0, 0, 1, 19, 10, 22, y_)
        m.cbox(b, 0, 9, 2, 16, 3, 18, tone(y_, .06))
        m.cbox(b, 0, 8, 11, 9, 7, 5, y_)
        m.cbox(b, 0, 12, 13, 6, 5, 4, y_)
        m.bone("cabeza", b, (0, 11, -5))
        m.cbox("cabeza", 0, 11, -6, 13, 11, 12, y_)
        m.cbox("cabeza", 0, 21.4, -5.6, 9, 2, 8.6, tone(y_, .08))
        m.cbox("cabeza", 0, 13.4, -14, 8, 2.4, 6, o)
        m.bone("jaw", "cabeza", (0, 13.4, -11))
        m.cbox("jaw", 0, 11.6, -13.4, 7, 1.8, 5.4, tone(o, -.15))
        for sx in (1, -1):
            m.cbox("cabeza", sx * 4, 16, -12, 3, 3.6, 1.2, BLACK)
            m.cbox("cabeza", sx * 3.6, 18, -12.6, 1.2, 1.2, .8, WHITE)
            m.cbox("cabeza", sx * 4, 19.8, -12.2, 4.6, 1.2, 1.4, o, rot=("z", sx * 22.5))
    blob(m, y_, y_, (18, 12, 20), None, False, top, y_, "solid", "bite", "spit")
    for s, sx in SIDES:
        q = m.bones["arm_" + s]
        q["cubes"], q["pivot"], q["rot"] = [], (sx * 9.4, 9, 0), (0, 0, 0)
        m.cbox("arm_" + s, sx * 10, 3, 2, 2.6, 7, 11, tone(y_, -.08))
        m.cbox("arm_" + s, sx * 10, 6, 8, 2.2, 5, 4, tone(y_, -.08))
    wag(m, "cabeza", (4, 9, 0), .1)
    m.anims["special"].keys("jaw", "rotation", (0, (0, 0, 0)), (.4, (-30, 0, 0)), (.7, (-26, 0, 0)), (.9, (0, 0, 0)))
    m.anims["attack"].keys("jaw", "rotation", (0, (0, 0, 0)), (.2, (-34, 0, 0)), (.32, (0, 0, 0)), (.6, (0, 0, 0)))


@mob("oso_peluche", "Gran Oso Remendado", "juguetes", 1.5, 400, 13, .24, boss=True, projectile="WHITE_WOOL", summon="soldado_plomo")
def _(m):
    f, k = Mat("fur", "#a8703f", "#c9905a"), Mat("fur", "#e0bf90")
    man(m, f, "smash", "slam", face=False, leg=10, lw=8, torso=(20, 17, 14), belly=6, bellymat=k, head=(17, 14, 14), arm=17, aw=7.4, belt=None, bend=20)
    skull(m, f)
    y, z, w, h, d = m.A["head"]
    fc(m, 0, 2, 8.4, 5.6, k, 4)
    fc(m, 0, 5.8, 3.6, 2.4, BLACK, 5)
    for i in range(5):
        fc(m, (i - 2) * 1.5, 2.6, .8, 2, BLACK, 4.6)
    fc(m, 4, 7.4, 4, 4, BLACK, 1.4)
    fc(m, 4, 9, 1.2, 1.2, WHITE, 2)
    fc(m, -4, 7.4, 4, 4, glow("#ff3b30"), 1.6)
    for q in (-1, 1):
        m.cbox("head", -4, y + 8.8, z - d / 2 - 1, 5, 1.1, .6, BLACK, rot=("z", q * 45))
    for sx in (1, -1):
        hd(m, sx * 7, h - 1.4, 1, 6.4, 6, 3.6, f)
        hd(m, sx * 7, h - .4, -.6, 4, 4, 1, k)
        px = m.bones["shin_" + ("r" if sx > 0 else "l")]["pivot"][0]
        m.cbox("shin_" + ("r" if sx > 0 else "l"), px, 1, -6.6, 6, 5, 1, k)
    p1, p2 = cloth("#c9302e", "#f3efe6"), cloth("#2f5fa8", "#f3efe6")
    ts(m, 7, 10, -6.4, 6, 6, 3, p2)
    ts(m, -7, 1, -7, 6, 6, 4, p1)
    arm(m, "l", 3, 8.6, 5, p1, "arm_")
    hd(m, -6, h - 3, 0, 6, 3.6, 8, p2)
    for i in range(4):
        ts(m, -9.6 + i * 1.7, 11 + i, -7.4, .7, 2.6, .7, BLACK)
    ts(m, 8, 5, 6.6, 5, 5, 3, WHITE)
    ts(m, 0, 15.4, -7.6, 5, 5, 3, p1)
    for sx in (1, -1):
        ts(m, sx * 5, 15, -7.4, 6, 6, 2.6, p1)
    held2(m, "lolly", n=1.5)
    done(m, heavy=True, swing=24)
