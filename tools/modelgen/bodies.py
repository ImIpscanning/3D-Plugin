"""Más cuerpos: bípedos horizontales, peces, tentáculos, flotantes y vehículos; y atajos para decorar."""
import copy
import math

from core import Mat
from creatures import O, _info
from parts import *


# ------------------------------------------------------------------ atajos de colocación
def hd(m, x, dy, dz, w, h, d, mat, b="head"):
    """Cubo en la cabeza: dy desde su base, dz desde su centro."""
    y, z, *_ = m.A["head"]
    m.cbox(b, x, y + dy, z + dz, w, h, d, mat)


def fc(m, x, dy, w, h, mat, d=1.0, b="head"):
    """Cubo pegado a la cara."""
    y, z, _w, _h, dd = m.A["head"]
    m.cbox(b, x, y + dy, z - dd / 2 - d / 2 + 0.35, w, h, d, mat)


def ts(m, x, dy, dz, w, h, d, mat):
    m.cbox("torso", x, m.A["y0"] + dy, dz, w, h, d, mat)


def ch(m, x, dy, w, h, mat, d=1.0, out=0.0):
    """Cubo en el pecho."""
    m.cbox("torso", x, m.A["y0"] + dy, -m.A["torso"][2] / 2 - d / 2 + 0.3 - out, w, h, d, mat)


def arm(m, s, dy, w, h, mat, part="forearm_"):
    """Banda alrededor del brazo; dy hacia abajo desde el codo o el hombro."""
    px, py, _z = m.bones[part + s]["pivot"]
    m.cbox(part + s, px, py - dy - h, 0, w, h, w, mat)


def head_box(m, mat, grow=0.0):
    y, z, w, h, d = m.A["head"]
    m.cbox("head", 0, y, z, w + grow, h, d + grow, mat)


def muzzle(m, w=5.4, h=4, d=5, mat=None, nose_=BLACK, fangs=True, y0=0.22):
    """Hocico con mandíbula para cabezas de animal sobre cuerpo humanoide (después de skull)."""
    y, z, _w, hh, dd = m.A["head"]
    mat = mat or tone(m.A["skin"], 0.16)
    fz = z - dd / 2
    m.cbox("head", 0, y + hh * y0, fz - d / 2 + 0.5, w, h, d + 1, mat)
    if nose_:
        m.cbox("head", 0, y + hh * y0 + h - 1.3, fz - d + 0.2, w * 0.5, 1.6, 1.1, nose_)
    m.cbox("jaw", 0, y + hh * y0 - 1.8, fz - d / 2 + 0.9, w * 0.84, 1.8, d, mat)
    if fangs:
        for sx in (1, -1):
            for i in range(2):
                m.cbox("head", sx * w * 0.38, y + hh * y0 - 1.1, fz - d + 1.3 + i * 1.8, 0.8, 1.4, 0.8, TOOTH)


def man(m, sk, atk, spec, iris=None, brow=None, nz=(1.8, 2, 1.8), er="round", hr=None, style="short", gl=None, face=True, **o):
    """Persona con proporciones de héroe; `gl` da ojos brillantes."""
    kw = dict(leg=13, lw=4.7, torso=(12.5, 13, 7), head=(10, 10, 9.5), arm=14.5, aw=4.5)
    kw.update(o)
    sk = sk if isinstance(sk, Mat) else skin(sk)
    humanoid(m, sk, **kw)
    m._atk = (atk, spec)
    if not face:
        return
    skull(m)
    if gl:
        eyes(m, "glow", gl if isinstance(gl, Mat) else glow(gl))
    else:
        eyes(m, iris=Mat("flat", iris or "#3a7ac9"), brow=brow or hr or tone(sk, -0.4))
    if nz:
        nose(m, nz)
    if er:
        ears(m, er)
    if hr:
        hair(m, hr, style)


def suit(c, trim=None, dark=0.0):
    a = c if isinstance(c, Mat) else cloth(c, trim)
    return dict(chest=a, sleeve=a, pants=tone(a, dark) if dark else a)


def done(m, **k):
    animate(m, *m._atk, **k)


def wag(m, bone, rot, phase=0.0, k=1.5, freq=1):
    """Balanceo en reposo y al andar para huesos sueltos (colas, trompas, antenas)."""
    m.anims["idle"].wave(bone, "rotation", rot, phase)
    m.anims["walk"].wave(bone, "rotation", tuple(v * k for v in rot), phase, freq)


def clone(m, bone, suffix, dx, rot, dz=0.0):
    """Duplica un hueso y sus hijos directos desplazados (cabezas extra)."""
    names = [bone] + [b for b, v in m.bones.items() if v["parent"] == bone]
    for n in names:
        q = copy.deepcopy(m.bones[n])
        q["name"] = n + suffix
        if n != bone:
            q["parent"] = bone + suffix
        q["pivot"] = (q["pivot"][0] + dx, q["pivot"][1], q["pivot"][2] + dz)
        for c in q["cubes"]:
            for k in ("f", "t", "org"):
                c[k] = (c[k][0] + dx, c[k][1], c[k][2] + dz)
        m.bones[q["name"]] = q
    m.bones[bone + suffix]["rot"] = rot


