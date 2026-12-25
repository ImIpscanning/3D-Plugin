"""Núcleo del generador: geometría por huesos, texturas por material y exportación a .bbmodel.

Convenciones: 16 unidades = 1 bloque (antes de aplicar `scale`), el mob mira a -Z y su lado
derecho es +X. Las rotaciones se escriben en sentido matemático (x positiva: lo que cuelga va
hacia delante) y `export` las pasa al signo que usa Blockbench 4 en los fotogramas clave.
"""
import base64
import colorsys
import io
import json
import math
import uuid
import zlib

import numpy as np
from PIL import Image

FACES = ("north", "south", "east", "west", "up", "down")


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def shade(color, t):
    """Rampa pixel art: las sombras giran a azul y ganan saturación, las luces a amarillo."""
    h, s, v = colorsys.rgb_to_hsv(*color)
    target = 0.68 if t < 0 else 0.14
    diff = ((target - h + 0.5) % 1) - 0.5
    h = (h + diff * min(abs(t), 1) * 0.10) % 1
    s = min(1, max(0, s * (1 - 0.28 * t)))
    v = min(1, max(0, v * (1 + 0.55 * t) + (0.06 * t if t > 0 else 0)))
    return colorsys.hsv_to_rgb(h, s, v)


class Mat:
    def __init__(self, kind, color, color2=None, glow=0, alpha=255, contrast=1.0):
        self.kind, self.color, self.color2 = kind, color, color2
        self.glow, self.alpha, self.contrast = glow, alpha, contrast

    def key(self):
        return (self.kind, self.color, self.color2, self.alpha, self.contrast)


