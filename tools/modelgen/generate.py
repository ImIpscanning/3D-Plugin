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
import roster2  # noqa: E402,F401
import roster3  # noqa: E402,F401
import roster4  # noqa: E402,F401

EFFECT = dict(throw="projectile", shoot="projectile", cast="projectile", spit="projectile", leap="leap", dive="leap",
              slam="slam", smash="slam", stomp="slam", spin="spin", charge="charge", roar="roar", screech="roar",
              breath="breath", summon="summon", bite="heavy", sting="poison", ram="charge", slap="heavy")


SOUND = dict(goblins="entity.piglin", orcos="entity.piglin_brute", no_muertos="entity.skeleton", calabazas="entity.witch",
             navidad="entity.pillager", bestias="entity.polar_bear", insectos="entity.spider", elementales="entity.iron_golem",
             pantano="entity.drowned", mitos="entity.ravager", oceano="entity.drowned", desierto="entity.husk",
             vikingos="entity.vindicator", infierno="entity.blaze", hadas="entity.allay", dinosaurios="entity.ravager", robots="entity.iron_golem",
             oriente="entity.pillager", reino="entity.vindicator", espacio="entity.shulker", granja="entity.ravager", circo="entity.witch",
             comida="entity.slime", selva="entity.ravager", vacio="entity.enderman", juguetes="entity.vex", end="entity.enderman")
SOUNDS = dict(momia="entity.husk", zombi_granjero="entity.zombie", zombi_minero="entity.zombie", fantasma="entity.vex", nigromante="entity.evoker",
              caballero_muerte="entity.wither_skeleton", hombre_lobo="entity.wolf", parca="entity.wither_skeleton", murcielago_vampiro="entity.bat",
              calabaza_saltarina="entity.slime", gato_negro="entity.cat", rey_calabaza="entity.ravager", espantapajaros="entity.husk", hombre_calabaza="entity.vindicator",
              muneco_nieve="entity.snow_golem", reno_furioso="entity.goat", yeti="entity.polar_bear", krampus="entity.ravager", jengibre="entity.vex",
              lobo_sombrio="entity.wolf", jabali_acorazado="entity.hoglin", toro_infernal="entity.hoglin", tortuga_ancestral="entity.turtle", raptor="entity.ravager",
              tigre_sable="entity.ocelot", avispa_asesina="entity.bee", elemental_fuego="entity.blaze", elemental_agua="entity.drowned", elemental_trueno="entity.breeze",
              slime_acido="entity.slime", slime_magma="entity.magma_cube", rey_slime="entity.slime", hongo_rojo="entity.slime", mimico="entity.shulker",
              capitan_pirata="entity.vindicator", hombre_sapo="entity.frog", grifo="entity.phantom", fenix="entity.phantom", dragon_rojo="entity.phantom", dragon_hielo="entity.phantom",
              ojo_flotante="entity.guardian", centauro="entity.horse", gorgona="entity.elder_guardian", ent_ancestral="entity.warden",
              tiburon_aereo="entity.dolphin", pez_linterna="entity.guardian", pulpo_pirata="entity.squid", medusa_electrica="entity.squid", grumete_esqueleto="entity.skeleton",
              canon_viviente="entity.iron_golem", mantarraya="entity.dolphin", caballito_mar="entity.dolphin", kraken="entity.elder_guardian",
              camello_guerra="entity.camel", bandido_dunas="entity.pillager", genio_lampara="entity.evoker", gusano_arena="entity.ravager", esfinge="entity.ravager",
              mamut="entity.ravager", morsa_colmillos="entity.polar_bear", ulfhednar="entity.wolf", draugr="entity.drowned", drakkar_maldito="entity.iron_golem",
              serpiente_mundo="entity.elder_guardian", cerbero="entity.wolf", corcel_pesadilla="entity.skeleton_horse", jaula_almas="entity.vex", demonio_gloton="entity.hoglin",
              unicornio="entity.horse", ciervo_espiritu="entity.goat", buho_sabio="entity.parrot", caracol_gigante="entity.slime", tocon_viviente="entity.creaking",
              pterodactilo="entity.phantom", dron_vigilante="entity.bee", arana_mecanica="entity.spider", perro_robot="entity.wolf",
              kitsune="entity.fox", dragon_oriental="entity.ender_dragon", panda_monje="entity.panda", kappa="entity.turtle", farolillo="entity.vex",
              jinete_real="entity.horse", catapulta="entity.iron_golem", armadura_hechizada="entity.iron_golem", astronauta_zombi="entity.zombie",
              cazador_xeno="entity.ravager", tripode_marciano="entity.iron_golem", rover_lunar="entity.iron_golem", devorador_estelar="entity.elder_guardian", planta_alien="entity.slime",
              gallo_pelea="entity.chicken", vaca_loca="entity.cow", cerdo_mosquetero="entity.pig", oveja_explosiva="entity.sheep", ganso_furioso="entity.chicken",
              cabra_montesa="entity.goat", granjero_furioso="entity.vindicator", conejo_asesino="entity.rabbit", tractor_poseido="entity.iron_golem", pavo_rey="entity.chicken",
              elefante_circo="entity.ravager", leon_aros="entity.ravager", forzudo="entity.vindicator", mono_platillos="entity.fox",
              guerrero_mascara="entity.vindicator", mono_ladron="entity.fox", guacamayo="entity.parrot", pirana_voladora="entity.dolphin", rana_venenosa="entity.frog",
              camaleon="entity.turtle", hipopotamo="entity.hoglin", totem_viviente="entity.creaking", sabueso_vacio="entity.wolf", libro_maldito="entity.vex",
              horror_reptante="entity.guardian", heraldo_vacio="entity.wither", soldado_plomo="entity.pillager", robot_cuerda="entity.iron_golem", tren_juguete="entity.iron_golem",
              dino_goma="entity.turtle", caballito_balancin="entity.horse", monstruo_bloques="entity.iron_golem", patito_goma="entity.chicken", oso_peluche="entity.polar_bear",
              golem_purpur="entity.iron_golem", bestia_chorus="entity.ravager", polilla_end="entity.phantom", caparazon_andante="entity.shulker",
              ojo_portal="entity.elder_guardian", caballero_elytra="entity.vindicator", astrologo_end="entity.evoker", dragon_end="entity.ender_dragon")


