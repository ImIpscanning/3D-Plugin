"""Los mobs 1 a 100. Cada función construye un modelo; el decorador guarda nombre, escala y estadísticas."""
import fichas
from core import Mat, Model
from parts import *
from creatures import blob, bug, flyer, orbiters, quadruped, serpent

MOBS = []


def talla(faction, boss):
    """Cuánto se agranda cada mob sobre la escala con la que se diseñó (los del End ya nacieron grandes)."""
    return 1 if faction == "end" else 1.6 if boss else 1.5


def mob(mid, name, faction, scale, hp, dmg, speed, boss=False, mood="hostile", **extra):
    aumento = talla(faction, boss)
    scale = round(scale * aumento, 3)
    if "hitbox" in extra:
        extra["hitbox"] = tuple(round(v * aumento, 2) for v in extra["hitbox"])
    if "ground" in extra:
        extra["ground"] = round(extra["ground"] * aumento, 2)
    def deco(fn):
        def build():
            m = Model(mid, name, scale)
            fn(m)
            fichas.anima(m)
            return m
        MOBS.append(dict(id=mid, name=name, faction=faction, scale=scale, hp=hp, dmg=dmg, speed=speed, boss=boss,
                         mood=mood, extra=extra, build=build))
        return fn
    return deco


# =============================================================== 1. GOBLINS
G1, G2, G3 = skin("#6fae3a"), skin("#8abf45"), skin("#5a9440")


def goblin(m, sk=G1, attack="slash", special="leap", tusk=1.4, eye=None, nz=(2.6, 2.4, 3.6), **o):
    kw = dict(leg=9, lw=4.6, torso=(11, 10, 7), belly=1.5, head=(12, 9.5, 10), arm=12, aw=4.2, hunch=14, head_fwd=2.4)
    kw.update(o)
    humanoid(m, sk, **kw)
    skull(m, chin=0.6)
    eyes(m, iris=eye, brow=tone(sk, -0.35), sz=1.1)
    nose(m, nz)
    ears(m)
    teeth(m, tusk)
    m._atk = (attack, special)


def done(m, **k):
    animate(m, *m._atk, **k)


@mob("goblin_cuchillero", "Goblin Cuchillero", "goblins", .62, 22, 4, .30)
def _(m):
    goblin(m, G2, chest=LEATHER, pants=cloth("#6b4a32"), belt=cloth("#c8422f"), bracer=LEATHER, strap=DARKLEATHER)
    hat(m, "pot")
    held(m, "sword", n=.85)
    done(m)


@mob("goblin_arquero", "Goblin Arquero", "goblins", .6, 18, 4, .29, projectile="ARROW")
def _(m):
    goblin(m, G3, "shoot", "leap", chest=cloth("#4f6b3a", "#c9b458"), pants=DARKLEATHER, torso=(10, 10, 6), belly=0)
    hat(m, "hood", cloth("#48652f"))
    back(m, "quiver")
    held(m, "bow", "l")
    done(m)


@mob("goblin_bombardero", "Goblin Bombardero", "goblins", .62, 20, 5, .27, projectile="TNT", fuse=True)
def _(m):
    goblin(m, G1, "punch", "throw", belly=3, chest=cloth("#b0552c"), pants=cloth("#3f3a4a"), gloves=DARKLEATHER, boots=DARKLEATHER)
    hat(m, "goggles")
    hair(m, cloth("#d9622b"), "mohawk")
    back(m, "barrel", Mat("wood", "#a23b2c"))
    held(m, "bomb")
    done(m)


@mob("goblin_chaman", "Goblin Chamán", "goblins", .62, 24, 5, .25, projectile="SLIME_BALL", particle="HAPPY_VILLAGER")
def _(m):
    goblin(m, G3, "slash", "cast", chest=cloth("#7a4b8c", "#e6c04a"), skirt=cloth("#6a3f7c"), pants=G3, belly=2)
    hat(m, "feathers")
    held(m, "bonestaff", mat=glow("#7dff5a"))
    m.cbox("torso", 0, m.A["y0"] + 7, -4.6, 8, 1.4, 1, BONE)
    done(m)


@mob("goblin_minero", "Goblin Minero", "goblins", .62, 26, 5, .26)
def _(m):
    goblin(m, G2, "smash", "throw", chest=cloth("#c49a4a"), pants=cloth("#49607c"), boots=DARKLEATHER, gloves=LEATHER, arm=13)
    hat(m, "miner")
    back(m, "pack", mat2=Mat("gem", "#48c9d6"))
    held(m, "pickaxe")
    done(m)


@mob("goblin_ladron", "Goblin Ladrón", "goblins", .58, 16, 4, .36)
def _(m):
    goblin(m, G3, "stab", "leap", chest=cloth("#3a3644"), sleeve=cloth("#3a3644"), pants=cloth("#2c2a36"), torso=(9.5, 9, 6), belly=0, boots=cloth("#24222c"))
    hat(m, "bandana", cloth("#2b2836"))
    m.cbox("head", 0, m.A["head"][0] + 1.6, m.A["head"][1] - 5.3, 12.6, 2.4, 1, cloth("#7d2430"))
    m.cbox("torso", 0, m.A["y0"] + 1, 6.4, 9, 10, 7, Mat("cloth", "#b98d55"))
    m.cbox("torso", 0, m.A["y0"] + 10.6, 6, 4, 2, 4, Mat("cloth", "#8d6a3c"))
    held(m, "dagger")
    held(m, "dagger", "l")
    done(m)


@mob("goblin_cocinero", "Goblin Cocinero", "goblins", .64, 28, 5, .25)
def _(m):
    goblin(m, G2, "smash", "throw", belly=5, torso=(12, 10, 8), chest=cloth("#e9e2d2"), pants=cloth("#7a5a3c"), loin=cloth("#f2ede0", "#c23b32"))
    hat(m, "chef")
    held(m, "pan")
    held(m, "cleaver", "l", n=.8)
    done(m)


@mob("goblin_ingeniero", "Goblin Ingeniero", "goblins", .62, 26, 5, .27, projectile="FIREWORK_ROCKET")
def _(m):
    goblin(m, G1, "slash", "throw", chest=LEATHER, sleeve=cloth("#d6b25c"), pants=cloth("#5b4632"), gloves=DARKLEATHER, boots=DARKLEATHER)
    hat(m, "goggles", mat2=glow("#ffb43a", 9))
    hair(m, cloth("#ede2c4"), "short")
    held(m, "wrench")
    m.cbox("torso", 0, m.A["y0"] + 1.5, 6, 8, 9, 5, Mat("metal", "#b9793a"))
    for sx in (1, -1):
        m.cbox("torso", sx * 2.6, m.A["y0"] + 10, 6.6, 1.8, 6, 1.8, DARKIRON)
        m.cbox("torso", sx * 2.6, m.A["y0"] + 15.6, 6.6, 2.4, 1.2, 2.4, glow("#ff7a2b", 10))
    done(m)


@mob("goblin_bruto", "Goblin Bruto", "goblins", .82, 60, 8, .24)
def _(m):
    goblin(m, G3, "smash", "slam", tusk=3, torso=(17, 13, 10), belly=3, arm=17, aw=7, leg=10, lw=6.4, head=(11, 9, 9.5), loin=LEATHER, pads=IRON, bracer=DARKIRON)
    hat(m, "helmet", DARKIRON)
    held(m, "club")
    done(m, heavy=True)


@mob("rey_goblin", "Rey Goblin", "goblins", 1.0, 260, 11, .24, boss=True, projectile="POTATO", summon="goblin_cuchillero")
def _(m):
    goblin(m, G1, "smash", "throw", tusk=3, eye=glow("#ffd22e", 8), torso=(19, 14, 12), belly=8, arm=17, aw=7, leg=10, lw=6.4, head=(14, 11, 12), nz=(3.6, 3, 5),
           skirt=cloth("#6a3a9a", "#f2b92c"), belt=LEATHER, bracer=GOLD, pants=cloth("#e0962c"), hunch=10)
    hat(m, "crown")
    back(m, "cape")
    held(m, "mace", mat=GOLD, n=1.05)
    for i in range(3):
        m.cbox("torso", (i - 1) * 4, m.A["y0"] + 11.4 - (i == 1), -7.4, 2.4, 2.4, 1.2, Mat("gem", ["#e0365a", "#3fb6e8", "#e0365a"][i]))
    done(m, heavy=True)


# =============================================================== 2. ORCOS, OGROS Y TROLES
K1, K2, K3 = skin("#5d7d4a"), skin("#7a8f52"), skin("#8a6a55")


def orc(m, sk=K1, attack="slash", special="roar", tusk=2.6, eye=None, brow=True, **o):
    kw = dict(leg=14, lw=6.2, torso=(18, 15, 10), head=(10, 10, 10), arm=17, aw=6.4, hunch=8, head_fwd=2)
    kw.update(o)
    humanoid(m, sk, **kw)
    skull(m, chin=1.4)
    eyes(m, iris=eye or glow("#ff7b2e", 7), brow=tone(sk, -0.4) if brow else None)
    nose(m, (3, 2, 1.6))
    ears(m, "elf")
    teeth(m, tusk)
    m._atk = (attack, special)


@mob("orco_guerrero", "Orco Guerrero", "orcos", .82, 45, 7, .27)
def _(m):
    orc(m, chest=LEATHER, pants=DARKLEATHER, boots=DARKLEATHER, pads=IRON, bracer=DARKIRON, skirt=LEATHER)
    hair(m, cloth("#231d22"), "tail")
    held(m, "axe", n=1.15)
    held(m, "roundshield", "l")
    done(m)


@mob("orco_berserker", "Orco Berserker", "orcos", .84, 42, 9, .33)
def _(m):
    orc(m, skin("#8a4a3c"), "claw", "spin", chest=None, pants=Mat("fur", "#5b4332"), loin=Mat("fur", "#6e523c"), bracer=LEATHER, strap=DARKLEATHER, eye=glow("#ff2e2e"))
    hair(m, cloth("#c43a22"), "mohawk")
    held(m, "axe")
    held(m, "axe", "l")
    done(m)


@mob("orco_lancero", "Orco Lancero", "orcos", .8, 38, 7, .28, projectile="TRIDENT")
def _(m):
    orc(m, K2, "stab", "throw", chest=Mat("scale", "#7c6a4a"), pants=LEATHER, boots=LEATHER, pads=BONE)
    hat(m, "helmet", BONE)
    held(m, "spear")
    done(m)


@mob("orco_carnicero", "Orco Carnicero", "orcos", .86, 58, 8, .24)
def _(m):
    orc(m, K3, "slash", "slam", belly=8, chest=cloth("#cbbfa6"), pants=cloth("#594434"), loin=cloth("#d8cdb4", "#a5342c"), gloves=DARKLEATHER, boots=DARKLEATHER)
    hat(m, "bandana", cloth("#a5342c"))
    held(m, "cleaver", n=1.3)
    held(m, "hook", "l")
    done(m, heavy=True)


@mob("orco_brujo", "Orco Brujo", "orcos", .8, 40, 7, .25, projectile="FIRE_CHARGE", particle="FLAME")
def _(m):
    orc(m, K1, "slash", "cast", chest=cloth("#7c2b2b", "#e0a030"), sleeve=cloth("#6a2424"), skirt=cloth("#7c2b2b"), torso=(16, 15, 9))
    hat(m, "hood", cloth("#5e2020"))
    horns(m, BONE, "up", .9)
    held(m, "staff", mat=glow("#ff7a2b"))
    done(m)


@mob("ogro_garrote", "Ogro del Garrote", "orcos", 1.15, 110, 12, .22)
def _(m):
    orc(m, skin("#b08a5c"), "smash", "slam", torso=(22, 16, 13), belly=9, arm=20, aw=8, leg=12, lw=8, head=(11, 10, 10), loin=Mat("fur", "#6b4b30"), strap=LEATHER, tusk=2)
    hair(m, cloth("#3a2a22"), "short")
    held(m, "club", n=1.4)
    done(m, heavy=True)


@mob("ogro_bicefalo", "Ogro Bicéfalo", "orcos", 1.2, 140, 13, .22)
def _(m):
    sk = skin("#8f7bab")
    orc(m, sk, "smash", "roar", torso=(26, 16, 13), belly=8, arm=20, aw=8, leg=12, lw=8, head=(10, 10, 9), loin=LEATHER, bracer=DARKIRON)
    # segunda cabeza: se clona y las dos se separan
    import copy
    for b in ("head", "jaw"):
        src = m.bones[b]
        m.bones[b + "2"] = copy.deepcopy(src)
        m.bones[b + "2"]["name"] = b + "2"
        m.bones[b + "2"]["parent"] = "torso" if b == "head" else "head2"
        for bn, dx in ((b, 6.6), (b + "2", -6.6)):
            q = m.bones[bn]
            q["pivot"] = (q["pivot"][0] + dx, *q["pivot"][1:])
            for c in q["cubes"]:
                for k in ("f", "t", "org"):
                    c[k] = (c[k][0] + dx, *c[k][1:])
    m.bones["head"]["rot"] = (8, 0, -6)
    m.bones["head2"]["rot"] = (8, 0, 6)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 6.6, y + h * .8, z, w + 1, 3, d + 1, DARKIRON)
    m.cbox("head2", -6.6, y + h, z, 2, 4, d * .8, cloth("#d88b2b"))
    held(m, "greataxe", n=1.1)
    done(m, heavy=True)


