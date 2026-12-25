# Modelos3D

Plugin de Paper 1.21.4 con **100 mobs 3D animados**. Caminan, persiguen, atacan, usan
habilidades, reciben daño y mueren. Los jugadores no instalan ningún mod: solo aceptan el
resource pack al entrar.

![Rey Goblin y goblins cuchilleros](docs/renders/combate.gif)

![Dragón Rojo Joven](docs/renders/dragon.gif)

![Santa Oscuro y sus duendes](docs/renders/navidad.gif)

Grabado en un cliente de Minecraft 1.21.4 sin mods.

## Instalar

Necesitas un servidor **Paper 1.21.4** con **Java 21**.

1. Compila con `./gradlew build` y copia `build/libs/Modelos3D-1.0.0.jar` a `plugins/`.
2. Abre el puerto TCP **8163**: por ahí descargan el pack los jugadores. Se cambia en
   `plugins/Modelos3D/config.yml`.
3. Reinicia el servidor y entra. Al aceptar el pack ya puedes usar `/m3d`.

Si los mobs no se ven, casi siempre es ese puerto. En un hosting, pon en `pack.url` la
dirección pública, por ejemplo `http://mi-ip:8163`.

## Comandos

Requieren ser operador o tener el permiso `modelos3d.admin`.

| Comando | Qué hace |
|---|---|
| `/m3d spawn <mob> [cantidad]` | Aparece un mob delante de ti |
| `/m3d spawn todos` | Los 100 a tu alrededor, y vienen por ti |
| `/m3d galeria [animación]` | Los 100 en filas, quietos y animados |
| `/m3d anim <animación>` | Reproduce una animación en los mobs cercanos |
| `/m3d lista` | Nombres de todos los mobs |
| `/m3d borrar [radio\|todos]` | Los quita |
| `/m3d pack` | Vuelve a enviarte el pack |
| `/m3d recargar` | Relee la configuración y los modelos |

Animaciones: `idle`, `walk`, `attack`, `special` y `death`. Desde la consola, añade el nombre
del jugador al final. En modo creativo los mobs no te atacan.

## Los 100

![Los 100 dentro del juego](docs/renders/galeria.png)

### Goblins

![Goblins](docs/renders/goblins.png)

### Orcos, ogros y trols

![Orcos, ogros y trols](docs/renders/orcos.png)

### No muertos

![No muertos](docs/renders/no_muertos.png)

### Noche de calabazas

![Noche de calabazas](docs/renders/calabazas.png)

### Navidad

![Navidad](docs/renders/navidad.png)

### Bestias

![Bestias](docs/renders/bestias.png)

### Insectos

![Insectos](docs/renders/insectos.png)

### Gólems y elementales

![Gólems y elementales](docs/renders/elementales.png)

### Pantano

![Pantano](docs/renders/pantano.png)

### Mitos

![Mitos](docs/renders/mitos.png)

## Cambiar o añadir mobs

- **Vida, daño, velocidad, tamaño, habilidad**: edita `plugins/Modelos3D/mobs.yml` y usa
  `/m3d recargar`.
- **Un modelo propio**: guarda `plugins/Modelos3D/models/<id>.bbmodel` con las cinco
  animaciones y añade su entrada en `mobs.yml`. Si el id ya existe, reemplaza al original.
- **Regenerar los incluidos**: `python3 tools/modelgen/generate.py`. Los diseños están en
  `tools/modelgen/roster.py`.

El prompt con el que se construyó todo está en [docs/PROMPT.md](docs/PROMPT.md).

## Cómo funciona

Un mob vanilla invisible pone la física, la vida y el camino. Encima lleva una
`ItemDisplay` por hueso, y cada dos ticks se manda la pose nueva, que el cliente interpola.
El golpe hace daño en el fotograma del impacto. Solo usa la API pública de Paper.

## Límites conocidos

- En modo **espectador** se ve el mob vanilla translúcido debajo del modelo: Minecraft
  muestra así a los invisibles.
- Los mobs no aparecen solos en el mundo; hay que usar el comando.
- Los `.bbmodel` siguen el formato de Blockbench, pero no se han abierto en el programa.