def hat2(m, kind, mat=None, mat2=None):
    y, z, w, h, d = m.A["head"]
    top = y + h
    cb = lambda *a, **k: m.cbox("head", *a, **k)
    if kind == "turban":
        mat = mat or cloth("#efe6d2")
        for i, (a, b) in enumerate(((2.4, 2.4), (3.2, 2.4), (1.6, 2.2), (-2, 1.8))):
            cb(0, top - 2.4 + i * 2, z, w + a, b, d + a, tone(mat, 0.1 * (i % 2)))
        cb(0, top - 0.6, z - d / 2 - 1.9, 2.4, 2.4, 0.9, mat2 or Mat("gem", "#d92b4b"))
    elif kind == "conical":
        mat = mat or Mat("wood", "#c9a45a")
        for i in range(5):
            cb(0, top - 1.6 + i * 1.4, z, w + 9 - i * 4, 1.6, d + 9 - i * 4, tone(mat, 0.06 * (i % 2)))
    elif kind == "jester":
        a, b = mat or cloth("#b32f5a"), mat2 or cloth("#3a4fa8")
        cb(0, top - 2, z, w + 1.2, 3, d + 1.2, a)
        for sx, c in ((1, a), (-1, b)):
            cb(sx * w * 0.32, top + 0.6, z, w * 0.5, 4, d * 0.7, c)
            cb(sx * (w * 0.6 + 1.6), top + 3, z, 5, 2.8, 3, c)
            cb(sx * (w * 0.6 + 4.2), top - 0.4, z, 2.4, 4, 2.4, tone(c, 0.12))
            cb(sx * (w * 0.6 + 4.2), top - 2.4, z, 2.2, 2.2, 2.2, GOLD)
    elif kind == "bubble":
        g = mat or Mat("slime", "#bfe8f7", alpha=90)
        cb(0, y - 1, z, w + 5, h + 5, d + 5, g)
        cb(0, y - 2, z, w + 6, 2.4, d + 6, mat2 or IRON)
    elif kind == "cowboy":
        mat = mat or LEATHER
        cb(0, top - 0.8, z, w + 7, 1, d + 6, mat)
        for sx in (1, -1):
            cb(sx * (w / 2 + 3.4), top - 0.4, z, 1.4, 2.2, d + 4, mat)
            cb(sx * w * 0.22, top, z, w * 0.42, 5, d * 0.86, mat)
        cb(0, top, z, w * 0.4, 4, d * 0.86, tone(mat, -0.1))
        cb(0, top + 0.2, z, w * 0.94, 1.4, d * 0.92, mat2 or DARKLEATHER)
    elif kind == "nemes":
        st = mat or Mat("stripe", "#e9b93a", "#2b5f9c")
        cb(0, top - 1, z + 0.5, w + 2.4, 3, d + 1.8, st)
        for sx in (1, -1):
            cb(sx * (w / 2 + 1.2), y - 4, z + 0.8, 2.6, h + 4, d * 0.75, st)
        cb(0, top, z - d / 2 - 1.2, 1.6, 4.4, 1.4, GOLD)
    elif kind == "hair_bun":
        mat = mat or cloth("#2a2024")
        hair(m, mat, "short")
        cb(0, top + 1.4, z + 1, 5, 4, 5, tone(mat, 0.08))
        for sx in (1, -1):
            cb(sx * 4, top + 2.6, z + 1, 5, 0.8, 0.8, mat2 or GOLD)
    elif kind == "cone":
        for i in range(5):
            cb(0, top - 1 + i * 3, z + i * 0.3, (w + 1) * (1 - i * 0.19), 3.2, (d + 1) * (1 - i * 0.19), tone(mat, 0.05 * (i % 2)))
        if mat2:
            cb(0, top - 1.6, z, w + 2, 2, d + 2, mat2)
    elif kind == "parka":
        f = mat2 or Mat("fur", "#efe9dc")
        hat(m, "hood", mat)
        for sx in (1, -1):
            cb(sx * (w / 2 + 0.8), y - 0.4, z - d / 2 - 0.4, 2, h + 1.6, 2, f)
        cb(0, top, z - d / 2 - 0.4, w + 3.4, 2.2, 2, f)


def held2(m, kind, side="r", mat=None, mat2=None, n=1.0):
    x, y, z, sx = m.A["hand_" + side]
    b = "forearm_" + side
    P = lambda dx, dy, dz, w, h, d, mt: m.box(b, x + dx * n - w * n / 2, y + dy * n - h * n / 2, z + dz * n, w * n, h * n, d * n, mt)
    if kind == "lolly":
        c, e = mat or Mat("stripe", "#e8487a", "#fbeef2"), mat2 or WHITE
        P(0, 0, -12, 1.3, 1.3, 17, e)
        P(0, 0, -21, 2, 7, 10, c)
        P(0, 0, -20, 2, 10, 7, c)
    elif kind == "blaster":
        a, g = mat or Mat("metal", "#8b93a8"), mat2 or glow("#6dff8a")
        P(0, -0.8, -1.6, 1.8, 4, 2.6, DARKIRON)
        P(0, 1.4, -8, 3, 3.4, 11, a)
        P(0, 1.4, -12, 2, 2, 4.4, tone(a, -0.3))
        P(0, 1.4, -13, 2.8, 2.8, 1.2, g)
        P(0, 3.6, -6, 1.4, 1.4, 5, g)
    elif kind == "fan":
        c = mat or cloth("#b32638", "#f2b92c")
        for i in range(5):
            P(0, (i - 2) * 2.6, -9 + abs(i - 2) * 1.1, 0.7, 2.4, 9 - abs(i - 2), tone(c, 0.1 * (i % 2)))
    elif kind == "lute":
        w_ = mat or WOOD
        P(0, 0, -7, 3, 8, 8, w_)
        P(0, 0, -11, 2.6, 5.6, 4.4, w_)
        P(-1.6, 0, -6, 0.6, 3, 3, BLACK)
        P(0, 0, -22, 1.4, 1.8, 13, tone(w_, -0.3))
        P(0, 0, -25, 1.8, 3.4, 3.4, tone(w_, -0.4))
    elif kind == "flail":
        P(0, 0, -7, 1.6, 1.6, 12, DARKWOOD)
        for i in range(3):
            P(0, -0.8 - i * 1.7, -7.6 - i * 0.6, 1.1, 1.6, 1.1, DARKIRON)
        P(0, -8, -11.6, 5.4, 5.4, 5.4, mat or IRON)
        for a in ((8, 1.4, 1.4), (1.4, 8, 1.4), (1.4, 1.4, 8)):
            P(0, -8, -8.9 - a[2] / 2, *a, tone(mat or IRON, 0.3))
    elif kind == "scimitar":
        s = mat or STEEL
        P(0, 0, -2.6, 1.4, 1.4, 6, mat2 or DARKLEATHER)
        P(0, 0, -3.8, 1.8, 5, 1.3, GOLD)
        for i, (dy, hh) in enumerate(((0, 2.6), (0.5, 3.2), (1.6, 3.8), (3.2, 3.2), (5, 2))):
            P(0, dy, -7.4 - i * 3.2, 0.9, hh, 3.8, tone(s, 0.06 * i))
    elif kind == "saw":
        g = mat or IRON
        P(0, 0, -6, 3, 3.6, 9, mat2 or Mat("metal", "#d98a2b"))
        P(0, 0, -16, 1, 9, 9, g)
        for dy, dz in ((5.2, -13), (-5.2, -13), (0, -18), (3.8, -16.6), (-3.8, -16.6)):
            P(0, dy, dz, 0.8, 2, 2, tone(g, 0.3))
    elif kind == "drumstick":
        P(0, 0, -6, 1.6, 1.6, 9, BONE)
        P(0, 0, -13, 5, 5, 8, mat or skin("#a5602f"))
        P(0, 0, -3, 2.4, 2.4, 1.6, BONE)