@mob("trol_puente", "Trol del Puente", "orcos", 1.1, 100, 11, .24, projectile="COBBLESTONE")
def _(m):
    sk = skin("#4f7f78")
    orc(m, sk, "claw", "throw", torso=(18, 18, 11), arm=26, aw=7, leg=13, lw=6.6, head=(10, 11, 10), hunch=24, head_fwd=4, claws=True, loin=cloth("#6b5a3c"), tusk=3.4, belly=2)
    hair(m, Mat("fur", "#3c5a34"), "long")
    for i in range(5):
        m.cbox("torso", (-1) ** i * 4, m.A["y0"] + 6 + i * 2.4, 5.6, 3, 2.4, 2, Mat("stone", "#77807a"))
    done(m, heavy=True, swing=26)


@mob("trol_escarcha", "Trol de Escarcha", "orcos", 1.1, 110, 11, .24, projectile="SNOWBALL", particle="SNOWFLAKE")
def _(m):
    sk = Mat("fur", "#bcd3e6", "#8fb2d0")
    orc(m, sk, "smash", "throw", torso=(20, 17, 12), arm=23, aw=8, leg=12, lw=7, head=(10, 10, 9), hunch=18, head_fwd=3, claws=True, belly=3, eye=glow("#59d7ff"))
    horns(m, Mat("gem", "#8fe3ff"), "ram")
    for sx in (1, -1):
        for i in range(3):
            m.cbox("arm_" + ("r" if sx > 0 else "l"), sx * (14 + i * 1.6), m.A["y0"] + 15 + i, -2 + i * 2, 2, 5 - i, 2, Mat("gem", "#9fe8ff"))
    done(m, heavy=True)


@mob("jefe_orco", "Jefe de Guerra Orco", "orcos", 1.1, 300, 13, .26, boss=True, summon="orco_guerrero")
def _(m):
    orc(m, skin("#4c6b41"), "slash", "roar", torso=(21, 17, 12), arm=20, aw=7.6, leg=16, lw=7.4, head=(11, 10, 10), chest=DARKIRON, pants=DARKLEATHER, boots=DARKIRON,
        gloves=DARKIRON, pads=Mat("metal", "#7a2a2a"), skirt=Mat("fur", "#5b4332"), eye=glow("#ff3322"), tusk=3.4)
    hat(m, "viking", DARKIRON)
    back(m, "cape", Mat("fur", "#6b4e38"))
    held(m, "greataxe", n=1.35)
    for sx in (1, -1):
        b = "arm_" + ("r" if sx > 0 else "l")
        for i in range(3):
            m.cbox(b, sx * (15.6 + i * 1.8), m.A["y0"] + 17.4, -3 + i * 3, 1.4, 4, 1.4, BONE)
    done(m, heavy=True)


# =============================================================== 3. NO MUERTOS
def skel(m, attack="slash", special="leap", mat=BONE, eye=None, **o):
    kw = dict(leg=13, lw=3, torso=(12, 13, 7), head=(9.5, 9, 9), arm=14, aw=3.2, belt=None, ribs=True, bend=30)
    kw.update(o)
    humanoid(m, mat, **kw)
    skull(m)
    eyes(m, "glow", eye or glow("#5ce1ff"))
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h * .34, z - d / 2 - .2, 1.6, 1.8, .7, BLACK)
    for i in range(4):
        m.cbox("head", (i - 1.5) * w * .19, y + h * .16, z - d / 2 - .1, w * .13, 1.4, .8, tone(TOOTH, .2))
        m.cbox("jaw", (i - 1.5) * w * .18, y + h * .2, z - d / 2 + .4, w * .12, 1.1, .7, tone(TOOTH, .1))
    m._atk = (attack, special)


@mob("esqueleto_guerrero", "Esqueleto Guerrero", "no_muertos", .85, 26, 5, .27)
def _(m):
    skel(m, "slash", "spin", pads=IRON, belt=LEATHER, skirt=cloth("#5a4a44"))
    hat(m, "helmet")
    held(m, "sword")
    held(m, "shield", "l", mat2=GOLD)
    done(m)


@mob("esqueleto_arquero", "Esqueleto Arquero Real", "no_muertos", .85, 22, 5, .27, projectile="ARROW")
def _(m):
    skel(m, "shoot", "leap", eye=glow("#8dff6a"), belt=LEATHER, loin=cloth("#3f5a3c"))
    hat(m, "hood", cloth("#3c5539"))
    back(m, "quiver")
    held(m, "bow", "l")
    done(m)


@mob("esqueleto_mago", "Esqueleto Mago", "no_muertos", .85, 24, 6, .25, projectile="ENDER_PEARL", particle="WITCH")
def _(m):
    skel(m, "slash", "cast", eye=glow("#d26bff"), sleeve=cloth("#3d2a63"), skirt=cloth("#3d2a63"), belt=GOLD)
    hat(m, "witch", cloth("#3d2a63"), cloth("#e0b43a"))
    held(m, "staff", mat=glow("#c65bff"))
    back(m, "cape", cloth("#33235a", "#c65bff"))
    done(m)


@mob("caballero_muerte", "Caballero de la Muerte", "no_muertos", .95, 90, 10, .26)
def _(m):
    dk, tr = Mat("metal", "#33384a"), Mat("metal", "#5b6b8c")
    humanoid(m, BONE, leg=15, lw=5.6, torso=(16, 15, 9), head=(9.5, 10, 9.5), arm=16, aw=5.4, chest=dk, sleeve=dk, pants=dk, boots=tr, gloves=tr, pads=tr, belt=DARKLEATHER, skirt=cloth("#27304a", "#59d7ff"))
    skull(m)
    eyes(m, "glow", glow("#59d7ff"))
    hat(m, "knight", dk, cloth("#2f6d9c"))
    back(m, "cape", cloth("#232b44", "#59d7ff"))
    held(m, "greatsword", mat=Mat("gem", "#7fd8f5"))
    m._atk = ("slash", "charge")
    done(m, heavy=True)


ZS = skin("#7d9a6c")


def zombie(m, attack="claw", special="bite", sk=ZS, **o):
    kw = dict(leg=13, lw=5, torso=(13, 13, 7), head=(10, 10, 9.5), arm=15, aw=4.8, hunch=12, bend=55, head_fwd=1.4)
    kw.update(o)
    humanoid(m, sk, **kw)
    skull(m)
    eyes(m, iris=Mat("flat", "#c23a2e"), brow=tone(sk, -.4))
    nose(m, (1.8, 2, 1.4))
    ears(m, "round")
    teeth(m)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", w * .3, y + h * .86, z - d * .2, w * .34, h * .2, d * .4, Mat("skin", "#c9707a"))
    m.cbox("torso", 3, m.A["y0"] + 5, -4.1, 4, 4, 1, Mat("flat", "#5c1f2a"))
    for i in range(2):
        m.cbox("torso", 3, m.A["y0"] + 5.7 + i * 1.8, -4.5, 3.6, .8, .8, BONE)
    m._atk = (attack, special)


@mob("zombi_granjero", "Zombi Granjero", "no_muertos", .85, 30, 5, .24)
def _(m):
    zombie(m, "stab", chest=cloth("#b4493c", "#efe2c8"), sleeve=cloth("#b4493c"), pants=cloth("#48638c"))
    hat(m, "straw")
    held(m, "trident", mat=IRON)
    for sx in (1, -1):
        m.cbox("torso", sx * 3.6, m.A["y0"] + 1, -3.7, 1.8, 12, 1, cloth("#48638c"))
    done(m)


@mob("zombi_minero", "Zombi Minero", "no_muertos", .85, 34, 6, .24)
def _(m):
    zombie(m, "smash", "throw", sk=skin("#6f8f86"), chest=cloth("#7a7468"), sleeve=cloth("#7a7468"), pants=cloth("#4a4038"), boots=DARKLEATHER)
    hat(m, "miner", Mat("metal", "#c98a2c"))
    held(m, "pickaxe")
    held(m, "lantern", "l")
    done(m)


@mob("momia", "Momia del Faraón", "no_muertos", .9, 48, 7, .23, particle="ASH")
def _(m):
    v = Mat("cloth", "#d9c9a0")
    humanoid(m, v, leg=14, lw=5, torso=(13, 14, 8), head=(10, 10, 9.5), arm=16, aw=4.8, bend=70, belt=GOLD, buckle=Mat("gem", "#2fa8c9"), loin=cloth("#2d6f8f", "#f2b92c"), bracer=GOLD)
    skull(m, jaw=True)
    eyes(m, "glow", glow("#ffe14a"))
    y, z, w, h, d = m.A["head"]
    for i in range(3):
        m.cbox("head", 0, y + h * (.14 + .34 * i), z, w + .7, 1.4, d + .7, tone(v, -.18 + .1 * i))
    st = Mat("stripe", "#e9b93a", "#2b5f9c")
    m.cbox("head", 0, y + h * .92, z + .4, w + 2, 2.4, d + 1.6, st)
    for sx in (1, -1):
        m.cbox("head", sx * (w / 2 + 1), y - h * .35, z + .6, 2, h * 1.3, d * .7, st)
    m.cbox("head", 0, y + h * .92, z - d / 2 - 1.2, 1.6, 4, 1.4, GOLD)
    for i, b in enumerate(("forearm_r", "forearm_l", "shin_r")):
        px, py, _z = m.bones[b]["pivot"]
        m.cbox(b, px + 2, py - 12, 1.8, 1.8, 7, .7, tone(v, .12))
    m._atk = ("claw", "cast")
    done(m, heavy=True)


@mob("nigromante", "Nigromante", "no_muertos", .9, 60, 7, .24, summon="esqueleto_guerrero", particle="SOUL")
def _(m):
    rb = cloth("#2c2f3d", "#6fd36a")
    humanoid(m, skin("#c7c3b0"), leg=14, lw=5, torso=(13, 15, 8), head=(9, 10, 9), arm=16, aw=4.6, chest=rb, sleeve=rb, skirt=rb, pants=rb, boots=DARKLEATHER, belt=BONE, buckle=glow("#7dff6a"), hunch=6)
    skull(m)
    eyes(m, "glow", glow("#7dff6a"))
    nose(m, (1.8, 2.6, 2))
    beard(m, cloth("#d8d8d0"), 9)
    hat(m, "hood", cloth("#262936"))
    back(m, "cape", rb)
    held(m, "bonestaff", mat=glow("#7dff6a"))
    held(m, "book", "l", mat=Mat("leather", "#3a4a3a"), mat2=glow("#7dff6a"))
    m._atk = ("cast", "summon")
    done(m)


@mob("fantasma", "Fantasma Encadenado", "no_muertos", .9, 26, 5, .27, flying=True, particle="SOUL")
def _(m):
    g = Mat("slime", "#b9e3ea", alpha=205)
    humanoid(m, g, leg=15, torso=(13, 13, 8), head=(10.5, 10, 10), arm=15, aw=4.6, lower="ghost", belt=None, bend=60, sleeve=tone(g, -.1), hunch=8)
    skull(m, g)
    eyes(m, "glow", glow("#f4ffff"), 1.3)
    y, z, w, h, d = m.A["head"]
    m.cbox("jaw", 0, y + 1, z - d / 2 - .2, 3.4, 3.2, 1, BLACK)
    for s, sx in SIDES:
        px, py, _z = m.bones["forearm_" + s]["pivot"]
        m.cbox("forearm_" + s, px, py - 7, 0, 5.6, 2, 5.6, DARKIRON)
        for i in range(4):
            m.cbox("forearm_" + s, px, py - 10 - i * 2, .4, 1.8 if i % 2 else .9, 2, .9 if i % 2 else 1.8, IRON)
    m._atk = ("claw", "roar")
    done(m, floaty=True)


@mob("rey_esqueleto", "Rey Esqueleto", "no_muertos", 1.15, 280, 12, .25, boss=True, summon="esqueleto_guerrero")
def _(m):
    skel(m, "slash", "summon", eye=glow("#ff5a2a"), torso=(17, 16, 10), leg=16, lw=4.4, arm=18, aw=4.6, head=(12, 11, 11), pads=GOLD, belt=GOLD, skirt=cloth("#7a1f2c", "#f2b92c"), bracer=GOLD, boots=GOLD)
    hat(m, "crown")
    back(m, "cape", cloth("#7a1f2c", "#f2b92c"))
    held(m, "greatsword", mat=Mat("metal", "#ffb04a"), n=1.1)
    done(m, heavy=True)


# =============================================================== 4. NOCHE DE CALABAZAS
PK = Mat("pumpkin", "#e8781f")
PG = glow("#ffd34a")


def pumpkin_head(m, sz=1.0, mat=PK, evil=True, bone="head"):
    y, z, w, h, d = m.A["head"]
    for k, (a, b) in enumerate(((1.0, 1.0), (.86, 1.1), (1.08, .84))):
        m.cbox(bone, 0, y + h * (1 - b) / 2, z, w * a * sz, h * b * sz, d * (1.08 if k == 0 else a) * sz, tone(mat, .06 * k))
    top = y + h * sz
    m.cbox(bone, 0, top + .2, z, 2.4, 3, 2.4, Mat("wood", "#5f7a35"))
    m.cbox(bone, .8, top + 2.6, z + .6, 1.8, 2, 1.8, Mat("wood", "#6f8a3d"))
    m.cbox(bone, 2.8, top + .3, z - .4, 3.4, .7, 2.6, Mat("cloth", "#4f8a3a"))
    fz = z - d * .54 * sz - .35
    for sx in (1, -1):
        m.cbox(bone, sx * w * .24 * sz, y + h * .54 * sz, fz, w * .24 * sz, h * .16 * sz, .9, PG)
        m.cbox(bone, sx * w * .29 * sz, y + h * .68 * sz, fz, w * .13 * sz, h * .1 * sz, .9, PG)
    m.cbox(bone, 0, y + h * .4 * sz, fz, w * .1 * sz, h * .1 * sz, .9, PG)
    m.cbox(bone, 0, y + h * .2 * sz, fz, w * .56 * sz, h * .12 * sz, .9, PG)
    for i in range(4):
        m.cbox(bone, (i - 1.5) * w * .2 * sz, y + h * (.12 if i % 2 else .3) * sz, fz, w * .1 * sz, h * .1 * sz, .9, PG)


