#!/usr/bin/env python3
"""Genera los .bbmodel y mobs.yml. Uso: python3 generate.py [id ...]"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "../../src/main/resources")
sys.path.insert(0, HERE)
from roster import MOBS  # noqa: E402

EFFECT = dict(throw="projectile", shoot="projectile", cast="projectile", spit="projectile", leap="leap", dive="leap",
              slam="slam", smash="slam", stomp="slam", spin="spin", charge="charge", roar="roar", screech="roar",
              breath="breath", summon="summon", bite="heavy", sting="poison")


SOUND = dict(goblins="entity.piglin", orcos="entity.piglin_brute", no_muertos="entity.skeleton", calabazas="entity.witch",
             navidad="entity.pillager", bestias="entity.polar_bear", insectos="entity.spider", elementales="entity.iron_golem",
             pantano="entity.drowned", mitos="entity.ravager")
SOUNDS = dict(momia="entity.husk", zombi_granjero="entity.zombie", zombi_minero="entity.zombie", fantasma="entity.vex", nigromante="entity.evoker",
              caballero_muerte="entity.wither_skeleton", hombre_lobo="entity.wolf", parca="entity.wither_skeleton", murcielago_vampiro="entity.bat",
              calabaza_saltarina="entity.slime", gato_negro="entity.cat", rey_calabaza="entity.ravager", espantapajaros="entity.husk", hombre_calabaza="entity.vindicator",
              muneco_nieve="entity.snow_golem", reno_furioso="entity.goat", yeti="entity.polar_bear", krampus="entity.ravager", jengibre="entity.vex",
              lobo_sombrio="entity.wolf", jabali_acorazado="entity.hoglin", toro_infernal="entity.hoglin", tortuga_ancestral="entity.turtle", raptor="entity.ravager",
              tigre_sable="entity.ocelot", avispa_asesina="entity.bee", elemental_fuego="entity.blaze", elemental_agua="entity.drowned", elemental_trueno="entity.breeze",
              slime_acido="entity.slime", slime_magma="entity.magma_cube", rey_slime="entity.slime", hongo_rojo="entity.slime", mimico="entity.shulker",
              capitan_pirata="entity.vindicator", hombre_sapo="entity.frog", grifo="entity.phantom", fenix="entity.phantom", dragon_rojo="entity.phantom", dragon_hielo="entity.phantom",
              ojo_flotante="entity.guardian", centauro="entity.horse", gorgona="entity.elder_guardian", ent_ancestral="entity.warden")


def hitbox(m):
    """Alto total y ancho del cuerpo (sin alas, armas, cola ni sombrero ancho) en bloques."""
    top, half = 0, 0
    for b in m.bones.values():
        for c in b["cubes"]:
            top = max(top, c["t"][1])
            if b["name"] in ("body", "torso", "hips"):
                half = max(half, abs(c["f"][0]), abs(c["t"][0]))
    low = m.A.get("lower")
    if low == "serpent":
        top = 22
    if low == "fly":
        top = m.A["torso"][1] + 5  # solo el cuerpo: las patas y las alas quedan fuera
        half = max(half, m.A["torso"][0] / 2 + 3)
    return round(min(2.6, max(0.5, half * 2 * m.scale / 16)), 2), round(max(0.6, top * 0.94 * m.scale / 16), 2)


def build(i):
    spec = MOBS[i]
    m = spec["build"]()
    for need in ("idle", "walk", "attack", "special", "death"):
        assert need in m.anims, (m.id, need)
    for b in m.bones.values():
        for c in b["cubes"]:
            assert not c["rot"] or abs(c["rot"][1]) in (22.5, 45), (m.id, b["name"], c["rot"])
            assert all(t > f for f, t in zip(c["f"], c["t"])), (m.id, b["name"], c["f"], c["t"])
    hb = hitbox(m)
    st = m.export(os.path.join(OUT, "models", m.id + ".bbmodel"))
    ex, x = spec["extra"], []
    a, s = m.info["attack"], m.info["special"]
    ranged = a["kind"] in ("shoot", "cast")
    eff = EFFECT[s["kind"]]
    y = [f"{m.id}:", f"  name: \"{spec['name']}\"", f"  faction: {spec['faction']}", f"  scale: {m.scale}",
         f"  health: {spec['hp']}", f"  damage: {spec['dmg']}", f"  speed: {spec['speed']}",
         f"  hitbox: [{hb[0]}, {hb[1]}]", f"  stride: {round(m.info['stride'], 2)}",
         f"  attack: {{hit: {a['hit']}, effect: {'projectile' if ranged else 'melee'}}}",
         f"  special: {{hit: {s['hit']}, effect: {eff}}}"]
    y.append(f"  sound: {SOUNDS.get(m.id, SOUND[spec['faction']])}")
    if m.A.get("lower") == "fly":
        y.append("  flying: true")
        y.append(f"  ground-offset: {round(m.A['leg'] * m.scale / 16, 2)}")
    if spec["boss"]:
        y.append("  boss: true")
    for k in ("projectile", "particle", "summon", "fuse"):
        if k in ex:
            y.append(f"  {k}: {str(ex[k]).lower() if isinstance(ex[k], bool) else ex[k]}")
    if (ranged or eff == "projectile") and "projectile" not in ex:
        y.append("  projectile: " + dict(orcos="COBBLESTONE", goblins="COBBLESTONE").get(spec["faction"], "SNOWBALL"))
    return m.id, "\n".join(y), st


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "models"), exist_ok=True)
    want = sys.argv[1:]
    ids = [i for i, s in enumerate(MOBS) if not want or s["id"] in want]
    assert len({s["id"] for s in MOBS}) == len(MOBS)
    with ProcessPoolExecutor() as ex:
        res = list(ex.map(build, ids))
    for mid, _, st in res:
        print(f"{mid:22} huesos={st['bones']:2} cubos={st['cubes']:3} textura={st['tex']}")
    if not want:
        with open(os.path.join(OUT, "mobs.yml"), "w") as f:
            f.write("# Generado por tools/modelgen/generate.py. Vida y daño en puntos (2 = 1 corazón), hitbox en bloques.\n\n")
            f.write("\n\n".join(y for _, y, _ in res) + "\n")
    print(len(res), "modelos,", sum(s["cubes"] for *_, s in res), "cubos,", sum(s["bones"] for *_, s in res), "huesos")