def _lowfreq(w, h, rng, cell):
    gw, gh = max(2, w // cell + 2), max(2, h // cell + 2)
    g = rng.uniform(-1, 1, (gh, gw))
    ys, xs = np.linspace(0, gh - 1.001, h), np.linspace(0, gw - 1.001, w)
    y0, x0 = ys.astype(int), xs.astype(int)
    fy, fx = (ys - y0)[:, None], (xs - x0)[None, :]
    a = g[y0][:, x0] * (1 - fx) + g[y0][:, x0 + 1] * fx
    b = g[y0 + 1][:, x0] * (1 - fx) + g[y0 + 1][:, x0 + 1] * fx
    return a * (1 - fy) + b * fy


def paint(mat, w, h, face, rng):
    k = mat.kind
    side = face not in ("up", "down")
    yy, xx = np.mgrid[0:h, 0:w]
    t = _lowfreq(w, h, rng, 4) * 0.24 + rng.uniform(-1, 1, (h, w)) * 0.10
    mix = np.zeros((h, w), bool)
    if side:
        t += 0.14 - 0.34 * (yy / max(1, h - 1) if h > 1 else 0.4)
    else:
        t += 0.16 if face == "up" else -0.38
    if w >= 4 and h >= 4:
        t[-1, :] -= 0.18
        t[:, 0] -= 0.08
        t[:, -1] -= 0.12
        t[0, :] += 0.16
    if k == "skin":
        t[rng.random((h, w)) < 0.035] -= 0.32
        t[rng.random((h, w)) < 0.03] += 0.25
    elif k == "cloth":
        t += 0.17 * np.sin(xx * 1.9 + rng.uniform(0, 6))
        if mat.color2 and side and h >= 4:
            mix[-1, :] = True
            if h >= 9:
                mix[-3, ::2] = True
    elif k == "leather":
        t += rng.uniform(-1, 1, (h, w)) * 0.10
        if w >= 5 and h >= 5:
            t[1, 1:-1:2] += 0.42
            t[-2, 1:-1:2] += 0.36
    elif k in ("metal", "gold"):
        glint = ((xx + yy + rng.integers(0, 7)) % 9) < 2
        t += np.where(glint, 0.36 if k == "metal" else 0.5, -0.05)
        if w >= 5 and h >= 5:
            for y, x in ((1, 1), (1, -2), (-2, 1), (-2, -2)):
                t[y, x] += 0.45
            t[-1, :] -= 0.2
    elif k == "wood":
        axis_x = w > h
        lines = rng.uniform(-1, 1, h if axis_x else w) * 0.30
        t += lines[:, None] if axis_x else lines[None, :]
        if w >= 4 and h >= 4 and rng.random() < 0.6:
            t[rng.integers(1, h - 1), rng.integers(1, w - 1)] -= 0.55
    elif k == "bone":
        if w >= 3 and h >= 3:
            x, y = rng.integers(0, w), rng.integers(0, h)
            for _ in range(rng.integers(2, 5)):
                t[y % h, x % w] -= 0.42
                y += 1
                x += rng.integers(-1, 2)
    elif k == "fur":
        for x in range(w):
            y = rng.integers(-3, 1)
            while y < h:
                n = rng.integers(3, 6)
                tip = mat.color2 and rng.random() < 0.3
                for i in range(n):
                    if 0 <= y + i < h:
                        mix[y + i, x] = tip and i < 2
                        t[y + i, x] += 0.17 - 0.34 * i / n
                y += n
    elif k == "scale":
        off = (yy // 2) % 2 * 2
        t += np.where((yy % 2 == 1), -0.18, 0.08) + np.where((xx + off) % 4 == 0, -0.26, 0.06)
        if mat.color2:
            mix = ((xx + off) % 4 == 2) & (yy % 4 == 0)
    elif k == "stone":
        t += _lowfreq(w, h, rng, 2) * 0.22
        if w >= 4 and h >= 4:
            for _ in range(1 + w * h // 90):
                x, y = rng.integers(0, w), rng.integers(0, h)
                for _ in range(rng.integers(3, 8)):
                    if 0 <= x < w and 0 <= y < h:
                        t[y, x] -= 0.5
                        if mat.color2:
                            mix[y, x] = True
                    x += rng.integers(-1, 2)
                    y += rng.integers(0, 2)
    elif k == "glow":
        cy, cx = (h - 1) / 2, (w - 1) / 2
        r = np.sqrt(((yy - cy) / (h / 2 + .5)) ** 2 + ((xx - cx) / (w / 2 + .5)) ** 2)
        t = 0.55 - r * 0.75 + rng.uniform(-1, 1, (h, w)) * 0.08
    elif k == "gem":
        t += np.where((xx - yy + rng.integers(0, 5)) % 6 < 2, 0.4, 0) - np.where((xx + yy) % 7 == 0, 0.25, 0)
    elif k == "feather":
        t += np.where((yy + (xx % 4 > 1)) % 3 == 0, -0.32, 0.08)
        if mat.color2 and side:
            mix = yy >= h - max(1, h // 4)
    elif k == "pumpkin":
        if side or True:
            t += np.where(xx % 4 == 0, -0.38, 0.06) + np.where(xx % 4 == 2, 0.10, 0)
    elif k == "stripe":
        mix = ((xx + yy) // 2) % 2 == 0
        t *= 0.6
    elif k == "slime":
        t *= 0.7
        for _ in range(w * h // 40):
            y, x = rng.integers(0, h), rng.integers(0, w)
            t[y, x] += 0.5
    elif k == "flat":
        t *= 0.45
    t = np.clip(np.round(t * mat.contrast * 7) / 7, -0.95, 0.95)
    out = np.zeros((h, w, 4), np.uint8)
    c1, c2 = rgb(mat.color), rgb(mat.color2 or mat.color)
    cache = {}
    for y in range(h):
        for x in range(w):
            key = (t[y, x], bool(mix[y, x]))
            if key not in cache:
                cache[key] = [int(round(c * 255)) for c in shade(c2 if key[1] else c1, key[0])]
            out[y, x, :3] = cache[key]
    out[..., 3] = mat.alpha
    return out


class Anim:
    """Animación por muestras. `wave` es para bucles y `keys` para acciones."""

    def __init__(self, name, length, loop):
        self.name, self.length, self.loop = name, length, loop
        self.waves, self.poses, self.freq = {}, {}, {}

    def wave(self, bone, ch, amp, phase=0.0, freq=1, offset=(0, 0, 0)):
        self.waves.setdefault((bone, ch), []).append((amp, phase, freq, offset))
        return self

    def fn(self, bone, ch, f, freq=1):
        self.waves.setdefault((bone, ch), []).append((f, None, freq, None))
        return self

    def keys(self, bone, ch, *ks):
        self.poses[(bone, ch)] = [(float(t), tuple(map(float, v))) for t, v in ks]
        return self

    def tracks(self):
        out = {}
        for (bone, ch), ws in self.waves.items():
            n = 8 * max(w[2] for w in ws)
            ks = []
            for i in range(n + 1):
                p = i / n
                v = [1.0, 1.0, 1.0] if ch == "scale" else [0.0, 0.0, 0.0]
                for amp, phase, freq, offset in ws:
                    add = amp(p) if phase is None else [
                        a * math.sin(2 * math.pi * (p * freq + phase)) + o for a, o in zip(amp, offset)]
                    v = [a + b for a, b in zip(v, add)]
                ks.append((p * self.length, tuple(v)))
            out[(bone, ch)] = ks
        out.update(self.poses)
        return out


class Model:
    def __init__(self, mid, name, scale=1.0):
        self.id, self.name, self.scale = mid, name, scale
        self.bones, self.anims, self.info = {}, {}, {}
        self.replaced = {}
        self.seed = zlib.crc32(mid.encode())
        self._n = 0

    # ---------- geometría ----------
    def bone(self, name, parent, pivot, rot=(0, 0, 0)):
        assert name not in self.bones, name
        assert parent is None or parent in self.bones, parent
        self.bones[name] = dict(name=name, parent=parent, pivot=tuple(pivot), rot=tuple(rot), cubes=[])
        return name

    def box(self, bone, x, y, z, w, h, d, mat, infl=0.0, rot=None, org=None, deco=None):
        """Cubo por esquina mínima y tamaño. rot=(eje, grados); deco={cara: fn(img)}."""
        c = dict(f=(x, y, z), t=(x + w, y + h, z + d), mat=mat, infl=infl, rot=rot,
                 org=org or (x + w / 2, y + h / 2, z + d / 2), deco=deco or {})
        self.bones[bone]["cubes"].append(c)
        return c

    def cbox(self, bone, cx, y, cz, w, h, d, mat, **kw):
        """Cubo centrado en x/z con base en y."""
        return self.box(bone, cx - w / 2, y, cz - d / 2, w, h, d, mat, **kw)

    def anim(self, name, length, loop=False):
        if name in self.anims:
            self.replaced.setdefault(name, self.anims[name].length)  # lo que duraba la primera versión
        a = self.anims[name] = Anim(name, length, loop)
        return a

    # ---------- limpieza ----------
    def fix_coplanar(self):
        """Infla un pelo el cubo más pequeño cuando dos caras visibles comparten plano y área."""
        for b in self.bones.values():
            cs = [c for c in b["cubes"] if not c["rot"]]
            for _ in range(6):
                changed = False
                for i, a in enumerate(cs):
                    for c in cs[i + 1:]:
                        if self._clash(a, c):
                            va = np.prod(np.subtract(a["t"], a["f"]))
                            vc = np.prod(np.subtract(c["t"], c["f"]))
                            (a if va < vc else c)["infl"] += 0.07
                            changed = True
                if not changed:
                    break

    @staticmethod
    def _clash(a, c):
        af, at = np.subtract(a["f"], a["infl"]), np.add(a["t"], a["infl"])
        cf, ct = np.subtract(c["f"], c["infl"]), np.add(c["t"], c["infl"])
        for ax in range(3):
            o = [i for i in range(3) if i != ax]
            if all(min(at[i], ct[i]) - max(af[i], cf[i]) > 0.02 for i in o):
                if abs(at[ax] - ct[ax]) < 0.03 or abs(af[ax] - cf[ax]) < 0.03:
                    return True
        return False

    # ---------- atlas ----------
    def _atlas(self):
        tiles, uses = {}, []
        for b in self.bones.values():
            for ci, c in enumerate(b["cubes"]):
                w, h, d = (max(1, math.ceil(t - f - 0.01)) for f, t in zip(c["f"], c["t"]))
                dims = dict(north=(w, h), south=(w, h), east=(d, h), west=(d, h), up=(w, d), down=(w, d))
                for face in FACES:
                    fw, fh = dims[face]
                    group = "side" if face in FACES[:4] else face
                    key = (c["mat"].key(), fw, fh, group, (ci + FACES.index(face)) % 3)
                    if face in c["deco"]:
                        key += (b["name"], ci, face)
                    if key not in tiles:
                        rng = np.random.default_rng(zlib.crc32(repr((self.seed, key)).encode()))
                        img = paint(c["mat"], fw, fh, face, rng)
                        if face in c["deco"]:
                            c["deco"][face](img)
                        tiles[key] = img
                    uses.append((c, face, key))
        order = sorted(tiles, key=lambda k: (-tiles[k].shape[0], -tiles[k].shape[1], repr(k)))
        for size in (64, 128, 256, 512):
            pos, x, y, row = {}, 0, 0, 0
            for k in order:
                h, w = tiles[k].shape[:2]
                if x + w > size:
                    x, y, row = 0, y + row, 0
                if y + h > size:
                    break
                pos[k] = (x, y)
                x, row = x + w, max(row, h)
            else:
                break
        else:
            raise ValueError("atlas demasiado grande: " + self.id)
        img = np.zeros((size, size, 4), np.uint8)
        for k, (x, y) in pos.items():
            h, w = tiles[k].shape[:2]
            img[y:y + h, x:x + w] = tiles[k]
        for c, face, k in uses:
            h, w = tiles[k].shape[:2]
            x, y = pos[k]
            c.setdefault("uv", {})[face] = [x, y, x + w, y + h]
        return size, img

    # ---------- exportación ----------
    def _uid(self):
        self._n += 1
        return str(uuid.uuid5(uuid.NAMESPACE_URL, f"modelos3d/{self.id}/{self._n}"))

    def export(self, path):
        self.fix_coplanar()
        size, img = self._atlas()
        r = lambda v: round(float(v), 4) + 0.0
        elements, groups, roots = [], {}, []
        for b in self.bones.values():
            g = dict(name=b["name"], origin=[r(v) for v in b["pivot"]], rotation=[r(v) for v in b["rot"]],
                     color=0, uuid=self._uid(), export=True, mirror_uv=False, isOpen=False, locked=False,
                     visibility=True, autouv=0, children=[])
            groups[b["name"]] = g
            (groups[b["parent"]]["children"] if b["parent"] else roots).append(g)
            for i, c in enumerate(b["cubes"]):
                rot = [0, 0, 0]
                if c["rot"]:
                    rot["xyz".index(c["rot"][0])] = c["rot"][1]
                e = {"name": f"{b['name']}_{i}", "box_uv": False, "rescale": False, "locked": False,
                     "light_emission": c["mat"].glow, "from": [r(v) for v in c["f"]], "to": [r(v) for v in c["t"]],
                     "autouv": 0, "color": 0, "inflate": r(c["infl"]), "rotation": rot,
                     "origin": [r(v) for v in c["org"]],
                     "faces": {f: {"uv": c["uv"][f], "texture": 0} for f in FACES},
                     "type": "cube", "uuid": self._uid()}
                elements.append(e)
                g["children"].append(e["uuid"])
        buf = io.BytesIO()
        Image.fromarray(img).save(buf, "PNG", optimize=True)
        anims = []
        for a in self.anims.values():
            animators = {}
            for (bone, ch), ks in a.tracks().items():
                if bone not in groups:
                    continue
                an = animators.setdefault(groups[bone]["uuid"], dict(name=bone, type="bone", keyframes=[]))
                for t, (x, y, z) in ks:
                    if ch == "rotation":
                        x, y = -x, -y
                    elif ch == "position":
                        x = -x
                    an["keyframes"].append(dict(
                        channel=ch, data_points=[dict(x=r(x), y=r(y), z=r(z))], uuid=self._uid(),
                        time=r(t), color=-1, interpolation="catmullrom"))
            anims.append(dict(uuid=self._uid(), name=a.name, loop="loop" if a.loop else "hold", override=False,
                              length=a.length, snapping=20, selected=False, animators=animators))
        doc = dict(meta=dict(format_version="4.10", model_format="free", box_uv=False), name=self.id,
                   model_identifier="", visible_box=[1, 1, 0], resolution=dict(width=size, height=size),
                   elements=elements, outliner=roots,
                   textures=[dict(path="", name=self.id + ".png", folder="", namespace="", id="0", width=size,
                                  height=size, uv_width=size, uv_height=size, particle=False, render_mode="default",
                                  visible=True, internal=True, saved=False, uuid=self._uid(),
                                  source="data:image/png;base64," + base64.b64encode(buf.getvalue()).decode())],
                   animations=anims)
        with open(path, "w") as fh:
            json.dump(doc, fh, separators=(",", ":"), ensure_ascii=False)
        return dict(bones=len(self.bones), cubes=len(elements), tex=size)
