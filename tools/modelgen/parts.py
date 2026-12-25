"""Humanoides: cuerpo, cara, ropa, sombreros, armas y animaciones."""
from core import Mat, Model, rgb, shade

WHITE = Mat("flat", "#f3efe2")
BLACK = Mat("flat", "#17131a")
TOOTH = Mat("bone", "#efe6c8")
GOLD = Mat("gold", "#f2b92c")
IRON = Mat("metal", "#a9b1bd")
DARKIRON = Mat("metal", "#565c6b")
STEEL = Mat("metal", "#cfd8e3")
WOOD = Mat("wood", "#8a5a33")
DARKWOOD = Mat("wood", "#5a3a26")
LEATHER = Mat("leather", "#7b4a2a")
DARKLEATHER = Mat("leather", "#4a2f22")
BONE = Mat("bone", "#e3dabd")
STONE = Mat("stone", "#8b8d92")
SIDES = (("r", 1), ("l", -1))


def glow(c, g=15):
    return Mat("glow", c, glow=g)


def cloth(c, trim=None):
    return Mat("cloth", c, trim)


def skin(c):
    return Mat("skin", c)


def tone(m, t):
    """Misma textura, más clara u oscura."""
    c = shade(rgb(m.color), t)
    return Mat(m.kind, "#%02x%02x%02x" % tuple(int(round(v * 255)) for v in c), m.color2, m.glow, m.alpha, m.contrast)


# ------------------------------------------------------------------ cuerpo
def humanoid(m, sk, leg=10, lw=5, torso=(12, 12, 7), belly=0, head=(10, 9, 9), arm=12, aw=4.6, hunch=0,
             chest=None, sleeve=None, pants=None, shin=None, boots=None, gloves=None, belt=LEATHER, buckle=GOLD, stance=None,
             bellymat=None, loin=None, skirt=None, lower="legs", head_fwd=0, claws=False, bracer=None, bend=28,
             head_mat=None, pads=None, strap=None, ribs=False):
    tw, th, td = torso
    chest, pants = chest or sk, pants or sk
    sleeve = sleeve or sk
    shin = shin or pants
    L = leg
    A = m.A = dict(L=L, torso=torso, leg=leg, lower=lower, arm=arm, aw=aw, belly=belly)
    m.bone("hips", None, (0, L, 0))
    hw = max(tw * 0.86, lw * 2 + 0.6) if lower == "legs" else tw * 0.8
    m.cbox("hips", 0, L - 2, 0, hw, 4, td * 0.94, pants)
    if lower == "legs":
        lx = stance or max(tw * 0.24, lw / 2 + 0.3)
        for s, sx in SIDES:
            m.bone("leg_" + s, "hips", (sx * lx, L, 0))
            m.cbox("leg_" + s, sx * lx, L * 0.48, 0, lw, L * 0.52, lw, pants)
            m.bone("shin_" + s, "leg_" + s, (sx * lx, L * 0.5, 0))
            b = "shin_" + s
            m.cbox(b, sx * lx, 1.6, 0, lw * 0.9, L * 0.5 - 1, lw * 0.9, shin)
            if boots:
                m.cbox(b, sx * lx, 0, -lw * 0.18, lw * 1.12, 2.4, lw * 1.5, boots)
                m.cbox(b, sx * lx, L * 0.5 - 2.4, 0, lw * 1.14, 1.6, lw * 1.14, tone(boots, 0.3))
                m.cbox(b, sx * lx, 0, -lw * 0.95, lw * 0.9, 1.6, 1, tone(boots, -0.25))
            else:
                m.cbox(b, sx * lx, 0, -lw * 0.2, lw * 1.1, 1.8, lw * 1.4, sk)
                for i in (-1, 0, 1):
                    m.cbox(b, sx * lx + i * lw * 0.34, 0, -lw * 0.98, lw * 0.28, 1.1, 1.4,
                           TOOTH if claws else tone(sk, 0.3))
    elif lower == "ghost":
        m.bone("tail1", "hips", (0, L - 1, 0))
        m.cbox("tail1", 0, L * 0.45, 0, tw * 0.72, L * 0.5, td * 0.85, pants)
        m.bone("tail2", "tail1", (0, L * 0.45, 0))
        m.cbox("tail2", 0, L * 0.12, 0.6, tw * 0.5, L * 0.36, td * 0.65, tone(pants, -0.12))
        for i in range(5):
            x = (i - 2) * tw * 0.11
            m.cbox("tail2", x, L * (-0.12 if i % 2 else 0.0), 0.8, tw * 0.09, L * 0.2, td * 0.4, tone(pants, -0.25))
            m.cbox("tail1", (i - 2) * tw * 0.16, L * (0.32 if i % 2 else 0.22), -td * 0.34, tw * 0.13, L * 0.26, 1,
                   tone(pants, 0.15))
    elif lower == "snake":
        zs, prev = [(tw * 0.8, 0), (tw * 0.72, 7), (tw * 0.6, 15), (tw * 0.46, 23), (tw * 0.3, 31)], "hips"
        m.cbox("hips", 0, 1, 0, tw * 0.82, L - 1, td * 1.0, pants)
        for i, (w, z) in enumerate(zs[1:], 1):
            b = m.bone(f"tail{i}", prev, (0, 3, z - 3))
            m.box(b, -w / 2, 0, z - 4, w, w * 0.72, 9, pants)
            m.box(b, -w * 0.18, w * 0.7, z - 3, w * 0.36, 1.2, 6, tone(pants, 0.35))
            prev = b
    elif lower == "centaur":
        m.cbox("hips", 0, L - 7, 9, tw * 0.95, 9, 26, pants)
        m.cbox("hips", 0, L - 8, 9, tw * 0.7, 2, 20, tone(pants, -0.2))
        for n, sx, z in (("fr", 1, -1), ("fl", -1, -1), ("br", 1, 19), ("bl", -1, 19)):
            x = sx * tw * 0.3
            m.bone("leg_" + n, "hips", (x, L - 5, z))
            m.cbox("leg_" + n, x, L * 0.42, z, lw, L * 0.5, lw + 0.8, pants)
            m.bone("shin_" + n, "leg_" + n, (x, L * 0.45, z))
            m.cbox("shin_" + n, x, 2, z, lw * 0.75, L * 0.42, lw * 0.75, tone(pants, -0.1))
            m.cbox("shin_" + n, x, 0, z - 0.3, lw * 1.05, 2.4, lw * 1.15, boots or DARKWOOD)
        m.bone("tail1", "hips", (0, L, 22), (-22, 0, 0))
        m.cbox("tail1", 0, L - 13, 23, 3, 13, 3, tone(pants, -0.45))
    # torso
    m.bone("torso", "hips", (0, L + 1, 0), (-hunch, 0, 0))
    y0 = L + 1
    if ribs:
        m.cbox("torso", 0, y0, 0.6, tw * 0.22, th, td * 0.3, sk)
        for i in range(4):
            w = tw * (0.62 + 0.09 * i)
            y = y0 + th * (0.32 + 0.16 * i)
            m.cbox("torso", 0, y, 0, w, 1.4, td * 0.82, sk)
        m.cbox("torso", 0, y0 + th * 0.36, 0, tw * 0.44, th * 0.52, td * 0.5, Mat("flat", "#2a2024"))
        m.cbox("torso", 0, y0 + th * 0.9, 0, tw * 0.98, 1.8, td * 0.5, sk)
    else:
        bm = bellymat or (tone(chest, 0.22) if chest is sk else chest)
        m.cbox("torso", 0, y0 + 0.4, -belly * 0.2, tw * 0.88 + belly * 0.5, th * 0.5, td * 0.9 + belly * 0.5, chest)
        if belly:
            # panza redondeada: tres capas de distinto fondo
            bwid = tw * 0.84 + belly * 0.8
            front = -td * 0.45 - belly * 0.45
            m.cbox("torso", 0, y0 + th * 0.12, -belly * 0.45, bwid, th * 0.42, td * 0.9 + belly, chest)
            m.cbox("torso", 0, y0 + th * 0.5, -belly * 0.4, bwid * 0.9, th * 0.14, td * 0.86 + belly * 0.62, chest)
            m.cbox("torso", 0, y0 + th * 0.18, front - belly * 0.5 + 0.2, bwid * 0.72, th * 0.3, 1.6, bm)
            m.cbox("torso", 0, y0 + th * 0.25, front - belly * 0.5 - 0.5, bwid * 0.46, th * 0.18, 1.2, tone(bm, 0.1))
            if chest is sk or bellymat:
                m.cbox("torso", 0, y0 + th * 0.31, front - belly * 0.5 - 0.7, 1.2, 1.2, 0.6, tone(bm, -0.55))
        elif bellymat:
            m.cbox("torso", 0, y0 + 1.2, -td * 0.45, tw * 0.6, th * 0.42, 1, bm)
        m.cbox("torso", 0, y0 + th * 0.44, 0, tw, th * 0.48, td, chest)
        if chest is sk:
            for sx in (1, -1):
                m.cbox("torso", sx * tw * 0.23, y0 + th * 0.56, -td * 0.5, tw * 0.4, th * 0.27, 1.2, tone(sk, 0.14))
        m.cbox("torso", 0, y0 + th * 0.9, 0.3, tw * 0.62, th * 0.14, td * 0.72, chest)
    if belt:
        bw, bd = tw * 0.92 + belly * 0.6, td * 0.98 + belly * 0.6
        m.cbox("torso", 0, y0 - 0.6, -belly * 0.2, bw, 2, bd, belt)
        if buckle:
            m.cbox("torso", 0, y0 - 0.9, -belly * 0.2 - bd / 2 - 0.2, 3, 2.6, 0.9, buckle)
            m.cbox("torso", 0, y0 - 0.1, -belly * 0.2 - bd / 2 - 0.7, 1.2, 1, 0.6, tone(buckle, -0.5))
    if strap:
        m.box("torso", -0.9, y0 + 0.5, -td / 2 - 0.6, 1.8, th * 0.98, td + 1.2, strap, rot=("z", 45 if tw > th * 1.3 else 22.5),
              org=(0, y0 + th * 0.55, 0))
    if loin:
        m.cbox("hips", 0, L - 6, -td * 0.5, tw * 0.42, 6.4, 0.8, loin)
        m.cbox("hips", 0, L - 5, td * 0.5, tw * 0.5, 5.4, 0.8, loin)
    if skirt:
        for z, d in ((-td * 0.52, 1), (td * 0.52, 1)):
            for i in range(4):
                m.cbox("hips", (i - 1.5) * hw * 0.26, L - 5 - (i % 2) * 0.7, z, hw * 0.25, 5.6 + (i % 2) * 0.7, d,
                       skirt if i % 2 else tone(skirt, 0.18))
        for sx in (1, -1):
            m.cbox("hips", sx * hw * 0.52, L - 4.6, 0, 1, 5.4, td * 0.8, skirt)
    # brazos
    ax, sy = tw / 2 + aw / 2, y0 + th * 0.92
    if ribs:
        ax -= aw * 0.2
    for s, sx in SIDES:
        a, f = "arm_" + s, "forearm_" + s
        x = sx * ax
        m.bone(a, "torso", (sx * (ax - aw * 0.15), sy - 1.2, 0), (hunch * 0.7, 0, sx * 5))
        m.cbox(a, x, sy - arm * 0.5, 0, aw, arm * 0.5, aw, sleeve)
        m.bone(f, a, (x, sy - arm * 0.48, 0), (bend, 0, 0))
        m.cbox(f, x, sy - arm * 0.94, 0, aw * 0.92, arm * 0.46, aw * 0.92, sk if not gloves else sleeve)
        if bracer:
            m.cbox(f, x, sy - arm * 0.86, 0, aw * 1.14, arm * 0.24, aw * 1.14, bracer)
        hm = gloves or sk
        hy = sy - arm - 1.2
        m.cbox(f, x, hy + 0.6, 0, aw * 0.98, 2.4, aw * 1.0, hm)
        for i in (-1, 0, 1):
            m.cbox(f, x + sx * aw * 0.16, hy - 0.6, i * aw * 0.31, aw * 0.5, 1.8, aw * 0.26, tone(hm, 0.12))
            if claws:
                m.cbox(f, x + sx * aw * 0.16, hy - 1.7, i * aw * 0.31, aw * 0.24, 1.3, aw * 0.16, TOOTH)
        m.cbox(f, x - sx * aw * 0.42, hy + 0.1, -aw * 0.32, aw * 0.28, 1.7, aw * 0.3, tone(hm, 0.12))
        A["hand_" + s] = (x, hy + 1.2, 0, sx)
        A["shoulder_" + s] = (x, sy, 0, sx)
        if pads:
            m.cbox(a, x + sx * 0.6, sy - 1.6, 0, aw * 1.5, 3, aw * 1.55, pads)
            m.cbox(a, x + sx * 0.9, sy + 1.2, 0, aw * 1.1, 1.2, aw * 1.1, tone(pads, 0.25))
            m.cbox(a, x + sx * 1.0, sy - 3, 0, aw * 1.2, 1.6, aw * 1.3, tone(pads, -0.2))
    # cabeza
    hw_, hh, hd = head
    hz = -head_fwd
    m.bone("head", "torso", (0, y0 + th, hz * 0.4), (hunch, 0, 0))
    A["head"] = (y0 + th - 0.2, hz, hw_, hh, hd)
    A["y0"] = y0
    m.cbox("torso", 0, y0 + th - 0.6, hz * 0.4, hw_ * 0.45, 1.6, hd * 0.45, sk)
    A["skin"] = sk
    A["back"] = (y0 + th * 0.9, td / 2)
    return A