def side_eyes(m, iris, y=0.55, z=-0.22, sz=1.0, brow=None):
    """Ojos a los lados, para cabezas con hocico ancho."""
    hy, hz, w, h, d = m.A["head"]
    for sx in (1, -1):
        x, yy, zz = sx * w / 2, hy + h * y, hz + d * z
        m.cbox("head", x + sx * 0.1, yy, zz, 0.9, 2.6 * sz, 3 * sz, iris)
        m.cbox("head", x + sx * 0.4, yy + 0.1 * sz, zz - 0.3 * sz, 0.8, 2.3 * sz, 1.1 * sz, BLACK)
        m.cbox("head", x + sx * 0.3, yy + 2.5 * sz, zz, 1.6, 1.1, 4 * sz, brow or tone(m.A["skin"], -0.4))


# ------------------------------------------------------------------ bípedo horizontal: terópodos y aves
def theropod(m, mt, body=(10, 10, 18), leg=14, lw=5, neck=(3, 6), head=(8, 8, 9), snout=(6, 4.4, 7), arms="claw", tail=20,
             under=None, feet=None, beak=None, spikes=None, hm=None, plume=None, attack="bite", special="leap", swing=34,
             wingm=None, legm=None, bands=None):
    bw, bh, bl = body
    under, feet, hm, legm = under or tone(mt, 0.3), feet or tone(mt, -0.2), hm or mt, legm or mt
    y, fz = leg, -bl / 2
    cy = y + bh / 2
    m.bone("body", None, (0, cy, 0))
    m.cbox("body", 0, y, 0, bw, bh, bl, mt)
    m.cbox("body", 0, y - 0.9, 0, bw * 0.72, 1.6, bl * 0.8, under)
    m.cbox("body", 0, y + bh * 0.1, fz - 0.7, bw * 0.8, bh * 0.76, 2.4, under)
    m.cbox("body", 0, y + bh, 0, bw * 0.66, 1.3, bl * 0.72, tone(mt, 0.1))
    m.cbox("body", 0, y + bh * 0.12, bl / 2 + 0.6, bw * 0.8, bh * 0.76, 2.4, mt)
    if bands:
        for i in range(4):
            m.cbox("body", 0, y + bh * 0.3, fz + bl * (0.18 + 0.2 * i), bw + 0.3, bh * 0.73, 1.5, bands)
    if spikes:
        for i in range(5):
            m.cbox("body", 0, y + bh + 0.9, fz + bl * (0.14 + 0.18 * i), 1.3, 3.2 - abs(i - 2) * 0.5, 2, spikes)
    nl, nu = neck
    hw, hh, hdp = head
    ny = y + bh * 0.5
    m.bone("neck", "body", (0, y + bh * 0.72, fz + 2))
    for i in range(3):
        u = (i + 0.5) / 3
        m.cbox("neck", 0, ny + u * nu - 0.6, fz + 1.4 - u * nl, hw * (0.78 - 0.06 * i), nu / 3 + hh * 0.42, hdp * 0.62, tone(mt, 0.05 * i))
    hy, hz = ny + nu + hh * 0.1, fz - nl - hdp * 0.22
    m.bone("head", "neck", (0, hy + hh * 0.3, hz + hdp * 0.35))
    m.A = dict(head=(hy, hz, hw, hh, hdp), skin=hm, leg=leg, torso=body, back=(y + bh, 0), lower="thero", belly=0)
    m.cbox("head", 0, hy + hh * 0.18, hz, hw, hh * 0.82, hdp, hm)
    m.cbox("head", 0, hy + hh * 0.96, hz + 0.5, hw * 0.7, 0.9, hdp * 0.7, tone(hm, 0.14))
    sw, sh, sd = snout
    f2 = hz - hdp / 2
    m.bone("jaw", "head", (0, hy + hh * 0.24, hz))
    if beak:
        m.box("head", -sw / 2, hy + hh * 0.3, f2 - sd * 0.6, sw, sh, sd * 0.6 + 0.6, beak)
        m.box("head", -sw * 0.36, hy + hh * 0.3 - 0.6, f2 - sd, sw * 0.72, sh * 0.8, sd * 0.45, tone(beak, 0.12))
        m.box("jaw", -sw * 0.38, hy + hh * 0.08, f2 - sd * 0.75, sw * 0.76, hh * 0.2, sd * 0.75 + 2, tone(beak, -0.2))
    else:
        m.box("head", -sw / 2, hy + hh * 0.24, f2 - sd, sw, sh, sd + 0.6, tone(hm, 0.08))
        for sx in (1, -1):
            m.cbox("head", sx * sw * 0.3, hy + hh * 0.24 + sh - 0.3, f2 - sd + 1.2, 1.1, 0.8, 1.2, tone(hm, -0.4))
            for i in range(4):
                m.cbox("head", sx * sw * 0.42, hy + hh * 0.24 - 1.2, f2 - sd + 0.8 + i * sd * 0.24, 0.8, 1.6, 0.9, TOOTH)
                m.cbox("jaw", sx * sw * 0.36, hy + hh * 0.2, f2 - sd + 1.7 + i * sd * 0.24, 0.7, 1.2, 0.8, TOOTH)
        m.box("jaw", -sw * 0.45, hy + hh * 0.22 - 2.2, f2 - sd + 0.7, sw * 0.9, 2.2, sd + hdp * 0.6, under)
    for s, sx in SIDES:
        x = sx * (bw / 2 - lw * 0.16)
        lb, sb = "leg_" + s, "shin_" + s
        m.bone(lb, "body", (x, y + bh * 0.35, 1))
        m.cbox(lb, x, leg * 0.48, 1, lw * 1.1, leg * 0.52 + bh * 0.42, lw * 1.5, legm)
        m.bone(sb, lb, (x, leg * 0.52, 1.6))
        m.cbox(sb, x, 1.4, 1.8, lw * 0.72, leg * 0.5, lw * 0.8, feet)
        m.cbox(sb, x, 0, 0.6, lw * 1.05, 1.8, lw * 1.3, feet)
        for i in (-1, 0, 1):
            m.cbox(sb, x + i * lw * 0.36, 0, 1 - lw * 0.95 - (i == 0) * 0.5, lw * 0.26, 1.2, 1.8, TOOTH if not beak else tone(feet, 0.2))
        if arms == "claw":
            ax = sx * bw * 0.46
            m.bone("arm_" + s, "body", (ax, y + bh * 0.4, fz + 2), (18, 0, 0))
            m.cbox("arm_" + s, ax, y - bh * 0.1, fz + 2, lw * 0.5, bh * 0.52, lw * 0.5, mt)
            m.cbox("arm_" + s, ax, y - bh * 0.2, fz + 0.6, lw * 0.46, bh * 0.16, lw * 0.9, tone(mt, 0.08))
            for i in (-1, 1):
                m.cbox("arm_" + s, ax + i * 0.6, y - bh * 0.24, fz + 0.6 - lw * 0.55, 0.6, 1.1, 1.4, TOOTH)
        elif arms == "wing":
            ax, wm = sx * (bw / 2 + 0.6), wingm or tone(mt, -0.12)
            m.bone("arm_" + s, "body", (ax, y + bh * 0.9, fz + 2.5), (0, 0, sx * 4))
            m.cbox("arm_" + s, ax, y + bh * 0.4, fz + bl * 0.34, 1.6, bh * 0.52, bl * 0.5, wm)
            for i in range(4):
                m.cbox("arm_" + s, ax + sx * 0.2, y + bh * (0.06 + 0.07 * i), fz + bl * (0.2 + 0.17 * i), 1.1, bh * 0.62, bl * 0.17, tone(wm, 0.12 * (i % 2)))
    tz, ty = bl / 2, y + bh * 0.56
    m.bone("tail1", "body", (0, ty, tz))
    m.bone("tail2", "tail1", (0, ty, tz + max(3, tail * 0.45)))
    if plume:
        for i in range(5):
            a = i - 2
            m.cbox("tail1", a * bw * 0.17, ty - 1 + (2 - abs(a)) * 0.8, tz + 2.4, bw * 0.17, tail * 0.55, 2.2, tone(plume, 0.12 * (i % 2)))
            m.cbox("tail1", a * bw * 0.22, ty + tail * 0.46 - abs(a), tz + 4.4, bw * 0.17, tail * 0.42, 1.8, tone(plume, -0.1 + 0.16 * (i % 2)))
    else:
        for i, (b, k, l0) in enumerate((("tail1", 0.6, 0), ("tail2", 0.4, 0.45), ("tail2", 0.22, 0.78))):
            m.box(b, -bw * k / 2, ty - bh * k * 0.5, tz + tail * l0 - 0.6, bw * k, bh * k, tail * (0.47 if i == 0 else 0.35) + 0.6, tone(mt, -0.06 * i))
            if spikes:
                m.cbox(b, 0, ty + bh * k * 0.5, tz + tail * (l0 + 0.18), 1.1, 2.4 - i * 0.5, 1.8, spikes)
    heavy = bw > 13
    idle, walk = m.anim("idle", 2.4, True), m.anim("walk", 1.0 if heavy else 0.65, True)
    idle.wave("body", "position", (0, 0.35, 0)).wave("neck", "rotation", (3, 0, 0), 0.2).wave("head", "rotation", (3, 9, 0), 0.4)
    idle.wave("tail1", "rotation", (2, 8, 0), 0.1).wave("tail2", "rotation", (2, 12, 0), 0.9)
    walk.wave("body", "position", (0, 0.06 * leg, 0), 0.1, 2).wave("body", "rotation", (1.5, 4, 3))
    walk.wave("neck", "rotation", (8, 0, 0), 0.3, 2, (-4, 0, 0)).wave("head", "rotation", (-6, -3, 0), 0.32, 2, (4, 0, 0))
    walk.wave("tail1", "rotation", (3, -10, 0)).wave("tail2", "rotation", (0, -14, 0), -0.15)
    for s, sx in SIDES:
        ph = 0 if sx > 0 else 0.5
        walk.wave("leg_" + s, "rotation", (swing, 0, 0), ph).wave("shin_" + s, "rotation", (-swing * 0.8, 0, 0), ph + 0.22, 1, (-swing * 0.7, 0, 0))
        if arms:
            idle.wave("arm_" + s, "rotation", (4, 0, sx * 3), 0.2)
            walk.wave("arm_" + s, "rotation", (8, 0, sx * (10 if arms == "wing" else 3)), ph, 1, (0, 0, sx * (12 if arms == "wing" else 0)))
    m.info["stride"] = 4 * leg * math.sin(math.radians(swing)) * m.scale / 16

    def act(name, kind):
        T = dict(bite=.65, leap=1.0, roar=1.4, breath=1.3, spit=.9, stomp=1.1, charge=1.0, spin=1.0)[kind]
        a = m.anim(name, T)
        K = lambda b, c, *ks: a.keys(b, c, *[(t * T, v) for t, v in ks]) if b in m.bones else None
        hit = .5
        if kind in ("bite", "spit"):
            f = 1 if kind == "bite" else .5
            K("neck", "rotation", (0, O), (.3, (30, 0, 0)), (.5, (-34 * f, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.3, (8, 0, 0)), (.5, (16 * f, 0, 10 * f)), (1, O))
            K("jaw", "rotation", (0, O), (.32, (-42, 0, 0)), (.5, (-2 if f == 1 else -36, 0, 0)), (1, O))
            K("body", "rotation", (0, O), (.3, (10, 0, 0)), (.5, (-12, 0, 0)), (1, O))
            K("body", "position", (0, O), (.3, (0, 0, 2)), (.5, (0, -1, -4)), (1, O))
        elif kind == "leap":
            K("body", "position", (0, O), (.22, (0, -leg * .3, 0)), (.45, (0, 4, 0)), (.65, (0, 2, 0)), (.82, (0, -leg * .2, 0)), (1, O))
            K("body", "rotation", (0, O), (.22, (-14, 0, 0)), (.45, (34, 0, 0)), (.68, (16, 0, 0)), (.82, (-10, 0, 0)), (1, O))
            for s, sx in SIDES:
                K("leg_" + s, "rotation", (0, O), (.22, (40, 0, 0)), (.42, (-34, 0, 0)), (.66, (66, 0, 0)), (.82, (24, 0, 0)), (1, O))
                K("shin_" + s, "rotation", (0, O), (.22, (-80, 0, 0)), (.42, (-20, 0, 0)), (.66, (-24, 0, 0)), (.82, (-60, 0, 0)), (1, O))
                K("arm_" + s, "rotation", (0, O), (.4, (60, 0, sx * (75 if arms == "wing" else 20))), (.72, (-10, 0, sx * 10)), (1, O))
            K("jaw", "rotation", (0, O), (.5, (-40, 0, 0)), (.76, (-2, 0, 0)), (1, O))
            hit = .72
        elif kind in ("roar", "breath"):
            K("neck", "rotation", (0, O), (.25, (-20, 0, 0)), (.45, (22, 0, 0)), (.8, (18, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.25, (-8, 0, 0)), (.45, (6, 12, 0)), (.62, (6, -12, 0)), (.8, (4, 8, 0)), (1, O))
            K("jaw", "rotation", (0, O), (.25, (-6, 0, 0)), (.42, (-46, 0, 0)), (.8, (-42, 0, 0)), (1, O))
            K("tail1", "rotation", (0, O), (.45, (14, 0, 0)), (1, O))
            for s, sx in SIDES:
                K("arm_" + s, "rotation", (0, O), (.42, (20, 0, sx * (80 if arms == "wing" else 26))), (.8, (20, 0, sx * (74 if arms == "wing" else 24))), (1, O))
        elif kind == "stomp":
            K("body", "rotation", (0, O), (.4, (16, 0, 14)), (.6, (-10, 0, -4)), (1, O))
            K("body", "position", (0, O), (.4, (0, 2, 0)), (.6, (0, -2, 0)), (1, O))
            K("leg_l", "rotation", (0, O), (.4, (75, 0, 0)), (.6, (6, 0, 0)), (1, O))
            K("shin_l", "rotation", (0, O), (.4, (-70, 0, 0)), (.6, (-6, 0, 0)), (1, O))
            K("jaw", "rotation", (0, O), (.4, (-34, 0, 0)), (1, O))
            hit = .6
        elif kind == "charge":
            K("neck", "rotation", (0, O), (.25, (-46, 0, 0)), (.72, (-46, 0, 0)), (.84, (16, 0, 0)), (1, O))
            K("body", "rotation", (0, O), (.25, (-10, 0, 0)), (.75, (-14, 0, 0)), (1, O))
            for s, ph in (("r", 0), ("l", .5)):
                K("leg_" + s, "rotation", (0, O), *[(.1 + i * .1, (46 * math.sin(2 * math.pi * (i * .27 + ph)), 0, 0)) for i in range(8)], (1, O))
            hit = .66
        else:
            K("body", "rotation", (0, O), (.2, (0, -40, 0)), (.55, (0, 260, 0)), (.85, (0, 372, 0)), (1, (0, 360, 0)))
            K("tail1", "rotation", (0, O), (.4, (0, -26, 0)), (.8, (0, -18, 0)), (1, O))
            K("tail2", "rotation", (0, O), (.4, (0, -26, 0)), (.8, (0, -18, 0)), (1, O))
        _info(m, name, kind, hit * T)

    act("attack", attack)
    act("special", special)
    d = m.anim("death", .9)
    side = -(cy - bw * .5)
    d.keys("body", "rotation", (0, O), (.2, (14, 0, -10)), (.6, (0, 0, 84)), (.72, (0, 0, 79)), (.9, (0, 0, 87)))
    d.keys("body", "position", (0, O), (.2, (0, 1, 0)), (.6, (0, side, 0)), (.9, (0, side, 0)))
    d.keys("neck", "rotation", (0, O), (.25, (34, 0, 0)), (.7, (-20, 0, 0)), (.9, (-14, 0, 0)))
    d.keys("jaw", "rotation", (0, O), (.25, (-36, 0, 0)), (.9, (-18, 0, 0)))
    for i, s in enumerate("rl"):
        d.keys("leg_" + s, "rotation", (0, O), (.3, (34 - i * 50, 0, 0)), (.9, (20 - i * 34, 0, 0)))
        d.keys("shin_" + s, "rotation", (0, O), (.3, (-44, 0, 0)), (.9, (-24, 0, 0)))


# ------------------------------------------------------------------ animaciones compartidas por lo que flota
def _float_acts(m, up, attack, special, wide=()):
    """Embestir, lanzar, girar... moviendo `body`. `wide`: [(hueso, rotación al atacar)]."""
    def act(name, kind):
        T = dict(ram=.65, bite=.65, cast=1.0, spit=.9, spin=1.0, dive=1.0, breath=1.3, roar=1.3, slam=1.1, summon=1.4, sting=.7, slap=.8, shoot=.9)[kind]
        a = m.anim(name, T)
        K = lambda b, c, *ks: a.keys(b, c, *[(t * T, v) for t, v in ks]) if b in m.bones else None
        U, hit = (1, 1, 1), .52
        if kind in ("ram", "bite", "sting", "slap"):
            K("body", "position", (0, O), (.3, (0, 1.6, 4)), (.52, (0, -1.4, -8)), (1, O))
            K("body", "rotation", (0, O), (.3, (20, 0, 0)), (.52, (-22, 0, 0)), (1, O))
            K("jaw", "rotation", (0, O), (.34, (-42, 0, 0)), (.52, (-2, 0, 0)), (1, O))
        elif kind == "dive":
            K("body", "rotation", (0, O), (.25, (32, 0, 0)), (.45, (-46, 0, 0)), (.7, (-40, 0, 0)), (1, O))
            K("body", "position", (0, O), (.25, (0, 3, 2)), (.64, (0, -min(up * .3, 5), -4)), (1, O))
            K("jaw", "rotation", (0, O), (.45, (-40, 0, 0)), (.66, (-2, 0, 0)), (1, O))
            hit = .64
        elif kind == "spin":
            K("body", "rotation", (0, O), (.2, (0, -40, 0)), (.5, (0, 330, 0)), (.8, (0, 690, 0)), (1, (0, 720, 0)))
            hit = .5
        elif kind == "slam":
            K("body", "position", (0, O), (.4, (0, 9, 0)), (.6, (0, -up * .7, 0)), (.74, (0, -up * .6, 0)), (1, O))
            K("body", "scale", (0, U), (.4, (.92, 1.12, .92)), (.6, (1.22, .74, 1.22)), (1, U))
            hit = .6
        else:
            K("body", "rotation", (0, O), (.35, (22, 0, 0)), (.52, (-14, 0, 0)), (.8, (-8, 0, 0)), (1, O))
            K("body", "scale", (0, U), (.35, (1.1, .92, 1.1)), (.52, (.94, 1.12, .94)), (1, U))
            K("jaw", "rotation", (0, O), (.35, (-8, 0, 0)), (.48, (-44, 0, 0)), (.8, (-40, 0, 0)), (1, O))
        for b, r in wide:
            r = r(kind) if callable(r) else r
            K(b, "rotation", (0, O), (hit * .6, tuple(-v * .6 for v in r)), (hit, r), (1, O))
        _info(m, name, kind, hit * T)
    act("attack", attack)
    act("special", special)


def floating(m, up, head, size=None):
    """Datos comunes de un volador hecho a mano. head=(y, z, w, h, d) para ojos y sombreros."""
    m.A = dict(head=head, skin=None, leg=up, torso=size or head[2:], back=(head[0] + head[3], 0), lower="fly", belly=0)


def hover(m, up, attack="ram", special="cast", bob=1.6, sway=(2, 0, 3), spin=None, flap=(), wide=()):
    """Anima un cuerpo flotante hecho a mano. `spin`: huesos que giran sin parar; `flap`: alas (hueso, grados)."""
    idle, walk = m.anim("idle", 2.0, True), m.anim("walk", 1.0, True)
    idle.wave("body", "position", (0, bob, 0)).wave("body", "rotation", sway, 0.25)
    walk.wave("body", "position", (0, bob, 0)).wave("body", "rotation", sway, 0.25, 1, (-10, 0, 0))
    if "jaw" in m.bones:
        idle.wave("jaw", "rotation", (-6, 0, 0), 0, 2, (-6, 0, 0))
        walk.wave("jaw", "rotation", (-8, 0, 0), 0, 2, (-8, 0, 0))
    for b, k in (spin or {}).items():
        for a in (idle, walk):
            a.fn(b, "rotation", lambda p, k=k: (0, 360 * k * p, 0), abs(k))
    for b, deg in flap:
        idle.wave(b, "rotation", (0, 0, deg), 0, 2)
        walk.wave(b, "rotation", (0, 0, deg * 1.3), 0, 2)
    m.info["stride"] = 2.6
    _float_acts(m, up, attack, special, wide)
    d = m.anim("death", .9)
    d.keys("body", "rotation", (0, O), (.3, (-20, 100, 30)), (.7, (30, 260, 70)), (.9, (20, 280, 84)))
    d.keys("body", "position", (0, O), (.2, (0, 2, 0)), (.75, (0, -up + 1, 0)), (.9, (0, -up + 1, 0)))


# ------------------------------------------------------------------ peces (nadan por el aire)
def fish(m, mt, body=(10, 12, 16), up=18, under=None, snout=(7, 6, 6), tail=16, finm=None, dorsal=6, side=8, attack="bite",
         special="dive", hsize=None, teeth_=True, hm=None):
    bw, bh, bl = body
    under, finm, hm = under or tone(mt, 0.45), finm or tone(mt, -0.2), hm or mt
    cy = up + bh / 2
    m.bone("body", None, (0, cy, 0))
    m.cbox("body", 0, up, 0, bw, bh, bl, mt)
    m.cbox("body", 0, up - 0.8, 0, bw * 0.76, 2, bl * 0.96, under)
    m.cbox("body", 0, up + bh, 0, bw * 0.6, 1.2, bl * 0.8, tone(mt, -0.12))
    for i in range(3):
        if dorsal > i * 1.8:
            m.cbox("body", 0, up + bh + i * dorsal / 3, 0.5 + i * 1.4, 1.2, dorsal / 3 + 0.4, bl * (0.46 - 0.12 * i), finm)
    hw, hh, hdp = hsize or (bw * 0.92, bh * 0.9, 8)
    hy, hz = up + (bh - hh) / 2, -bl / 2 - hdp / 2 + 0.6
    m.bone("head", "body", (0, cy, -bl / 2))
    m.cbox("head", 0, hy, hz, hw, hh, hdp, hm)
    m.A = dict(head=(hy, hz, hw, hh, hdp), skin=hm, leg=up, torso=body, back=(up + bh, 0), lower="fly", belly=0)
    sw, sh, sd = snout
    f = hz - hdp / 2
    m.bone("jaw", "head", (0, hy + hh * 0.3, hz + 1))
    m.box("head", -sw / 2, hy + hh * 0.3, f - sd, sw, sh, sd + 0.6, tone(hm, 0.06))
    m.box("jaw", -sw * 0.44, hy + hh * 0.3 - 2.2, f - sd + 1.2, sw * 0.88, 2.2, sd + 2, under)
    if teeth_:
        for sx in (1, -1):
            for i in range(4):
                m.cbox("head", sx * sw * 0.4, hy + hh * 0.3 - 1.2, f - sd + 0.8 + i * sd * 0.25, 0.8, 1.5, 0.9, TOOTH)
                m.cbox("jaw", sx * sw * 0.35, hy + hh * 0.26, f - sd + 1.9 + i * sd * 0.24, 0.7, 1.2, 0.8, TOOTH)
    for sx in (1, -1):
        for i in range(3):
            m.cbox("body", sx * bw * 0.5, up + bh * 0.25, -bl * 0.36 + i * 1.8, 0.5, bh * 0.42, 0.7, tone(mt, -0.45))
    m.bone("tail1", "body", (0, cy, bl / 2 - 1))
    m.box("tail1", -bw * 0.34, cy - bh * 0.34, bl / 2 - 1, bw * 0.68, bh * 0.68, tail * 0.5 + 1, mt)
    m.box("tail1", -bw * 0.24, cy - bh * 0.4, bl / 2 - 1, bw * 0.48, 1.2, tail * 0.45, under)
    z2 = bl / 2 - 1 + tail * 0.5
    m.bone("tail2", "tail1", (0, cy, z2))
    m.box("tail2", -bw * 0.18, cy - bh * 0.2, z2, bw * 0.36, bh * 0.4, tail * 0.5, mt)
    for i in range(3):
        z = z2 + tail * 0.36 + i * 2
        m.box("tail2", -0.6, cy + i * bh * 0.24, z, 1.2, bh * 0.3, 4.4, tone(finm, 0.06 * i))
        m.box("tail2", -0.6, cy - (i + 1) * bh * 0.2, z, 1.2, bh * 0.24, 4, tone(finm, 0.06 * i))
    for s, sx in SIDES:
        x = sx * bw * 0.45
        m.bone("fin_" + s, "body", (x, up + bh * 0.3, -bl * 0.12), (0, 0, -sx * 18))
        for i in range(3):
            m.cbox("fin_" + s, x + sx * side * (i + 0.5) / 3, up + bh * 0.26, -bl * 0.12 + i * 1.5, side / 3 + 0.3, 0.9, 6.4 - i * 1.4, tone(finm, 0.06 * i))
    idle, walk = m.anim("idle", 1.8, True), m.anim("walk", 0.8, True)
    for a, k in ((idle, .55), (walk, 1)):
        a.wave("body", "position", (0, 1.2, 0), .3).wave("body", "rotation", (0, 7 * k, 0)).wave("head", "rotation", (0, 8 * k, 0), .1)
        a.wave("tail1", "rotation", (0, 20 * k, 0), -.2).wave("tail2", "rotation", (0, 28 * k, 0), -.38).wave("jaw", "rotation", (-5, 0, 0), 0, 1, (-6, 0, 0))
        for s, sx in SIDES:
            a.wave("fin_" + s, "rotation", (0, 0, sx * 14), .2)
    m.info["stride"] = 3.0
    _float_acts(m, up, attack, special, (("tail1", (0, 26, 0)), ("tail2", (0, 34, 0))))
    d = m.anim("death", .9)
    d.keys("body", "rotation", (0, O), (.3, (10, 40, 60)), (.7, (0, 80, 172)), (.9, (0, 84, 180)))
    d.keys("body", "position", (0, O), (.2, (0, 2, 0)), (.75, (0, -up + 1, 0)), (.9, (0, -up + 1, 0)))


# ------------------------------------------------------------------ tentáculos y patas radiales
def radial(m, mt, build, n=8, r=6, up=6, seg=(9, 9, 8), tw=4, bend=(18, -62, 44), tip=None, sucker=None, off=0.5, flying=False,
           attack="slap", special="spin", amp=12, taper=0.25, head=None, center=None):
    """Cuerpo sobre patas en círculo. `build(m)` llena el hueso `body`; `up` es la altura del arranque."""
    m.bone("body", None, (0, center or up, 0))
    build(m)
    hy = head or (up, 0, 10, 10, 10)
    m.A = dict(head=hy, skin=mt, leg=up, torso=hy[2:], back=(hy[0] + hy[3], 0), lower="fly" if flying else "radial", belly=0)
    for i in range(n):
        yaw = 360 * (i + off) / n
        a = math.radians(yaw)
        px, pz, prev = -r * math.sin(a), -r * math.cos(a), "body"
        for k, l in enumerate(seg):
            b = m.bone(f"t{i}_{k}", prev, (px, up, pz), (bend[k], yaw if k == 0 else 0, 0))
            s = tw * (1 - taper * k)
            mk = tip if tip and k == len(seg) - 1 else mt
            m.box(b, px - s / 2, up - s / 2, pz - l, s, s, l + s * 0.35, tone(mk, -0.05 * k))
            if sucker:
                for q in range(2):
                    m.cbox(b, px, up - s / 2 - 0.5, pz - l * (0.28 + 0.42 * q), s * 0.5, 0.8, s * 0.5, sucker)
            prev, pz = b, pz - l
    idle, walk = m.anim("idle", 2.4, True), m.anim("walk", 1.2 if flying else 0.9, True)
    idle.wave("body", "position", (0, 1.4 if flying else 0.5, 0))
    walk.wave("body", "position", (0, 2 if flying else 0.7, 0), 0, 1 if flying else 2).wave("body", "rotation", (0, 0, 2), 0, 1, (-8 if flying else -3, 0, 0))
    for i in range(n):
        for k in range(len(seg)):
            idle.wave(f"t{i}_{k}", "rotation", (amp * .3, amp * .25, 0), i / n * 2 - .15 * k)
            if flying:
                walk.wave(f"t{i}_{k}", "rotation", (amp * 1.2, 0, 0), -.15 * k)
            elif k == 0:
                side = 1 if math.sin(math.radians(360 * (i + off) / n)) < 0 else -1
                walk.wave(f"t{i}_0", "rotation", (0, amp * 1.3 * side, 0), .5 * (i % 2)).wave(f"t{i}_0", "rotation", (amp, 0, 0), .5 * (i % 2) + .25, 1, (amp * .5, 0, 0))
            else:
                walk.wave(f"t{i}_{k}", "rotation", (amp * .7, 0, 0), .5 * (i % 2) + .1 * k)
    m.info["stride"] = 3 if flying else sum(seg) * 1.1 * m.scale / 16
    front = [f"t{i}_0" for i in range(n) if math.cos(math.radians(360 * (i + off) / n)) > .3]
    rest = [f"t{i}_0" for i in range(n) if f"t{i}_0" not in front]
    lift = lambda kind: (-6, 0, 0) if kind != "spin" else (30, 0, 0)
    _float_acts(m, up if flying else 0, attack, special, [(b, lambda k: (-24, 0, 0) if k not in ("spin", "slam") else (34, 0, 0)) for b in front] + [(b, lift) for b in rest])
    if not flying:
        # apoyado en el suelo: el cuerpo no puede bajar del todo
        for an in ("attack", "special"):
            ks = m.anims[an].poses.get(("body", "position"))
            if ks:
                m.anims[an].poses[("body", "position")] = [(t, (x, max(y, -up * .35), z)) for t, (x, y, z) in ks]
    d = m.anim("death", .9)
    d.keys("body", "position", (0, O), (.2, (0, 3, 0)), (.7, (0, -up * .92, 0)), (.9, (0, -up * .92, 0)))
    d.keys("body", "rotation", (0, O), (.3, (0, 60, 8)), (.9, (0, 100, 14)))
    for i in range(n):
        d.keys(f"t{i}_0", "rotation", (0, O), (.25, (40, 0, 0)), (.8, (-bend[0], (-1) ** i * 12, 0)), (.9, (-bend[0], (-1) ** i * 12, 0)))
        for k in range(1, len(seg)):
            d.keys(f"t{i}_{k}", "rotation", (0, O), (.8, (-bend[k] * .9, (-1) ** (i + k) * 14, 0)), (.9, (-bend[k] * .9, (-1) ** (i + k) * 14, 0)))


# ------------------------------------------------------------------ vehículos
def rover(m, mt, build, size=(16, 7, 22), wheel=9, wm=None, hub=GOLD, n=2, attack="shoot", special="charge", y=None):
    """Chasis con ruedas que giran según lo que avanza. `build(m, y)` añade torreta (`head`) y detalles."""
    w, h, l = size
    y = y or wheel * 0.45
    wm = wm or Mat("leather", "#2c2a30")
    m.bone("body", None, (0, y, 0))
    m.cbox("body", 0, y, 0, w, h, l, mt)
    m.cbox("body", 0, y - 1, 0, w * 0.7, 2, l * 0.9, tone(mt, -0.35))
    m.A = dict(head=(y + h, 0, w * .7, 9, w * .7), skin=mt, leg=y, torso=size, back=(y + h, l / 2), lower="rover", belly=0)
    names = []
    for i in range(n):
        z = -l / 2 + l * (i + .5) / n
        for s, sx in SIDES:
            b = m.bone(f"wheel{i}_{s}", "body", (sx * (w / 2 + 1.8), wheel / 2, z))
            x = sx * (w / 2 + 1.8)
            m.cbox(b, x, wheel * .08, z, 3.4, wheel * .84, wheel * .84, wm)
            m.box(b, x - 1.6, wheel * .08, z - wheel * .42, 3.2, wheel * .84, wheel * .84, tone(wm, .1), rot=("x", 45), org=(x, wheel / 2, z))
            m.cbox(b, x + sx * 1, wheel * .32, z, 2, wheel * .36, wheel * .36, hub)
            names.append(b)
    build(m, y + h)
    idle, walk = m.anim("idle", 1.6, True), m.anim("walk", 0.8, True)
    idle.wave("body", "position", (0, .3, 0), 0, 4).wave("body", "rotation", (2.2, 0, 1.6), .1)
    if "head" in m.bones:
        idle.wave("head", "rotation", (3, 11, 0), .2)
    walk.wave("body", "position", (0, .4, 0), 0, 3).wave("body", "rotation", (1, 0, 1.4), 0, 2)
    for b in names:
        walk.fn(b, "rotation", lambda p: (-360 * p, 0, 0), 2)
    m.info["stride"] = math.pi * wheel * m.scale / 16

    def act(name, kind):
        T = dict(shoot=.8, charge=1.0, ram=.7, spin=1.0, slam=1.1, breath=1.3, throw=.9, roar=1.2)[kind]
        a = m.anim(name, T)
        K = lambda b, c, *ks: a.keys(b, c, *[(t * T, v) for t, v in ks]) if b in m.bones else None
        hit = .5
        if kind in ("shoot", "throw", "breath", "roar"):
            K("body", "rotation", (0, O), (.44, (-3, 0, 0)), (.54, (10, 0, 0)), (.7, (-3, 0, 0)), (1, O))
            K("head", "position", (0, O), (.44, O), (.54, (0, 0, 4)), (1, O))
            K("head", "rotation", (0, O), (.3, (6, 0, 0)), (.54, (12, 0, 0)), (1, O))
        elif kind in ("charge", "ram"):
            K("body", "rotation", (0, O), (.2, (-4, 0, 0)), (.35, (14, 0, 0)), (.62, (6, 0, 0)), (.72, (-14, 0, 0)), (1, O))
            K("body", "position", (0, O), (.25, (0, 0, 4)), (.62, (0, 1, -5)), (1, O))
            hit = .62
        elif kind == "spin":
            K("body", "rotation", (0, O), (.2, (0, -30, 0)), (.5, (0, 330, 0)), (.8, (0, 690, 0)), (1, (0, 720, 0)))
        else:
            K("body", "position", (0, O), (.4, (0, 11, 0)), (.6, O), (1, O))
            K("body", "rotation", (0, O), (.4, (18, 0, 0)), (.6, (-4, 0, 0)), (1, O))
            hit = .6
        K("jaw", "rotation", (0, O), (hit * .7, (-34, 0, 0)), (hit, (-6, 0, 0)), (1, O))
        for s, sx in SIDES:
            K("arm_" + s, "rotation", (0, O), (hit * .7, (90, 0, sx * 16)), (hit, (20, 0, 0)), (1, O))
        for b in names:
            K(b, "rotation", (0, O), (1, (-360 if kind in ("charge", "ram") else 0, 0, 0)))
        _info(m, name, kind, hit * T)

    act("attack", attack)
    act("special", special)
    d = m.anim("death", .9)
    d.keys("body", "rotation", (0, O), (.2, (-10, 0, 14)), (.45, (8, 0, -16)), (.9, (4, 0, 24)))
    d.keys("body", "position", (0, O), (.2, (0, 5, 0)), (.5, O), (.9, (0, -1, 0)))
    d.keys("head", "rotation", (0, O), (.3, (30, 40, 20)), (.9, (-24, 70, 30)))
    for i, b in enumerate(names):
        d.keys(b, "rotation", (0, O), (.5, (0, 0, (1 if i % 2 else -1) * -40)), (.9, (0, 0, (1 if i % 2 else -1) * -66)))