@mob("espantapajaros", "Espantapájaros", "calabazas", .92, 34, 6, .26)
def _(m):
    st = Mat("wood", "#d6b14f")
    humanoid(m, st, leg=15, lw=3.6, torso=(12, 14, 6.5), head=(10, 9.4, 9.6), arm=16, aw=3.8, chest=cloth("#7a5236", "#d9b25a"), sleeve=cloth("#7a5236"), pants=cloth("#4a5a78"), belt=Mat("wood", "#c9a54a"), buckle=None, bend=12)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y, z, w, h, d, Mat("cloth", "#cfa566"))
    eyes(m, "glow", PG)
    for i in range(5):
        m.cbox("head", (i - 2) * 1.6, y + 2 + (i % 2) * .7, z - d / 2 - .3, .7, 1.6, .6, BLACK)
    m.cbox("head", 0, y + 1.9, z - d / 2 - .1, 7.6, .7, .5, BLACK)
    hat(m, "straw", Mat("wood", "#a8843c"))
    for s, sx in SIDES:
        hx, hy, *_r = m.A["hand_" + s]
        for i in range(4):
            m.cbox("forearm_" + s, hx + (i - 1.5) * 1.1, hy - 4.6 - (i % 2), (i % 2) - .5, .7, 5, .7, st)
    m.cbox("torso", 5, m.A["y0"] + 12, -1, 3, 3.4, 5, Mat("feather", "#2a2833"))
    m.cbox("torso", 5, m.A["y0"] + 14.6, -3.4, 2.4, 2.4, 2.6, Mat("feather", "#2a2833"))
    m.cbox("torso", 5, m.A["y0"] + 15, -5.4, .9, .9, 1.8, GOLD)
    held(m, "scythe", mat=IRON)
    m._atk = ("slash", "spin")
    done(m)


@mob("hombre_calabaza", "Jinete Calabaza", "calabazas", .9, 44, 7, .28, projectile="JACK_O_LANTERN", particle="FLAME")
def _(m):
    dk = cloth("#2c2636", "#e8781f")
    humanoid(m, DARKLEATHER, leg=14, lw=4.8, torso=(13, 14, 7.5), head=(12, 10.5, 11.5), arm=15, aw=4.6, chest=dk, sleeve=dk, pants=cloth("#3a3244"), boots=DARKLEATHER, gloves=LEATHER, pads=Mat("leather", "#4a2f4f"))
    pumpkin_head(m)
    back(m, "cape", cloth("#3a1f4a", "#e8781f"))
    held(m, "sword", mat=Mat("metal", "#ff9a4a"))
    held(m, "jack", "l")
    m._atk = ("slash", "throw")
    done(m)


@mob("bruja_pantano", "Bruja del Pantano", "calabazas", .85, 36, 6, .26, projectile="SPLASH_POTION", particle="WITCH")
def _(m):
    rb = cloth("#4b2d63", "#8fd14f")
    humanoid(m, skin("#8fb35c"), leg=12, lw=4.4, torso=(11, 13, 7.5), head=(10, 10, 9.5), arm=14, aw=4.2, chest=rb, sleeve=rb, skirt=rb, pants=rb, boots=DARKLEATHER, hunch=16, belly=1, head_fwd=2)
    skull(m, chin=1.6)
    eyes(m, iris=glow("#c9ff4a", 6), brow=cloth("#cfcfcf"))
    nose(m, (2.2, 2.4, 5.4))
    hair(m, cloth("#c7c9c4"), "long")
    hat(m, "witch", cloth("#3a2450"), cloth("#8fd14f"))
    held(m, "staff", mat=glow("#8fff4a"), mat2=WOOD)
    m._atk = ("cast", "throw")
    done(m)


@mob("vampiro", "Conde Vampiro", "calabazas", .92, 70, 8, .29, particle="CRIMSON_SPORE")
def _(m):
    bk = cloth("#25202c")
    humanoid(m, skin("#d9cfd0"), leg=16, lw=4.8, torso=(12.5, 15, 7), head=(9.4, 10, 9), arm=16, aw=4.4, chest=bk, sleeve=bk, pants=bk, boots=Mat("leather", "#1d1a22"), belt=GOLD)
    skull(m)
    eyes(m, iris=glow("#ff2436"), brow=BLACK)
    nose(m, (1.7, 2.4, 1.6))
    ears(m, "elf")
    hair(m, cloth("#1c1822"), "short")
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        m.cbox("head", sx * 1.7, y + h * .1, z - d / 2 - .3, .9, 2, .7, WHITE)
        m.cbox("torso", sx * 6, m.A["y0"] + 14, 2, 2, 6.4, 6, cloth("#a31c30"))
    m.cbox("torso", 0, m.A["y0"] + 6, -3.7, 6, 8.6, 1, cloth("#ece6e0"))
    m.cbox("torso", 0, m.A["y0"] + 12, -4.4, 2.4, 2.4, .9, Mat("gem", "#d92b4b"))
    back(m, "cape", cloth("#25202c", "#a31c30"))
    m._atk = ("claw", "leap")
    done(m)


@mob("hombre_lobo", "Hombre Lobo", "calabazas", 1.0, 80, 9, .33)
def _(m):
    f = Mat("fur", "#5d5a66", "#8a8794")
    humanoid(m, f, leg=14, lw=5.6, torso=(17, 15, 10), head=(10, 9, 9.5), arm=20, aw=6, hunch=24, head_fwd=4, claws=True, pants=cloth("#5a4636"), shin=f, belt=None)
    y, z, w, h, d = m.A["head"]
    skull(m)
    m.cbox("head", 0, y + h * .24, z - d / 2 - 3, 5.4, 4, 6.4, tone(f, .16))
    m.cbox("head", 0, y + h * .24 + 3, z - d / 2 - 6, 2.6, 1.6, 1.2, BLACK)
    m.cbox("jaw", 0, y, z - d / 2 - 2.6, 4.6, 1.8, 5.8, f)
    for sx in (1, -1):
        for i in range(3):
            m.cbox("head", sx * 2.2, y + h * .13, z - d / 2 - 5 + i * 1.7, .8, 1.6, .8, TOOTH)
    eyes(m, iris=glow("#ffd22e", 9), brow=tone(f, -.4))
    ears(m, "wolf", f)
    for i in range(4):
        m.cbox("torso", 0, m.A["y0"] + 4 + i * 3, 5.6, 5, 3.4, 2.4 + (i % 2), tone(f, -.18))
    m.bone("tailx", "hips", (0, 14, 4), (-35, 0, 0))
    m.cbox("tailx", 0, 1, 5, 3.6, 13, 3.6, f)
    m._atk = ("claw", "leap")
    done(m)


@mob("parca", "La Parca", "calabazas", 1.0, 95, 11, .26, flying=True, particle="SOUL")
def _(m):
    rb = cloth("#1f1d29")
    humanoid(m, BONE, leg=16, torso=(14, 15, 8), head=(9.4, 10, 9), arm=17, aw=4.4, lower="ghost", chest=rb, sleeve=rb, pants=rb, belt=Mat("metal", "#7b7f8c"), hunch=8)
    skull(m)
    eyes(m, "glow", glow("#59ffe0"))
    hat(m, "hood", rb)
    held(m, "scythe", n=1.15)
    held(m, "lantern", "l", mat=glow("#59ffe0"))
    m._atk = ("slash", "spin")
    done(m, floaty=True, heavy=True)


@mob("calabaza_saltarina", "Calabaza Saltarina", "calabazas", .8, 20, 4, .30)
def _(m):
    def top(m, b, y):
        m.cbox(b, 0, y - .3, 0, 3, 4, 3, Mat("wood", "#5f7a35"))
        m.cbox(b, 1, y + 3, .6, 2.2, 2.4, 2.2, Mat("wood", "#6f8a3d"))
        for sx in (1, -1):
            m.cbox(b, sx * 4, y + .2, sx, 5, .8, 3.4, Mat("cloth", "#4f8a3a"))
    blob(m, PK, PK, (18, 14, 17), PG, True, top, None, "solid", "bite", "slam", Mat("wood", "#5f7a35"))


@mob("murcielago_vampiro", "Murciélago Vampiro", "calabazas", .72, 16, 4, .30)
def _(m):
    f = Mat("fur", "#4a3550", "#6b4d72")
    flyer(m, f, (8, 9, 8), (9, 8, 8), "bat", 18, 12, Mat("leather", "#8c2f4a"), tone(f, -.2), (4, 3, 2.4), 1, True, "none", flap=1.4, special="dive")
    eyes(m, iris=glow("#ff3344"), sz=1.1)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        m.cbox("head", sx * 3.2, y + h - .6, z + .8, 3, 6, 1.4, f)
        m.cbox("head", sx * 3.2, y + h + .2, z, 1.7, 4.2, .7, Mat("skin", "#c77a92"))
        m.cbox("head", sx * 3.8, y + h + 5, z + .8, 1.6, 2, 1.2, f)


@mob("gato_negro", "Gato Hechizado", "calabazas", .55, 18, 4, .36)
def _(m):
    f = Mat("fur", "#2b2734", "#463f55")
    quadruped(m, f, (8, 8, 17), 9, 3, (3, 5), (9.4, 8, 8), (4, 2.6, 1.6), tail="up", attack="bite", special="leap", nose=Mat("flat", "#d97a93"), swing=34)
    eyes(m, iris=glow("#9dff4a"), sz=1.25)
    ears(m, "wolf", f)
    hat(m, "witch", cloth("#4b2d63"), cloth("#e8781f"))


@mob("rey_calabaza", "Rey Calabaza", "calabazas", 1.2, 320, 13, .24, boss=True, projectile="JACK_O_LANTERN", summon="calabaza_saltarina", particle="FLAME")
def _(m):
    vn = Mat("wood", "#4f6b33")
    humanoid(m, vn, leg=16, lw=5.4, torso=(17, 17, 10), head=(17, 14, 16), arm=20, aw=5.6, chest=Mat("wood", "#5d4a30"), pads=PK, belt=GOLD, skirt=Mat("cloth", "#4f8a3a", "#e8781f"), claws=True, bracer=PK, hunch=6)
    m.cbox("torso", 0, m.A["y0"] + 5, -5.6, 7, 7, 1.6, glow("#ff9a2e"))
    for i in range(4):
        m.cbox("torso", (i - 1.5) * 2.2, m.A["y0"] + 4, -6.2, .9, 9, 1, vn)
    pumpkin_head(m)
    y, z, w, h, d = m.A["head"]
    m.A["head"] = (y, z, w * .8, h * 1.02, d * .8)
    hat(m, "crown")
    m.A["head"] = (y, z, w, h, d)
    back(m, "cape", cloth("#3a1f4a", "#e8781f"))
    held(m, "scythe", mat=Mat("metal", "#ff9a4a"), mat2=vn, n=1.2)
    m._atk = ("slash", "throw")
    done(m, heavy=True)


# =============================================================== 5. NAVIDAD
RED, GRN, SNOW = cloth("#c2303a", "#f4efe6"), cloth("#2f8a4a", "#f4efe6"), Mat("fur", "#f1f3f6")


def elf(m, c, attack, special, sk="#f0c39a", **o):
    kw = dict(leg=9, lw=4, torso=(9.5, 10, 6), head=(10.5, 10, 9.5), arm=11, aw=3.6, chest=c, sleeve=c, pants=tone(c, -.25), boots=Mat("leather", "#8a5a33"), belt=DARKLEATHER, gloves=WHITE, skirt=c)
    kw.update(o)
    humanoid(m, skin(sk), **kw)
    skull(m)
    eyes(m, iris=Mat("flat", "#3a8f5a"), brow=cloth("#a35a2a"))
    nose(m, (1.9, 1.9, 1.8), skin("#e89a80"))
    ears(m, "elf")
    m._atk = (attack, special)


@mob("duende_navideno", "Duende Navideño", "navidad", .6, 18, 3, .31, projectile="SNOWBALL")
def _(m):
    elf(m, GRN, "punch", "throw")
    hair(m, cloth("#c9702e"), "short")
    hat(m, "elf", GRN, RED)
    held(m, "gift", n=.8)
    done(m)


@mob("duende_guardian", "Duende Guardián", "navidad", .64, 30, 6, .30)
def _(m):
    elf(m, RED, "slash", "spin", sk="#e0a57c", pads=GOLD, torso=(11, 11, 7))
    beard(m, cloth("#e6dfd2"), 6)
    hat(m, "elf", RED, GRN)
    held(m, "candycane")
    held(m, "roundshield", "l", mat=Mat("stripe", "#d6273b", "#f6f1ea"), n=.8)
    done(m)