def skull(m, mat=None, jaw=True, chin=0.0):
    """Cráneo base con pómulos y mandíbula móvil."""
    y, z, w, h, d = m.A["head"]
    mat = mat or m.A["skin"]
    m.cbox("head", 0, y + h * 0.26, z, w, h * 0.74, d, mat)
    m.cbox("head", 0, y + h * 0.12, z + d * 0.08, w * 0.9, h * 0.2, d * 0.8, mat)
    for sx in (1, -1):
        m.cbox("head", sx * w * 0.34, y + h * 0.28, z - d * 0.5, w * 0.26, h * 0.2, 0.9, tone(mat, 0.16))
    if jaw:
        m.bone("jaw", "head", (0, y + h * 0.26, z + d * 0.15))
        m.cbox("jaw", 0, y - 0.2, z - d * 0.07 - chin * 0.4, w * 0.86 + chin, h * 0.27, d * 0.84 + chin * 0.6, mat)


def eyes(m, style="normal", iris=None, sz=1.0, brow=None, one=False, y=0.52):
    hy, z, w, h, d = m.A["head"]
    fz = z - d / 2
    ew, eh = max(1.6, w * 0.24) * sz, max(1.4, h * 0.2) * sz
    for sx in ((0,) if one else (1, -1)):
        x = sx * w * 0.24
        ey = hy + h * y
        if style == "glow":
            m.cbox("head", x, ey - 0.3, fz - 0.1, ew + 0.8, eh + 0.6, 0.6, BLACK)
            m.cbox("head", x, ey, fz - 0.4, ew, eh, 0.6, iris or glow("#ff5a2a"))
        elif style == "dots":
            m.cbox("head", x, ey, fz - 0.2, ew * 0.8, eh, 0.7, BLACK)
            m.cbox("head", x + 0.3, ey + eh * 0.5, fz - 0.5, 0.6, 0.6, 0.4, WHITE)
        else:
            m.cbox("head", x, ey, fz - 0.2, ew, eh, 0.8, WHITE)
            m.cbox("head", x - sx * ew * 0.14, ey + eh * 0.1, fz - 0.45, ew * 0.5, eh * 0.76, 0.7, iris or glow("#f5c518", 6))
            m.cbox("head", x - sx * ew * 0.14, ey + eh * 0.24, fz - 0.62, ew * 0.24, eh * 0.45, 0.7, BLACK)
        if brow:
            m.cbox("head", x, ey + eh, fz - 0.5, ew * 1.25, h * 0.11, 1.2, brow,
                   rot=("z", sx * 22.5) if sx else None)


def nose(m, size=(2.4, 2.2, 3), mat=None, y=0.32, tip=None):
    hy, z, w, h, d = m.A["head"]
    mat = mat or tone(m.A["skin"], 0.1)
    a, b, c = size
    m.cbox("head", 0, hy + h * y, z - d / 2 - c / 2 + 0.3, a, b, c, mat)
    m.cbox("head", 0, hy + h * y - 0.5, z - d / 2 - c + 0.2, a * 1.25, b * 0.72, c * 0.4, tip or tone(mat, 0.12))


def ears(m, kind="goblin", mat=None):
    hy, z, w, h, d = m.A["head"]
    mat = mat or m.A["skin"]
    for sx in (1, -1):
        x = sx * w / 2
        if kind == "goblin":
            for i, (ln, hh) in enumerate(((2.6, h * 0.42), (2.4, h * 0.32), (2.2, h * 0.2), (1.6, h * 0.1))):
                cx = x + sx * (1.2 + i * 2.1)
                m.cbox("head", cx, hy + h * 0.42 + i * 0.7, z + 0.6 + i * 0.35, ln, hh, 1.6 - i * 0.2, mat)
                if i < 3:
                    m.cbox("head", cx, hy + h * 0.47 + i * 0.7, z - 0.25 + i * 0.35, ln * 0.8, hh * 0.55, 0.5, tone(mat, -0.35))
        elif kind == "elf":
            m.cbox("head", x + sx * 0.8, hy + h * 0.38, z + 0.5, 1.6, h * 0.26, 1.6, mat)
            m.cbox("head", x + sx * 1.9, hy + h * 0.48, z + 0.9, 1.6, h * 0.22, 1.1, mat)
            m.cbox("head", x + sx * 2.8, hy + h * 0.6, z + 1.2, 1, h * 0.16, 0.8, tone(mat, 0.2))
        elif kind == "round":
            m.cbox("head", x + sx * 0.5, hy + h * 0.36, z + 0.3, 1.4, h * 0.26, 2, mat)
        elif kind == "wolf":
            m.cbox("head", sx * w * 0.32, hy + h * 0.95, z + 0.6, w * 0.26, h * 0.32, 1.8, mat)
            m.cbox("head", sx * w * 0.35, hy + h * 1.22, z + 0.8, w * 0.15, h * 0.22, 1.3, mat)
            m.cbox("head", sx * w * 0.32, hy + h * 0.98, z - 0.45, w * 0.14, h * 0.24, 0.5, tone(mat, 0.35))


