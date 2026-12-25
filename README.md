# Modelos3D

Plugin de Paper 1.21.4 con **260 mobs 3D animados**, repartidos en 26 familias. Caminan, persiguen, atacan, usan
habilidades, reciben daño y mueren. Los jugadores no instalan ningún mod: solo aceptan el
resource pack al entrar.

![Rey Goblin y goblins cuchilleros](docs/renders/combate.gif)

![Tiranosaurio Rey](docs/renders/tiranosaurio.gif) ![Lancero a Caballo](docs/renders/lancero.gif)

![Hamburguesa Voraz](docs/renders/hamburguesa.gif) ![Tren Descarrilado](docs/renders/tren.gif)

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

**Si ya tenías la versión de 100 mobs**, borra o renombra `plugins/Modelos3D/mobs.yml` antes
de reiniciar: el plugin respeta ese archivo y, si se queda el viejo, solo verás los 100.

## Comandos

Requieren ser operador o tener el permiso `modelos3d.admin`.

| Comando | Qué hace |
|---|---|
| `/m3d spawn <mob> [cantidad]` | Aparece un mob delante de ti |
| `/m3d spawn <familia>` | Los 10 de esa familia a tu alrededor |
| `/m3d spawn todos` | Los 260 a tu alrededor, y vienen por ti |
| `/m3d galeria [animación] [familia]` | Todos, o una familia, en filas, quietos y animados |
| `/m3d anim <animación>` | Reproduce una animación en los mobs cercanos |
| `/m3d lista [familia]` | Las familias, o los mobs de una |
| `/m3d borrar [radio\|todos]` | Los quita |
| `/m3d pack` | Vuelve a enviarte el pack |
| `/m3d recargar` | Relee la configuración y los modelos |

Familias: `goblins`, `orcos`, `no_muertos`, `calabazas`, `navidad`, `bestias`, `insectos`, `elementales`, `pantano`, `mitos`, `oceano`, `desierto`, `vikingos`, `infierno`, `hadas`, `dinosaurios`, `robots`, `oriente`, `reino`, `espacio`, `granja`, `circo`, `comida`, `selva`, `vacio`, `juguetes`.

Animaciones: `idle`, `walk`, `attack`, `special` y `death`. Desde la consola, añade el nombre
del jugador al final. En modo creativo los mobs no te atacan.

## Los 260

![Los 260 dentro del juego](docs/renders/galeria.png)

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

### Océano y piratas

![Océano y piratas](docs/renders/oceano.png)

### Desierto y faraones

![Desierto y faraones](docs/renders/desierto.png)

### Vikingos

![Vikingos](docs/renders/vikingos.png)

### Infierno

![Infierno](docs/renders/infierno.png)

### Bosque de hadas

![Bosque de hadas](docs/renders/hadas.png)

### Dinosaurios

![Dinosaurios](docs/renders/dinosaurios.png)

### Robots

![Robots](docs/renders/robots.png)

### Lejano Oriente

![Lejano Oriente](docs/renders/oriente.png)

### Reino medieval

![Reino medieval](docs/renders/reino.png)

### Espacio

![Espacio](docs/renders/espacio.png)

### Granja rebelde

![Granja rebelde](docs/renders/granja.png)

### Circo

![Circo](docs/renders/circo.png)

### Comida

![Comida](docs/renders/comida.png)

### Selva

![Selva](docs/renders/selva.png)

### Vacío

![Vacío](docs/renders/vacio.png)

### Juguetes

![Juguetes](docs/renders/juguetes.png)

## Cambiar o añadir mobs

- **Vida, daño, velocidad, tamaño, habilidad**: edita `plugins/Modelos3D/mobs.yml` y usa
  `/m3d recargar`.
- **Un modelo propio**: guarda `plugins/Modelos3D/models/<id>.bbmodel` con las cinco
  animaciones y añade su entrada en `mobs.yml`. Si el id ya existe, reemplaza al original.
- **Regenerar los incluidos**: `python3 tools/modelgen/generate.py`. Los diseños están en
  `roster.py`, `roster2.py` y `roster3.py`, dentro de `tools/modelgen/`.

El prompt con el que se construyó todo está en [docs/PROMPT.md](docs/PROMPT.md).

## Cómo funciona

Un mob vanilla invisible pone la física, la vida y el camino. Encima lleva una
`ItemDisplay` por hueso, y cada dos ticks se manda la pose nueva, que el cliente interpola.
El golpe hace daño en el fotograma del impacto. Solo usa la API pública de Paper.

## Límites conocidos

- En modo **espectador** se ve el mob vanilla translúcido debajo del modelo: Minecraft
  muestra así a los invisibles.
- Con los 260 vivos a la vez, el servidor de prueba (4 núcleos) usó unos 20 ms de los 50 de
  cada tick. El resource pack pesa 5,8 MB.
- Los mobs no aparecen solos en el mundo; hay que usar el comando.
- Los `.bbmodel` siguen el formato de Blockbench, pero no se han abierto en el programa.
