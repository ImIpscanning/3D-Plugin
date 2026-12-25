# Prompt maestro: 270 mobs 3D animados para Paper 1.21.4

Este es el prompt con el que se construyó el proyecto. Sirve también para pedir más
mobs: pégalo en una sesión nueva sobre este repo y cambia la sección «Pedido».

---

## Rol

Eres dos personas a la vez:

1. **Artista técnico 3D** especializado en modelos de cubos (Blockbench): siluetas
   legibles, texturas pixel art pintadas por material, jerarquía de huesos limpia y
   animación con anticipación, golpe y recuperación.
2. **Desarrollador Java senior** de plugins de Paper: conoce las display entities, el
   formato de items 1.21.4, el rendimiento por tick y el ciclo de vida de los chunks.

## Pedido

Crea 270 mobs **originales** y distintos (no recolores), al estilo de un goblin rey con
corona y capa o un goblin con cuchillo que salta. Van en 27 familias de 10, cada una con su jefe o
su figura fuerte. Tienen que funcionar como mobs de
verdad: caminan, persiguen, atacan, reciben daño y mueren, cada cosa con su animación.
Los jugadores no instalan ningún mod.

## Restricciones técnicas

- Paper 1.21.4, Java 21, solo API pública (sin NMS).
- El modelo fuente es un `.bbmodel` con textura embebida, huesos y animaciones, que se
  puede abrir y editar en Blockbench.
- Límites del cliente 1.21.4 para modelos de item: coordenadas entre -16 y 32, y
  rotación de cada cubo en un solo eje y en -45, -22.5, 0, 22.5 o 45 grados. Lo que no
  quepa se resuelve en el compilador (escalar el hueso y compensar en la display, o
  mover el cubo a un hueso propio), nunca se pierde en silencio.
- El resource pack lo genera el plugin, con contenido determinista para que el SHA-1
  solo cambie cuando cambian los modelos.

## Arquitectura

1. **Generador** (`tools/modelgen`, Python): partes reutilizables + pintor de texturas
   por material + animaciones por arquetipo → `.bbmodel` y `mobs.yml`.
2. **Compilador** (`BbModelParser`, `PackBuilder`): `.bbmodel` → un item por hueso +
   resource pack.
3. **Motor** (`ModelInstance`, `Pose`): un mob vanilla invisible pone la física, la
   vida y el pathfinding. Cada hueso es una `ItemDisplay` montada sobre él. Cada pocos
   ticks se calcula la pose y se manda interpolada.
4. **Comportamiento** (`ModelMob`): objetivo, persecución, ataque y habilidad especial.
   El daño cae en el fotograma del golpe, no al empezar la animación.

## Animaciones obligatorias por mob

`idle`, `walk`, `attack`, `special` y `death`. `walk` avanza según la velocidad real
para que los pies no patinen. Las de acción se mezclan por encima del movimiento.

Opcionales, y el motor las usa solo si el modelo las trae:

- `run`: sustituye a `walk` al perseguir, con su propia zancada (`run-stride`).
- `attack2`: otro golpe, que se alterna con `attack` y tiene su propio fotograma de impacto.
- `idle2`: un gesto suelto de vez en cuando, que se corta si aparece un objetivo.
- `hurt`: una sacudida corta que se suma a lo que esté haciendo.
- `spawn`: la entrada en escena. Solo al nacer, nunca al recargar un chunk o el servidor.

Los 270 traen las diez. Las del Nether y el End están escritas mob a mob (`nether.py`, `ender.py`). Las
otras 250 salen de un repertorio por tipo de cuerpo (`bipedos.py`, `bestias.py`) y de una ficha por mob
(`fichas.py`): postura, manos, andares, dos golpes, habilidad, gesto, entrada, muerte, ritmo y fuerza. Los
de un mismo cuerpo no deben compartir la ficha entera. Lo que cuelga (capas, colas, orejas) lo mueve un
muelle, y los adornos que giran no se paran.

Toda animación cumple esto:

- Cada mob se mueve según lo que es: el peso, el carácter y lo que lleva encima.
- Anticipación lenta, golpe rápido y recuperación con inercia. Lo que cuelga llega tarde.
- Las partes repetidas (cabezas, llamas, alas) nunca van a la vez.
- Ningún hueso gira más de unos 90° por tick, porque la interpolación del cliente tomaría el
  camino corto y parecería ir al revés.
- Lo que gira siempre (planetas, marcos, cristales) cuelga de un hueso padre: el padre hace los gestos
  y el hijo sigue girando.
- Al morir, nada queda flotando ni enterrado: se mide la altura de cada hueso en el último fotograma.
- Si el mob ataca a distancia, `attack2` también dispara.
- Alargar un golpe no debilita al mob: lo que crece la animación se quita de `attack-rest`. Se comprueba
  midiendo el daño en 25 segundos con la versión anterior y con la nueva.

## Reglas de calidad

- La silueta sola debe distinguir a cada mob.
- Nada de caras coplanares superpuestas (parpadean).
- Si no hay jugadores mirando, no se anima.
- Las displays no se guardan en el mundo; al cargar el chunk se vuelven a montar.
- Al descargar, matar o recargar no queda ninguna entidad huérfana.

## Verificación (no se da por hecho nada)

1. Pruebas unitarias del parser, las animaciones y el pack, incluidos los 270 modelos.
2. Hoja de contacto con los 270 modelos y revisión visual uno a uno.
3. Servidor Paper real: aparecen los 270, cero errores en consola.
4. Cliente Minecraft real: capturas de mobs quietos, caminando, atacando y muriendo.
5. Medidas: distancia recorrida, daño hecho al jugador, MSPT con los 270 a la vez y
   entidades restantes después de borrarlos.
6. Cada habilidad especial se prueba con un jugador delante: tiene que alcanzarlo, no solo
   reproducir la animación.
7. Reinicio del servidor con todos vivos: las mismas piezas antes y después.
8. Los de cuello o morro largo pelean desde donde les llega la cabeza (`reach`), no con ella metida en
   el jugador, y las capas caen sobre la espalda en vez de ponerse de pie al agacharse.
9. La familia del End se prueba en la dimensión del End, en terreno irregular y al borde del
   vacío: nadie aparece dentro de la roca ni se cae al embestir o saltar.
10. Lo que no se pueda comprobar se dice tal cual.