def teeth(m, tusks=0, upper=True, mat=TOOTH):
    hy, z, w, h, d = m.A["head"]
    fz = z - d / 2
    if "jaw" in m.bones:
        for i in range(4):
            m.cbox("jaw", (i - 1.5) * w * 0.17, hy + h * 0.24, fz + 0.55, w * 0.08, 1.0, 0.7, mat)
        if tusks:
            for sx in (1, -1):
                m.cbox("jaw", sx * w * 0.31, hy + h * 0.2, fz - 0.1, 1.3, tusks * 0.7, 1.3, mat)
                m.cbox("jaw", sx * w * 0.33, hy + h * 0.2 + tusks * 0.65, fz - 0.2, 0.8, tusks * 0.5, 0.8, tone(mat, 0.2))
    if upper:
        for sx in (1, -1):
            m.cbox("head", sx * w * 0.12, hy + h * 0.14, fz + 0.1, w * 0.08, h * 0.14, 0.6, mat)


def beard(m, mat, ln=8, wide=0.9):
    hy, z, w, h, d = m.A["head"]
    b = "jaw" if "jaw" in m.bones else "head"
    fz = z - d / 2
    m.cbox(b, 0, hy - 0.6, fz + 1, w * wide + 1, h * 0.32, 3, mat)
    m.cbox(b, 0, hy - ln * 0.4, fz + 0.6, w * wide * 0.8, ln * 0.45, 2.6, tone(mat, 0.1))
    m.cbox(b, 0, hy - ln * 0.75, fz + 0.5, w * wide * 0.5, ln * 0.4, 2.2, mat)
    m.cbox(b, 0, hy - ln, fz + 0.4, w * wide * 0.24, ln * 0.3, 1.8, tone(mat, 0.15))
    for sx in (1, -1):
        m.cbox("head", sx * w * 0.2, hy + h * 0.24, fz - 0.5, w * 0.34, 1.4, 1.2, tone(mat, 0.2))
        m.cbox("head", sx * (w / 2), hy + h * 0.05, z - d * 0.12, 1.2, h * 0.5, d * 0.35, mat)


def hair(m, mat, style="short"):
    y, z, w, h, d = m.A["head"]
    if style in ("short", "long", "tail"):
        m.cbox("head", 0, y + h * 0.88, z, w + 1, h * 0.2, d + 1, mat)
        m.cbox("head", 0, y + h * 0.45, z + d * 0.42, w + 0.9, h * 0.5, d * 0.26, mat)
        for i in range(4):
            m.cbox("head", (i - 1.5) * w * 0.25, y + h * (0.76 - 0.05 * (i % 2)), z - d / 2 - 0.1, w * 0.2, h * 0.2, 1, tone(mat, 0.1 * (i % 3)))
    if style == "long":
        for i in range(5):
            m.cbox("head", (i - 2) * w * 0.2, y - h * (0.35 + 0.12 * (i % 2)), z + d * 0.5, w * 0.19, h * 0.95, 1.8, tone(mat, 0.12 * (i % 2)))
        for sx in (1, -1):
            m.cbox("head", sx * w * 0.52, y - h * 0.2, z + d * 0.12, 1.4, h * 1.1, d * 0.45, mat)
    if style == "tail":
        m.cbox("head", 0, y + h * 0.95, z + d * 0.4, 3, 3, 3, tone(mat, 0.2))
        m.cbox("head", 0, y + h * 0.2, z + d * 0.72, 2.2, h * 0.85, 2.2, mat)
    if style == "mohawk":
        for i in range(6):
            m.cbox("head", 0, y + h * 0.95, z - d * 0.42 + i * d * 0.18, 1.8, 3.4 + 1.6 * (i % 2) + (2 if 1 < i < 5 else 0), d * 0.17, tone(mat, 0.14 * (i % 2)))


def horns(m, mat=BONE, kind="up", n=1.0):
    y, z, w, h, d = m.A["head"]
    for sx in (1, -1):
        if kind == "up":
            for i, (dx, dy, s) in enumerate(((0, 0, 2.4), (1.0, 2, 2), (1.6, 3.8, 1.5), (1.4, 5.3, 1))):
                m.cbox("head", sx * (w * 0.36 + dx * n), y + h * 0.88 + dy * n, z - d * 0.1, s * n, 2.2 * n, s * n, tone(mat, -0.25 + i * 0.16))
        elif kind == "side":
            for i, (dx, dy, s) in enumerate(((0.8, 0, 3), (3.2, 0.5, 2.6), (5.2, 2, 2.2), (6.0, 4, 1.7), (6.2, 5.6, 1.1))):
                m.cbox("head", sx * (w * 0.5 + dx * n), y + h * 0.7 + dy * n, z, 2.8 * n if i < 2 else s * n, s * n, s * n, tone(mat, -0.3 + i * 0.15))
        elif kind == "ram":
            for i, (dy, dz, s) in enumerate(((3, 0, 3), (4, 2.6, 2.8), (2.4, 4.8, 2.6), (-0.4, 5, 2.3), (-2.4, 3.2, 2), (-2.4, 1, 1.5))):
                m.cbox("head", sx * (w * 0.5 + 1.0 + i * 0.25), y + h * 0.45 + dy * n, z + dz * n, 2.4, s * n, s * n, tone(mat, -0.25 + (i % 2) * 0.2))
        elif kind == "antler":
            m.cbox("head", sx * w * 0.3, y + h * 0.9, z, 1.4, 5, 1.4, mat)
            m.cbox("head", sx * (w * 0.3 + 2), y + h * 0.9 + 4, z, 4.4, 1.3, 1.3, mat)
            m.cbox("head", sx * (w * 0.3 + 3.8), y + h * 0.9 + 4.6, z, 1.2, 5, 1.2, tone(mat, 0.15))
            m.cbox("head", sx * (w * 0.3 + 1.4), y + h * 0.9 + 5, z, 1.1, 3.4, 1.1, tone(mat, 0.15))
            m.cbox("head", sx * (w * 0.3 + 0.2), y + h * 0.9 + 2.4, z - 1.8, 1, 1, 3, tone(mat, 0.1))


