"""Criaturas no humanoides. Todas dejan `m.A['head']` como las humanoides para reutilizar ojos, cuernos y sombreros."""
import math

from core import Mat
from parts import BLACK, BONE, SIDES, TOOTH, WHITE, glow, tone

O = (0, 0, 0)


def _info(m, name, kind, hit):
    m.info[name] = dict(kind=kind, hit=round(hit, 3))


def quadruped(m, fur, body=(11, 11, 22), leg=10, lw=4, neck=(5, 4), head=(9, 8, 9), snout=(5, 4, 6), under=None,
              feet=None, tail="fur", mane=None, shell=None, spikes=None, stripes=None, fat=0, attack="bite",
              special="charge", nose=BLACK, claws=True, head_mat=None, swing=30, snout_mat=None, crocjaw=False):
    bw, bh, bl = body
    under, feet, hm = under or tone(fur, 0.3), feet or tone(fur, -0.25), head_mat or fur
    cy = leg + bh / 2
    m.bone("body", None, (0, cy, 0))
    fz, bz = -bl / 2, bl / 2
    m.box("body", -bw / 2, leg, fz, bw, bh, bl * 0.5, fur)
    m.box("body", -bw * 0.45, leg + bh * 0.05, 0, bw * 0.9, bh * 0.88, bl * 0.5, fur)
    m.box("body", -bw * 0.38 - fat / 2, leg - 1 - fat * 0.3, fz + 2, bw * 0.76 + fat, 2 + fat * 0.4, bl - 5, under)
    m.box("body", -bw * 0.34, leg + bh, fz + 1, bw * 0.68, 1.4, bl * 0.42, tone(fur, 0.12))
    if stripes:
        for i in range(5):
            m.box("body", -bw / 2 - 0.15, leg + bh * (0.25 + 0.1 * (i % 2)), fz + 2.4 + i * bl * 0.18, bw + 0.3, bh * 0.72, 1.4, stripes)
    if mane:
        m.box("body", -bw * 0.56, leg + bh * 0.1, fz - 1, bw * 1.12, bh * 1.08, bl * 0.24, mane)
        for i in range(4):
            m.box("body", -1.2, leg + bh, fz + i * bl * 0.17, 2.4, 3.4 - i * 0.6, bl * 0.15, tone(mane, 0.12 * (i % 2)))
    if spikes:
        for i in range(6):
            s = 3.6 - abs(i - 2) * 0.5
            z = fz + 1 + i * bl * 0.16
            m.box("body", -0.8, leg + bh, z, 1.6, s + 1.2, 2.6, spikes)
            m.box("body", -0.5, leg + bh + s + 1, z + 0.8, 1, 1.4, 1.5, tone(spikes, 0.25))
    if shell:
        m.box("body", -bw * 0.66, leg + bh * 0.45, fz - 0.5, bw * 1.32, bh * 0.5, bl + 1, shell)
        m.box("body", -bw * 0.54, leg + bh * 0.95, fz + 1.6, bw * 1.08, bh * 0.36, bl - 3.2, tone(shell, 0.1))
        m.box("body", -bw * 0.36, leg + bh * 1.3, fz + 4.4, bw * 0.72, bh * 0.22, bl - 8.8, tone(shell, 0.22))
        for i in range(3):
            for sx in (1, -1):
                m.cbox("body", sx * bw * 0.3, leg + bh * 1.28, fz + bl * (0.27 + 0.23 * i), 3, 1.6, 3, tone(shell, -0.35))
    # cuello y cabeza
    nl, nu = neck
    hw, hh, hd = head
    ny = leg + bh * 0.72
    m.bone("neck", "body", (0, ny, fz + 2))
    m.box("neck", -hw * 0.36, ny - hh * 0.4, fz - nl, hw * 0.72, hh * 0.8 + nu * 0.4, nl + 4, mane or fur)
    if nu > 4:
        m.box("neck", -hw * 0.32, ny, fz - nl, hw * 0.64, nu + 1, hd * 0.55, mane or fur)
    hz, hy = fz - nl - hd * 0.28, ny + nu - hh * 0.35
    m.bone("head", "neck", (0, hy + hh * 0.4, hz + hd * 0.4))
    m.A = dict(head=(hy, hz, hw, hh, hd), skin=hm, leg=leg, torso=(bw, bh, bl), back=(leg + bh, 0), lower="quad", belly=0)
    m.cbox("head", 0, hy + hh * 0.18, hz, hw, hh * 0.82, hd, hm)
    m.cbox("head", 0, hy + hh * 0.95, hz + 0.6, hw * 0.7, 1, hd * 0.7, tone(hm, 0.14))
    sw, sh, sd = snout
    fz2 = hz - hd / 2
    sm = snout_mat or tone(hm, 0.16)
    if sd > 0:
        m.box("head", -sw / 2, hy + hh * 0.22, fz2 - sd, sw, sh, sd + 0.6, sm)
        if nose:
            m.box("head", -sw * 0.3, hy + hh * 0.22 + sh - 1.3, fz2 - sd - 0.5, sw * 0.6, 1.6, 1, nose)
    m.bone("jaw", "head", (0, hy + hh * 0.22, hz))
    if sw:
        m.box("jaw", -sw * 0.44, hy + hh * 0.22 - max(1.6, sh * 0.42), fz2 - sd + 0.7, sw * 0.88, max(1.6, sh * 0.42), sd + hd * 0.7, tone(sm, -0.12))
    n = 5 if crocjaw else 2 if sw else 0
    for sx in (1, -1):
        for i in range(n):
            z = fz2 - sd + 0.6 + i * (sd * 0.8 / n if n > 2 else 1.8)
            m.cbox("head", sx * sw * 0.4, hy + hh * 0.22 - 1.1, z + 0.5, 0.7, 1.4, 0.8, TOOTH)
            if n > 2:
                m.cbox("jaw", sx * sw * 0.36, hy + hh * 0.2, z + 1.3, 0.6, 1.1, 0.7, TOOTH)
    # patas
    for n_, sx, z in (("fr", 1, fz + lw * 0.9), ("fl", -1, fz + lw * 0.9), ("br", 1, bz - lw * 0.9), ("bl", -1, bz - lw * 0.9)):
        x = sx * (bw / 2 - lw * 0.38)
        back = n_[0] == "b"
        top = leg + bh * (0.42 if back else 0.3)
        m.bone("leg_" + n_, "body", (x, leg + bh * 0.2, z))
        m.cbox("leg_" + n_, x, leg * 0.46, z, lw * (1.24 if back else 1.05), top - leg * 0.46, lw * (1.5 if back else 1.2), fur)
        m.bone("shin_" + n_, "leg_" + n_, (x, leg * 0.5, z))
        m.cbox("shin_" + n_, x, 1.2, z + (0.5 if back else 0), lw * 0.84, leg * 0.5, lw * 0.84, tone(fur, -0.08))
        m.cbox("shin_" + n_, x, 0, z - lw * 0.18, lw * 1.1, 1.9, lw * 1.36, feet)
        if claws:
            for i in (-1, 0, 1):
                m.cbox("shin_" + n_, x + i * lw * 0.33, 0, z - lw * 0.98, 0.8, 0.9, 1.2, TOOTH)
    # cola
    ty = leg + bh * 0.78
    m.bone("tail1", "body", (0, ty, bz - 0.5), (dict(fur=34, thin=62, croc=5, short=-20, up=-52).get(tail, 20), 0, 0))
    if tail == "croc":
        for i, (w, l) in enumerate(((bw * 0.62, 9), (bw * 0.42, 8))):
            m.box("tail1", -w / 2, ty - bh * 0.62, bz - 1 + i * 8, w, bh * (0.62 - i * 0.14), l + 1, fur)
            m.box("tail1", -0.7, ty - bh * 0.62 + bh * (0.62 - i * 0.14), bz + i * 8, 1.4, 1.8, 6, spikes or tone(fur, -0.3))
        m.bone("tail2", "tail1", (0, ty - bh * 0.3, bz + 14))
        m.box("tail2", -bw * 0.13, ty - bh * 0.5, bz + 14, bw * 0.26, bh * 0.32, 11, fur)
    else:
        tw = dict(fur=3.4, thin=1.5, short=3, up=1.7).get(tail, 3)
        ln = dict(fur=9, thin=8, short=3, up=10).get(tail, 8)
        m.box("tail1", -tw / 2, ty - tw / 2, bz - 1, tw, tw, ln + 1, fur)
        m.bone("tail2", "tail1", (0, ty, bz + ln - 0.5))
        if tail != "short":
            k = 1.25 if tail != "thin" else 2
            m.box("tail2", -tw * k / 2, ty - tw * k / 2, bz + ln - 0.6, tw * k, tw * k, ln * 0.7, mane or tone(fur, -0.2))
            m.box("tail2", -tw * 0.4, ty - tw * 0.4, bz + ln * 1.65, tw * 0.8, tw * 0.8, 2.4, tone(under, 0.1))
    # animación
    heavy = bw > 14
    idle, walk = m.anim("idle", 2.4, True), m.anim("walk", 0.9 if heavy else 0.7, True)
    idle.wave("body", "position", (0, 0.35, 0)).wave("neck", "rotation", (2.5, 0, 0), 0.2).wave("head", "rotation", (2, 5, 0), 0.4)
    idle.wave("tail1", "rotation", (3, 12, 0), 0.1).wave("tail2", "rotation", (3, 14, 0), 0.9).wave("jaw", "rotation", (-3, 0, 0), 0, 2, (-3, 0, 0))
    walk.wave("body", "position", (0, 0.07 * leg, 0), 0.1, 2).wave("body", "rotation", (1.6, 0, 2.2))
    walk.wave("neck", "rotation", (4, 0, 0), 0.35, 2).wave("head", "rotation", (-3, 0, 0), 0.45, 2)
    walk.wave("tail1", "rotation", (4, 14, 0)).wave("tail2", "rotation", (0, 16, 0), -0.18)
    for n_, ph in (("fr", 0), ("bl", 0.04), ("fl", 0.5), ("br", 0.54)):
        walk.wave("leg_" + n_, "rotation", (swing, 0, 0), ph)
        walk.wave("shin_" + n_, "rotation", (-swing * 0.9, 0, 0), ph + 0.22, 1, (-swing * 0.8, 0, 0))
    m.info["stride"] = 4 * leg * math.sin(math.radians(swing)) * m.scale / 16

    def act(name, kind):
        T = dict(bite=.6, gore=.8, charge=1.0, leap=.9, roar=1.4, breath=1.3, slam=1.1, stomp=1.0)[kind]
        a = m.anim(name, T)
        K = lambda b, ch, *ks: a.keys(b, ch, *[(t * T, v) for t, v in ks])
        hit = .5
        if kind == "bite":
            K("neck", "rotation", (0, O), (.3, (24, 0, 0)), (.5, (-20, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.3, (12, 0, 0)), (.5, (8, 0, 14)), (.7, (4, 0, -10)), (1, O))
            K("jaw", "rotation", (0, O), (.32, (-40, 0, 0)), (.5, (-2, 0, 0)), (1, O))
            K("body", "position", (0, O), (.3, (0, -1, 1.6)), (.5, (0, 0.6, -4)), (1, O))
        elif kind == "gore":
            K("neck", "rotation", (0, O), (.35, (-38, 0, 0)), (.55, (30, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.35, (-26, 0, 0)), (.55, (22, 0, 0)), (1, O))
            K("body", "position", (0, O), (.35, (0, -1.5, 2)), (.55, (0, 1, -4)), (1, O))
            K("body", "rotation", (0, O), (.35, (-6, 0, 0)), (.55, (8, 0, 0)), (1, O))
            hit = .55
        elif kind == "charge":
            K("neck", "rotation", (0, O), (.25, (-34, 0, 0)), (.75, (-34, 0, 0)), (.85, (24, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.25, (-16, 0, 0)), (.75, (-16, 0, 0)), (1, O))
            K("body", "rotation", (0, O), (.2, (8, 0, 0)), (.4, (-7, 0, 0)), (.8, (-7, 0, 0)), (1, O))
            for n_, ph in (("fr", 0), ("fl", .15), ("br", .5), ("bl", .65)):
                K("leg_" + n_, "rotation", (0, O), *[(.1 + i * .1, (42 * math.sin(2 * math.pi * (i * .27 + ph)), 0, 0)) for i in range(8)], (1, O))
            hit = .7
        elif kind == "leap":
            K("body", "position", (0, O), (.22, (0, -leg * .35, 0)), (.45, (0, 3, 0)), (.65, (0, 2, 0)), (.82, (0, -leg * .2, 0)), (1, O))
            K("body", "rotation", (0, O), (.22, (-8, 0, 0)), (.42, (24, 0, 0)), (.65, (-14, 0, 0)), (1, O))
            for n_ in ("fr", "fl"):
                K("leg_" + n_, "rotation", (0, O), (.22, (30, 0, 0)), (.45, (75, 0, 0)), (.65, (50, 0, 0)), (.82, (20, 0, 0)), (1, O))
                K("shin_" + n_, "rotation", (0, O), (.22, (-70, 0, 0)), (.45, (-30, 0, 0)), (.82, (-45, 0, 0)), (1, O))
            for n_ in ("br", "bl"):
                K("leg_" + n_, "rotation", (0, O), (.22, (40, 0, 0)), (.45, (-55, 0, 0)), (.65, (-20, 0, 0)), (1, O))
                K("shin_" + n_, "rotation", (0, O), (.22, (-80, 0, 0)), (.45, (-15, 0, 0)), (1, O))
            K("jaw", "rotation", (0, O), (.5, (-38, 0, 0)), (.72, (-2, 0, 0)), (1, O))
            hit = .72
        elif kind in ("roar", "breath"):
            K("neck", "rotation", (0, O), (.25, (30, 0, 0)), (.45, (-8, 0, 0)), (.8, (-6, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.25, (12, 0, 0)), (.45, (10, 10, 0)), (.62, (10, -10, 0)), (.8, (8, 8, 0)), (1, O))
            K("jaw", "rotation", (0, O), (.25, (-8, 0, 0)), (.42, (-42, 0, 0)), (.8, (-40, 0, 0)), (1, O))
            K("body", "rotation", (0, O), (.25, (6, 0, 0)), (.45, (-4, 0, 0)), (1, O))
            hit = .5
        elif kind in ("slam", "stomp"):
            K("body", "rotation", (0, O), (.4, (42, 0, 0)), (.5, (42, 0, 0)), (.64, (-7, 0, 0)), (1, O))
            K("body", "position", (0, O), (.4, (0, bl * .24, 0)), (.5, (0, bl * .24, 0)), (.64, (0, -1.4, 0)), (1, O))
            for n_ in ("fr", "fl"):
                K("leg_" + n_, "rotation", (0, O), (.4, (40, 0, 0)), (.64, (8, 0, 0)), (1, O))
                K("shin_" + n_, "rotation", (0, O), (.4, (-65, 0, 0)), (.64, (-10, 0, 0)), (1, O))
            for n_ in ("br", "bl"):
                K("leg_" + n_, "rotation", (0, O), (.4, (-40, 0, 0)), (.5, (-40, 0, 0)), (.64, (7, 0, 0)), (1, O))
            K("jaw", "rotation", (0, O), (.4, (-34, 0, 0)), (1, O))
            hit = .64
        _info(m, name, kind, hit * T)

    act("attack", attack)
    act("special", special)
    d = m.anim("death", 0.9)
    side = -(cy - bw * 0.45)
    d.keys("body", "rotation", (0, O), (.2, (6, 0, -8)), (.6, (0, 0, 86)), (.72, (0, 0, 80)), (.9, (0, 0, 88)))
    d.keys("body", "position", (0, O), (.2, (0, 1, 0)), (.6, (0, side, 0)), (.9, (0, side, 0)))
    d.keys("neck", "rotation", (0, O), (.25, (26, 0, 0)), (.7, (-14, 0, 0)), (.9, (-8, 0, 0)))
    d.keys("jaw", "rotation", (0, O), (.25, (-34, 0, 0)), (.9, (-14, 0, 0)))
    for i, n_ in enumerate(("fr", "fl", "br", "bl")):
        d.keys("leg_" + n_, "rotation", (0, O), (.3, (30 - i * 14, 0, 0)), (.9, (12 - i * 8, 0, 0)))
        d.keys("shin_" + n_, "rotation", (0, O), (.3, (-40, 0, 0)), (.9, (-18, 0, 0)))


def bug(m, sh, body=(11, 7, 11), abdomen=(13, 10, 15), head=(8, 7, 6), legs=8, reach=11, height=8, claws=None,
        stinger=None, mand=True, accent=None, wings=None, n_eyes=6, eye=None, attack="bite", special="leap", fuzz=None,
        scythes=None, hornm=None):
    bw, bh, bl = body
    accent = accent or tone(sh, 0.35)
    y = height - bh * 0.35
    m.bone("body", None, (0, height, 0))
    m.cbox("body", 0, y, 0, bw, bh, bl, sh)
    m.cbox("body", 0, y + bh, 0.4, bw * 0.7, 1.4, bl * 0.72, accent)
    aw, ah, al = abdomen
    az = bl / 2
    m.bone("abdomen", "body", (0, height, az), (0 if not stinger else 6, 0, 0))
    m.box("abdomen", -aw / 2, y + 0.5, az + 0.6, aw, ah, al, sh)
    m.box("abdomen", -aw * 0.36, y + ah + 0.4, az + 2, aw * 0.72, 1.6, al * 0.76, accent)
    m.box("abdomen", -aw * 0.34, y - 0.5, az + 2, aw * 0.68, 1.2, al * 0.7, tone(sh, -0.3))
    m.box("abdomen", -aw * 0.34, y + ah * 0.2, az + al, aw * 0.68, ah * 0.66, 2, tone(sh, -0.15))
    if fuzz:
        for i in range(6):
            m.cbox("abdomen", (-1) ** i * aw * 0.3, y + ah + 0.4, az + 3 + i * al * 0.13, 1, 2.4, 1, fuzz)
    if wings:
        for s, sx in SIDES:
            m.bone("wing_" + s, "body", (sx * 2, y + bh + 1.2, 0), (6, sx * 14, 0))
            m.box("wing_" + s, sx * 5 - 4, y + bh + 1.4, 1, 8, 0.4, al + 5, wings)
            m.box("wing_" + s, sx * 5 - 0.5, y + bh + 1.5, 1, 1, 0.6, al + 2, tone(wings, -0.4))
    hw, hh, hd = head
    fz = -bl / 2
    hy = height - hh * 0.45
    m.bone("head", "body", (0, height, fz))
    m.A = dict(head=(hy, fz - hd / 2 + 0.6, hw, hh, hd), skin=sh, leg=height, torso=body, back=(y + bh, 0), lower="bug", belly=0)
    m.cbox("head", 0, hy, fz - hd / 2 + 0.6, hw, hh, hd, tone(sh, 0.08))
    ez = fz - hd + 0.4
    eye = eye or glow("#ff3b30", 10)
    for i in range(n_eyes):
        sx, r = (1 if i % 2 else -1), i // 2
        m.cbox("head", sx * (hw * (0.17 + 0.13 * r)), hy + hh * (0.45 + 0.16 * r), ez, 1.7 - r * 0.35, 1.7 - r * 0.35, 0.9, eye)
    if mand:
        m.bone("jaw", "head", (0, hy + 1.4, ez + 1))
        for sx in (1, -1):
            m.cbox("jaw", sx * hw * 0.28, hy - 1.2, ez - 0.6, 1.8, 3, 1.8, accent)
            m.cbox("jaw", sx * hw * 0.2, hy - 2.8, ez - 1.1, 1.1, 2.2, 1.1, TOOTH)
    if hornm:
        for i, s in enumerate((3, 2.6, 2.2, 1.6)):
            m.cbox("head", 0, hy + hh * 0.7 + i * 2.2, ez - 0.4 - i * 1.6, s, 2.8, s, tone(hornm, 0.1 * i))
        for sx in (1, -1):
            m.cbox("head", sx * 1.8, hy + hh * 0.7 + 8.2, ez - 6.4, 1.6, 2, 1.6, tone(hornm, 0.35))
    # patas: muslo hacia arriba y canilla hacia abajo, un hueso por pata
    pairs = legs // 2
    for p in range(pairs):
        z = -bl * 0.36 + p * bl * 0.72 / max(1, pairs - 1)
        yaw = (p - (pairs - 1) / 2) * 24
        for s, sx in SIDES:
            b = m.bone(f"leg{p}_{s}", "body", (sx * bw * 0.45, height, z), (0, -sx * yaw, 0))
            x0 = bw * 0.45
            m.box(b, sx * (x0 + reach * 0.3) - reach * 0.32, height - 1, z - 1, reach * 0.64, 2, 2, sh, rot=("z", sx * 22.5), org=(sx * x0, height, z))
            kx, ky = x0 + reach * 0.57, height + reach * 0.24
            m.cbox(b, sx * kx, ky - 1.3, z, 2.6, 2.6, 2.6, accent)
            m.box(b, sx * (kx + reach * 0.14) - 0.8, ky - (ky + 0.6) * 1.08, z - 0.8, 1.6, (ky + 0.6) * 1.08, 1.6, tone(sh, -0.15),
                  rot=("z", sx * 22.5), org=(sx * kx, ky, z))
    for s, sx in SIDES:
        if claws:
            x = sx * bw * 0.6
            m.bone("arm_" + s, "body", (x, height, fz), (0, -sx * 20, 0))
            m.cbox("arm_" + s, x + sx * 1.4, height - 1.4, fz - 3.5, 3, 3, 8, sh)
            m.bone("claw_" + s, "arm_" + s, (x + sx * 1.4, height, fz - 7), (0, sx * 26, 0))
            cx = x + sx * 1.6
            m.cbox("claw_" + s, cx, height - 2.8, fz - 11, 6.4, 6, 7, claws)
            m.cbox("claw_" + s, cx + sx * 2, height - 1.8, fz - 17, 2.2, 4, 6.4, tone(claws, 0.12))
            m.cbox("claw_" + s, cx - sx * 2, height - 1.4, fz - 16, 1.8, 3.2, 4.6, tone(claws, 0.2))
            m.cbox("claw_" + s, cx + sx * 1.3, height - 1, fz - 20.4, 1.5, 2.2, 1.6, TOOTH)
        if scythes:
            x = sx * bw * 0.6
            m.bone("arm_" + s, "body", (x, height + bh * 0.4, fz), (38, 0, 0))
            m.cbox("arm_" + s, x, height + bh * 0.4 - 1.2, fz - 5, 2.4, 2.4, 11, sh)
            m.bone("claw_" + s, "arm_" + s, (x, height + bh * 0.4, fz - 10), (-60, 0, 0))
            for i in range(4):
                m.cbox("claw_" + s, x, height + bh * 0.4 - 1.6 + i * 0.2, fz - 12.6 - i * 3.2, 1.4 - i * 0.2, 3.4 - i * 0.7, 3.6, tone(scythes, 0.1 * i))
    if stinger:
        prev, py, pz = "abdomen", y + ah * 0.6, az + al
        for i, (l, s, r) in enumerate(((7, 5, 38), (7, 4.2, 42), (6, 3.6, 46))):
            b = m.bone(f"tail{i + 1}", prev, (0, py, pz), (-r, 0, 0))
            m.box(b, -s / 2, py - s / 2, pz - 0.5, s, s, l, sh)
            m.box(b, -s * 0.3, py + s / 2 - 0.2, pz + 1, s * 0.6, 1, l - 2.4, accent)
            prev, pz = b, pz + l - 0.8
        m.box("tail3", -2.6, py - 2.6, pz, 5.2, 5.2, 4.6, tone(sh, 0.15))
        m.box("tail3", -1, py - 1, pz + 4.4, 2, 2, 2.6, stinger)
        m.box("tail3", -0.5, py - 0.7, pz + 6.8, 1, 1.2, 2, tone(stinger, 0.3))
    idle, walk = m.anim("idle", 2.0, True), m.anim("walk", 0.55, True)
    idle.wave("body", "position", (0, 0.5, 0)).wave("abdomen", "rotation", (3, 0, 0), 0.2).wave("head", "rotation", (2, 6, 0), 0.3)
    walk.wave("body", "position", (0, 0.4, 0), 0, 2).wave("body", "rotation", (0, 3, 1.5)).wave("abdomen", "rotation", (3, -5, 0), 0.1)
    if mand:
        idle.wave("jaw", "rotation", (7, 0, 0), 0, 2)
        walk.wave("jaw", "rotation", (9, 0, 0), 0, 2)
    for p in range(pairs):
        for s, sx in SIDES:
            ph = 0.5 * ((p + (sx > 0)) % 2)
            walk.wave(f"leg{p}_{s}", "rotation", (0, 19, 0), ph if sx > 0 else ph + 0.5).wave(f"leg{p}_{s}", "rotation", (0, 0, sx * 11), ph + 0.25, 1, (0, 0, sx * 7))
            idle.wave(f"leg{p}_{s}", "rotation", (0, 1.5, sx * 1.2), 0.13 * p)
    for s, sx in SIDES:
        if claws or scythes:
            idle.wave("arm_" + s, "rotation", (4, sx * 5, 0), 0.2 if sx > 0 else 0.55).wave("claw_" + s, "rotation", (0 if claws else 6, sx * 8, 0), 0.1)
            walk.wave("arm_" + s, "rotation", (6, sx * 6, 0), 0 if sx > 0 else 0.5)
        if wings:
            idle.wave("wing_" + s, "rotation", (0, 0, sx * 5), 0, 1)
            walk.wave("wing_" + s, "rotation", (0, 0, sx * 22), 0, 2, (0, sx * 14, sx * 14))
    if stinger:
        for i in range(3):
            idle.wave(f"tail{i + 1}", "rotation", (4, 5, 0), -0.12 * i)
            walk.wave(f"tail{i + 1}", "rotation", (5, 6, 0), -0.12 * i)
    m.info["stride"] = reach * 1.1 * m.scale / 16

    def act(name, kind):
        T = dict(bite=.6, leap=.9, claw=.7, sting=.8, spit=.9, slash=.7, slam=1.0)[kind]
        a = m.anim(name, T)
        K = lambda b, ch, *ks: a.keys(b, ch, *[(t * T, v) for t, v in ks]) if b in m.bones else None
        hit = .5
        if kind in ("bite", "spit"):
            K("body", "rotation", (0, O), (.32, (14, 0, 0)), (.5, (-10, 0, 0)), (1, O))
            K("body", "position", (0, O), (.32, (0, 1.4, 2)), (.5, (0, 0, -5 if kind == "bite" else -1)), (1, O))
            K("head", "rotation", (0, O), (.32, (24, 0, 0)), (.5, (-12, 0, 0)), (1, O))
            K("jaw", "rotation", (0, O), (.32, (-38, 0, 0)), (.5, (14, 0, 0)), (1, O))
            K("abdomen", "rotation", (0, O), (.4, (18, 0, 0)), (1, O))
        elif kind == "leap":
            K("body", "position", (0, O), (.25, (0, -height * .38, 0)), (.45, (0, 3, 0)), (.7, (0, 1, 0)), (.82, (0, -height * .25, 0)), (1, O))
            K("body", "rotation", (0, O), (.25, (6, 0, 0)), (.45, (22, 0, 0)), (.72, (-14, 0, 0)), (1, O))
            for p in range(pairs):
                for s, sx in SIDES:
                    K(f"leg{p}_{s}", "rotation", (0, O), (.25, (0, 0, sx * 16)), (.48, (0, 0, -sx * 34)), (.82, (0, 0, sx * 12)), (1, O))
            K("jaw", "rotation", (0, O), (.5, (-36, 0, 0)), (.75, (12, 0, 0)), (1, O))
            hit = .74
        elif kind in ("claw", "slash"):
            for s, sx in SIDES:
                o = 0 if sx > 0 else .1
                K("arm_" + s, "rotation", (0, O), (.3 + o, (34 if claws else 60, -sx * 30, 0)), (.5 + o, (-14 if claws else -30, sx * 24, 0)), (1, O))
                K("claw_" + s, "rotation", (0, O), (.3 + o, (0, -sx * 20, 0)), (.5 + o, (0 if claws else 40, sx * 24, 0)), (1, O))
            K("body", "position", (0, O), (.3, (0, 1, 2)), (.55, (0, 0, -4)), (1, O))
            hit = .56
        elif kind == "sting":
            K("tail1", "rotation", (0, O), (.32, (26, 0, 0)), (.52, (-34, 0, 0)), (.62, (-34, 0, 0)), (1, O))
            K("tail2", "rotation", (0, O), (.32, (24, 0, 0)), (.52, (-24, 0, 0)), (.62, (-24, 0, 0)), (1, O))
            K("tail3", "rotation", (0, O), (.32, (16, 0, 0)), (.52, (24, 0, 0)), (.62, (24, 0, 0)), (1, O))
            K("body", "rotation", (0, O), (.32, (8, 0, 0)), (.52, (-12, 0, 0)), (1, O))
            hit = .52
        elif kind == "slam":
            K("body", "rotation", (0, O), (.4, (32, 0, 0)), (.6, (-8, 0, 0)), (1, O))
            K("body", "position", (0, O), (.4, (0, 5, 2)), (.6, (0, -height * .3, 0)), (1, O))
            for s, sx in SIDES:
                K(f"leg0_{s}", "rotation", (0, O), (.4, (0, sx * 26, sx * 48)), (.6, (0, 0, -sx * 8)), (1, O))
            hit = .6
        _info(m, name, kind, hit * T)

    act("attack", attack)
    act("special", special)
    d = m.anim("death", 0.9)
    d.keys("body", "position", (0, O), (.25, (0, 5, 0)), (.6, (0, -height + bh * .75, 0)), (.9, (0, -height + bh * .75, 0)))
    d.keys("body", "rotation", (0, O), (.25, (0, 0, 40)), (.6, (0, 0, 176)), (.9, (0, 0, 180)))
    for p in range(pairs):
        for s, sx in SIDES:
            d.keys(f"leg{p}_{s}", "rotation", (0, O), (.3, (0, 0, -sx * 20)), (.6, (0, 0, sx * 10)), (.9, (0, 0, -sx * 48)))


def flyer(m, mt, body=(8, 8, 11), head=(8, 7, 7), wings="bat", span=16, chord=11, wmat=None, wbone=None, snout=(4, 3, 4),
          neck=2, legs=True, tail="long", under=None, up=24, beak=None, spikes=None, attack="bite", special="dive",
          flap=1.0, stripes=None, stinger=None, chest=None):
    """Volador: el cuerpo queda a `up` unidades del suelo."""
    bw, bh, bl = body
    under, wmat, wbone = under or tone(mt, 0.32), wmat or tone(mt, -0.12), wbone or tone(mt, -0.35)
    y = up
    m.bone("body", None, (0, y + bh / 2, 0))
    m.cbox("body", 0, y, 0, bw, bh, bl, mt)
    m.cbox("body", 0, y - 0.7, 0, bw * 0.74, 1.5, bl * 0.86, under)
    m.cbox("body", 0, y + bh * 0.12, -bl / 2 - 0.3, bw * 0.8, bh * 0.76, 1.4, chest or under)
    m.cbox("body", 0, y + bh * 0.08, bl / 2 + 0.6, bw * 0.76, bh * 0.74, 2.4, tone(mt, -0.1))
    if stripes:
        for i in range(3):
            m.cbox("body", 0, y - 0.2, -bl * 0.28 + i * bl * 0.28, bw + 0.4, bh + 0.4, bl * 0.13, stripes)
    if spikes:
        for i in range(4):
            m.cbox("body", 0, y + bh, -bl * 0.36 + i * bl * 0.24, 1.3, 3 - 0.3 * i, 2, spikes)
    hw, hh, hd = head
    hy, hz = y + bh * 0.42 + neck, -bl / 2 - neck * 0.8 - hd * 0.36
    m.bone("head", "body", (0, y + bh * 0.6, -bl / 2))
    if neck > 2:
        m.cbox("head", 0, y + bh * 0.42, -bl / 2 - neck * 0.35, hw * 0.55, neck + hh * 0.5, neck + 2, mt)
    m.A = dict(head=(hy, hz, hw, hh, hd), skin=mt, leg=up, torso=body, back=(y + bh, 0), lower="fly", belly=0)
    m.cbox("head", 0, hy, hz, hw, hh, hd, mt)
    m.cbox("head", 0, hy + hh, hz + 0.4, hw * 0.7, 0.9, hd * 0.72, tone(mt, 0.14))
    fz = hz - hd / 2
    sw, sh, sd = snout
    m.bone("jaw", "head", (0, hy + hh * 0.3, hz))
    if beak:
        m.box("head", -sw / 2, hy + hh * 0.3, fz - sd, sw, sh, sd + 0.6, beak)
        m.box("head", -sw * 0.3, hy + hh * 0.3 - 1.2, fz - sd - 0.7, sw * 0.6, sh * 0.9, 1.4, tone(beak, 0.2))
        m.box("jaw", -sw * 0.36, hy + hh * 0.1, fz - sd * 0.7, sw * 0.72, 1.6, sd * 0.7 + 2, tone(beak, -0.2))
    elif sd > 0:
        m.box("head", -sw / 2, hy + hh * 0.24, fz - sd, sw, sh, sd + 0.6, tone(mt, 0.12))
        for sx in (1, -1):
            m.cbox("head", sx * sw * 0.28, hy + hh * 0.24 + sh - 0.2, fz - sd + 1, 1, 0.8, 1, tone(mt, -0.4))
            m.cbox("head", sx * sw * 0.36, hy + hh * 0.24 - 1.1, fz - sd + 0.8, 0.7, 1.3, 0.7, TOOTH)
        m.box("jaw", -sw * 0.42, hy + hh * 0.02, fz - sd + 0.7, sw * 0.84, 1.8, sd + hd * 0.5, under)
    for s, sx in SIDES:
        wy = y + bh * 0.82
        m.bone("wing_" + s, "body", (sx * bw * 0.42, wy, 0))
        m.bone("wing2_" + s, "wing_" + s, (sx * (bw * 0.42 + span * 0.5), wy, 0))
        x0 = bw * 0.42
        for part, b in enumerate(("wing_" + s, "wing2_" + s)):
            xa = x0 + part * span * 0.5
            half = span * (0.5 if part == 0 else 0.62)
            mx = sx * (xa + half / 2)
            if wings in ("bat", "dragon"):
                m.cbox(b, mx, wy - 0.7, -chord * 0.42, half + 0.4, 1.6, 1.6, wbone)
                n = 3
                for i in range(n):
                    u = (i + 0.5) / n
                    c = chord * (1 - (0.0 if part == 0 else 0.55) * u) * (1.0 if i % 2 else 0.9)
                    m.box(b, sx * (xa + half * u) - half / n / 2, wy - 0.2, -chord * 0.38, half / n, 0.5, c, tone(wmat, 0.1 * (i % 2)))
                m.cbox(b, sx * (xa + half * 0.98), wy - 0.5, 0, 0.9, 1, chord * (0.85 if part == 0 else 0.5), wbone)
                if part == 0:
                    m.cbox(b, sx * (xa + half), wy + 0.4, -chord * 0.46, 1, 1.4, 2.4, TOOTH)
            elif wings == "feather":
                m.cbox(b, mx, wy - 0.9, -chord * 0.28, half + 0.4, 2, chord * 0.4, wmat)
                for i in range(4):
                    u = (i + 0.5) / 4
                    m.box(b, sx * (xa + half * u) - half / 8, wy - 0.4 - 0.12 * (i % 2), -chord * 0.1, half / 4, 0.7,
                          chord * (0.7 + 0.16 * (i % 2) + part * 0.1), tone(wbone if i % 2 else wmat, 0.08 * part))
            elif wings == "insect":
                m.cbox(b, mx, wy + 0.3, -chord * 0.1 + part, half + 0.3, 0.35, chord * (0.55 + 0.16 * (1 - part)), wmat)
                m.cbox(b, mx, wy + 0.4, -chord * 0.38 + part, half + 0.3, 0.6, 0.7, wbone)
    if legs:
        for s, sx in SIDES:
            m.bone("leg_" + s, "body", (sx * bw * 0.28, y + 1, bl * 0.2), (-25, 0, 0))
            m.cbox("leg_" + s, sx * bw * 0.28, y - 4, bl * 0.2, 2.2, 5, 2.4, mt)
            m.cbox("leg_" + s, sx * bw * 0.28, y - 5.6, bl * 0.2 - 0.7, 2.6, 1.8, 3.4, beak or wbone)
            for i in (-1, 1):
                m.cbox("leg_" + s, sx * bw * 0.28 + i * 0.8, y - 6.2, bl * 0.2 - 2.3, 0.8, 1.2, 1.2, TOOTH)
    tz, ty = bl / 2 + 1.6, y + bh * 0.42
    m.bone("tail1", "body", (0, ty, tz - 0.6))
    m.bone("tail2", "tail1", (0, ty, tz + 7))
    if tail == "long":
        m.box("tail1", -bw * 0.2, ty - bw * 0.2, tz - 0.6, bw * 0.4, bw * 0.4, 8, mt)
        m.box("tail2", -bw * 0.13, ty - bw * 0.13, tz + 7, bw * 0.26, bw * 0.26, 8, mt)
        m.box("tail2", -bw * 0.34, ty - 0.4, tz + 14, bw * 0.68, 0.9, 4, spikes or wmat)
    elif tail == "fan":
        for i in (-1, 0, 1):
            m.box("tail1", i * 2.4 - 1.2, ty - 0.4 + 0.1 * abs(i), tz - 0.6, 2.4, 0.8, 9 - abs(i) * 1.6, tone(wmat, 0.1 * abs(i)))
    elif tail == "plume":
        for i in (-1, 0, 1):
            m.box("tail1", i * 2.4 - 0.9, ty - 0.4, tz - 0.6, 1.8, 0.8, 9, wmat)
            m.box("tail2", i * 3.2 - 1, ty - 0.4, tz + 7, 2, 0.8, 9 - abs(i) * 2, tone(wmat, 0.2))
            m.box("tail2", i * 3.2 - 1.5, ty - 0.5, tz + 15 - abs(i) * 2, 3, 1.1, 2.6, stripes or tone(wmat, 0.5))
    elif tail == "abdomen":
        m.box("tail1", -bw * 0.46, ty - bw * 0.46, tz - 1, bw * 0.92, bw * 0.92, 7, mt)
        m.box("tail1", -bw * 0.49, ty - bw * 0.49, tz + 1.4, bw * 0.98, bw * 0.98, 1.8, stripes or BLACK)
        m.box("tail2", -bw * 0.34, ty - bw * 0.36, tz + 5.6, bw * 0.68, bw * 0.68, 4.4, stripes or mt)
        m.box("tail2", -0.6, ty - 0.6, tz + 9.8, 1.2, 1.2, 4, stinger or TOOTH)
    idle, walk = m.anim("idle", 1.0 / flap, True), m.anim("walk", 0.7 / flap, True)
    amp = 34 if wings != "insect" else 40
    for a, k, lean in ((idle, 0.85, 8), (walk, 1.1, -6)):
        a.wave("body", "position", (0, 1.6 if flap < 2 else 0.4, 0), 0.55).wave("body", "rotation", (3, 0, 0), 0.2, 1, (lean, 0, 0))
        a.wave("head", "rotation", (3, 0, 0), 0.6, 1, (-lean * 0.7, 0, 0))
        a.wave("tail1", "rotation", (9, 0, 0), 0.4).wave("tail2", "rotation", (12, 0, 0), 0.2)
        for s, sx in SIDES:
            a.wave("wing_" + s, "rotation", (0, 0, sx * amp * k), 0, 1, (0, 0, sx * 10))
            a.wave("wing2_" + s, "rotation", (0, 0, sx * amp * 0.8 * k), -0.2, 1, (0, 0, -sx * 6))
            if legs:
                a.wave("leg_" + s, "rotation", (6, 0, 0), 0.3, 1, (-8 + lean, 0, 0))
    m.info["stride"] = 3.2 / flap

    def act(name, kind):
        T = dict(bite=.6, dive=1.0, breath=1.2, sting=.7, cast=1.1, screech=1.2)[kind]
        a = m.anim(name, T)
        K = lambda b, ch, *ks: a.keys(b, ch, *[(t * T, v) for t, v in ks]) if b in m.bones else None
        hit = .52
        if kind == "bite":
            K("body", "position", (0, O), (.3, (0, 2, 3)), (.52, (0, -2, -7)), (1, O))
            K("body", "rotation", (0, O), (.3, (24, 0, 0)), (.52, (-22, 0, 0)), (1, O))
            K("jaw", "rotation", (0, O), (.34, (-40, 0, 0)), (.52, (0, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.3, (14, 0, 0)), (.52, (-12, 0, 0)), (1, O))
        elif kind == "dive":
            K("body", "rotation", (0, O), (.25, (34, 0, 0)), (.45, (-52, 0, 0)), (.7, (-46, 0, 0)), (1, O))
            for s, sx in SIDES:
                K("wing_" + s, "rotation", (0, O), (.25, (0, 0, sx * 52)), (.45, (0, -sx * 48, sx * 12)), (.7, (0, -sx * 48, sx * 12)), (1, O))
                K("wing2_" + s, "rotation", (0, O), (.45, (0, -sx * 34, 0)), (.7, (0, -sx * 34, 0)), (1, O))
                K("leg_" + s, "rotation", (0, O), (.45, (10, 0, 0)), (.62, (80, 0, 0)), (1, O))
            hit = .64
        elif kind == "sting":
            K("body", "rotation", (0, O), (.3, (-16, 0, 0)), (.55, (62, 0, 0)), (.66, (60, 0, 0)), (1, O))
            K("tail1", "rotation", (0, O), (.55, (34, 0, 0)), (1, O))
            K("tail2", "rotation", (0, O), (.55, (26, 0, 0)), (1, O))
            K("body", "position", (0, O), (.3, (0, 2, 3)), (.55, (0, -1, -6)), (1, O))
            hit = .55
        else:
            K("body", "rotation", (0, O), (.35, (28, 0, 0)), (.5, (-10, 0, 0)), (.8, (-8, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.35, (22, 0, 0)), (.5, (-8, 8, 0)), (.65, (-8, -8, 0)), (.8, (-6, 5, 0)), (1, O))
            K("jaw", "rotation", (0, O), (.35, (-8, 0, 0)), (.48, (-46, 0, 0)), (.8, (-42, 0, 0)), (1, O))
            hit = .52
        _info(m, name, kind, hit * T)

    act("attack", attack)
    act("special", special)
    d = m.anim("death", 0.9)
    d.keys("body", "rotation", (0, O), (.3, (-30, 90, 30)), (.7, (-10, 250, 140)), (.9, (0, 270, 176)))
    d.keys("body", "position", (0, O), (.2, (0, 2, 0)), (.75, (0, -up + 1, 0)), (.9, (0, -up + 1, 0)))
    for s, sx in SIDES:
        d.keys("wing_" + s, "rotation", (0, O), (.3, (0, 0, sx * 60)), (.9, (0, 0, -sx * 12)))
        d.keys("wing2_" + s, "rotation", (0, O), (.3, (0, 0, sx * 40)), (.9, (0, 0, -sx * 10)))


def blob(m, outer, core, size=(16, 14, 16), eye=None, mouth=True, top=None, arms=None, style="slime", attack="bite",
         special="slam", feet=None):
    """Cuerpos blandos: slimes, setas, cubos. `top` recibe (m, bone, y) para decorar la parte de arriba."""
    w, h, d = size
    m.bone("body", None, (0, 0, 0))
    m.bone("head", "body", (0, h * 0.5, 0))
    if style == "slime":
        m.cbox("body", 0, 2.4, 0, w * 0.62, h * 0.66, d * 0.62, core)
        m.cbox("body", 0, 0, 0, w * 1.12, h * 0.3, d * 1.12, outer)
        m.cbox("body", 0, h * 0.28, 0, w, h * 0.5, d, outer)
        m.cbox("body", 0, h * 0.76, 0, w * 0.84, h * 0.24, d * 0.84, outer)
    else:
        m.cbox("body", 0, 1.4 if feet else 0, 0, w * 0.94, h * 0.4, d * 0.94, core)
        m.cbox("body", 0, h * 0.24, 0, w, h * 0.56, d, core)
        m.cbox("body", 0, h * 0.78, 0, w * 0.86, h * 0.22, d * 0.86, core)
    fz = -d / 2
    eye = eye or WHITE
    m.A = dict(head=(h * 0.2, 0, w, h * 0.8, d), skin=core, leg=2, torso=(w, h, d), back=(h, d / 2), lower="blob", belly=0)
    for sx in (1, -1):
        m.cbox("body", sx * w * 0.23, h * 0.46, fz - 0.3, w * 0.2, h * 0.2, 1, eye)
        m.cbox("body", sx * w * 0.21, h * 0.48, fz - 0.7, w * 0.1, h * 0.13, 0.7, BLACK)
        m.cbox("body", sx * w * 0.25, h * 0.58, fz - 0.95, w * 0.05, h * 0.05, 0.5, WHITE)
    if mouth:
        m.bone("jaw", "body", (0, h * 0.26, fz + 1))
        m.cbox("body", 0, h * 0.2, fz - 0.25, w * 0.4, h * 0.16, 0.8, BLACK)
        m.cbox("jaw", 0, h * 0.16, fz - 0.4, w * 0.44, h * 0.09, 1.4, tone(core, -0.15))
        for i in range(3):
            m.cbox("jaw", (i - 1) * w * 0.12, h * 0.24, fz - 0.5, 1, 1.3, 0.8, TOOTH)
            m.cbox("body", (i - 1) * w * 0.12 + 0.9, h * 0.3, fz - 0.5, 0.9, 1.2, 0.8, TOOTH)
    if feet:
        for s, sx in SIDES:
            m.bone("foot_" + s, "body", (sx * w * 0.26, 2, 0))
            m.cbox("foot_" + s, sx * w * 0.26, 0, -1, w * 0.3, 2.6, d * 0.44, feet)
    if arms:
        for s, sx in SIDES:
            m.bone("arm_" + s, "body", (sx * w * 0.5, h * 0.46, 0), (0, 0, sx * 24))
            m.cbox("arm_" + s, sx * (w * 0.5 + 1.2), h * 0.46 - 6, 0, 2.8, 6.6, 2.8, arms)
            m.cbox("arm_" + s, sx * (w * 0.5 + 1.2), h * 0.46 - 8.4, -0.2, 3.8, 3, 3.8, tone(arms, 0.2))
    if top:
        top(m, "body", h)
    idle, walk = m.anim("idle", 1.6, True), m.anim("walk", 0.75, True)
    q = 1 if style == "slime" else 0.45
    idle.fn("body", "scale", lambda p: (0.045 * q * math.sin(6.283 * p), -0.06 * q * math.sin(6.283 * p), 0.045 * q * math.sin(6.283 * p)))

    def hop(p):
        return (max(0, math.sin(math.pi * (p - 0.2) / 0.6)) if 0.2 < p < 0.8 else 0)

    walk.fn("body", "position", lambda p: (0, 7 * hop(p), 0), 2)
    walk.fn("body", "scale", lambda p: tuple(q * v for v in ((-0.12, 0.22, -0.12) if 0.25 <= p <= 0.75 else (0.2, -0.26, 0.2))), 2)
    walk.fn("body", "rotation", lambda p: (-9 * math.sin(6.283 * p) * (p < 0.9), 0, 0), 2)
    for s, sx in SIDES:
        if arms:
            idle.wave("arm_" + s, "rotation", (0, 0, sx * 9), 0.1)
            walk.wave("arm_" + s, "rotation", (0, 0, sx * 34), 0.8, 1, (0, 0, sx * 30))
        if feet:
            walk.wave("foot_" + s, "rotation", (28, 0, 0), 0.3)
    if mouth:
        idle.wave("jaw", "rotation", (-5, 0, 0), 0, 1, (-5, 0, 0))
    m.info["stride"] = 1.5 * m.scale

    def act(name, kind):
        T = dict(bite=.6, slam=1.1, spit=.9, spin=1.0, cast=1.0)[kind]
        a = m.anim(name, T)
        K = lambda b, ch, *ks: a.keys(b, ch, *[(t * T, v) for t, v in ks]) if b in m.bones else None
        U = (1, 1, 1)
        hit = .52
        if kind == "bite":
            K("body", "position", (0, O), (.3, (0, 0, 3)), (.52, (0, 3, -8)), (.75, (0, 0, -2)), (1, O))
            K("body", "rotation", (0, O), (.3, (22, 0, 0)), (.52, (-30, 0, 0)), (1, O))
            K("body", "scale", (0, U), (.3, (1.1, .86, 1.1)), (.52, (.92, 1.12, .96)), (1, U))
            K("jaw", "position", (0, O), (.35, (0, -2, 0)), (.52, O), (1, O))
        elif kind == "slam":
            K("body", "scale", (0, U), (.22, (1.22, .62, 1.22)), (.42, (.82, 1.28, .82)), (.62, (1.4, .5, 1.4)), (.78, (.94, 1.12, .94)), (1, U))
            K("body", "position", (0, O), (.22, O), (.45, (0, 16, 0)), (.62, O), (1, O))
            hit = .62
        elif kind == "spin":
            K("body", "rotation", (0, O), (.2, (0, -30, 0)), (.5, (0, 330, 0)), (.8, (0, 690, 0)), (1, (0, 720, 0)))
            K("body", "scale", (0, U), (.4, (1.14, .9, 1.14)), (1, U))
        else:
            K("body", "scale", (0, U), (.35, (1.22, .8, 1.22)), (.52, (.86, 1.2, .86)), (1, U))
            K("body", "rotation", (0, O), (.35, (22, 0, 0)), (.52, (-18, 0, 0)), (1, O))
            K("jaw", "position", (0, O), (.4, (0, -2.4, 0)), (.7, (0, -2, 0)), (1, O))
        for s, sx in SIDES:
            K("arm_" + s, "rotation", (0, O), (.35, (0, 0, sx * 100)), (hit, (50, 0, sx * 10)), (1, O))
        _info(m, name, kind, hit * T)

    act("attack", attack)
    act("special", special)
    dth = m.anim("death", 0.9)
    dth.keys("body", "scale", (0, (1, 1, 1)), (.2, (.8, 1.3, .8)), (.6, (1.6, .22, 1.6)), (.9, (1.8, .06, 1.8)))


def serpent(m, mt, segs=7, w=8, l=8, under=None, head=(9, 6, 10), hood=None, rise=2, legs=False, mand=False, spikes=None,
            attack="bite", special="spit", fin=None, taper=0.6):
    """Serpiente o ciempiés: cadena de segmentos con la parte delantera levantada."""
    under = under or tone(mt, 0.35)
    hy0 = w * 0.36
    m.bone("body", None, (0, hy0, 0))
    m.cbox("body", 0, 0.6, 0, w, w * 0.8, l + 1, mt)
    m.cbox("body", 0, 0, 0, w * 0.72, 1.4, l, under)
    prev, y, z = "body", hy0, -l / 2
    for i in range(rise):
        b = m.bone(f"neck{i + 1}", prev, (0, y, z), ((46, 0, 0) if i == 0 else (6, 0, 0)))
        s = w * (0.94 - 0.06 * i)
        m.box(b, -s / 2, y - s * 0.4, z - l, s, s * 0.8, l + 1.4, mt)
        m.box(b, -s * 0.36, y - s * 0.4 - 0.6, z - l, s * 0.72, 1.2, l, under)
        if hood and i == rise - 1:
            m.box(b, -s * 1.15, y - s * 0.12, z - l + 0.5, s * 2.3, s * 0.32, l - 1, hood)
            m.box(b, -s * 0.85, y - s * 0.14, z - l - 1.4, s * 1.7, s * 0.3, l + 2.4, tone(hood, 0.15))
        if fin:
            m.box(b, -0.5, y + s * 0.38, z - l + 0.6, 1, 3.6, l - 1, fin)
        prev, z = b, z - l
    hw, hh, hd = head
    m.bone("head", prev, (0, y, z), (-46 - 6 * (rise - 1), 0, 0) if rise else O)
    m.A = dict(head=(y - hh * 0.4, z - hd / 2 + 1, hw, hh, hd), skin=mt, leg=2, torso=(w, w, l), back=(w * 0.8, 0), lower="serpent", belly=0)
    m.cbox("head", 0, y - hh * 0.12, z - hd / 2 + 1, hw, hh * 0.72, hd, mt)
    m.cbox("head", 0, y + hh * 0.56, z - hd / 2 + 2, hw * 0.7, 0.9, hd * 0.6, tone(mt, 0.15))
    m.bone("jaw", "head", (0, y - hh * 0.12, z))
    m.cbox("jaw", 0, y - hh * 0.42, z - hd / 2 + 1.3, hw * 0.88, hh * 0.32, hd * 0.92, under)
    for sx in (1, -1):
        if mand:
            m.cbox("jaw", sx * hw * 0.4, y - hh * 0.3, z - hd - 0.6, 1.5, 1.8, 4, tone(mt, -0.4))
            m.cbox("jaw", sx * hw * 0.24, y - hh * 0.3, z - hd - 2.6, 2, 1.4, 1.4, TOOTH)
            m.cbox("head", sx * hw * 0.3, y + hh * 0.5, z - hd - 2, 0.8, 0.8, 7, tone(mt, -0.4))
        else:
            m.cbox("head", sx * hw * 0.28, y - hh * 0.44, z - hd + 1.8, 0.9, 2.4, 0.9, TOOTH)
    if not mand:
        m.cbox("jaw", 0, y - hh * 0.14, z - hd - 0.8, 1, 0.5, 5, Mat("flat", "#d6365a"))
    prev, z = "body", l / 2
    for i in range(segs):
        s = w * (1 - taper * (i + 1) / segs)
        b = m.bone(f"seg{i + 1}", prev, (0, hy0, z))
        m.box(b, -s / 2, 0.6, z - 0.5, s, s * 0.8, l + 1, mt if i % 2 else tone(mt, -0.12))
        m.box(b, -s * 0.36, 0, z, s * 0.72, 1.2, l, under)
        if spikes:
            m.box(b, -0.7, 0.6 + s * 0.8, z + l * 0.3, 1.4, 2.2, 2.6, spikes)
        if legs:
            for sx in (1, -1):
                m.cbox(b, sx * (s / 2 + 2), 1.4, z + l / 2, 4.6, 1.4, 1.4, tone(under, -0.1))
                m.cbox(b, sx * (s / 2 + 4), 0, z + l / 2, 1.2, 2, 1.2, tone(under, -0.4))
        prev, z = b, z + l
    if legs:
        for sx in (1, -1):
            m.cbox("body", sx * (w / 2 + 2), 1.4, 0, 4.6, 1.4, 1.4, tone(under, -0.1))
    idle, walk = m.anim("idle", 2.4, True), m.anim("walk", 0.9, True)
    for a, amp in ((idle, 5), (walk, 22 if not legs else 13)):
        a.wave("body", "rotation", (0, amp * 0.5, 0))
        for i in range(segs):
            a.wave(f"seg{i + 1}", "rotation", (0, amp, 0), -0.16 * (i + 1))
        for i in range(rise):
            a.wave(f"neck{i + 1}", "rotation", (2.5, amp * 0.35, 0), 0.12 * i + 0.4)
        a.wave("head", "rotation", (2, amp * 0.3, 0), 0.2)
        a.wave("jaw", "rotation", (-4, 0, 0), 0, 2, (-4, 0, 0))
    m.info["stride"] = segs * l * 0.62 * m.scale / 16
    nk = "neck1" if rise else "head"

    def act(name, kind):
        T = dict(bite=.6, spit=.9, spin=1.0)[kind]
        a = m.anim(name, T)
        K = lambda b, ch, *ks: a.keys(b, ch, *[(t * T, v) for t, v in ks]) if b in m.bones else None
        hit = .5
        if kind in ("bite", "spit"):
            f = 1 if kind == "bite" else 0.45
            K(nk, "rotation", (0, O), (.3, (26, 0, 0)), (.5, (-36 * f, 0, 0)), (1, O))
            K("head", "rotation", (0, O), (.3, (10, 0, 0)), (.5, (24 * f, 0, 0)), (1, O))
            K("jaw", "rotation", (0, O), (.34, (-46, 0, 0)), (.5, (-4 if kind == "bite" else -42, 0, 0)), (.75, (-20 * (1 - f), 0, 0)), (1, O))
            K("body", "position", (0, O), (.3, (0, 0, 3)), (.5, (0, 0, -6 * f)), (1, O))
        else:
            K("body", "rotation", (0, O), (.2, (0, -40, 0)), (.55, (0, 250, 0)), (.85, (0, 370, 0)), (1, (0, 360, 0)))
            for i in range(segs):
                K(f"seg{i + 1}", "rotation", (0, O), (.4, (0, -13, 0)), (.75, (0, -10, 0)), (1, O))
        _info(m, name, kind, hit * T)

    act("attack", attack)
    act("special", special)
    d = m.anim("death", 0.9)
    d.keys("body", "rotation", (0, O), (.3, (0, 20, 20)), (.9, (0, 10, 150)))
    d.keys(nk, "rotation", (0, O), (.25, (30, 0, 0)), (.6, (-50, 20, 0)), (.9, (-46, 24, 0)))
    d.keys("head", "rotation", (0, O), (.3, (20, 0, 0)), (.9, (46, 0, 0)))
    for i in range(segs):
        d.keys(f"seg{i + 1}", "rotation", (0, O), (.4, (0, (-1) ** i * 26, 0)), (.9, (0, (-1) ** (i // 2) * 24, 0)))


def orbiters(m, fn, n=4, r=16, y=None, parent=None):
    """Anillo de objetos que gira alrededor del cuerpo. fn(m, bone, x, y, z, i)."""
    parent = parent or next(iter(m.bones))
    y = y if y is not None else m.bones[parent]["pivot"][1] + 4
    m.bone("orbit", parent, (0, y, 0))
    for i in range(n):
        a = 2 * math.pi * i / n
        fn(m, "orbit", r * math.cos(a), y + (2 if i % 2 else -1), r * math.sin(a), i)
    for nme in ("idle", "walk"):
        if nme in m.anims and ("orbit", "rotation") not in m.anims[nme].waves:
            m.anims[nme].fn("orbit", "rotation", lambda p: (0, 360 * p, 0))
