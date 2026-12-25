# Modelos3D

Plugin de Paper 1.21.4 con **270 mobs 3D animados**, repartidos en 27 familias. Caminan, persiguen, atacan, usan
habilidades, reciben daño y mueren. Los jugadores no instalan ningún mod: solo aceptan el
resource pack al entrar.

![Emperador Dragón del End](docs/renders/dragon_end.gif)

![El Archiduque de las Llamas surge del suelo y ataca](docs/renders/archiduque.gif)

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

**Si ya tenías una versión anterior**, borra o renombra `plugins/Modelos3D/mobs.yml` antes de
reiniciar. El plugin respeta ese archivo y, si se queda el viejo, no verás los mobs ni los golpes
nuevos, y el daño puede caer a destiempo.

## Comandos

Requieren ser operador o tener el permiso `modelos3d.admin`.

| Comando | Qué hace |
|---|---|
| `/m3d spawn <mob> [cantidad]` | Aparece un mob delante de ti |
| `/m3d spawn <familia>` | Los 10 de esa familia a tu alrededor |
| `/m3d spawn todos` | Los 270 a tu alrededor, y vienen por ti |
| `/m3d galeria [animación] [familia]` | Todos, o una familia, en filas, quietos y animados |
| `/m3d anim <animación>` | Reproduce una animación en los mobs cercanos |
| `/m3d lista [familia]` | Las familias, o los mobs de una |
| `/m3d borrar [radio\|todos]` | Los quita |
| `/m3d pack` | Vuelve a enviarte el pack |
| `/m3d recargar` | Relee la configuración y los modelos |

Familias: `goblins`, `orcos`, `no_muertos`, `calabazas`, `navidad`, `bestias`, `insectos`, `elementales`, `pantano`, `mitos`, `oceano`, `desierto`, `vikingos`, `infierno`, `hadas`, `dinosaurios`, `robots`, `oriente`, `reino`, `espacio`, `granja`, `circo`, `comida`, `selva`, `vacio`, `juguetes`, `end`.

Animaciones, en todos: `idle`, `walk`, `run`, `attack`, `attack2`, `special`, `idle2` (un gesto suelto),
`hurt`, `spawn` (la aparición) y `death`. Desde la consola, añade el nombre del jugador al final. En
modo creativo los mobs no te atacan.

## Los 270

Los 260 primeros, dentro del juego (la familia del End va al final):

![Los 260 primeros dentro del juego](docs/renders/galeria.png)

Todos tienen las diez animaciones, y cada uno, su carácter: la postura, los andares, los dos golpes, la
habilidad, el gesto, la entrada y la muerte. El oso se levanta sobre las patas, el reno da coces, la
araña baja del techo, el tanque patina y el mimo toca una pared que no está.

![Diez mobs con brazos pasando por sus animaciones](docs/renders/anim_bipedos.gif)

![Diez animales y dinosaurios pasando por sus animaciones](docs/renders/anim_bestias.gif)

![Diez voladores, bichos, máquinas y rarezas pasando por sus animaciones](docs/renders/anim_raros.gif)

Son grandes: más de la mitad pasa de los 3 bloques de alto, y muchos jefes, de los 5.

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

![Las animaciones de los diez mobs del Nether](docs/renders/infierno_anim.gif)

![El Corcel de Pesadilla galopa y se encabrita](docs/renders/corcel.gif) ![La Gárgola se lanza en picado](docs/renders/gargola.gif)

Cada uno tiene diez animaciones hechas a mano: reposo, gesto en reposo, paso, carrera, dos golpes que se
alternan, habilidad, sacudida al recibir daño, aparición y muerte.

- `diablillo`: corretea a saltos, clava el tridente girando en el aire y se ríe a carcajadas.
- `cerbero`: las tres cabezas miran, muerden y aúllan cada una por su lado, y al morir caen de una en una.
- `verdugo_infernal`: camina con el hacha al hombro, y le cuesta arrancarla del suelo tras cada golpe.
- `calavera_ardiente`: nace de una llama, sacude lo que muerde y se hincha antes de escupir fuego.
- `gargola`: llega como estatua envuelta en sus alas, galopa a cuatro patas y al morir se rompe.
- `corcel_pesadilla`: trota, galopa, se encabrita y da coces, con la crin de fuego al viento.
- `jaula_almas`: el alma empuja los barrotes, saca los brazos y levanta la tapa para gritarte.
- `demonio_gloton`: la boca de la barriga mastica sola, y su lengua te engancha.
- `rueda_infernal`: rueda sin patinar y barre tumbada, y cuando muere baila como una moneda.
- `carnero_infernal` (jefe): surge de rodillas, persigue volando e invoca diablillos.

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

### End

![Familia del End](docs/renders/end.png)

![La familia dentro del End](docs/renders/end_juego.png)