# ------------------------------------------------------------------ sombreros
def hat(m, kind, mat=None, mat2=None):
    y, z, w, h, d = m.A["head"]
    top = y + h
    cb = lambda *a, **k: m.cbox("head", *a, **k)
    if kind == "crown":
        mat, gem = mat or GOLD, mat2 or Mat("gem", "#d92b4b")
        cb(0, top - 1, z, w + 2, 2.6, d + 2, mat)
        cb(0, top + 0.4, z, w + 0.6, 1.6, d + 0.6, cloth("#9c1f35"))
        for i in range(4):
            u = (i - 1.5) * (w + 0.6) / 3.4
            for zz in (-1, 1):
                cb(u, top + 1.5, z + zz * (d / 2 + 0.5), 1.7, 2.4 + (i in (1, 2)) * 0.9, 1.1, mat)
            for xx in (-1, 1):
                m.cbox("head", xx * (w / 2 + 0.5), top + 1.5, z + (i - 1.5) * (d + 0.6) / 3.4, 1.1, 2.4 + (i in (1, 2)) * 0.9, 1.7, mat)
        cb(0, top - 0.5, z - d / 2 - 1.1, 2, 1.8, 0.8, gem)
        for sx in (1, -1):
            cb(sx * w * 0.32, top - 0.3, z - d / 2 - 1.05, 1.3, 1.3, 0.6, Mat("gem", "#3fb6e8"))
    elif kind == "pot":
        mat = mat or Mat("metal", "#6d7a8c")
        cb(0, top - 1.2, z, w + 5, 1.2, d + 5, mat)
        cb(0, top - 0.2, z, w + 1.4, 3.4, d + 1.4, mat)
        cb(0, top + 3, z, w - 0.6, 1.2, d - 0.6, tone(mat, 0.2))
        cb(0, top + 4, z, 2, 1.2, 2, tone(mat, -0.3))
        for sx in (1, -1):
            cb(sx * (w / 2 + 1.6), top + 0.8, z, 1.8, 1.2, 3.6, tone(mat, -0.35))
    elif kind in ("witch", "santa", "elf"):
        mat = mat or cloth("#3b2a57")
        band = mat2 or GOLD
        fur = kind == "santa"
        if kind == "witch":
            cb(0, top - 0.8, z, w + 7, 1.1, d + 7, mat)
        cb(0, top - (1.6 if fur else 0), z, w + (2 if fur else 1), 2.4, d + (2 if fur else 1), band)
        cb(0, top + 1.4, z, w * 0.88, 3, d * 0.88, mat)
        cb(0.4, top + 4, z + 0.8, w * 0.66, 3, d * 0.66, tone(mat, 0.08))
        cb(1.4, top + 6.6, z + 2, w * 0.44, 2.8, d * 0.44, mat)
        cb(3, top + 8.4, z + 3.2, w * 0.32, 1.9, d * 0.28, tone(mat, 0.1))
        if kind == "witch":
            cb(0, top - 0.2, z - d / 2 - 0.7, 2.8, 2.6, 0.8, tone(GOLD, 0.2))
        else:
            cb(4.6, top + 7, z + 3.4, 2.6, 2.6, 2.6, band if fur else GOLD)
    elif kind == "hood":
        mat = mat or cloth("#3d4a35")
        cb(0, y + h * 0.9, z + 0.4, w + 1.8, h * 0.24, d + 1.4, mat)
        cb(0, y - 0.6, z + d * 0.42, w + 1.8, h * 1.0, d * 0.34, mat)
        for sx in (1, -1):
            cb(sx * (w / 2 + 0.5), y - 0.6, z + 0.2, 1.3, h * 1.0, d + 0.8, mat)
            cb(sx * w * 0.42, y + h * 0.7, z - d / 2 - 0.5, w * 0.2, h * 0.28, 1.2, tone(mat, 0.2))
        cb(0, y + h * 1.08, z + d * 0.35, w * 0.6, h * 0.16, d * 0.5, tone(mat, 0.12))
        cb(0, y + h * 0.95, z + d * 0.7, w * 0.36, h * 0.18, d * 0.3, mat)
        cb(0, y - 1.4, z + 0.5, w + 3, 2, d + 2, tone(mat, -0.15))
    elif kind in ("helmet", "viking", "knight", "spartan"):
        mat = mat or IRON
        cb(0, top - h * 0.3, z, w + 1.4, h * 0.38, d + 1.4, mat)
        cb(0, top + h * 0.06, z, w * 0.74, h * 0.16, d * 0.74, tone(mat, 0.15))
        cb(0, top - h * 0.34, z, w + 1.9, 1.2, d + 1.9, mat2 or tone(mat, -0.35))
        cb(0, y + h * 0.36, z - d / 2 - 0.6, 1.5, h * 0.4, 1, tone(mat, 0.1))
        if kind in ("knight", "spartan"):
            for sx in (1, -1):
                cb(sx * (w / 2 + 0.4), y + 0.2, z - 0.2, 1.2, h * 0.72, d + 1, mat)
                cb(sx * w * 0.34, y + 0.2, z - d / 2 - 0.5, w * 0.32, h * 0.44, 1, mat)
            cb(0, y, z + d / 2 + 0.2, w + 1.2, h * 0.8, 1.2, mat)
        if kind == "knight":
            for i in range(3):
                cb(0, y + h * (0.08 + i * 0.12), z - d / 2 - 0.9, w * 0.4, 0.6, 0.6, BLACK)
        if kind == "spartan" or (kind == "knight" and mat2):
            p = mat2 or cloth("#b32638")
            for i in range(6):
                cb(0, top + h * 0.16, z - d * 0.5 + i * d * 0.2, 1.8, 3.4 + (1.2 if 0 < i < 5 else 0), d * 0.19, tone(p, 0.14 * (i % 2)))
        if kind == "viking":
            horns(m, BONE, "side", 0.8)
    elif kind == "straw":
        mat = mat or Mat("wood", "#d8b25a")
        cb(0, top - 1, z, w + 8, 1, d + 8, mat)
        cb(0, top - 0.6, z, w + 5, 1.2, d + 5, tone(mat, 0.15))
        cb(0, top, z, w + 0.6, 3, d + 0.6, mat)
        cb(0, top, z, w + 1.2, 1.2, d + 1.2, mat2 or cloth("#a8432f"))
        cb(0, top + 2.8, z, w * 0.7, 1.4, d * 0.7, tone(mat, 0.2))
    elif kind == "top":
        mat = mat or cloth("#26222e")
        cb(0, top - 0.6, z, w + 4.6, 1, d + 4.6, mat)
        cb(0, top, z, w * 0.92, 7.6, d * 0.92, mat)
        cb(0, top + 0.3, z, w * 0.98, 1.8, d * 0.98, mat2 or cloth("#c2342e"))
        cb(0, top + 7.4, z, w * 1.02, 1, d * 1.02, tone(mat, 0.12))
    elif kind == "tricorn":
        mat = mat or DARKLEATHER
        cb(0, top - 0.4, z, w + 1.4, 3, d + 1.4, mat)
        cb(0, top - 0.6, z - d / 2 - 1.6, w + 5, 3.4, 1.2, mat)
        cb(0, top + 2.6, z - d / 2 - 1.7, w + 5.4, 0.8, 1.6, mat2 or GOLD)
        for sx in (1, -1):
            cb(sx * (w / 2 + 1.6), top - 0.6, z + 1, 1.2, 3.2, d + 3, mat)
            cb(sx * (w / 2 + 1.6), top + 2.4, z + 1, 1.5, 0.8, d + 3.4, mat2 or GOLD)
        cb(0, top + 0.2, z - d / 2 - 2.4, 2.8, 2.4, 0.6, BONE)
        for sx in (1, -1):
            cb(sx * 0.7, top + 1.2, z - d / 2 - 2.8, 0.7, 0.8, 0.4, BLACK)
    elif kind == "bandana":
        mat = mat or cloth("#b32f2f")
        cb(0, top - h * 0.3, z, w + 1, h * 0.36, d + 1, mat)
        cb(w * 0.4, top - h * 0.34, z + d / 2 + 1, 2, 2, 2, tone(mat, 0.2))
        cb(w * 0.5, top - h * 0.8, z + d / 2 + 1.6, 1.6, h * 0.5, 1, mat)
    elif kind == "miner":
        mat = mat or Mat("metal", "#e0a52b")
        cb(0, top - h * 0.2, z, w + 1.4, h * 0.34, d + 1.4, mat)
        cb(0, top - h * 0.22, z - 1, w + 3, 1, d + 4, tone(mat, -0.15))
        cb(0, top + h * 0.12, z, 2, 1.2, d * 0.9, tone(mat, 0.2))
        cb(0, top - h * 0.12, z - d / 2 - 1.5, 3.4, 3, 1.6, DARKIRON)
        cb(0, top - h * 0.12 + 0.5, z - d / 2 - 2.3, 2.2, 2, 0.8, glow("#fff2a8"))
    elif kind == "goggles":
        cb(0, y + h * 0.72, z, w + 0.8, 1.6, d + 0.8, LEATHER)
        for sx in (1, -1):
            cb(sx * w * 0.24, y + h * 0.66, z - d / 2 - 0.9, 3.4, 3, 1.4, mat or Mat("metal", "#b9793a"))
            cb(sx * w * 0.24, y + h * 0.66 + 0.6, z - d / 2 - 1.5, 2.2, 1.8, 0.7, mat2 or glow("#59e0d0", 8))
    elif kind == "chef":
        mat = mat or cloth("#f0ece4")
        cb(0, top - 1, z, w + 0.8, 3, d + 0.8, mat)
        cb(0, top + 1.8, z, w + 3, 3.4, d + 3, tone(mat, 0.05))
        cb(0, top + 4.8, z, w * 0.8, 1.4, d * 0.8, mat)
    elif kind == "kabuto":
        mat = mat or Mat("metal", "#8f2430")
        cb(0, top - h * 0.3, z, w + 1.6, h * 0.4, d + 1.6, mat)
        cb(0, top + h * 0.08, z, w * 0.7, 1.6, d * 0.7, tone(mat, 0.2))
        for i in range(3):
            cb(0, top - h * (0.44 + i * 0.16), z + d * 0.35 + i * 0.6, w + 3 + i * 1.6, h * 0.18, d * 0.6, tone(mat, -0.12 * i))
        for sx in (1, -1):
            for i in range(4):
                cb(sx * (1 + i * 1.5), top + 0.4 + i * 1.7, z - d / 2 - 1.1, 1.7, 2, 0.8, GOLD)
        cb(0, y + h * 0.02, z - d / 2 - 0.5, w * 0.84, h * 0.34, 1.2, mat2 or DARKIRON)
    elif kind == "bishop":
        mat = mat or cloth("#542a72")
        for i, (a, b) in enumerate(((1.0, 3), (1.08, 3), (0.86, 2.6), (0.56, 2.2), (0.26, 1.6))):
            cb(0, top - 1 + i * 2.5, z, w * a + 0.8, b, d * (0.9 - i * 0.13), tone(mat, 0.05 * i))
        cb(0, top + 1, z - d / 2 - 0.4, 1.4, 8, 0.8, mat2 or GOLD)
        cb(0, top + 4.6, z - d / 2 - 0.5, 4.6, 1.4, 0.8, mat2 or GOLD)
    elif kind == "feathers":
        cb(0, y + h * 0.74, z, w + 0.9, 1.7, d + 0.9, mat2 or LEATHER)
        for i in range(5):
            cb((i - 2) * w * 0.2, top + 0.2 - abs(i - 2), z + d * 0.38, 1.7, 7 - abs(i - 2) * 1.2, 0.8,
               Mat("feather", ["#d8433a", "#f0ead8", "#3a86c8", "#f0ead8", "#e6a02b"][i], "#2a2430"))
    elif kind == "halo":
        g = glow("#ffe27a")
        for a in (1, -1):
            cb(0, top + 3, z + a * 4, 9, 1, 1.2, g)
            cb(a * 4, top + 3, z, 1.2, 1, 7, g)