@mob("muneco_nieve", "Muñeco de Nieve Rabioso", "navidad", .85, 32, 5, .25, projectile="SNOWBALL", particle="SNOWFLAKE")
def _(m):
    s = Mat("skin", "#eef3f8")
    humanoid(m, s, leg=9, torso=(13, 10, 12), head=(10.5, 9.6, 10.5), arm=14, aw=2.2, lower="none", belt=None, sleeve=Mat("wood", "#6b4a32"), gloves=Mat("wood", "#6b4a32"), bend=20)
    m.cbox("hips", 0, 0, 0, 18, 8, 17, s)
    m.cbox("hips", 0, 7, 0, 14.6, 3, 14, s)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y, z, w, h, d, s)
    m.cbox("head", 0, y + .8, z, w + 1.2, h - 2, d + 1.2, s)
    eyes(m, "dots")
    m.cbox("head", 0, y + h * .4, z - d / 2 - 2.6, 1.8, 1.8, 5, Mat("wood", "#ee7f2a"))
    for i in range(5):
        m.cbox("head", (i - 2) * 1.7, y + 1.6 + abs(i - 2) * .7, z - d / 2 - .8, 1.1, 1.1, .8, BLACK)
    for i in range(3):
        m.cbox("torso", 0, m.A["y0"] + 1.4 + i * 3, -6.5, 1.7, 1.7, 1, BLACK)
    m.cbox("torso", 0, m.A["y0"] + 9.4, 0, 12.4, 2.6, 12.4, RED)
    m.cbox("torso", 4, m.A["y0"] + 2, -6.8, 3, 8, 1.2, RED)
    hat(m, "top")
    m._atk = ("claw", "throw")
    animate(m, *m._atk)
    m.anims["walk"].waves.pop(("hips", "position"), None)
    m.anims["walk"].fn("hips", "position", lambda p: (0, 3.4 * abs(__import__("math").sin(6.283 * p)), 0), 2)


@mob("jengibre", "Galleta de Jengibre", "navidad", .66, 20, 4, .33)
def _(m):
    g, ic = Mat("skin", "#b8743a"), Mat("flat", "#f8f1e6")
    humanoid(m, g, leg=10, lw=5.4, torso=(11, 10, 5), head=(12, 11, 5), arm=11, aw=5, belt=None, bend=8)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y, z, w, h, d, g)
    m.cbox("head", 0, y + 1, z, w + 2, h - 2.4, d - .4, g)
    eyes(m, "dots")
    for i in range(5):
        m.cbox("head", (i - 2) * 1.7, y + 2.4 + abs(i - 2) * .8, z - d / 2 - .4, 1.7, 1, .8, ic)
    for i in range(2):
        m.cbox("torso", 0, m.A["y0"] + 3 + i * 4, -3.2, 2, 2, 1, Mat("gem", ["#d92b4b", "#3aa655"][i]))
    for s, sx in SIDES:
        px, py, _z = m.bones["forearm_" + s]["pivot"]
        m.cbox("forearm_" + s, px, py - 3.4, 0, 5.6, 1.1, 5.6, ic)
        m.cbox("shin_" + s, m.bones["shin_" + s]["pivot"][0], 2.6, 0, 6, 1.1, 6, ic)
    held(m, "candycane", n=.75)
    m._atk = ("slash", "leap")
    done(m)


@mob("cascanueces", "Cascanueces", "navidad", .9, 46, 7, .26)
def _(m):
    r, w_ = Mat("cloth", "#c22f36"), cloth("#f3efe6")
    humanoid(m, Mat("skin", "#f0c8a0"), leg=15, lw=4.8, torso=(12.5, 14, 7.5), head=(9.6, 10, 9), arm=15, aw=4.4, chest=r, sleeve=r, pants=w_, shin=Mat("leather", "#25222c"), boots=Mat("leather", "#25222c"), gloves=w_, pads=GOLD, belt=w_, bend=10)
    skull(m)
    eyes(m, iris=Mat("flat", "#2f5fa8"), brow=cloth("#f3efe6"))
    nose(m, (1.8, 2, 2), skin("#e8a585"))
    beard(m, cloth("#f3efe6"), 6)
    teeth(m, mat=WHITE)
    for i in range(3):
        for sx in (1, -1):
            m.cbox("torso", sx * 2.4, m.A["y0"] + 3 + i * 3.4, -4.2, 1.6, 1.4, 1, GOLD)
        m.cbox("torso", 0, m.A["y0"] + 3.3 + i * 3.4, -4, 6.4, .8, .8, GOLD)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h - .6, z, w + 1.4, 2, d + 1.4, GOLD)
    m.cbox("head", 0, y + h + 1, z, w + .6, 8, d + .6, Mat("cloth", "#25222c"))
    m.cbox("head", 0, y + h + 3.4, z - d / 2 - .7, 4, 4, 1, GOLD)
    m.cbox("head", 0, y + h + 8.6, z - 1, 2, 4, 2, RED)
    held(m, "halberd")
    m._atk = ("stab", "bite")
    done(m, swing=38)


@mob("krampus", "Krampus", "navidad", 1.05, 180, 11, .28, boss=True, summon="duende_guardian")
def _(m):
    f = Mat("fur", "#4a3430", "#6b4a3e")
    humanoid(m, skin("#7c3b34"), leg=16, lw=6, torso=(17, 16, 10), head=(10.5, 11, 10), arm=19, aw=6, chest=f, pants=f, shin=f, boots=DARKWOOD, hunch=16, head_fwd=3, claws=True, belt=Mat("metal", "#7b7f8c"), pads=f, loin=cloth("#a3202f", "#f4efe6"))
    skull(m, chin=1.4)
    eyes(m, iris=glow("#ffcf2e"), brow=tone(f, -.3))
    nose(m, (2.4, 2.4, 3))
    teeth(m, 2.4)
    beard(m, tone(f, -.2), 9, .7)
    horns(m, Mat("bone", "#8c7a5c"), "ram", 1.25)
    m.cbox("jaw", 0, m.A["head"][0] - 1, m.A["head"][1] - 7.4, 2.2, .8, 6, Mat("flat", "#d6365a"))
    back(m, "pack", Mat("cloth", "#8c5a3a"), cloth("#a3202f"))
    held(m, "whip", mat=Mat("metal", "#8a8f9c"))
    held(m, "candycane", "l", n=.9)
    m._atk = ("slash", "roar")
    done(m, heavy=True)


@mob("reno_furioso", "Reno Furioso", "navidad", .9, 40, 7, .32)
def _(m):
    f = Mat("fur", "#8c5f3e", "#a97b55")
    quadruped(m, f, (11, 11, 22), 15, 3.8, (4, 9), (8, 8, 10), (6, 5, 4.6), tail="short", attack="gore", special="charge", feet=DARKWOOD, claws=False, nose=glow("#ff3b30"), under=Mat("fur", "#e6d7bd"))
    eyes(m, "dots", sz=1.1)
    horns(m, Mat("bone", "#c9a77a"), "antler", 1)
    m.box("neck", -4, 25, -14.6, 8, 3, 9, RED)
    m.cbox("neck", 0, 23.4, -15, 3, 3, 3, GOLD)
    m.box("body", -6, 21, -4, 12, 6, 9, RED)


@mob("yeti", "Yeti", "navidad", 1.15, 120, 12, .25, projectile="SNOWBALL", particle="SNOWFLAKE")
def _(m):
    f, bl = Mat("fur", "#e9eff5", "#c3d3e2"), skin("#7f9fbf")
    humanoid(m, f, leg=13, lw=7.6, torso=(21, 18, 13), head=(12, 11, 10), arm=24, aw=8, hunch=16, head_fwd=3, claws=True, belly=3, bellymat=bl, belt=None, gloves=bl)
    skull(m, bl, chin=1)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h * .78, z + .6, w + 3, h * .36, d + 1.4, f)
    for sx in (1, -1):
        m.cbox("head", sx * (w / 2 + .7), y - 1, z + 1, 2.4, h, d * .9, f)
    eyes(m, iris=glow("#59d7ff"), brow=f)
    nose(m, (3, 2, 1.2), tone(bl, -.2))
    teeth(m, 3)
    horns(m, Mat("bone", "#6d7a8c"), "side", .8)
    m._atk = ("smash", "throw")
    done(m, heavy=True)


@mob("pinguino_guerrero", "Pingüino Guerrero", "navidad", .62, 20, 4, .26)
def _(m):
    bk, wh, og = Mat("feather", "#2b3142"), Mat("feather", "#f3f1ea"), Mat("skin", "#f0a02e")
    humanoid(m, bk, leg=5, lw=4.4, torso=(13, 13, 11), belly=2, bellymat=wh, head=(10.5, 9, 10), arm=11, aw=2.6, belt=None, boots=og, gloves=bk, bend=4)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y, z, w, h, d, bk)
    m.cbox("head", 0, y + h * .1, z - d / 2 - .1, w * .84, h * .62, .9, wh)
    eyes(m, "dots", sz=1.1)
    m.cbox("head", 0, y + h * .28, z - d / 2 - 1.8, 4, 2, 4, og)
    m.bone("jaw", "head", (0, y + h * .28, z - d / 2))
    m.cbox("jaw", 0, y + h * .14, z - d / 2 - 1.4, 3.2, 1.2, 3, tone(og, -.2))
    m.cbox("torso", 0, m.A["y0"] + 11, 0, 14.4, 2.8, 12.4, RED)
    m.cbox("torso", -4, m.A["y0"] + 3.6, -7.4, 3, 8, 1.2, RED)
    hat(m, "viking")
    held(m, "axe", n=.72)
    m._atk = ("slash", "leap")
    done(m, swing=24)


@mob("papa_noel_oscuro", "Santa Oscuro", "navidad", 1.15, 340, 13, .24, boss=True, projectile="TNT", fuse=True, summon="duende_navideno")
def _(m):
    r = cloth("#8c1f2b", "#e9e4da")
    humanoid(m, skin("#d9a88c"), leg=14, lw=7, torso=(20, 17, 13), belly=8, head=(12, 11.5, 11), arm=18, aw=7, chest=r, sleeve=r, pants=r, boots=DARKLEATHER, gloves=DARKLEATHER, pads=SNOW, belt=DARKLEATHER, bracer=SNOW, skirt=r)
    skull(m)
    eyes(m, iris=glow("#ff3b30"), brow=SNOW)
    nose(m, (3, 2.6, 2.4), skin("#d9786a"))
    ears(m, "round")
    beard(m, SNOW, 14, 1.05)
    hat(m, "santa", cloth("#8c1f2b"), SNOW)
    back(m, "pack", Mat("cloth", "#5f4030"), Mat("flat", "#2f8a4a"))
    held(m, "candycane", n=1.5)
    held(m, "gift", "l", mat=Mat("flat", "#2f8a4a"))
    m._atk = ("smash", "throw")
    done(m, heavy=True)


# =============================================================== 6. BESTIAS
@mob("lobo_sombrio", "Lobo Sombrío", "bestias", .85, 34, 6, .35)
def _(m):
    f = Mat("fur", "#474b5c", "#6a7088")
    quadruped(m, f, (11, 11, 23), 12, 4, (5, 5), (10, 9, 9), (5, 4.4, 6), mane=tone(f, -.25), attack="bite", special="leap", under=tone(f, .4))
    eyes(m, iris=glow("#59d7ff"), brow=tone(f, -.4))
    ears(m, "wolf", f)


@mob("jabali_acorazado", "Jabalí Acorazado", "bestias", .9, 52, 7, .30)
def _(m):
    f = Mat("fur", "#6b4a38", "#8a6650")
    quadruped(m, f, (15, 13, 23), 8, 5, (3, 1), (12, 11, 10), (7, 6, 5.4), tail="thin", mane=tone(f, -.35), attack="gore", special="charge", feet=DARKWOOD, claws=False, nose=skin("#c98a7a"), fat=2)
    eyes(m, iris=glow("#ff7b2e", 7), brow=tone(f, -.45), y=.74)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        for i in range(3):
            m.cbox("jaw", sx * (4 + i * .5), y + 1 + i * 1.8, z - d / 2 - 4 + i * .3, 1.6 - i * .3, 2.4, 1.6 - i * .3, TOOTH)
    m.box("body", -8.2, 16, -8, 16.4, 6, 15, DARKIRON)
    m.cbox("head", 0, y + h - 1, z - 1, 9, 2, 8, DARKIRON)
    for i in range(3):
        m.cbox("body", 0, 22, -6 + i * 5, 1.6, 3, 1.6, IRON)


@mob("oso_pardo", "Oso Ancestral", "bestias", 1.05, 95, 10, .27)
def _(m):
    f = Mat("fur", "#7a5136", "#9a6d4c")
    quadruped(m, f, (18, 17, 27), 11, 7, (4, 2), (13, 12, 11), (7, 5.6, 5), tail="short", attack="bite", special="slam", fat=2, snout_mat=Mat("fur", "#c9a47c"))
    eyes(m, "dots", sz=1.1, y=.72)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        m.cbox("head", sx * 5.4, y + h - .6, z + 1, 4, 4, 2, f)
        m.cbox("head", sx * 5.4, y + h, z + .2, 2.2, 2.4, 1, tone(f, .4))
    for i in range(4):
        m.cbox("body", (-1) ** i * 5, 28, -9 + i * 5, 5, 1.4, 4, Mat("cloth", "#5d8a45"))
    m.cbox("body", 3, 29, 2, 1.4, 4, 1.4, Mat("bone", "#e8dcc4"))
    m.cbox("body", 3, 32.4, 2, 4, 2, 4, Mat("skin", "#c93a34"))