def hitbox(m):
    """Alto total y ancho del cuerpo (sin alas, armas, cola ni sombrero ancho) en bloques."""
    top, half = 0, 0
    for b in m.bones.values():
        for c in b["cubes"]:
            if b["name"] not in ("orbit", "aro", "cruceta"):  # adornos que flotan alrededor
                top = max(top, c["t"][1])
            if b["name"] in ("body", "torso", "hips"):
                half = max(half, abs(c["f"][0]), abs(c["t"][0]))
    half = half or m.A["torso"][0] / 2
    low = m.A.get("lower")
    if low == "serpent":
        top = 22
    if low == "fly":
        top = m.A["torso"][1] + 5  # solo el cuerpo: las patas y las alas quedan fuera
        half = max(half, m.A["torso"][0] / 2 + 3)
    return round(min(2.6 * max(1, m.scale / 1.9), max(0.5, half * 2 * m.scale / 16)), 2), round(max(0.6, top * 0.94 * m.scale / 16), 2)


def build(i):
    spec = MOBS[i]
    m = spec["build"]()
    for need in ("idle", "walk", "attack", "special", "death"):
        assert need in m.anims, (m.id, need)
    for b in m.bones.values():
        for c in b["cubes"]:
            assert not c["rot"] or abs(c["rot"][1]) in (22.5, 45), (m.id, b["name"], c["rot"])
            assert all(t > f for f, t in zip(c["f"], c["t"])), (m.id, b["name"], c["f"], c["t"])
    ex = spec["extra"]
    hb = ex.get("hitbox") or hitbox(m)
    st = m.export(os.path.join(OUT, "models", m.id + ".bbmodel"))
    a, s = m.info["attack"], m.info["special"]
    ranged = a["kind"] in ("shoot", "cast", "throw")
    eff = ex.get("effect") or EFFECT[s["kind"]]
    y = [f"{m.id}:", f"  name: \"{spec['name']}\"", f"  faction: {spec['faction']}", f"  scale: {m.scale}",
         f"  health: {spec['hp']}", f"  damage: {spec['dmg']}", f"  speed: {spec['speed']}",
         f"  hitbox: [{hb[0]}, {hb[1]}]", f"  stride: {round(m.info['stride'], 2)}",
         f"  attack: {{hit: {a['hit']}, effect: {'projectile' if ranged else 'melee'}}}",
         f"  special: {{hit: {s['hit']}, effect: {eff}}}"]
    if "attack2" in m.anims:
        y.append(f"  attack2: {{hit: {m.info['attack2']['hit']}, effect: {'projectile' if ranged else 'melee'}}}")
        # Un golpe más largo no debe hacerlo pegar menos: lo que se alarga la animación se quita de la espera.
        extra = (m.anims["attack"].length + m.anims["attack2"].length) / 2 - m.replaced["attack"]
        rest = 30 if ranged else 14
        y.append(f"  attack-rest: {max(3, min(rest, round(rest - extra * 20)))}")
    # Los de cuello o morro largo se paran donde les llega la cabeza, no con ella dentro del objetivo.
    morro = max([-c["f"][2] for n, b in m.bones.items() if n.startswith(("body", "torso", "hips", "neck", "head", "jaw")) for c in b["cubes"]] or [0])
    alcance = min(5, morro * m.scale / 16 - hb[0] / 2)
    if m.A.get("lower") != "fly" and not ranged and alcance > 1.1 + hb[0] * 0.35 + 0.05:
        y.append(f"  reach: {round(alcance, 2)}")
    if "run" in m.anims:
        y.append(f"  run-stride: {round(m.info['run'], 2)}")
    if "second" in ex:  # otra habilidad con la misma animación
        y.append(f"  special2: {{hit: {s['hit']}, effect: {ex['second']}}}")
    y.append(f"  sound: {SOUNDS.get(m.id, SOUND[spec['faction']])}")
    if m.A.get("lower") == "fly":
        y.append("  flying: true")
        y.append(f"  ground-offset: {ex.get('ground') or round(m.A['leg'] * m.scale / 16, 2)}")
    if spec["boss"]:
        y.append("  boss: true")
    for k in ("projectile", "particle", "summon", "fuse", "levitate"):
        if k in ex and (k != "projectile" or ranged or eff == "projectile"):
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