# ------------------------------------------------------------------ armas: se construyen hacia -Z desde la mano
def held(m, kind, side="r", mat=None, mat2=None, n=1.0):
    x, y, z, sx = m.A["hand_" + side]
    b = "forearm_" + side
    P = lambda dx, dy, dz, w, h, d, mt, **k: m.box(b, x + dx * n - w * n / 2, y + dy * n - h * n / 2, z + dz * n, w * n, h * n, d * n, mt, **k)
    if kind in ("sword", "greatsword", "dagger", "katana"):
        ln = dict(sword=16, greatsword=25, dagger=8, katana=20)[kind]
        bw = dict(sword=3, greatsword=5, dagger=2.4, katana=2)[kind]
        bl = mat or STEEL
        P(0, 0, -2.6, 1.3, 1.3, 6, mat2 or LEATHER)
        P(0, 0, 3.2, 1.9, 1.9, 1.5, GOLD)
        P(0, 0, -4, 1.8, bw * 2.0, 1.5, GOLD if kind != "dagger" else DARKIRON)
        P(0, 0, -4 - ln, 0.9, bw, ln, bl)
        P(0, 0, -4 - ln * 0.9, 1.3, bw * 0.3, ln * 0.85, tone(bl, -0.3))
        P(0, 0, -5.8 - ln, 0.8, bw * 0.6, 2, tone(bl, 0.2))
        P(0, 0, -6.8 - ln, 0.7, bw * 0.26, 1.2, tone(bl, 0.3))
        if kind == "greatsword":
            for i in range(4):
                P(0, bw * 0.5, -8 - i * 5, 0.8, 1.6, 2, tone(bl, 0.1))
    elif kind in ("axe", "greataxe", "cleaver"):
        ln = 20 if kind == "greataxe" else 13
        bl = mat or IRON
        if kind == "cleaver":
            P(0, 0, -2, 1.5, 1.5, 6, DARKWOOD)
            P(0, -1, -13, 0.9, 6, 11, bl)
            P(0, -4, -13, 0.7, 1.2, 11, tone(bl, 0.35))
            P(0, 0.8, -12, 1.1, 1, 1, BLACK)
        else:
            P(0, 0, -ln, 1.5, 1.5, ln + 5, mat2 or DARKWOOD)
            P(0, 0, -ln + 1, 2.2, 2.4, 4, DARKIRON)
            for dy in ((1, -1) if kind == "greataxe" else (-1,)):
                P(0, dy * 3, -ln + 0.4, 1.2, 4, 5, bl)
                P(0, dy * 5.4, -ln - 1, 1, 2.2, 7.6, tone(bl, 0.15))
                P(0, dy * 6.8, -ln - 0.4, 0.7, 1, 6.6, tone(bl, 0.4))
            if kind == "axe":
                P(0, 2.4, -ln + 1.6, 1, 3, 1.6, tone(bl, -0.2))
    elif kind in ("club", "mace", "bat"):
        mt = mat or WOOD
        P(0, 0, -7, 1.7, 1.7, 11, mat2 or DARKWOOD)
        P(0, 0, -12, 3.6, 3.6, 6, mt)
        P(0, 0, -17, 4.8, 4.8, 6, mt)
        sp = BONE if kind == "club" else tone(IRON, 0.1)
        for dz in (-15.6, -12.6):
            P(0, 0, dz, 7, 1.1, 1.1, sp)
            P(0, 0, dz - 0.4, 1.1, 7, 1.1, sp)
        P(0, 0, -18.4, 1.4, 1.4, 2, sp)
    elif kind == "hammer":
        mt = mat or STONE
        P(0, 0, -17, 1.8, 1.8, 22, mat2 or DARKWOOD)
        P(0, 0, -20, 6, 11, 6.4, mt)
        P(0, 5.4, -20.4, 7, 1.8, 7.2, GOLD if mat else DARKIRON)
        P(0, -5.4, -20.4, 7, 1.8, 7.2, GOLD if mat else DARKIRON)
        P(0, 0, -20.6, 3, 3, 1, mat2 or DARKIRON)
    elif kind in ("spear", "trident", "halberd", "banner"):
        bl = mat or STEEL
        P(0, 0, -18, 1.3, 1.3, 34, mat2 or WOOD)
        if kind == "trident":
            P(0, 0, -20, 1.4, 8, 1.6, bl)
            for dy in (-3.4, 0, 3.4):
                P(0, dy, -26 - (dy == 0) * 1.6, 1.1, 1.2, 7 + (dy == 0) * 1.6, tone(bl, 0.15))
        elif kind == "banner":
            P(0, 0, -19, 1.8, 10, 1.4, GOLD)
            m.box(b, x - 0.3, y - 4.5, z - 17.6, 0.7, 9, 12, mat or cloth("#a32a2a"))
        else:
            P(0, 0, -19, 2, 2, 2, GOLD)
            P(0, 0, -24, 1, 3.2, 5.4, bl)
            P(0, 0, -27, 0.8, 1.6, 3.2, tone(bl, 0.3))
            if kind == "halberd":
                P(0, -3.4, -23, 0.9, 5, 6, bl)
                P(0, -6, -24, 0.7, 1.2, 8, tone(bl, 0.35))
    elif kind in ("staff", "bonestaff", "candystaff"):
        wood = mat2 or DARKWOOD
        orb = mat or glow("#59d7ff")
        P(0, 0, -15, 1.5, 1.5, 28, wood)
        P(0, 0, -10, 2, 2, 1.4, GOLD)
        if kind == "bonestaff":
            P(0, 0, -20, 5, 5, 5, BONE)
            P(0, -2.6, -19.4, 3.4, 1.6, 3.6, BONE)
            for d_ in (1.2, -1.2):
                P(d_, 0.4, -20.3, 1.4, 1.5, 0.6, orb)
            for d_ in (3, -3):
                P(d_, 2.4, -18.6, 1.2, 3.6, 1.2, tone(BONE, -0.2))
        else:
            P(0, 0, -20.5, 3.6, 3.6, 3.6, orb)
            for dx, dy in ((2.2, 0), (-2.2, 0), (0, 2.2), (0, -2.2)):
                P(dx, dy, -20.4, 1, 1, 6, wood)
            P(0, 0, -16, 3.4, 3.4, 1.4, tone(wood, -0.2))
    elif kind == "candycane":
        s = mat or Mat("stripe", "#d6273b", "#f6f1ea")
        P(0, 0, -16, 2, 2, 20, s)
        P(0, 1, -18.4, 2, 3.6, 2.6, s)
        P(0, 3.4, -17.6, 2, 2, 5, s)
        P(0, 2.6, -13.4, 2, 2.4, 1.8, s)
    elif kind == "scythe":
        P(0, 0, -19, 1.5, 1.5, 34, mat2 or DARKWOOD)
        bl = mat or STEEL
        P(0, 0, -20.4, 2.2, 2.6, 3, DARKIRON)
        for i, (dy, dz, h, d) in enumerate(((-3, -20.4, 5, 3.4), (-7, -20, 4.6, 3), (-10.6, -19, 3.6, 2.4), (-13.2, -17.8, 2.6, 1.6))):
            P(0, dy, dz, 0.9, h, d, tone(bl, 0.1 * i))
    elif kind == "pickaxe":
        P(0, 0, -13, 1.6, 1.6, 18, WOOD)
        bl = mat or IRON
        P(0, 0, -14.6, 2.2, 5, 2.6, bl)
        for sy in (1, -1):
            P(0, sy * 4.4, -14.2, 1.7, 4, 2.2, bl)
            P(0, sy * 7.4, -13.4, 1.2, 2.6, 1.7, tone(bl, 0.3))
    elif kind in ("bow", "icebow"):
        mt = mat or WOOD
        P(0, 0, -0.9, 1.7, 4, 1.8, mat2 or LEATHER)
        for sy in (1, -1):
            P(0, sy * 4, -0.8, 1.3, 5, 1.5, mt)
            P(0, sy * 7.6, 0.6, 1.2, 4, 1.4, tone(mt, 0.1))
            P(0, sy * 9.8, 2.2, 1.1, 1.8, 1.6, tone(mt, -0.2))
        P(0, 0, 3.0, 0.4, 19, 0.4, WHITE)
        P(0, 0, -7, 0.7, 0.7, 11, tone(WOOD, 0.3))
        P(0, 0, -8.6, 1.3, 1.3, 2, STEEL)
    elif kind == "crossbow":
        P(0, 0, -9, 1.9, 2.2, 14, mat or DARKWOOD)
        P(0, 0.6, -9.4, 13, 1.3, 1.6, IRON)
        for sx_ in (1, -1):
            P(sx_ * 6.6, 0.6, -8.6, 1.4, 1.2, 3, tone(IRON, -0.2))
        P(0, 0.8, -5, 12, 0.4, 0.4, WHITE)
        P(0, 1.4, -12, 0.8, 0.8, 9, STEEL)
    elif kind == "pan":
        mt = mat or DARKIRON
        P(0, 0, -6, 1.4, 1.4, 10, DARKWOOD)
        P(0, 0, -14.4, 1.4, 8.4, 8.6, mt)
        P(0.8, 0, -13.6, 1, 6.6, 7, tone(mt, -0.4))
    elif kind == "wrench":
        mt = mat or IRON
        P(0, 0, -13, 1.6, 2, 18, mt)
        P(0, 0, -15.4, 2, 5, 3.6, mt)
        for sy in (1, -1):
            P(0, sy * 2, -18, 2, 1.8, 3, tone(mt, 0.2))
    elif kind == "bomb":
        mt = Mat("metal", "#2d2c38")
        P(0, -3, -3.6, 6.4, 6.4, 6.4, mt)
        P(0, 0.8, -1.8, 2.2, 1.6, 2.2, tone(mt, 0.4))
        P(0, 2.4, -1, 0.8, 2, 0.8, WOOD)
        P(0, 3.8, -1.2, 1.4, 1.4, 1.4, glow("#ffb52e"))
    elif kind in ("lantern", "jack"):
        P(0, -1.2, -0.6, 0.7, 2, 0.7, DARKIRON)
        P(0, -2.6, -1.8, 3.6, 1, 3.6, DARKIRON)
        if kind == "jack":
            P(0, -6, -3, 6, 5.4, 6, Mat("pumpkin", "#e8781f"))
            for d_ in (1.4, -1.4):
                P(d_, -5, -3.4, 1.2, 1.3, 0.6, glow("#ffd34a"))
            P(0, -7.2, -3.4, 3.4, 0.9, 0.6, glow("#ffd34a"))
        else:
            P(0, -5.4, -1.5, 3, 4.6, 3, mat or glow("#ffcf5a"))
            P(0, -8, -1.8, 3.6, 1, 3.6, DARKIRON)
            for a in (1.6, -1.6):
                P(a, -5.4, -1.7, 0.6, 4.6, 0.6, DARKIRON)
                P(a, -5.4, 1.2, 0.6, 4.6, 0.6, DARKIRON)
    elif kind == "torch":
        P(0, 0, -8, 1.7, 1.7, 12, WOOD)
        P(0, 0, -10.6, 2.6, 2.6, 3, glow("#ff8b2b"))
        P(0, 0.4, -13, 1.7, 1.7, 2.6, glow("#ffd75a"))
    elif kind == "book":
        P(0, -0.6, -4, 6, 1.6, 7, mat or LEATHER)
        P(0, 0.4, -3.6, 5.4, 1, 6.2, WHITE)
        P(0, 1, -2.4, 2.6, 0.4, 3, mat2 or glow("#a86bff"))
    elif kind == "anchor":
        mt = mat or DARKIRON
        P(0, 0, -20, 2, 2, 24, mt)
        P(0, 0, -4, 1.8, 8, 1.8, DARKWOOD)
        P(0, 0, -21.4, 2.2, 14, 2.4, mt)
        for sy in (1, -1):
            P(0, sy * 6.6, -19, 2, 2.4, 5, tone(mt, 0.15))
            P(0, sy * 6.4, -14.6, 1.6, 4, 1.8, tone(mt, 0.3))
    elif kind == "hook":
        mt = mat or STEEL
        P(0, 0, -2.4, 4, 4, 3, DARKLEATHER)
        P(0, 0, -6, 1.3, 1.3, 4, mt)
        P(0, -1.8, -8, 1.3, 4.6, 2, mt)
        P(0, -4, -6, 1.2, 1.4, 3, tone(mt, 0.2))
    elif kind == "whip":
        P(0, 0, -4, 1.6, 1.6, 7, DARKLEATHER)
        for i in range(5):
            P(0, -0.6 - i * 0.9, -8 - i * 3.6, 1.2 - i * 0.13, 1.2 - i * 0.13, 4.2, mat or LEATHER)
    elif kind == "gift":
        P(0, -2.6, -4, 7, 6, 7, mat or Mat("flat", "#c62f3b"))
        P(0, -2.6, -4.2, 1.6, 6.3, 7.4, mat2 or GOLD)
        P(0, -2.6, -1.3, 7.4, 6.3, 1.6, mat2 or GOLD)
        for d_ in (1.3, -1.3):
            P(d_, 1, -1.2, 2.2, 1.6, 1.5, mat2 or GOLD)
    elif kind in ("shield", "roundshield", "towershield"):
        f = mat or Mat("wood", "#7c4c2b")
        rim = mat2 or IRON
        ox = x + sx * 3.2
        W = lambda dy, dz, h, d, w, mt, o=0: m.box(b, ox + sx * o - w / 2, y + 2 + dy - h / 2, z + dz - d / 2, w, h, d, mt)
        if kind == "roundshield":
            W(0, 0, 14 * n, 9 * n, 1.2, f)
            W(0, 0, 9 * n, 14 * n, 1.2, f)
            W(0, 0, 12 * n, 12 * n, 1.0, rim)
            W(0, 0, 4 * n, 4 * n, 1.6, rim, 0.9)
        elif kind == "shield":
            W(1.6, 0, 12 * n, 12 * n, 1.4, f)
            W(-6 * n, 0, 4 * n, 8 * n, 1.4, f)
            W(-8.6 * n, 0, 2.4 * n, 4 * n, 1.4, f)
            W(8 * n, 0, 1.4, 13 * n, 1.9, rim)
            W(0, 0, 14 * n, 2, 1.0, rim, 0.6)
            W(2, 0, 2, 11 * n, 1.0, rim, 0.6)
        else:
            W(0, 0, 24 * n, 13 * n, 1.6, f)
            W(12 * n, 0, 1.6, 14 * n, 2.1, rim)
            W(-12 * n, 0, 1.6, 14 * n, 2.1, rim)
            W(0, 6.6 * n, 24 * n, 1.4, 2.1, rim)
            W(0, -6.6 * n, 24 * n, 1.4, 2.1, rim)
            W(1, 0, 6, 6, 1.4, rim, 0.9)