@mob("tigre_sable", "Tigre Dientes de Sable", "bestias", .95, 62, 9, .34)
def _(m):
    f = Mat("fur", "#d98a34", "#f0b566")
    quadruped(m, f, (12, 12, 26), 12, 4.8, (4, 4), (11.4, 10, 9), (6.4, 4.6, 4), tail="thin", stripes=Mat("fur", "#3a2a28"), attack="bite", special="leap", under=Mat("fur", "#f3e8d4"), snout_mat=Mat("fur", "#f3e8d4"), nose=Mat("flat", "#d97a7a"), swing=34)
    eyes(m, iris=glow("#8dff4a", 7), brow=Mat("fur", "#3a2a28"))
    ears(m, "wolf", f)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        m.cbox("head", sx * 2.4, y - 4.4, z - d / 2 - 3, 1.4, 7, 1.6, TOOTH)
        m.cbox("head", sx * (w / 2 + .3), y + 3, z, 1, 5, 2, Mat("fur", "#3a2a28"))


@mob("rinoceronte", "Rinoceronte de Guerra", "bestias", 1.15, 130, 12, .27)
def _(m):
    s = Mat("stone", "#7d8290", "#5d626f")
    quadruped(m, s, (19, 17, 30), 11, 7, (5, -1), (12, 12, 13), (9, 7, 6), tail="thin", attack="gore", special="charge", fat=2, feet=tone(s, -.3), claws=False, nose=None)
    eyes(m, "dots", y=.72)
    y, z, w, h, d = m.A["head"]
    for i, (q, a) in enumerate(((5, 4), (4, 4), (3, 4), (1.8, 3))):
        m.cbox("head", 0, y + 8 + i * 3.4, z - d / 2 - 3.4 - i * 1.1, q, a, q, tone(BONE, -.2 + .15 * i))
    m.cbox("head", 0, y + h - .4, z - 3, 2.6, 4, 2.6, BONE)
    for sx in (1, -1):
        m.cbox("head", sx * 5, y + h - 1, z + 4, 2.6, 4.4, 1.6, s)
        m.box("body", 9.4 if sx > 0 else -11, 14, -10, 1.6, 12, 18, cloth("#a3302a", "#f2b92c"))
    m.box("body", -8, 28.6, -8, 16, 2, 14, cloth("#a3302a", "#f2b92c"))


@mob("toro_infernal", "Toro Infernal", "bestias", 1.05, 90, 11, .30, particle="FLAME")
def _(m):
    f = Mat("fur", "#3a2a2e", "#5a3a38")
    quadruped(m, f, (17, 16, 26), 13, 5.6, (4, 2), (11, 11, 11), (7.4, 6, 5), tail="thin", mane=glow("#ff6a1f", 12), attack="gore", special="charge", feet=glow("#ff8b2b", 10), claws=False, nose=BLACK)
    eyes(m, "glow", glow("#ffcf3a"))
    horns(m, BONE, "side", 1.1)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + 2, z - d / 2 - 5.6, 3.6, 3, .8, GOLD)


@mob("raptor", "Raptor", "bestias", .95, 44, 7, .36)
def _(m):
    s = Mat("scale", "#4f9a6a", "#e0b43a")
    humanoid(m, s, leg=15, lw=3.8, stance=3.6, torso=(10, 14, 9), head=(8.4, 8, 9), arm=9, aw=2.8, hunch=52, head_fwd=5, claws=True, belt=None, bend=60)
    y, z, w, h, d = m.A["head"]
    m.bones["head"]["rot"] = (52, 0, 0)
    skull(m)
    m.cbox("head", 0, y + h * .3, z - d / 2 - 4, 5.6, 4.4, 8.4, tone(s, .1))
    m.cbox("jaw", 0, y, z - d / 2 - 3.6, 4.8, 2, 8, tone(s, .3))
    for sx in (1, -1):
        for i in range(4):
            m.cbox("head", sx * 2.4, y + h * .16, z - d / 2 - 7 + i * 1.9, .8, 1.4, .8, TOOTH)
    eyes(m, iris=glow("#ffb42e", 7), y=.6)
    for i in range(4):
        m.cbox("head", 0, y + h, z - 1 + i * 1.8, 1.4, 4 - i * .5, 1.7, Mat("feather", "#d8433a"))
        m.cbox("torso", 0, m.A["y0"] + 2 + i * 3, 5.4, 1.4, 2.4, 2, Mat("feather", "#d8433a"))
    m.bone("tailx", "hips", (0, 15, 4), (-8, 0, 0))
    for i in range(4):
        m.box("tailx", -(7 - i * 1.6) / 2, 12 + i * .8, 3 + i * 7, 7 - i * 1.6, 6 - i * 1.3, 8, tone(s, -.08 * (i % 2)))
    m._atk = ("bite", "leap")
    done(m, swing=38)


@mob("cocodrilo", "Cocodrilo Gigante", "bestias", 1.0, 80, 10, .24)
def _(m):
    s = Mat("scale", "#55713c", "#3f5530")
    quadruped(m, s, (16, 9, 30), 5, 5, (4, 0), (11, 7, 9), (8, 3.6, 13), tail="croc", spikes=tone(s, -.35), attack="bite", special="leap", under=Mat("scale", "#cfc48f"), crocjaw=True, nose=tone(s, -.4), swing=26)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        m.cbox("head", sx * 3.4, y + h - .4, z - 2, 3, 2.6, 3, s)
        m.cbox("head", sx * 3.4, y + h + .1, z - 3.7, 2, 1.7, .8, glow("#ffd22e", 7))
        m.cbox("head", sx * 3.4, y + h + .1, z - 4.1, .7, 1.7, .6, BLACK)


@mob("gorila", "Gorila Plateado", "bestias", 1.1, 100, 11, .27, projectile="MELON_SLICE")
def _(m):
    f = Mat("fur", "#33353f", "#4b4e5c")
    humanoid(m, f, leg=10, lw=7, torso=(21, 16, 13), head=(11, 11, 11), arm=22, aw=8, hunch=26, head_fwd=4, bellymat=skin("#5b5560"), belly=3, belt=None, gloves=skin("#4a4550"))
    skull(m, chin=1.4)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h * .2, z - d / 2 - 1.4, 8, 5, 3, skin("#6a6470"))
    m.cbox("head", 0, y + h, z + 1.4, 7, 3, 7, f)
    eyes(m, iris=Mat("flat", "#7a4a2a"), brow=tone(f, -.3))
    ears(m, "round", skin("#5b5560"))
    teeth(m, 1.4)
    m.cbox("torso", 0, m.A["y0"] + 4, 6.6, 17, 11, 1.4, Mat("fur", "#a9adb8"))
    m._atk = ("smash", "slam")
    done(m, heavy=True, swing=26)


@mob("tortuga_ancestral", "Tortuga Ancestral", "bestias", 1.1, 160, 8, .19)
def _(m):
    s = Mat("scale", "#6d8a4a", "#8aa860")
    quadruped(m, s, (20, 12, 26), 7, 7, (7, 3), (9, 8, 9), (6, 4, 3), tail="short", shell=Mat("stone", "#7a5a3c", "#4f3a28"), attack="bite", special="slam", under=Mat("scale", "#d9cf9a"), nose=None, swing=22)
    eyes(m, iris=Mat("flat", "#e0a02e"), brow=tone(s, -.35))
    for i, (x, z, h) in enumerate(((-4, -4, 5), (4, 2, 7), (-2, 7, 4))):
        m.cbox("body", x, 25, z, 3, h, 3, Mat("wood", "#6b4a32"))
        m.cbox("body", x, 24 + h, z, 8, 5, 8, Mat("fur", "#4f8a3a", "#6fae4a"))
        m.cbox("body", x, 28.6 + h, z, 5, 3, 5, Mat("fur", "#5d9a44", "#7fbe55"))


# =============================================================== 7. INSECTOS
@mob("arana_cueva", "Araña Tejedora", "insectos", .85, 26, 5, .31, projectile="COBWEB")
def _(m):
    s = Mat("fur", "#4a4152", "#6d6078")
    bug(m, s, (10, 7, 10), (14, 11, 15), special="leap", accent=Mat("fur", "#8a6fb0"), fuzz=tone(s, .3))


@mob("arana_lava", "Araña de Lava", "insectos", .95, 40, 7, .30, projectile="MAGMA_CREAM", particle="FLAME")
def _(m):
    s = Mat("stone", "#3a3034", "#ff7a1f")
    bug(m, s, (11, 8, 11), (15, 12, 16), special="spit", accent=glow("#ff8b2b", 12), eye=glow("#ffe14a"))


@mob("escorpion", "Escorpión del Desierto", "insectos", .9, 44, 8, .28, particle="ITEM_SLIME")
def _(m):
    s = Mat("scale", "#c98f3c", "#a86f28")
    bug(m, s, (12, 6, 13), (11, 6, 9), (8, 5, 5), 6, 10, 6, claws=s, stinger=Mat("gem", "#7a2f5a"), accent=Mat("scale", "#8a5a24"), attack="claw", special="sting", n_eyes=4, eye=BLACK)


@mob("cangrejo_coloso", "Cangrejo Coloso", "insectos", 1.0, 70, 8, .24, projectile="PUFFERFISH")
def _(m):
    s = Mat("skin", "#d9552f")
    bug(m, s, (20, 9, 13), (15, 6, 3), (8, 5, 3), 6, 12, 8, claws=tone(s, .06), accent=Mat("skin", "#f0a05a"), attack="claw", special="slam", n_eyes=0, mand=True)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        m.cbox("head", sx * 3, y + 4, z, 1.4, 6, 1.4, s)
        m.cbox("head", sx * 3, y + 9.4, z, 3, 3, 3, WHITE)
        m.cbox("head", sx * 3, y + 10, z - 1.4, 1.5, 1.7, .8, BLACK)
    for i in range(5):
        m.cbox("body", (i - 2) * 4, 13.6 + (i % 2), 2, 2.4, 2, 2.4, Mat("bone", "#e8dcc4"))


@mob("escarabajo", "Escarabajo Hércules", "insectos", .85, 56, 7, .25)
def _(m):
    s = Mat("metal", "#2f5a7a")
    bug(m, s, (13, 9, 10), (16, 12, 15), (8, 6, 6), 6, 9, 8, accent=Mat("metal", "#4a8fb5"), hornm=DARKIRON, wings=Mat("slime", "#cfe9f2", alpha=150), special="slam", n_eyes=2, eye=glow("#ffcf3a", 8))


@mob("mantis", "Mantis Segadora", "insectos", 1.0, 46, 9, .32)
def _(m):
    s = Mat("skin", "#6fb53c")
    bug(m, s, (7, 9, 12), (9, 8, 20), (9, 6, 5), 4, 11, 13, scythes=Mat("bone", "#cfe07a"), accent=Mat("skin", "#a5d653"), wings=Mat("slime", "#c9f0a0", alpha=170), attack="slash", special="leap", n_eyes=2, eye=glow("#ff5a8a", 8))


@mob("hormiga_soldado", "Hormiga Soldado", "insectos", .72, 20, 4, .32)
def _(m):
    s = Mat("skin", "#a5402c")
    bug(m, s, (7, 6, 9), (11, 9, 12), (10, 8, 8), 6, 9, 7, accent=tone(s, -.35), n_eyes=2, eye=BLACK)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        m.cbox("head", sx * 2.6, y + h - .5, z - 3, 1, 4, 1, tone(s, -.3))
        m.cbox("head", sx * 3, y + h + 3, z - 5, 1, 1, 5, tone(s, -.3))
        m.cbox("jaw", sx * 3.4, y - .6, z - d / 2 - 2, 1.8, 2, 5, tone(s, -.4))


@mob("avispa_asesina", "Avispa Asesina", "insectos", .75, 20, 5, .34)
def _(m):
    y_, b_ = Mat("skin", "#f0b52e"), Mat("flat", "#2a232b")
    flyer(m, y_, (8, 8, 9), (9, 8, 6.5), "insect", 15, 9, Mat("slime", "#dff3ff", alpha=150), b_, (0, 0, 0), 1, True, "abdomen", stripes=b_, stinger=IRON, attack="sting", special="dive", flap=3.2, up=22)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        m.cbox("head", sx * 3.4, y + 3, z - d / 2, 2.8, 4, 2, glow("#d9402e", 5))
        m.cbox("head", sx * 1.8, y + h - .4, z - 2, .9, 4, .9, b_)
        m.cbox("head", sx * 2.4, y + h + 3, z - 3, 1.2, 1.2, 2, b_)
        m.cbox("jaw", sx * 1.7, y - .8, z - d / 2 - .6, 1.4, 2.6, 1.4, b_)


@mob("ciempies", "Ciempiés Devorador", "insectos", .95, 58, 7, .29)
def _(m):
    s = Mat("scale", "#7a2f2a", "#a8432f")
    serpent(m, s, 8, 10, 7, Mat("skin", "#e0a04a"), (11, 8, 9), rise=2, legs=True, mand=True, attack="bite", special="spin", taper=.35)
    eyes(m, "glow", glow("#ffe14a"), .8)


@mob("reina_arana", "Reina Araña", "insectos", 1.35, 300, 12, .27, boss=True, summon="arana_cueva", projectile="COBWEB")
def _(m):
    s = Mat("fur", "#3c2440", "#6a3a70")
    a = Mat("gem", "#c43ad9")
    bug(m, s, (13, 9, 13), (20, 16, 22), (11, 9, 8), 8, 14, 12, accent=a, special="slam", eye=glow("#ff4ad0"), fuzz=tone(s, .3))
    y, z, w, h, d = m.A["head"]
    m.A["head"] = (y, z, w * .8, h, d * .8)
    hat(m, "crown", Mat("gold", "#d9b0ff"), Mat("gem", "#ff4ad0"))
    for i in range(4):
        m.cbox("abdomen", 0, 27 - abs(i - 1.5), 10 + i * 5, 3, 3, 3, glow("#e07bff", 9))