![Las animaciones de los diez mobs del End](docs/renders/end_anim.gif)

![El Acechador se teletransporta a tu espalda](docs/renders/acechador.gif) ![El Caballero de Élitros carga y salta](docs/renders/caballero.gif)

![El Caparazón Andante cae del cielo y dispara](docs/renders/caparazon.gif)

También tienen las diez animaciones hechas a mano:

- `centinela_end`: vigila su puesto y desfila; embiste con la alabarda en ristre tras el escudo, y frena
  antes de caerse al vacío.
- `acechador_end`: corre a seis patas, se pliega en una raya de sombra, reaparece a tu espalda y golpea
  con cuatro brazos. En reposo gira la cabeza una vuelta entera.
- `golem_purpur`: nace bloque a bloque y su corazón de cristal late, se carga y revienta al morir.
- `bestia_chorus`: pasta con un jardín en el lomo que se mece, brota cuando cae al suelo y se marchita al morir.
- `polilla_end`: vuela a tirones, hace rizos, enseña los ojos de las alas y echa polvo del vacío.
- `caparazon_andante`: cae cerrado del cielo, espía por la rendija, dispara como un mortero y huye girando
  como una peonza. Sus proyectiles te hacen levitar.
- `ojo_portal`: mira a los lados, parpadea y dispara por el centro del marco, que se abre y se cierra.
- `caballero_elytra`: dos espadas y unas alas que se abren en abanico al saltar.
- `astrologo_end`: flota mientras los planetas le orbitan; los alinea para invocar polillas. Sus proyectiles
  también hacen levitar.
- `dragon_end` (jefe, 600 de vida): baja en espiral desde lo alto y ruge; muerde, pega con la maza de la cola,
  echa aliento e invoca centinelas.

También son enormes: la mayoría mide entre 4 y 6 bloques de alto, y el dragón vuela con unos
24 de punta a punta. Necesitan espacio, así que rinden mejor al aire libre.

Prueba `/m3d spawn end` dentro del End.

## Cambiar o añadir mobs

- **Vida, daño, velocidad, tamaño, habilidad**: edita `plugins/Modelos3D/mobs.yml` y usa
  `/m3d recargar`.
- **Agrandar o encoger uno**: multiplica por lo mismo `scale`, `hitbox`, `stride`, `run-stride`, `reach`
  (hasta dónde llega su golpe) si lo tiene y, si vuela, `ground-offset`.
- **Efectos**: `levitate: true` hace levitar al golpear, `effect: blink` teletransporta y
  `special2` añade otra habilidad.
- **Un modelo propio**: guarda `plugins/Modelos3D/models/<id>.bbmodel` con `idle`, `walk`, `attack`,
  `special` y `death`, y añade su entrada en `mobs.yml`. Si el id ya existe, reemplaza al original.
- **Animaciones opcionales**: si el modelo trae `run`, `idle2`, `hurt` o `spawn`, se usan solas.
  `attack2` necesita además su línea en `mobs.yml`, por ejemplo `attack2: {hit: 0.5, effect: melee}`
  (o `projectile` si el mob ataca a distancia).
- **Ritmo de golpes**: `attack-rest` son los ticks de espera tras cada golpe; sin él, 14, o 30 a distancia.
- **Regenerar los incluidos**: `python3 tools/modelgen/generate.py`. Los diseños están en
  `roster.py` a `roster4.py`, dentro de `tools/modelgen/`. Las animaciones del Nether están en `nether.py`
  y las del End, en `ender.py`. Las demás se eligen en `fichas.py`, con una línea por mob, de los
  repertorios de `bipedos.py` y `bestias.py`. Cuánto se agranda cada familia, en `talla`, dentro de
  `roster.py`.

El prompt con el que se construyó todo está en [docs/PROMPT.md](docs/PROMPT.md).

## Cómo funciona

Un mob vanilla invisible pone la física, la vida y el camino. Encima lleva una
`ItemDisplay` por hueso, y cada dos ticks se manda la pose nueva, que el cliente interpola. Mientras
dura un golpe o cualquier otra acción se manda en cada tick.
El golpe hace daño en el fotograma del impacto. Solo usa la API pública de Paper.

## Límites conocidos

- En modo **espectador** se ve el mob vanilla translúcido debajo del modelo: Minecraft
  muestra así a los invisibles.
- Con los 270 vivos a la vez, el servidor de prueba (4 núcleos) usó entre 20 y 30 ms de los 50 de
  cada tick. El resource pack pesa 6 MB.
- Los mobs no aparecen solos en el mundo, tampoco en el End; hay que usar el comando.
- Persiguiendo o paseando no se tiran al vacío, pero un jugador sí puede empujarlos.
- Los `.bbmodel` siguen el formato de Blockbench, pero no se han abierto en el programa.