# ------------------------------------------------------------------ espalda
def back(m, kind, mat=None, mat2=None, ln=None):
    y, z = m.A["back"]
    tw, th, td = m.A["torso"]
    if kind == "cape":
        mat = mat or cloth("#a3202f", "#f2b92c")
        ln = ln or (y - 3)
        m.bone("cape", "torso", (0, y, z + 0.4), (-6, 0, 0))
        m.cbox("cape", 0, y - ln * 0.36, z + 1, tw * 0.96, ln * 0.38, 1, mat)
        m.cbox("cape", 0, y - ln * 0.7, z + 1.2, tw * 1.08, ln * 0.36, 1, mat)
        for i in range(5):
            m.cbox("cape", (i - 2) * tw * 0.235, y - ln * (1.0 - 0.06 * (i % 2)), z + 1.35, tw * 0.23, ln * 0.34, 1, tone(mat, 0.08 * (i % 2)))
        m.cbox("torso", 0, y - 0.6, 0, tw * 0.9, 2.2, td + 1.6, mat2 or tone(mat, 0.2))
    elif kind == "pack":
        mat = mat or LEATHER
        m.cbox("torso", 0, y - th * 0.8, z + 2.6, tw * 0.8, th * 0.75, 5.4, mat)
        m.cbox("torso", 0, y - th * 0.16, z + 2.8, tw * 0.86, 2.6, 6, tone(mat, 0.2))
        m.cbox("torso", 0, y + 1.8, z + 2.8, tw * 1.05, 3.2, 3.2, mat2 or cloth("#4d7a53"))
        for sx in (1, -1):
            m.cbox("torso", sx * tw * 0.42, y - th * 0.7, z + 2.8, 2.6, th * 0.4, 3.4, tone(mat, -0.2))
            m.cbox("torso", sx * tw * 0.3, y - th * 0.7, -td / 2 - 0.3, 1.4, th * 0.72, 0.8, tone(mat, -0.3))
    elif kind == "quiver":
        mat = mat or LEATHER
        m.box("torso", -2, y - th * 0.7, z, 4, 11, 3.4, mat, rot=("z", 22.5), org=(0, y - th * 0.3, z))
        for i in range(3):
            m.box("torso", -1.6 + i * 1.2, y - th * 0.7 + 11, z + 0.8 + (i % 2), 0.7, 3, 0.7, WOOD, rot=("z", 22.5), org=(0, y - th * 0.3, z))
            m.box("torso", -1.9 + i * 1.2, y - th * 0.7 + 13, z + 0.5 + (i % 2), 1.3, 2, 1.3, Mat("feather", "#e8e2d2"), rot=("z", 22.5), org=(0, y - th * 0.3, z))
    elif kind in ("batwings", "featherwings", "fairywings"):
        for s, sx in SIDES:
            m.bone("wing_" + s, "torso", (sx * 2, y - 2, z), (0, -sx * 25, 0))
            w = "wing_" + s
            if kind == "batwings":
                mat_, b_ = mat or Mat("leather", "#7a2230"), mat2 or DARKLEATHER
                m.cbox(w, sx * 9, y + 3, z + 1, 16, 1.5, 1.5, b_)
                for i in range(4):
                    m.cbox(w, sx * (4 + i * 3.7), y + 3 - (13 - i * 2.4), z + 1, 3.7, 13 - i * 2.4, 0.6, tone(mat_, -0.08 * (i % 2)))
                    m.cbox(w, sx * (5.6 + i * 3.7), y + 2 - (14 - i * 2.4), z + 1, 0.8, 14 - i * 2.4, 1, b_)
                m.cbox(w, sx * 17.4, y + 3.6, z + 1, 1.4, 3, 1.4, TOOTH)
            elif kind == "featherwings":
                f = mat or Mat("feather", "#f3f0e8", "#c9d3e6")
                m.cbox(w, sx * 7, y + 1.4, z + 1, 12, 3, 2, f)
                for i in range(6):
                    m.cbox(w, sx * (2.4 + i * 2.4), y + 2 - (11 + i * 1.3), z + 1.2 + (i % 2) * 0.5, 2.5, 11 + i * 1.3, 0.8, tone(f, 0.07 * (i % 2)))
            else:
                f = mat or Mat("slime", "#aef2ff", alpha=170)
                m.cbox(w, sx * 6, y - 1, z + 1, 9, 9, 0.4, f)
                m.cbox(w, sx * 5, y - 8, z + 1, 7, 7, 0.4, f)
    elif kind == "barrel":
        m.cbox("torso", 0, y - 11, z + 4.4, 9, 12, 8, mat or WOOD)
        for dy in (-9.6, -1.6):
            m.cbox("torso", 0, y + dy, z + 4.4, 9.8, 1.4, 8.8, DARKIRON)