# =============================================================== 8. ELEMENTALES Y GÓLEMS
def golem(m, mat, core, attack="smash", special="slam", eye=None, **o):
    kw = dict(leg=12, lw=7.4, torso=(22, 17, 13), head=(9.6, 9, 9), arm=23, aw=8.4, hunch=8, head_fwd=4, belt=None, bend=16)
    kw.update(o)
    humanoid(m, mat, **kw)
    y0 = m.A["y0"]
    tw, th, td = m.A["torso"]
    skull(m, mat)
    eyes(m, "glow", eye or core, .9)
    m.cbox("torso", 0, y0 + th * .42, -td / 2 - .5, 6, 6, 1.4, core)
    m.cbox("torso", 0, y0 + th * .36, -td / 2 - .9, 8, 1.4, 1.4, tone(mat, -.35))
    m.cbox("torso", 0, y0 + th * .78, -td / 2 - .9, 8, 1.4, 1.4, tone(mat, -.35))
    for s, sx in SIDES:
        px, py, _z = m.bones["forearm_" + s]["pivot"]
        m.cbox("forearm_" + s, px, py - 11, 0, 10.4, 8, 10.4, tone(mat, .08))
        m.cbox("forearm_" + s, px + sx * 2, py - 4, -4.6, 3, 1.6, 2, core)
        x, sy, *_r = m.A["shoulder_" + s]
        m.cbox("arm_" + s, x + sx * 1, sy - 3, 0, 11, 6, 11, mat)
        m.cbox("arm_" + s, x + sx * 2.4, sy + 2, 1, 6, 4, 6, tone(mat, .15))
        m.cbox("torso", sx * tw * .3, y0 + th * .92, 1, 7, 5, 8, tone(mat, -.1))
    m._atk = (attack, special)


@mob("golem_piedra", "Gólem de Piedra", "elementales", 1.1, 140, 12, .21, projectile="COBBLESTONE")
def _(m):
    s = Mat("stone", "#868b8f", "#5f6468")
    golem(m, s, glow("#59d7ff"), special="throw")
    for i, x in enumerate((-7, 2, 8)):
        m.cbox("torso", x, m.A["y0"] + 16.6, -1 + i * 2, 6, 1.4, 5, Mat("fur", "#5d8a45", "#7aa85a"))
    done(m, heavy=True, swing=26)


@mob("golem_hierro_viejo", "Autómata Oxidado", "elementales", 1.05, 130, 11, .23)
def _(m):
    s = Mat("metal", "#9a6a4a", None)
    golem(m, s, glow("#ffb43a"), special="spin", hunch=2)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h, z, 2, 5, 2, DARKIRON)
    m.cbox("head", 0, y + h + 4.6, z, 3, 3, 3, glow("#ff5a2a"))
    for sx in (1, -1):
        m.cbox("torso", sx * 6, m.A["y0"] + 14, 7.6, 4, 12, 4, DARKIRON)
        m.cbox("torso", sx * 6, m.A["y0"] + 25.6, 7.6, 5, 1.4, 5, IRON)
    done(m, heavy=True, swing=24)


@mob("golem_lava", "Gólem de Magma", "elementales", 1.15, 150, 13, .22, projectile="FIRE_CHARGE", particle="FLAME")
def _(m):
    golem(m, Mat("stone", "#3d3236", "#ff7a1f"), glow("#ff8b2b"), special="slam", eye=glow("#ffe14a"))
    for i in range(5):
        m.cbox("torso", (i - 2) * 4, m.A["y0"] + 16, 3 - abs(i - 2), 3, 7 - abs(i - 2) * 1.6, 3, Mat("stone", "#2c2428", "#ff7a1f"))
    m.cbox("head", 0, m.A["head"][0] + 8.4, m.A["head"][1], 6, 3, 6, glow("#ffb03a"))
    done(m, heavy=True, swing=26)


@mob("golem_hielo", "Gólem de Hielo", "elementales", 1.1, 130, 12, .22, projectile="ICE", particle="SNOWFLAKE")
def _(m):
    i_ = Mat("gem", "#9ed8f2")
    golem(m, i_, glow("#e8fbff"), special="throw", eye=glow("#2f7fe0"))
    for k, (x, h, z) in enumerate(((-8, 10, 2), (-3, 13, 4), (3, 15, 3), (8, 9, 2))):
        m.cbox("torso", x, m.A["y0"] + 15, z, 4, h, 4, tone(i_, .15 * (k % 2)))
        m.cbox("torso", x, m.A["y0"] + 15 + h, z, 2, 3, 2, tone(i_, .4))
    done(m, heavy=True, swing=26)


@mob("ent_ancestral", "Ent Ancestral", "elementales", 1.25, 170, 12, .20, projectile="OAK_SAPLING")
def _(m):
    w_ = Mat("wood", "#6b4c32")
    lf, lf2 = Mat("fur", "#4f8a3a", "#7fbe55"), Mat("fur", "#6aa544", "#8fce5e")
    humanoid(m, w_, leg=15, lw=6.6, torso=(16, 19, 12), head=(12, 12, 11), arm=24, aw=6, belt=None, claws=True, bend=14, hunch=4)
    skull(m, chin=1)
    eyes(m, "glow", glow("#c9ff4a"))
    nose(m, (2.6, 4, 3.4), tone(w_, .1))
    beard(m, Mat("fur", "#6f8a4a", "#8aa860"), 13)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h - 1, z, 18, 6, 17, lf)
    m.cbox("head", -2, y + h + 4, z + 1, 14, 5, 13, lf2)
    m.cbox("head", 2, y + h + 8.4, z, 8, 4, 8, lf)
    for s, sx in SIDES:
        x, sy, *_r = m.A["shoulder_" + s]
        m.cbox("arm_" + s, x + sx, sy - 1, 0, 11, 5, 10, lf2 if sx > 0 else lf)
        m.cbox("arm_" + s, x + sx * 4, sy + 3, 0, 2, 6, 2, w_)
        m.cbox("arm_" + s, x + sx * 4, sy + 8, 0, 6, 4, 6, lf)
    m._atk = ("smash", "slam")
    done(m, heavy=True, swing=24)


@mob("golem_cristal", "Gólem de Amatista", "elementales", 1.05, 120, 11, .24, projectile="AMETHYST_SHARD", particle="WITCH")
def _(m):
    c = Mat("gem", "#9a5fd0")
    golem(m, Mat("stone", "#4b4458"), glow("#d79bff"), special="cast")
    for k in range(7):
        x = (k - 3) * 3.2
        hh = 12 - abs(k - 3) * 2
        m.cbox("torso", x, m.A["y0"] + 14, 4 + (k % 2) * 2, 3, hh, 3, tone(c, .12 * (k % 3)))
        m.cbox("torso", x, m.A["y0"] + 14 + hh, 4 + (k % 2) * 2, 1.6, 2, 1.6, tone(c, .5))
    for s, sx in SIDES:
        px, py, _z = m.bones["forearm_" + s]["pivot"]
        for k in range(3):
            m.cbox("forearm_" + s, px + sx * 5.6, py - 10 + k * 3, -3 + k * 3, 2.4, 5, 2.4, tone(c, .15 * k))
    done(m, heavy=True, swing=26)


@mob("elemental_fuego", "Elemental de Fuego", "elementales", .95, 60, 8, .28, flying=True, projectile="FIRE_CHARGE", particle="FLAME")
def _(m):
    a, b, c = glow("#ff7a1f"), glow("#ffb52e"), glow("#ffe98a")
    humanoid(m, a, leg=16, torso=(13, 13, 9), head=(9, 9, 8.6), arm=16, aw=5, lower="ghost", pants=a, belt=None, chest=a, bend=30)
    skull(m, b)
    eyes(m, "dots", sz=1.2)
    m.cbox("torso", 0, m.A["y0"] + 4, -4.8, 7, 7, 1.2, c)
    y, z, w, h, d = m.A["head"]
    for i in range(5):
        m.cbox("head", (i - 2) * 2, y + h - .5, z + (i % 2) * 2 - 1, 2.4, 7 - abs(i - 2) * 2, 2.4, [a, b, c, b, a][i])
    for s, sx in SIDES:
        x, sy, *_r = m.A["shoulder_" + s]
        m.cbox("arm_" + s, x, sy, 0, 6, 4, 6, b)
        m.cbox("arm_" + s, x + sx, sy + 3.4, 0, 3, 3, 3, c)
        m.cbox("forearm_" + s, x, sy - 18, 0, 6, 5, 6, b)
    m._atk = ("claw", "cast")
    done(m, floaty=True)
    orbiters(m, lambda m, bn, x, y, z, i: m.cbox(bn, x, y, z, 4, 4, 4, Mat("stone", "#3d3236", "#ff7a1f")), 4, 15, 24, "hips")


@mob("elemental_agua", "Elemental de Agua", "elementales", .95, 64, 7, .27, flying=True, projectile="HEART_OF_THE_SEA", particle="SPLASH")
def _(m):
    a, b = Mat("slime", "#3f8fe0", alpha=215), Mat("slime", "#7cc4f5", alpha=215)
    humanoid(m, a, leg=16, torso=(14, 14, 9), head=(10, 9.4, 9), arm=17, aw=5.6, lower="ghost", belt=Mat("bone", "#e8dcc4"), buckle=Mat("gem", "#3fe0c9"), chest=a, pads=Mat("bone", "#e88a6a"))
    skull(m, b)
    eyes(m, "glow", glow("#f4ffff"))
    y, z, w, h, d = m.A["head"]
    for i in range(4):
        m.cbox("head", 0, y + h - 1 + i, z - 3 + i * 2.6, 2.4, 5 - i, 3, b)
    held(m, "trident", mat=GOLD)
    m._atk = ("stab", "cast")
    done(m, floaty=True)
    orbiters(m, lambda m, bn, x, y, z, i: m.cbox(bn, x, y, z, 3.4, 3.4, 3.4, b), 5, 15, 22, "hips")


@mob("elemental_trueno", "Elemental de Trueno", "elementales", .95, 66, 9, .30, flying=True, projectile="BLAZE_ROD", particle="ELECTRIC_SPARK")
def _(m):
    a, y_ = Mat("cloth", "#55608c"), glow("#ffe64a")
    humanoid(m, a, leg=16, torso=(15, 13, 10), head=(9.6, 9, 9), arm=16, aw=5.4, lower="ghost", belt=None, pants=tone(a, -.2), gloves=y_)
    skull(m)
    eyes(m, "glow", y_)
    beard(m, Mat("fur", "#c3cbe0"), 8)
    for i, (x, w_, zz) in enumerate(((-7, 9, 2), (0, 11, 4), (7, 9, 2), (0, 8, -3))):
        m.cbox("torso", x, m.A["y0"] + 10 + (i % 2) * 2, zz, w_, 5, 8, Mat("fur", "#d5dbea", "#aeb8d4"))
    for i, (x, dy) in enumerate(((-1, 8), (1, 5), (-1, 2))):
        m.cbox("torso", x, m.A["y0"] + dy, -5.4, 3.6, 3.2, 1.2, y_)
    m._atk = ("punch", "cast")
    done(m, floaty=True)
    orbiters(m, lambda m, bn, x, y, z, i: (m.cbox(bn, x, y, z, 1.4, 5, 1.4, y_), m.cbox(bn, x + 1.2, y - 3.6, z, 1.4, 4, 1.4, y_)), 4, 15, 24, "hips")


@mob("coloso_arena", "Coloso del Templo", "elementales", 1.45, 380, 15, .20, boss=True, projectile="SANDSTONE", particle="ASH")
def _(m):
    s = Mat("stone", "#d3b06a", "#a8843f")
    golem(m, s, glow("#3fe0c9"), special="slam", torso=(24, 19, 14), arm=25, leg=14, loin=cloth("#2d6f8f", "#f2b92c"))
    y, z, w, h, d = m.A["head"]
    st = Mat("stripe", "#e9b93a", "#2b5f9c")
    m.cbox("head", 0, y + h - 1.4, z + .5, w + 4, 4, d + 3, st)
    for sx in (1, -1):
        m.cbox("head", sx * (w / 2 + 2), y - 5, z + 1, 3, h + 4, d * .8, st)
    m.cbox("head", 0, y + h, z - d / 2 - 1.4, 2, 5, 1.6, GOLD)
    m.cbox("head", 0, y - 5, z - d / 2 + 1, 2.4, 6, 2.4, GOLD)
    for sx in (1, -1):
        for k in range(3):
            m.cbox("torso", sx * (4 + k * 2.6), m.A["y0"] + 14 - k, -8, 2.4, 3, 1.2, GOLD)
    done(m, heavy=True, swing=24)


# =============================================================== 9. PANTANO, MAR Y SLIMES
@mob("slime_acido", "Slime Ácido", "pantano", .85, 22, 4, .27, projectile="SLIME_BALL", particle="ITEM_SLIME")
def _(m):
    def top(m, b, y):
        for i, (x, z, s) in enumerate(((-4, -3, 3), (3, 2, 4), (0, 5, 2.4))):
            m.cbox(b, x, y, z, s, s * .8, s, Mat("slime", "#b6f56a", alpha=220))
    blob(m, Mat("slime", "#6fdc4a", alpha=165), Mat("slime", "#3f9a35"), (16, 13, 16), None, True, top, None, "slime", "bite", "spit")