# ------------------------------------------------------------------ animaciones de humanoide
def animate(m, attack="slash", special="leap", heavy=False, swing=32, floaty=False):
    A, B = m.A, m.bones
    L, th = A["leg"], A["torso"][1]
    legs, low = "leg_r" in B, A["lower"]
    bob = 0.5 if heavy else 0.35
    idle = m.anim("idle", 2.8 if heavy else 2.2, True)
    walk = m.anim("walk", 1.2 if heavy else 0.8, True)
    idle.wave("torso", "rotation", (1.8, 0, 0)).wave("torso", "position", (0, bob, 0), 0.1)
    idle.wave("head", "rotation", (1.4, 3, 0), 0.3)
    for s, sx in SIDES:
        idle.wave("arm_" + s, "rotation", (3, 0, sx * 2), 0.15 if sx > 0 else 0.3)
        idle.wave("forearm_" + s, "rotation", (4, 0, 0), 0.2)
    walk.wave("torso", "rotation", (1.5, 0, 0), 0.1, 2, (-6, 0, 0)).wave("torso", "rotation", (0, 7, 0), 0.0)
    walk.wave("head", "rotation", (0, -5, 0)).wave("head", "rotation", (2, 0, 0), 0.3, 2, (4, 0, 0))
    for s, sx in SIDES:
        ph = 0 if sx > 0 else 0.5
        walk.wave("arm_" + s, "rotation", (-swing * 0.85, 0, 0), ph, 1, (0, 0, sx * 3))
        walk.wave("forearm_" + s, "rotation", (-9, 0, 0), ph, 1, (10, 0, 0))
    if legs:
        walk.wave("hips", "position", (0, 0.055 * L, 0), 0.12, 2, (0, -0.03 * L, 0))
        walk.wave("hips", "rotation", (0, -5, 2.5))
        for s, sx in SIDES:
            ph = 0 if sx > 0 else 0.5
            walk.wave("leg_" + s, "rotation", (swing, 0, 0), ph)
            walk.wave("shin_" + s, "rotation", (-swing * 0.8, 0, 0), ph + 0.22, 1, (-swing * 0.8, 0, 0))
        import math
        m.info["stride"] = 4 * L * math.sin(math.radians(swing)) * m.scale / 16
    elif low == "centaur":
        for a, amp in ((walk, 1.0),):
            for n, ph in (("fr", 0), ("bl", 0.08), ("fl", 0.5), ("br", 0.58)):
                a.wave("leg_" + n, "rotation", (30, 0, 0), ph).wave("shin_" + n, "rotation", (-24, 0, 0), ph + 0.22, 1, (-22, 0, 0))
            a.wave("hips", "position", (0, 0.8, 0), 0, 2)
        idle.wave("tail1", "rotation", (3, 0, 12))
        walk.wave("tail1", "rotation", (10, 0, 8), 0, 1, (18, 0, 0))
        m.info["stride"] = 4 * L * 0.5 * m.scale / 16
    elif low == "snake":
        for a, amp in ((idle, 6), (walk, 20)):
            for i in range(1, 5):
                a.wave(f"tail{i}", "rotation", (0, amp, 0), -0.17 * i)
            a.wave("hips", "rotation", (0, amp * 0.35, 0))
        m.info["stride"] = 34 * m.scale / 16
    else:
        for a, amp, lean in ((idle, 6, 0), (walk, 9, -14)):
            a.wave("hips", "position", (0, 1.5, 0), 0, 1, (0, 2.5, 0))
            a.wave("tail1", "rotation", (amp, 0, 3), 0.2, 1, (lean * 1.2, 0, 0)).wave("tail2", "rotation", (amp * 1.4, 0, 5), 0.45, 1, (lean * 1.4, 0, 0))
        m.info["stride"] = 40 * m.scale / 16
    if "cape" in B:
        idle.wave("cape", "rotation", (3, 0, 1.5), 0.2)
        walk.wave("cape", "rotation", (6, 0, 2), 0.2, 2, (-22, 0, 0))
    if "orbit" in B:
        for a in (idle, walk):
            a.fn("orbit", "rotation", lambda p: (0, 360 * p, 0))
    for s, sx in SIDES:
        if "wing_" + s in B:
            idle.wave("wing_" + s, "rotation", (0, sx * 14, 0), 0, 1 if not floaty else 2)
            walk.wave("wing_" + s, "rotation", (0, sx * 30, 0), 0, 1 if not floaty else 2)
    for nme, bone in (("a", "tailx"), ("b", "head2")):
        if bone in B:
            idle.wave(bone, "rotation", (2, 9, 0), 0.5)
            walk.wave(bone, "rotation", (3, 14, 0), 0.5)

    def base_legs(a, T, deep=1.0):
        if legs:
            a.keys("leg_r", "rotation", (0, (0, 0, 0)), (T * .3, (-14 * deep, 0, 4)), (T * .55, (24 * deep, 0, 4)), (T, (0, 0, 0)))
            a.keys("leg_l", "rotation", (0, (0, 0, 0)), (T * .3, (16 * deep, 0, -4)), (T * .55, (-20 * deep, 0, -4)), (T, (0, 0, 0)))
            a.keys("shin_r", "rotation", (0, (0, 0, 0)), (T * .3, (-10 * deep, 0, 0)), (T * .55, (-22 * deep, 0, 0)), (T, (0, 0, 0)))
            a.keys("shin_l", "rotation", (0, (0, 0, 0)), (T * .3, (-20 * deep, 0, 0)), (T * .55, (-6 * deep, 0, 0)), (T, (0, 0, 0)))

    def make(name, kind):
        T = dict(slash=.7, stab=.6, punch=.6, smash=1.0, shoot=1.0, cast=1.1, throw=1.0, leap=1.0, slam=1.2, spin=1.0,
                 charge=1.0, roar=1.4, bite=.6, claw=.7, summon=1.5)[kind] * (1.2 if heavy else 1)
        a = m.anim(name, T)
        K = lambda b, ch, *ks: a.keys(b, ch, *[(t * T, v) for t, v in ks]) if b in B else None
        O = (0, 0, 0)
        hit = .5
        if kind == "slash":
            K("arm_r", "rotation", (0, O), (.32, (155, 0, 18)), (.42, (160, 0, 14)), (.58, (28, -24, -8)), (.7, (18, -28, -10)), (1, O))
            K("forearm_r", "rotation", (0, O), (.35, (25, 0, 0)), (.58, (-18, 0, 0)), (1, O))
            K("torso", "rotation", (0, O), (.35, (10, -28, 0)), (.58, (-20, 30, 0)), (.72, (-16, 26, 0)), (1, O))
            K("arm_l", "rotation", (0, O), (.35, (35, 0, -14)), (.6, (-35, 0, -20)), (1, O))
            base_legs(a, T)
            hit = .56
        elif kind == "claw":
            K("arm_r", "rotation", (0, O), (.2, (130, 0, 50)), (.38, (40, -40, -15)), (.7, (10, 0, 10)), (1, O))
            K("arm_l", "rotation", (0, O), (.4, (130, 0, -50)), (.62, (40, 40, 15)), (.8, (10, 0, -8)), (1, O))
            K("torso", "rotation", (0, O), (.2, (0, -25, 0)), (.38, (-20, 25, 0)), (.62, (-22, -25, 0)), (1, O))
            base_legs(a, T)
            hit = .6
        elif kind == "stab":
            K("arm_r", "rotation", (0, O), (.35, (-45, 0, 12)), (.55, (82, -6, 0)), (.68, (80, -6, 0)), (1, O))
            K("forearm_r", "rotation", (0, O), (.35, (55, 0, 0)), (.55, (-78, 0, 0)), (.68, (-74, 0, 0)), (1, O))
            K("torso", "rotation", (0, O), (.35, (4, -30, 0)), (.55, (-16, 26, 0)), (1, O))
            base_legs(a, T, 1.2)
            hit = .55
        elif kind == "punch":
            K("arm_r", "rotation", (0, O), (.32, (-50, 0, 25)), (.52, (95, -14, 0)), (.65, (92, -14, 0)), (1, O))
            K("forearm_r", "rotation", (0, O), (.32, (70, 0, 0)), (.52, (-22, 0, 0)), (1, O))
            K("torso", "rotation", (0, O), (.32, (6, -30, 0)), (.52, (-18, 34, 0)), (1, O))
            K("arm_l", "rotation", (0, O), (.5, (-25, 0, -12)), (1, O))
            base_legs(a, T, 1.2)
            hit = .52
        elif kind in ("smash", "slam"):
            up = 6 if kind == "slam" else 0
            for s, sx in SIDES:
                K("arm_" + s, "rotation", (0, O), (.38, (168, 0, sx * -6)), (.5, (172, 0, sx * -6)), (.62, (38, 0, sx * -10)), (.78, (32, 0, sx * -10)), (1, O))
                K("forearm_" + s, "rotation", (0, O), (.4, (18, 0, 0)), (.62, (-20, 0, 0)), (1, O))
            K("torso", "rotation", (0, O), (.42, (20, 0, 0)), (.62, (-36, 0, 0)), (.78, (-32, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.42, (-8, 0, 0)), (.62, (20, 0, 0)), (1, O))
            K("hips", "position", (0, O), (.2, (0, -L * .1, 0)), (.45, (0, up, 0)), (.62, (0, -L * .18, 0)), (.78, (0, -L * .14, 0)), (1, O))
            for s, sx in SIDES:
                K("leg_" + s, "rotation", (0, O), (.2, (20, 0, sx * 5)), (.45, (-6, 0, sx * 4)), (.62, (32, 0, sx * 8)), (.78, (28, 0, sx * 8)), (1, O))
                K("shin_" + s, "rotation", (0, O), (.2, (-40, 0, 0)), (.45, (-8, 0, 0)), (.62, (-58, 0, 0)), (.78, (-50, 0, 0)), (1, O))
            hit = .62
        elif kind == "shoot":
            K("arm_l", "rotation", (0, O), (.25, (88, 0, 8)), (.75, (88, 0, 8)), (1, O))
            K("forearm_l", "rotation", (0, O), (.25, (-28, 0, 0)), (.75, (-28, 0, 0)), (1, O))
            K("arm_r", "rotation", (0, O), (.25, (84, 30, 0)), (.55, (72, -34, 0)), (.64, (70, -40, 0)), (1, O))
            K("forearm_r", "rotation", (0, O), (.25, (-10, 0, 0)), (.55, (45, 30, 0)), (.64, (20, 0, 0)), (1, O))
            K("torso", "rotation", (0, O), (.3, (0, -26, 0)), (.62, (2, -26, 0)), (1, O))
            K("head", "rotation", (0, O), (.3, (0, 24, 0)), (.62, (0, 24, 0)), (1, O))
            hit = .62
        elif kind in ("cast", "summon"):
            K("arm_r", "rotation", (0, O), (.35, (150, 0, 12)), (.52, (150, 0, 12)), (.64, (88, 0, 0)), (.8, (85, 0, 0)), (1, O))
            K("arm_l", "rotation", (0, O), (.35, (120, 0, -40) if kind == "summon" else (60, 0, -40)), (.64, (95, 0, -16)), (1, O))
            K("forearm_r", "rotation", (0, O), (.35, (-10, 0, 0)), (.64, (-20, 0, 0)), (1, O))
            K("torso", "rotation", (0, O), (.4, (14, 0, 0)), (.64, (-18, 8, 0)), (1, O))
            K("head", "rotation", (0, O), (.4, (12, 0, 0)), (.64, (-4, 0, 0)), (1, O))
            K("hips", "position", (0, O), (.4, (0, 1.5, 0)), (.64, (0, -1, 0)), (1, O))
            hit = .64
        elif kind == "throw":
            K("arm_r", "rotation", (0, O), (.2, (60, 0, 10)), (.45, (190, 0, 26)), (.6, (70, -20, 0)), (.72, (10, -30, -10)), (1, O))
            K("forearm_r", "rotation", (0, O), (.45, (62, 0, 0)), (.6, (-22, 0, 0)), (1, O))
            K("arm_l", "rotation", (0, O), (.45, (75, 0, -18)), (.65, (-30, 0, -20)), (1, O))
            K("torso", "rotation", (0, O), (.45, (16, -42, 0)), (.62, (-24, 34, 0)), (1, O))
            K("head", "rotation", (0, O), (.45, (-8, 34, 0)), (.62, (10, -20, 0)), (1, O))
            base_legs(a, T, 1.2)
            hit = .6
        elif kind == "leap":
            K("hips", "position", (0, O), (.2, (0, -L * .3, 0)), (.4, (0, 3, 0)), (.65, (0, 2, 0)), (.8, (0, -L * .22, 0)), (1, O))
            K("hips", "rotation", (0, O), (.2, (8, 0, 0)), (.42, (-34, 0, 0)), (.65, (-10, 0, 0)), (.8, (-4, 0, 0)), (1, O))
            K("arm_r", "rotation", (0, O), (.2, (-50, 0, 20)), (.45, (165, 0, 12)), (.62, (165, 0, 10)), (.78, (30, -20, 0)), (1, O))
            K("arm_l", "rotation", (0, O), (.2, (-50, 0, -20)), (.45, (110, 0, -30)), (.78, (10, 0, -20)), (1, O))
            K("torso", "rotation", (0, O), (.2, (-26, 0, 0)), (.45, (12, -16, 0)), (.78, (-28, 22, 0)), (1, O))
            K("head", "rotation", (0, O), (.2, (22, 0, 0)), (.45, (22, 0, 0)), (.78, (16, 0, 0)), (1, O))
            K("leg_r", "rotation", (0, O), (.2, (48, 0, 0)), (.42, (-30, 0, 0)), (.65, (45, 0, 0)), (.8, (40, 0, 0)), (1, O))
            K("leg_l", "rotation", (0, O), (.2, (48, 0, 0)), (.42, (30, 0, 0)), (.65, (10, 0, 0)), (.8, (24, 0, 0)), (1, O))
            K("shin_r", "rotation", (0, O), (.2, (-88, 0, 0)), (.42, (-24, 0, 0)), (.65, (-30, 0, 0)), (.8, (-70, 0, 0)), (1, O))
            K("shin_l", "rotation", (0, O), (.2, (-88, 0, 0)), (.42, (-60, 0, 0)), (.65, (-20, 0, 0)), (.8, (-60, 0, 0)), (1, O))
            hit = .74
        elif kind == "spin":
            K("hips", "rotation", (0, O), (.2, (0, -40, 0)), (.4, (0, 120, 0)), (.6, (0, 400, 0)), (.8, (0, 680, 0)), (1, (0, 720, 0)))
            for s, sx in SIDES:
                K("arm_" + s, "rotation", (0, O), (.22, (0, 0, sx * 84)), (.8, (0, 0, sx * 84)), (1, O))
                K("leg_" + s, "rotation", (0, O), (.3, (6, 0, sx * 12)), (.8, (6, 0, sx * 12)), (1, O))
            hit = .5
        elif kind == "charge":
            K("torso", "rotation", (0, O), (.25, (14, 0, 0)), (.45, (-44, 0, 0)), (.8, (-44, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.25, (-10, 0, 0)), (.45, (14, 0, 0)), (.8, (14, 0, 0)), (1, O))
            for s, sx in SIDES:
                K("arm_" + s, "rotation", (0, O), (.25, (40, 0, sx * 30)), (.45, (-40, 0, sx * 26)), (.8, (-40, 0, sx * 26)), (1, O))
            hit = .6
        elif kind == "roar":
            K("torso", "rotation", (0, O), (.2, (-20, 0, 0)), (.4, (18, 0, 0)), (.75, (16, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.2, (-14, 0, 0)), (.4, (24, 8, 0)), (.58, (24, -8, 0)), (.75, (22, 6, 0)), (1, O))
            for s, sx in SIDES:
                K("arm_" + s, "rotation", (0, O), (.2, (30, 0, 0)), (.4, (20, 0, sx * 62)), (.75, (20, 0, sx * 58)), (1, O))
                K("forearm_" + s, "rotation", (0, O), (.4, (45, 0, 0)), (.75, (45, 0, 0)), (1, O))
            hit = .45
        elif kind == "bite":
            K("torso", "rotation", (0, O), (.35, (12, 0, 0)), (.55, (-38, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.35, (22, 0, 0)), (.55, (4, 0, 0)), (1, O))
            for s, sx in SIDES:
                K("arm_" + s, "rotation", (0, O), (.35, (70, 0, sx * 30)), (.55, (95, 0, sx * 4)), (1, O))
            base_legs(a, T)
            hit = .55
        K("jaw", "rotation", (0, O), (hit * .7, (-24 if kind in ("roar", "bite", "leap", "smash", "slam") else -12, 0, 0)),
          (min(.85, hit + .2), (-6, 0, 0)), (1, O))
        K("cape", "rotation", (0, O), (hit * .8, (-30, 0, 0)), (min(.9, hit + .2), (-55, 0, 0)), (1, O))
        m.info[name] = dict(kind=kind, hit=round(hit * T, 3))

    make("attack", attack)
    make("special", special)
    d = m.anim("death", 0.9)
    O = (0, 0, 0)
    drop = -(L - A["torso"][2] * 0.55 - A["belly"] * 0.3)
    if low in ("legs",):
        d.keys("hips", "rotation", (0, O), (.2, (-12, 0, 0)), (.6, (84, 8, 0)), (.72, (78, 8, 0)), (.9, (86, 8, 0)))
        d.keys("hips", "position", (0, O), (.2, (0, -1, 0)), (.6, (0, drop, 2)), (.9, (0, drop, 2)))
    elif low == "ghost":
        d.keys("hips", "position", (0, O), (.4, (0, 5, 0)), (.9, (0, -4, 0)))
        d.keys("hips", "scale", (0, (1, 1, 1)), (.4, (1.1, 1.1, 1.1)), (.9, (.05, .05, .05)))
        d.keys("hips", "rotation", (0, O), (.9, (0, 300, 0)))
    else:
        d.keys("hips", "rotation", (0, O), (.2, (0, 0, -8)), (.7, (0, 0, 82)), (.9, (0, 0, 86)))
        d.keys("hips", "position", (0, O), (.7, (0, -(L - A["torso"][0] * .45), 0)), (.9, (0, -(L - A["torso"][0] * .45), 0)))
    d.keys("torso", "rotation", (0, O), (.2, (-16, 14, 0)), (.6, (8, 0, 0)), (.9, (3, 0, 0)))
    d.keys("head", "rotation", (0, O), (.25, (-20, 0, 0)), (.65, (14, 20, 0)), (.9, (4, 24, 0)))
    for s, sx in SIDES:
        d.keys("arm_" + s, "rotation", (0, O), (.25, (50, 0, sx * 20)), (.6, (100, 0, sx * 50)), (.9, (8, 0, sx * 66)))
        if legs:
            d.keys("leg_" + s, "rotation", (0, O), (.2, (22, 0, 0)), (.6, (18 if sx > 0 else 4, 0, sx * 8)), (.9, (3, 0, sx * 10)))
            d.keys("shin_" + s, "rotation", (0, O), (.2, (-40, 0, 0)), (.6, (-24 if sx > 0 else -6, 0, 0)), (.9, (-5, 0, 0)))