@mob("slime_magma", "Slime de Magma", "pantano", .95, 34, 6, .26, projectile="MAGMA_CREAM", particle="FLAME")
def _(m):
    k = Mat("stone", "#3a2c30", "#ff7a1f")

    def top(m, b, y):
        for i in range(4):
            m.cbox(b, (i - 1.5) * 4, y - 1, (i % 2) * 4 - 2, 3.4, 3 + i % 2 * 2, 3.4, k)
        m.cbox(b, 0, y - .5, 0, 6, 1.4, 6, glow("#ffb03a"))
    blob(m, k, glow("#ff8b2b", 10), (17, 14, 17), glow("#ffe14a"), True, top, None, "solid", "bite", "slam")


@mob("rey_slime", "Rey Slime", "pantano", 1.6, 260, 10, .22, boss=True, summon="slime_acido", projectile="SLIME_BALL")
def _(m):
    def top(m, b, y):
        a = dict(m.A)
        m.A["head"] = (y - 9, 0, 11, 9, 11)
        g = GOLD
        m.cbox(b, 0, y, 0, 12, 2.6, 12, g)
        for i in range(4):
            u = (i - 1.5) * 3.4
            for q in (-1, 1):
                m.cbox(b, u, y + 2.4, q * 5.4, 1.8, 3, 1.2, g)
                m.cbox(b, q * 5.4, y + 2.4, u, 1.2, 3, 1.8, g)
        m.cbox(b, 0, y + .5, -6.3, 2, 1.8, .8, Mat("gem", "#d92b4b"))
        m.A = a
    sk = Mat("slime", "#4a90e0")
    blob(m, Mat("slime", "#6fb4f5", alpha=165), sk, (20, 16, 20), None, True, top, tone(sk, .1), "slime", "bite", "slam")


@mob("hongo_rojo", "Hongo Explosivo", "pantano", .75, 20, 5, .28, particle="CRIMSON_SPORE")
def _(m):
    red = Mat("skin", "#d13a32")

    def top(m, b, y):
        m.cbox(b, 0, y - 3, 0, 24, 5, 24, red)
        m.cbox(b, 0, y + 1.6, 0, 19, 4, 19, red)
        m.cbox(b, 0, y + 5.2, 0, 12, 2.6, 12, red)
        m.cbox(b, 0, y - 3.6, 0, 20, .8, 20, Mat("cloth", "#e8d5b8"))
        for x, z, s, yy in ((-7, -12, 4, -2), (6, -12, 3, -1.4), (-5, -6, 4, 5), (5, 3, 5, 5), (0, -1, 3, 7.2), (12, 2, 3, -1.6), (-12, 4, 4, -2)):
            m.cbox(b, x, y + yy, z, s if abs(x) < 12 else 1, s if yy < 3 else 1.2, s if abs(z) < 12 else 1, WHITE)
    blob(m, red, Mat("skin", "#f0dfc4"), (13, 14, 13), None, True, top, Mat("skin", "#f0dfc4"), "solid", "bite", "slam", Mat("skin", "#c9a884"))


@mob("hongo_azul", "Hongo Hechicero", "pantano", .85, 32, 6, .25, projectile="GLOW_INK_SAC", particle="GLOW")
def _(m):
    bl, sk = Mat("skin", "#3a66c9"), Mat("skin", "#d5dcf0")
    humanoid(m, sk, leg=9, lw=4.6, torso=(11, 11, 8), belly=2, head=(11, 8, 10), arm=12, aw=4, chest=cloth("#31407a", "#59e0ff"), sleeve=cloth("#31407a"), skirt=cloth("#31407a"), pants=sk)
    skull(m)
    eyes(m, "glow", glow("#59e0ff"))
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h - 1.4, z, 24, 4, 23, bl)
    m.cbox("head", 0, y + h + 2.4, z, 18, 4, 17, bl)
    m.cbox("head", 0, y + h + 6, z, 10, 3.6, 10, bl)
    m.cbox("head", 0, y + h - 2, z, 20, .8, 19, tone(sk, -.1))
    for x, zz, yy in ((-6, -11.4, .4), (5, -11.4, 0), (-3, -8.4, 3), (6, 4, 5.6), (-6, 2, 5.6)):
        m.cbox("head", x, y + h + yy, z + zz, 3, 2.4, 1.2 if zz < -8 else 3, glow("#7de8ff"))
    held(m, "staff", mat=glow("#59e0ff"), mat2=Mat("wood", "#d5dcf0"))
    m._atk = ("cast", "throw")
    done(m)


@mob("planta_carnivora", "Planta Carnívora", "pantano", 1.05, 60, 9, .16, projectile="WHEAT_SEEDS")
def _(m):
    g, r = Mat("skin", "#4f9a3a"), Mat("skin", "#c9304a")
    serpent(m, g, 2, 7, 7, Mat("skin", "#8fce5e"), (15, 11, 15), rise=2, attack="bite", special="spit", taper=.5)
    m.bones["neck1"]["rot"] = (66, 0, 0)
    m.bones["head"]["rot"] = (-66, 0, 0)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h * .3, z, w + .8, h * .7, d + .8, r)
    m.cbox("head", 0, y + h, z, w * .7, 2, d * .7, r)
    m.cbox("jaw", 0, y - h * .1, z, w + .6, h * .34, d + .4, r)
    for i in range(6):
        for b, yy in (("head", y + h * .16), ("jaw", y + h * .2)):
            m.cbox(b, (i - 2.5) * 2.5 + (b == "jaw") * 1.1, yy, z - d / 2 - .1, 1.2, 2.2, 1.2, TOOTH)
    for x, zz, yy in ((-4, -3, 9.6), (4, 2, 9.6), (0, 5, 9.6), (5, -5, 9.6)):
        m.cbox("head", x, y + h + 1.2 if abs(x) < 5 and abs(zz) < 5 else y + yy, z + zz, 3, 1.4, 3, WHITE)
    for k in range(6):
        import math
        a = k * math.pi / 3 + .4
        m.cbox("body", 9 * math.cos(a), .2 + (k % 2) * .6, 9 * math.sin(a), 9, 1, 6, Mat("cloth", "#5daa42") if k % 2 else Mat("cloth", "#458a34"))


@mob("hombre_sapo", "Hombre Sapo", "pantano", .85, 36, 6, .29, projectile="SLIME_BALL")
def _(m):
    s = skin("#6a9a4a")
    humanoid(m, s, leg=9, lw=6, torso=(15, 11, 11), belly=5, bellymat=skin("#e0dca0"), head=(15, 8, 12), arm=13, aw=4.6, hunch=20, head_fwd=2, loin=cloth("#8a5a33"), strap=LEATHER)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h * .36, z, w, h * .6, d, s)
    m.bone("jaw", "head", (0, y + h * .36, z + 3))
    m.cbox("jaw", 0, y, z, w * .96, h * .38, d * .97, skin("#e0dca0"))
    m.cbox("jaw", 0, y + h * .3, z - 3, 3.6, 1, 8, Mat("flat", "#d6365a"))
    for sx in (1, -1):
        m.cbox("head", sx * 4.6, y + h * .8, z - 1.6, 5, 5, 5, s)
        m.cbox("head", sx * 4.6, y + h * .92, z - 4.3, 3.6, 3.4, .8, glow("#ffc92e", 6))
        m.cbox("head", sx * 4.6, y + h * 1.06, z - 4.8, 3, 1, .7, BLACK)
    held(m, "spear", mat=BONE)
    m._atk = ("stab", "leap")
    done(m)


@mob("hombre_pez", "Tritón Abisal", "pantano", .9, 46, 7, .28, projectile="TRIDENT", particle="SPLASH")
def _(m):
    s = Mat("scale", "#2f8a9a", "#59d0c9")
    fn = Mat("cloth", "#e0803a")
    humanoid(m, s, leg=14, lw=5, torso=(14, 14, 8), head=(9.4, 10, 10), arm=16, aw=4.8, bellymat=Mat("scale", "#c9e6d0"), claws=True, bracer=Mat("bone", "#e8a08a"), loin=Mat("cloth", "#3f6a4a"), pads=Mat("bone", "#e8a08a"))
    skull(m, chin=.6)
    eyes(m, iris=glow("#d8ff5a", 8), sz=1.25)
    teeth(m)
    y, z, w, h, d = m.A["head"]
    for i in range(5):
        m.cbox("head", 0, y + h - 1 - (i > 3) * 3, z - 3 + i * 2.4, 1, 6 - abs(i - 1.5), 2.4, tone(fn, .12 * (i % 2)))
    for sx in (1, -1):
        for i in range(3):
            m.cbox("head", sx * (w / 2 + 1 + i * 1.2), y + 3 - i * .4, z + 2 + i, 1.4, 5 + i, 1, fn)
    for i in range(3):
        m.cbox("torso", 0, m.A["y0"] + 4 + i * 3.4, 5.4 + (i == 1), 1, 4, 4, fn)
    held(m, "trident", mat=Mat("gold", "#59d0c9"))
    m._atk = ("stab", "throw")
    done(m)


@mob("capitan_pirata", "Capitán Pirata", "pantano", .92, 75, 8, .28, projectile="GUNPOWDER")
def _(m):
    cr = Mat("cloth", "#23405f", "#f2b92c")
    humanoid(m, skin("#c98f68"), leg=14, lw=5, torso=(14, 14, 8), head=(10, 10, 9.5), arm=16, aw=5, chest=cr, sleeve=cr, pants=cloth("#6b4a3a"), boots=DARKLEATHER, pads=GOLD, skirt=cr, strap=LEATHER, belly=1)
    skull(m)
    eyes(m, iris=Mat("flat", "#3a7a5a"), brow=cloth("#2c221f"))
    y, z, w, h, d = m.A["head"]
    m.cbox("head", -w * .24, y + h * .48, z - d / 2 - .7, 3.4, 3.2, 1, BLACK)
    m.cbox("head", 0, y + h * .72, z, w + .6, .9, d + .6, BLACK)
    nose(m, (2.2, 2.2, 2.4))
    ears(m, "round")
    beard(m, cloth("#2c221f"), 10)
    hat(m, "tricorn")
    held(m, "sword", mat2=GOLD)
    held(m, "hook", "l")
    m._atk = ("slash", "spin")
    done(m)


@mob("mimico", "Cofre Mímico", "pantano", .95, 50, 9, .27)
def _(m):
    w_ = Mat("wood", "#9a6636")
    m.bone("body", None, (0, 0, 0))
    m.cbox("body", 0, 1.4, 0, 18, 9, 14, w_)
    for x in (-8.4, 0, 8.4):
        m.cbox("body", x, 1, 0, 2, 9.8, 14.8, DARKIRON)
    m.cbox("body", 0, 9.6, 0, 16, 1, 12, Mat("skin", "#7a2036"))
    m.bone("head", "body", (0, 10.6, 6.4), (24, 0, 0))
    m.cbox("head", 0, 11, 0, 18, 5, 14, w_)
    m.cbox("head", 0, 15.6, 0, 16, 2.4, 11, w_)
    for x in (-8.4, 0, 8.4):
        m.cbox("head", x, 10.8, 0, 2, 5.6, 14.8, DARKIRON)
        m.cbox("head", x, 15.9, 0, 2, 2.6, 11.6, DARKIRON)
    m.cbox("head", 0, 10.4, -7.8, 4, 4.4, 1.6, GOLD)
    for i in range(7):
        m.cbox("head", (i - 3) * 2.5, 9, -6.4, 1.3, 2.4, 1.3, TOOTH)
        m.cbox("body", (i - 3) * 2.5 + 1.1, 10, -6.4, 1.3, 2.4, 1.3, TOOTH)
    for sx in (1, -1):
        m.cbox("head", sx * 4.4, 11.8, -7.2, 3.4, 2.8, 1, glow("#ffd22e", 9))
        m.cbox("head", sx * 4.2, 12, -7.6, 1.2, 2.3, .8, BLACK)
    m.bone("tongue", "body", (0, 10.6, -3))
    m.cbox("tongue", 0, 10.4, -8, 5, 1.2, 11, Mat("skin", "#e0506e"))
    m.cbox("tongue", 0, 5.4, -13, 5, 6, 1.2, Mat("skin", "#e0506e"))
    for s, sx in SIDES:
        for q, zz in (("f", -4), ("b", 4)):
            m.bone(f"foot_{q}{s}", "body", (sx * 6, 2, zz))
            m.cbox(f"foot_{q}{s}", sx * 6, 0, zz, 4, 2.4, 4, DARKIRON)
    m.A = dict(head=(10, 0, 18, 8, 14), leg=2, torso=(18, 10, 14), back=(10, 7), lower="mimic", belly=0)
    O = (0, 0, 0)
    a = m.anim("idle", 2.0, True)
    a.wave("head", "rotation", (7, 0, 0)).wave("tongue", "rotation", (4, 9, 0), .2)
    a = m.anim("walk", .7, True)
    a.wave("head", "rotation", (-15, 0, 0), .1, 2, (8, 0, 0)).wave("tongue", "rotation", (6, 14, 0), .2)
    a.fn("body", "position", lambda p: (0, 5 * abs(__import__("math").sin(6.283 * p)), 0), 2).wave("body", "rotation", (5, 0, 4))
    for s, sx in SIDES:
        for q, ph in (("f", 0), ("b", .5)):
            a.wave(f"foot_{q}{s}", "rotation", (34, 0, 0), ph + (.5 if sx > 0 else 0))
    m.info["stride"] = 1.3
    a = m.anim("attack", .6)
    a.keys("head", "rotation", (0, O), (.2, (52, 0, 0)), (.32, (-24, 0, 0)), (.42, (-20, 0, 0)), (.6, O))
    a.keys("body", "position", (0, O), (.2, (0, 2, 3)), (.32, (0, 3, -9)), (.6, O))
    a.keys("body", "rotation", (0, O), (.2, (18, 0, 0)), (.32, (-24, 0, 0)), (.6, O))
    m.info["attack"] = dict(kind="bite", hit=.32)
    a = m.anim("special", 1.0)
    a.keys("head", "rotation", (0, O), (.25, (-20, 0, 0)), (.5, (62, 0, 0)), (.74, (-24, 0, 0)), (1, O))
    a.keys("body", "position", (0, O), (.25, (0, -1, 0)), (.5, (0, 10, 0)), (.74, O), (1, O))
    a.keys("tongue", "rotation", (0, O), (.5, (40, 0, 0)), (1, O))
    m.info["special"] = dict(kind="leap", hit=.74)
    a = m.anim("death", .9)
    a.keys("head", "rotation", (0, O), (.3, (70, 0, 0)), (.6, (150, 0, 0)), (.9, (160, 0, 0)))
    a.keys("body", "position", (0, O), (.3, (0, 4, 0)), (.6, (0, -1, 0)), (.9, (0, -1, 0)))
    a.keys("tongue", "rotation", (0, O), (.9, (-30, 24, 0)))


# =============================================================== 10. MITOS Y DRAGONES
def dragon(m, c, under, horn, wm, sp=None, **o):
    s = Mat("scale", c, under)
    kw = dict(body=(12, 11, 17), head=(10, 9, 9), wings="dragon", span=24, chord=16, wmat=Mat("leather", wm), snout=(6.4, 4.4, 6.4), neck=6, up=22, spikes=Mat("bone", horn), under=Mat("scale", under), special="breath", flap=.9)
    kw.update(o)
    flyer(m, s, **kw)
    eyes(m, iris=sp or glow("#ffd22e", 9), brow=tone(s, -.35), sz=.95)
    horns(m, Mat("bone", horn), "up", .9)


@mob("dragon_rojo", "Dragón Rojo Joven", "mitos", 1.05, 110, 10, .30, projectile="FIRE_CHARGE", particle="FLAME")
def _(m):
    dragon(m, "#b8342c", "#e8b05a", "#e8dcc4", "#e0703a")


@mob("dragon_hielo", "Dragón de Escarcha", "mitos", 1.05, 110, 10, .30, projectile="SNOWBALL", particle="SNOWFLAKE")
def _(m):
    dragon(m, "#4f93c9", "#d9f0fa", "#bfe8ff", "#8fd0f0", glow("#e8fbff"), head=(10, 8, 11), neck=8)
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        for i in range(3):
            m.cbox("head", sx * (w / 2 + .8 + i * .6), y + 1 + i * 2, z + 2 + i * 1.4, 1.6, 3, 4, Mat("gem", "#bfe8ff"))
    for i in range(3):
        m.cbox("body", (-1) ** i * 3, 33, -5 + i * 5, 2.4, 6 - i, 2.4, Mat("gem", "#bfe8ff"))


@mob("grifo", "Grifo Real", "mitos", 1.0, 90, 9, .32)
def _(m):
    g, w_ = Mat("fur", "#c98f45", "#e0b06a"), Mat("feather", "#f0e8d8", "#c9a877")
    flyer(m, g, (11, 11, 20), (9, 9, 9), "feather", 24, 15, w_, Mat("feather", "#a8703a"), (4.6, 4.4, 4.4), 5, True, "long", up=20, beak=GOLD, special="dive", flap=.85, chest=w_)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + 2, z, w + .8, h - 1.4, d + .6, w_)
    eyes(m, iris=glow("#ff9a2e", 7), brow=tone(g, -.3))
    for i in range(4):
        m.cbox("head", (i - 1.5) * 2, y + h, z + 1 + (i % 2), 1.6, 4, 2, w_)
    for s, sx in SIDES:
        m.bone("foot_" + s, "body", (sx * 3.4, 21, -7), (-20, 0, 0))
        m.cbox("foot_" + s, sx * 3.4, 13, -7, 3, 8, 3, GOLD)
        m.cbox("foot_" + s, sx * 3.4, 12, -8, 4, 1.8, 5, GOLD)
    for a in ("idle", "walk"):
        for s, sx in SIDES:
            m.anims[a].wave("foot_" + s, "rotation", (8, 0, 0), .2 if sx > 0 else .4)


@mob("fenix", "Fénix", "mitos", .95, 80, 9, .33, projectile="FIRE_CHARGE", particle="FLAME")
def _(m):
    f = Mat("feather", "#e8542a", "#ffb52e")
    flyer(m, f, (9, 9, 13), (7.6, 7.6, 7.6), "feather", 22, 14, Mat("feather", "#e8542a", "#ffb52e"), glow("#ffb52e", 11), (2.6, 2.6, 4), 4, True, "plume", up=22, beak=GOLD, special="breath", attack="bite", stripes=None, chest=glow("#ffcf4a", 9))
    eyes(m, "dots")
    y, z, w, h, d = m.A["head"]
    for i in range(4):
        m.cbox("head", 0, y + h - .6 + i * .6, z - 2 + i * 2.2, 1.6, 6 - i, 2, glow(["#ffe98a", "#ffcf4a", "#ff9a2e", "#ff7a1f"][i]))


@mob("ojo_flotante", "Observador", "mitos", .95, 56, 8, .26, projectile="ENDER_EYE", particle="WITCH")
def _(m):
    s = Mat("skin", "#8a4a7c")
    flyer(m, s, (18, 17, 17), (1, 1, 1), "bat", 11, 8, Mat("leather", "#5a2f63"), None, (0, 0, 0), 0, False, "long", up=16, special="cast", attack="bite", flap=1.2)
    m.bones["head"]["cubes"].clear()
    m.cbox("body", 0, 18, 0, 20, 13, 15, s)
    m.cbox("body", 0, 20, -9, 12, 10, 1.4, WHITE)
    m.cbox("head", 0, 21.4, -9.8, 6.4, 7, 1.4, glow("#ffb42e", 10))
    m.cbox("head", 0, 22, -10.4, 2.2, 5.8, 1.2, BLACK)
    m.cbox("body", 0, 29.4, -8.6, 14, 2.6, 2.6, tone(s, -.25))
    for i in range(6):
        m.cbox("jaw", (i - 2.5) * 2, 16.6, -8.4, 1.2, 2.2, 1.2, TOOTH)
    m.cbox("jaw", 0, 15.4, -7.6, 13, 1.6, 3, tone(s, -.3))
    for i in range(5):
        x = (i - 2) * 4.4
        m.cbox("body", x, 32.4, (i % 2) * 5 - 2, 1.6, 6 - abs(i - 2), 1.6, s)
        m.cbox("body", x, 37.6 - abs(i - 2), (i % 2) * 5 - 2, 3.4, 3.4, 3.4, WHITE)
        m.cbox("body", x, 38.4 - abs(i - 2), (i % 2) * 5 - 4, 1.6, 1.8, .8, glow("#d92b4b", 7))


@mob("minotauro", "Minotauro", "mitos", 1.15, 130, 13, .28)
def _(m):
    f, sk = Mat("fur", "#6b4632", "#8a604a"), skin("#a5714f")
    humanoid(m, sk, leg=16, lw=7, torso=(21, 17, 12), head=(11, 11, 11), arm=20, aw=7.4, pants=f, shin=f, boots=DARKWOOD, hunch=10, head_fwd=3, loin=cloth("#a3302a", "#f2b92c"), bracer=GOLD, belt=LEATHER, strap=LEATHER)
    skull(m, f)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h * .14, z - d / 2 - 2, 8, 6, 5, tone(f, .3))
    for sx in (1, -1):
        m.cbox("head", sx * 2, y + h * .4, z - d / 2 - 4.6, 1.6, 1.5, .7, BLACK)
    m.cbox("head", 0, y + h * .06, z - d / 2 - 4.9, 3.4, 3, .9, GOLD)
    eyes(m, iris=glow("#ff3b30"), brow=tone(f, -.4))
    horns(m, BONE, "side", 1.2)
    hair(m, tone(f, -.35), "long")
    held(m, "greataxe", n=1.25)
    m._atk = ("slash", "charge")
    done(m, heavy=True)


@mob("ciclope", "Cíclope", "mitos", 1.4, 180, 14, .22, projectile="COBBLESTONE")
def _(m):
    sk = skin("#c98a78")
    humanoid(m, sk, leg=14, lw=7.6, torso=(21, 18, 13), belly=6, head=(13, 13, 12), arm=22, aw=7.6, hunch=8, loin=Mat("fur", "#7a5a3c"), strap=Mat("fur", "#7a5a3c"), belt=LEATHER, bracer=LEATHER)
    skull(m, chin=1.2)
    eyes(m, iris=glow("#59c9e0", 6), sz=1.7, one=True, brow=tone(sk, -.45), y=.48)
    nose(m, (3, 2.2, 2.4), y=.28)
    ears(m, "round")
    teeth(m, 2)
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y + h - .6, z - 2, 2.4, 5, 2.4, BONE)
    held(m, "club", n=1.5)
    m._atk = ("smash", "throw")
    done(m, heavy=True, swing=26)


@mob("gorgona", "Gorgona", "mitos", .98, 95, 9, .27, projectile="ENDER_EYE", particle="ITEM_SLIME")
def _(m):
    s, sn = skin("#8fb58a"), Mat("scale", "#3f8a5a", "#e0c04a")
    humanoid(m, s, leg=14, torso=(12, 14, 7.5), head=(9.4, 10, 9), arm=16, aw=4.2, lower="snake", pants=sn, chest=Mat("scale", "#d9a83a", "#f2cf6a"), bracer=GOLD, claws=True, belt=GOLD, buckle=Mat("gem", "#d92b4b"))
    skull(m)
    eyes(m, "glow", glow("#ffe14a"))
    nose(m, (1.5, 2, 1.4))
    y, z, w, h, d = m.A["head"]
    for i in range(8):
        a = (i - 3.5)
        x, yy, zz = a * 1.7, y + h - .5 + (2.6 - abs(a) * .4), z + (i % 2) * 3 - 1
        m.cbox("head", x, y + h - 1.4, zz, 1.8, 4 - abs(a) * .3, 1.8, sn)
        m.cbox("head", x + (a > 0) * 1.2 - (a < 0) * 1.2, yy, zz - 1, 1.8, 1.8, 4, tone(sn, .2))
        m.cbox("head", x + (a > 0) * 1.2 - (a < 0) * 1.2, yy + .7, zz - 3.2, 1.3, .7, .6, glow("#ff3b30", 8))
    for sx in (1, -1):
        for i in range(3):
            m.cbox("head", sx * (w / 2 + .8), y + 5 - i * 4, z + 1 + i, 1.8, 4.4, 1.8, tone(sn, .1 * i))
    held(m, "bow", "l", mat=GOLD)
    m._atk = ("claw", "cast")
    done(m)


@mob("centauro", "Centauro Guardián", "mitos", 1.0, 100, 9, .33, projectile="ARROW")
def _(m):
    f = Mat("fur", "#8a5a38", "#a87a55")
    humanoid(m, skin("#d09a70"), leg=18, lw=4.8, torso=(13, 14, 8), head=(9.4, 10, 9.4), arm=16, aw=5, lower="centaur", pants=f, belt=LEATHER, bracer=LEATHER, strap=LEATHER, pads=Mat("metal", "#b9793a"))
    skull(m)
    eyes(m, iris=Mat("flat", "#3a7ac9"), brow=cloth("#5a3524"))
    nose(m, (1.8, 2.2, 1.8))
    ears(m, "elf")
    hair(m, cloth("#5a3524"), "long")
    beard(m, cloth("#5a3524"), 5)
    back(m, "quiver")
    held(m, "bow", "l")
    m._atk = ("shoot", "charge")
    done(m)


@mob("senor_demonio", "Señor Demonio", "mitos", 1.35, 420, 16, .27, boss=True, projectile="FIRE_CHARGE", particle="FLAME", summon="toro_infernal")
def _(m):
    s = skin("#a32c2c")
    humanoid(m, s, leg=18, lw=7, torso=(21, 18, 12), head=(11, 11, 10.6), arm=22, aw=7.4, hunch=8, claws=True, pants=Mat("fur", "#3a2226"), shin=Mat("fur", "#3a2226"), boots=BLACK, pads=Mat("stone", "#33272c", "#ff7a1f"), bracer=Mat("stone", "#33272c", "#ff7a1f"), loin=cloth("#2b2027", "#f2b92c"), belt=GOLD, buckle=glow("#ff8b2b"))
    skull(m, chin=1.6)
    eyes(m, "glow", glow("#ffe14a"))
    nose(m, (2.2, 1.8, 1.4))
    teeth(m, 2.6)
    ears(m, "elf")
    horns(m, Mat("bone", "#4a3a3c"), "side", 1.35)
    m.cbox("torso", 0, m.A["y0"] + 9, -7, 4, 5, 1.2, glow("#ff8b2b"))
    back(m, "batwings", Mat("leather", "#7a2230"))
    held(m, "greatsword", mat=glow("#ff9a2e"), mat2=BLACK, n=1.35)
    m._atk = ("slash", "roar")
    done(m, heavy=True)
