"""La ficha de cada mob: qué elige del repertorio de su cuerpo. Una línea por mob.

Bípedos: porte | manos (derecha izquierda) | andares (paso carrera) | dos golpes | habilidad | gesto | entrada | muerte | ritmo fuerza
Un «-» delante de un golpe o de una habilidad lo hace con la izquierda.
"""

BIPEDOS = """
goblin_cuchillero   nervioso  | guardia garras    | sigilo loca       | tajo estocada           | voltereta       | afila       | pirueta    | gira        | .85 1.1
goblin_arquero      agazapado | suelto baja       | sigilo ninja      | arco arco_rodilla       | voltereta       | otea        | cae        | espaldas    | .95 1
goblin_bombardero   bailon    | jarra garras      | saltarin loca     | punetazo cabezazo       | bombazo         | lanza_arma  | brota      | explota     | .9 1.1
goblin_chaman       torpe     | baston garras     | sigilo saltos     | martillazo reves        | circulo         | baila       | torbellino | derrite     | 1 1
goblin_minero       pesado    | hombro suelto     | cansado torpe     | mazo bajo               | bombazo         | apoya       | escala     | bruces      | 1 1
goblin_ladron       agazapado | espalda garras    | sigilo ninja      | pinchos cruz            | zarpa_voladora  | pesca       | torbellino | costado     | .85 1
goblin_cocinero     normal    | jarra guardia     | pato torpe        | martillazo tijera       | rafaga          | panza       | escala     | sentado     | .95 1.1
goblin_ingeniero    nervioso  | guardia caderas   | normal sprint     | martillazo reves        | tira_llave      | botones     | piezas     | explota     | .95 1
goblin_bruto        pesado    | hombro ancho      | pesado pesada     | mazazo barrido          | bomba           | rie         | cae        | espaldas    | 1.1 1.1
rey_goblin          altivo    | baston caderas    | chulo pesada      | mazo barrido            | pedrusco        | rie         | escala     | sentado     | 1.1 1.1
orco_guerrero       fiero     | guardia escudo    | fiero carga       | tajo escudazo           | rugido          | escudo      | escala     | bruces      | 1 1.1
orco_berserker      fiero     | garras garras     | fiero loca        | tijera cruz             | remolino        | tic         | cae        | gira        | .85 1.25
orco_lancero        firme     | baston suelto     | marcha sprint     | estocada ensarta        | bombazo         | otea        | rezo       | bruces      | .95 1
orco_carnicero      pesado    | baja jarra        | chulo pesada      | mazo -reves             | bomba           | afila       | escala     | costado     | 1.05 1.1
orco_brujo          mago      | baston garras     | cansado torpe     | vara barrido            | invoca_suelta   | manos       | brota      | desvanece   | 1 1
ogro_garrote        pesado    | hombro ancho      | pesado pesada     | mazazo manotazo         | bomba           | dormita     | despierta  | espaldas    | 1.2 1.1
ogro_bicefalo       torpe     | arrastra ancho    | pesado torpe      | mazazo barrido          | rugido          | rasca       | escala     | sentado     | 1.2 1.1
trol_puente         agazapado | gorila gorila     | pesado nudillos   | zarpas manotazo         | pedrusco        | olfatea     | desdobla   | costado     | 1.1 1.1
trol_escarcha       fiero     | gorila gorila     | nudillos nudillos | aplasta zarpazo         | pedrusco        | sacude      | piezas     | desmorona   | 1.15 1
jefe_orco           altivo    | hombro caderas    | chulo carga       | mazazo giro_tajo        | grito           | cuello      | cae        | rodilla_rey | 1.1 1.2
esqueleto_guerrero  firme     | baja escudo       | marcha torpe      | tajo escudazo           | remolino        | cuello      | piezas     | desmorona   | .95 1
esqueleto_arquero   firme     | suelto baja       | rigido sprint     | arco arco_rodilla       | patada_voladora | reverencia  | escala     | desmorona   | 1 1
esqueleto_mago      mago      | baston garras     | noble noble       | molinete martillazo     | rayo            | manos       | torbellino | desmorona   | 1 1
caballero_muerte    firme     | baston suelto     | marcha carga      | mazo giro_tajo          | carga_tajo      | reza        | rezo       | rodilla_rey | 1.1 1.1
zombi_granjero      torpe     | arrastra zombi    | zombi zombi       | ensarta bajo            | devora          | cuello      | escala     | talado      | 1.1 1
zombi_minero        torpe     | arrastra farol    | zombi zombi       | mazo reves              | bombazo         | otea        | escala     | espaldas    | 1.1 1
momia               torpe     | zombi zombi       | zombi zombi       | agarron zarpas          | onda            | estira      | ataud      | derrite     | 1.1 1
nigromante          mago      | baston libro      | noble noble       | vara molinete           | invoca          | manos       | brota      | desvanece   | 1.05 1
fantasma            fiero     | zombi zombi       | normal loca       | zarpas zarpazo          | grito           | llora       | torbellino | desvanece   | 1 1.1
rey_esqueleto       altivo    | baston caderas    | noble carga       | giro_tajo mazo          | invoca_arma     | cuello      | piezas     | rodilla_rey | 1.1 1.1
espantapajaros      torpe     | hombro colgando   | bailon loca       | barrido bajo            | segadora        | cuelgue     | hilos      | corta_hilos | 1 1.1
hombre_calabaza     fiero     | guardia fardo     | noble carga       | tajo dos_tajos          | -bombazo        | rie         | escala     | decapita    | 1 1.1
bruja_pantano       agazapado | baston garras     | sigilo torpe      | vara dedo               | -bombazo        | rie         | torbellino | derrite     | 1 1
vampiro             altivo    | caderas garras    | noble ninja       | zarpazo zarpas          | zarpa_voladora  | reverencia  | ataud      | desvanece   | .95 1.1
hombre_lobo         fiero     | garras garras     | fiero cuatro      | zarpas bocado           | zarpa_voladora  | aulla       | desdobla   | costado     | .9 1.15
parca               agazapado | hombro farol      | normal noble      | barrido bajo            | segadora        | ordena_ven  | brota      | desvanece   | 1.1 1
rey_calabaza        altivo    | baston caderas    | chulo pesada      | barrido mazo            | bombazo         | rie         | escala     | decapita    | 1.1 1.2
duende_navideno     bailon    | fardo suelto      | saltarin saltos   | punetazo patada         | -bombazo        | baila       | pirueta    | espaldas    | .85 1.1
duende_guardian     firme     | guardia escudo    | marcha rigida     | reves escudazo          | peonza          | saluda      | desfila    | gira        | .95 1
muneco_nieve        bailon    | ancho ancho       | normal loca       | zarpas zarpazo          | rafaga          | saluda      | piezas     | derrite     | .95 1.2
jengibre            bailon    | guardia ancho     | saltarin baile    | tajo giro_tajo          | voltereta       | baila       | pirueta    | desmorona   | .85 1.1
cascanueces         rigido    | baston rigido     | rigido rigida     | estocada barrido        | devora          | reinicia    | desfila    | apaga       | 1 .9
krampus             fiero     | arrastra hombro   | fiero carga       | latigazo -reves         | rugido          | rie         | escala     | bruces      | 1 1.2
yeti                pesado    | gorila gorila     | pesado nudillos   | aplasta manotazo        | pedrusco        | pecho       | cae        | espaldas    | 1.15 1.1
pinguino_guerrero   bailon    | baja alas         | pato pato         | martillazo reves        | panzazo         | baila       | desfila    | espaldas    | .9 1.1
papa_noel_oscuro    altivo    | baston fardo      | chulo pesada      | barrido mazo            | -bombazo        | rie         | cae        | sentado     | 1.1 1.1
raptor              fiero     | garras garras     | fiero sprint      | bocado zarpas           | patada_voladora | olfatea     | pirueta    | costado     | .8 1
gorila              pesado    | gorila gorila     | nudillos nudillos | aplasta manotazo        | apalea          | pecho       | cae        | bruces      | 1.05 1.1
golem_piedra        pesado    | gorila gorila     | pesado pesada     | aplasta manotazo        | pedrusco        | dormita     | piezas     | desmorona   | 1.25 1
golem_hierro_viejo  rigido    | ancho ancho       | rigido rigida     | uno_dos aplasta         | remolino        | reinicia    | piezas     | apaga       | 1.15 .9
golem_lava          fiero     | gorila gorila     | pesado carga      | aplasta gancho          | bomba           | pecho       | escala     | derrite     | 1.15 1.1
golem_hielo         pesado    | ancho garras      | pesado pesada     | manotazo aplasta        | pedrusco        | sacude      | brota      | desmorona   | 1.2 1
ent_ancestral       triste    | garras ancho      | cansado pesada    | manotazo aplasta        | pisoton         | estira      | escala     | talado      | 1.35 .9
golem_cristal       elegante  | punos punos       | noble pesada      | uno_dos gancho          | circulo         | mira_manos  | torbellino | explota     | 1.05 1
elemental_fuego     fiero     | garras garras     | fiero loca        | zarpas zarpazo          | conjuro_vuelo   | baila       | torbellino | derrite     | .9 1.2
elemental_agua      elegante  | baston suelto     | noble ninja       | ensarta barrido         | onda            | vuelta      | brota      | derrite     | 1 1.1
elemental_trueno    nervioso  | punos punos       | saltarin sprint   | uno_dos gancho          | rayo            | tic         | cae        | explota     | .8 1.2
coloso_arena        altivo    | ancho ancho       | pesado pesada     | aplasta punetazo        | apalea          | forzudo     | escala     | desmorona   | 1.3 1
hongo_azul          mago      | baston ancho      | pato pato         | vara molinete           | bombazo         | sombrero    | brota      | explota     | 1 1.1
hombre_sapo         agazapado | baston ancho      | saltarin saltos   | estocada ensarta        | pisoton_aereo   | come        | pirueta    | espaldas    | .9 1.1
hombre_pez          elegante  | baston suelto     | chulo sprint      | ensarta estocada        | bombazo         | sacude      | torbellino | bruces      | 1 1
capitan_pirata      elegante  | guardia caderas   | chulo noble       | estocada dos_tajos      | remolino        | sombrero    | desfila    | gira        | .95 1.1
minotauro           fiero     | hombro punos      | fiero carga       | mazazo barrido          | cornada         | patea       | escala     | bruces      | 1.05 1.2
ciclope             pesado    | arrastra ancho    | pesado pesada     | mazazo manotazo         | pedrusco        | otea        | despierta  | espaldas    | 1.25 1.1
gorgona             elegante  | garras baja       | noble ninja       | zarpas zarpazo          | onda            | estira      | torbellino | costado     | .95 1.1
centauro            firme     | suelto baja       | marcha sprint     | arco arco               | embestida       | otea        | brota      | costado     | 1 1
senor_demonio       altivo    | baston garras     | noble carga       | mazo giro_tajo          | grito           | rie         | cae        | rodilla_rey | 1.1 1.2
grumete_esqueleto   bailon    | guardia guardia   | bailon loca       | tijera cruz             | voltereta       | baila       | pirueta    | desmorona   | .9 1.1
guardia_anubis      firme     | baston suelto     | marcha sprint     | estocada barrido        | remolino        | mira_arma   | rezo       | rodilla_rey | 1.05 1
sacerdote_horus     elegante  | baston rezo       | noble noble       | vara_corta barrido      | conjuro_vuelo   | reza        | torbellino | desvanece   | 1.05 1
guerrero_cobra      fiero     | guardia escudo    | fiero ninja       | tajo escudazo           | devora          | baila       | torbellino | costado     | .9 1.1
cactus_boxeador     boxeador  | punos punos       | saltarin saltos   | uno_dos gancho          | rafaga          | finta       | escala     | espaldas    | .85 1.1
bandido_dunas       agazapado | guardia espalda   | sigilo ninja      | dos_tajos tijera        | salto_tajo      | afila       | pirueta    | gira        | .85 1
genio_lampara       altivo    | cruzados cruzados | chulo loca        | punetazo uno_dos        | circulo         | forzudo     | torbellino | desvanece   | 1 1.1
faraon_eterno       altivo    | baston hombro     | noble noble       | martillazo -barrido     | invoca          | ordena_ven  | ataud      | derrite     | 1.15 1
vikingo_hachero     fiero     | hombro escudo     | chulo carga       | mazo escudazo           | grito           | escudo      | desfila    | espaldas    | 1 1.15
valquiria           firme     | baston escudo     | noble noble       | estocada escudazo       | bombazo         | reza        | cae        | rodilla_rey | .95 1
ulfhednar           fiero     | garras garras     | fiero cuatro      | tijera cruz             | grito           | aulla       | desdobla   | gira        | .85 1.25
escaldo             bailon    | jarra libro       | bailon baile      | mazo reves              | solo            | toca        | desfila    | sentado     | 1 1.1
gigante_escarcha    pesado    | hombro ancho      | pesado pesada     | mazazo barrido          | bomba           | bosteza     | despierta  | talado      | 1.3 1.1
draugr              torpe     | arrastra ancho    | cansado carga     | mazo dos_tajos          | carga_tajo      | cuello      | ataud      | bruces      | 1.1 1.1
hada                elegante  | guardia ancho     | saltarin baile    | vara_corta giro_tajo    | conjuro_vuelo   | vuelta      | torbellino | desvanece   | .8 1.1
fauno               bailon    | caderas caderas   | bailon baile      | patada uno_dos          | patada_voladora | baila       | pirueta    | espaldas    | .85 1.1
driade              elegante  | rezo ancho        | noble ninja       | zarpas barrido          | circulo         | vuelta      | brota      | talado      | 1 1
gnomo_jardin        altivo    | hombro caderas    | pato pato         | martillazo mazo         | pedrusco        | pesca       | brota      | desmorona   | .9 1.2
reina_hadas         altivo    | baston ancho      | noble noble       | vara_corta barrido      | invoca          | levita      | torbellino | desvanece   | 1.1 1
androide_soldado    robot_f   | apunta suelto     | marcha sprint     | dos_pistolas dos_canones    | embestida       | botones     | desdobla   | apaga       | .95 .9
robot_sierra        fiero     | garras garras     | rigido loca       | cruz tijera             | remolino        | reinicia    | piezas     | explota     | .95 1.1
mecha_minero        pesado    | ancho punos       | pesado pesada     | punetazo gancho         | bomba           | botones     | cae        | apaga       | 1.15 1
titan_mecanico      altivo    | ancho ancho       | pesado carga      | aplasta uno_dos         | pedrusco        | reinicia    | cae        | explota     | 1.2 1
samurai             firme     | baja rezo         | noble noble       | tajo_seco giro_tajo     | carga_tajo      | mira_arma   | rezo       | rodilla_rey | .95 1
ninja_sombra        agazapado | espalda guardia   | sigilo ninja      | pinchos dos_tajos       | rafaga          | medita      | pirueta    | desvanece   | .8 1.1
oni                 fiero     | hombro caderas    | chulo carga       | mazazo barrido          | rugido          | rie         | escala     | espaldas    | 1.1 1.2
kappa               torpe     | jarra garras      | pato torpe        | zarpas manotazo         | -pedrusco       | reverencia  | despierta  | espaldas    | .95 1.1
panda_monje         elegante  | baston caderas    | chulo baile       | punetazo patada         | peonza          | come        | desdobla   | sentado     | 1 1.1
tengu               altivo    | jarra baston      | noble ninja       | reves dos_tajos         | conjuro_vuelo   | vuelta      | torbellino | gira        | .9 1.1
shogun_dragon       altivo    | baja baja         | noble carga       | tijera cruz             | remolino        | mira_arma   | rezo       | rodilla_rey | 1.05 1.1
caballero_real      firme     | baja escudo       | marcha noble      | tajo escudazo           | embestida       | reza        | desfila    | rodilla_rey | 1 1
ballestero          firme     | suelto apunta     | sigilo sprint     | dispara dispara_rodilla    | voltereta       | otea        | rezo       | espaldas    | .95 1
portaestandarte     altivo    | estandarte escudo | marcha noble      | estocada barrido        | arenga          | saluda      | desfila    | rodilla_rey | 1.05 1
archimago           mago      | baston libro      | noble noble       | vara_corta molinete     | lee             | levita      | torbellino | desvanece   | 1.05 1
bufon               bailon    | guardia jarra     | bailon baile      | pinchos -reves          | rafaga          | malabar     | pirueta    | gira        | .85 1.2
paladin             firme     | hombro caderas    | marcha noble      | martillazo mazo         | rayo            | reza        | cae        | rodilla_rey | 1.1 1
armadura_hechizada  rigido    | baston rigido     | rigido carga      | mazo giro_tajo          | segadora        | tic         | piezas     | desmorona   | 1.05 1
rey_tirano          altivo    | hombro escudo     | noble pesada      | mazo escudazo           | ordena          | rie         | desfila    | rodilla_rey | 1.1 1.1
marciano            nervioso  | suelto apunta     | sigilo loca       | dispara dispara_cadera  | patada_voladora | botones     | hilos      | derrite     | .9 1.1
astronauta_zombi    torpe     | zombi ancho       | zombi saltos      | zarpas agarron          | zarpa_voladora  | levita      | hilos      | espaldas    | 1.15 1
emperador_galactico altivo    | baston caderas    | noble noble       | vara_corta giro_tajo    | ordena          | levita      | desfila    | explota     | 1.1 1
vaca_loca           boxeador  | punos punos       | saltarin carga    | uno_dos patada          | cornada         | come        | cae        | espaldas    | .95 1.15
cerdo_mosquetero    elegante  | guardia caderas   | chulo noble       | estocada pinchos        | salto_tajo      | sombrero    | pirueta    | costado     | .9 1.1
granjero_furioso    fiero     | baston punos      | cansado torpe     | ensarta barrido         | bombazo         | apoya       | escala     | bruces      | 1 1.1
payaso              bailon    | hombro ancho      | bailon loca       | martillazo mazazo       | -bombazo        | rie         | brota      | explota     | .95 1.25
forzudo             altivo    | ancho ancho       | chulo pesada      | punetazo aplasta        | bomba           | forzudo     | cae        | espaldas    | 1.05 1.1
malabarista         bailon    | bandeja bandeja   | bailon baile      | patada uno_dos          | rafaga          | malabar     | pirueta    | gira        | .9 1.1
mono_platillos      bailon    | ancho ancho       | pato loca         | platillazo zarpas       | platillos       | baila       | piezas     | apaga       | .8 1.2
mimo                elegante  | rezo rezo         | sigilo baile      | punetazo gancho         | onda            | pared       | desdobla   | teatral     | .95 1.1
mago_chistera       elegante  | baston caderas    | noble noble       | vara_corta latigazo     | circulo         | sombrero    | torbellino | desvanece   | 1 1
maestro_ceremonias  altivo    | arrastra baston   | chulo noble       | latigazo giro_tajo      | ordena          | dirige      | desfila    | teatral     | 1.05 1.1
pizza_mutante       torpe     | zombi zombi       | pato torpe        | zarpazo manotazo        | disco           | sacude      | desdobla   | bruces      | 1 1.1
perrito_caliente    fiero     | baston ancho      | pato loca         | ensarta punetazo        | panzazo         | sacude      | brota      | costado     | .9 1.1
helado_gigante      triste    | zombi colgando    | cansado torpe     | manotazo aplasta        | pedrusco        | llora       | cae        | derrite     | 1.15 1
zanahoria_lancera   firme     | baston suelto     | saltarin saltos   | estocada pinchos        | salto_tajo      | otea        | escala     | talado      | .85 1.1
sushi_ronin         firme     | baja rezo         | noble ninja       | tajo_seco dos_tajos     | salto_tajo      | medita      | desdobla   | rodilla_rey | .85 1
brocoli_bruto       pesado    | punos punos       | pesado pesada     | gancho aplasta          | apalea          | forzudo     | escala     | talado      | 1.1 1.1
guerrero_mascara    agazapado | baston escudo     | fiero sprint      | estocada escudazo       | bombazo         | baila       | hilos      | bruces      | .9 1.15
chaman_jaguar       fiero     | garras escudo     | fiero ninja       | zarpas -escudazo        | zarpa_voladora  | aulla       | desdobla   | costado     | .85 1.1
mono_ladron         nervioso  | gorila garras     | nudillos cuatro   | zarpas manotazo         | bombazo         | rasca       | pirueta    | espaldas    | .8 1.2
sombra              agazapado | zombi garras      | sigilo ninja      | zarpas zarpazo          | zarpa_voladora  | tic         | brota      | desvanece   | .95 1.1
cultista            mago      | espalda libro     | noble torpe       | pinchos tajo            | lee             | reza        | rezo       | bruces      | 1 1
sabio_tentaculos    mago      | baston rezo       | noble noble       | vara_corta zarpas       | conjuro_vuelo   | levita      | torbellino | derrite     | 1.1 1
heraldo_vacio       altivo    | baston ancho      | noble carga       | barrido bajo            | invoca_arma     | levita      | brota      | desvanece   | 1.15 1.1
soldado_plomo       rigido    | rigido rigido     | rigido rigida     | dispara dispara_rodilla    | lanza           | saluda      | desfila    | tieso       | .95 .8
muneca_trapo        torpe     | colgando colgando | saltarin torpe    | punalada manotazo       | grito           | remienda    | hilos      | corta_hilos | 1 1.3
robot_cuerda        rigido    | punos punos       | rigido rigida     | uno_dos punetazo        | peonza          | reinicia    | desfila    | apaga       | .9 .9
marioneta           torpe     | bandeja colgando  | bailon loca       | zarpas patada           | zarpa_voladora  | cuelgue     | hilos      | corta_hilos | .95 1.25
monstruo_bloques    pesado    | ancho ancho       | pesado saltos     | aplasta uno_dos         | apalea          | forzudo     | piezas     | desmorona   | 1.05 1
oso_peluche         torpe     | hombro ancho      | pesado torpe      | aplasta agarron         | bomba           | remienda    | cae        | sentado     | 1.2 1.1
"""

# id porte | andar correr | golpe1 golpe2 | habilidad | gesto | entrada | muerte | ritmo fuerza
CUADRUPEDOS = """
gato_negro         acecha     | acecha brinco     | zarpazo dentellada       | presa      | lame      | salta      | lado       | .8 1.1
reno_furioso       alerta     | noble galope      | cornada coz              | embiste    | escarba   | salta      | encabrita  | .95 1.1
lobo_sombrio       acecha     | trote galope      | dentellada zarpazo       | presa      | aulla     | salta      | lado       | .9 1.1
jabali_acorazado   nervioso   | trote pesada      | cornada cornada_lado     | embiste    | escarba   | madriguera | vuelca     | .85 1.1
oso_pardo          pesado     | pesado pesada     | dos_zarpas zarpazo       | derriba    | sienta    | levanta    | patas      | 1.05 1.1
tigre_sable        acecha     | acecha galope     | sacudon zarpazo          | presa      | bosteza   | salta      | lado       | .9 1.1
rinoceronte        pesado     | pesado pesada     | cornada cornada_lado     | embiste    | escarba   | levanta    | vuelca     | 1.1 1
toro_infernal      nervioso   | paso galope       | cornada cornada_lado     | embiste    | escarba   | madriguera | encabrita  | .95 1.15
cocodrilo          tranquilo  | reptil reptil     | sacudon coletazo         | presa      | bosteza   | madriguera | vuelca     | .95 1.1
tortuga_ancestral  tranquilo  | reptil reptil     | dentellada tope          | terremoto  | bosteza   | madriguera | patas      | 1.3 1
esfinge            alerta     | noble galope      | zarpazo dos_zarpas       | derriba    | reina     | levanta    | patas      | 1.1 1
camello_guerra     alerta     | noble trote       | dentellada coz           | placaje    | pasta     | levanta    | patas      | 1.05 1.05
mamut              pesado     | pesado pesada     | cornada pisoton          | derriba    | trompa    | cae        | lado       | 1.2 .95
morsa_colmillos    pesado     | reptil reptil     | dentellada cornada_lado  | terremoto  | aulla     | madriguera | patas      | 1.1 1
unicornio          alerta     | noble galope      | cornada coz              | embiste    | relincha  | salta      | encabrita  | .95 1
ciervo_espiritu    alerta     | noble brinco      | cornada pisoton          | brinco     | pasta     | brota      | esfuma     | 1 1
triceratops        pesado     | pesado pesada     | cornada cornada_lado     | embiste    | escarba   | levanta    | otro_lado  | 1.1 1
estegosaurio       cabizbajo  | pesado pesada     | coletazo tope            | terremoto  | pasta     | madriguera | patas      | 1.15 1
anquilosaurio      cabizbajo  | pesado reptil     | coletazo tope            | terremoto  | escarba   | madriguera | patas      | 1.05 1
braquiosaurio      tranquilo  | pesado pesada     | pisoton dentellada       | derriba    | pasta     | levanta    | otro_lado  | 1.35 .8
perro_robot        rigido     | rigido trote      | dentellada tope          | brinco     | cola      | cae        | apaga      | .85 1
kitsune            alerta     | acecha brinco     | zarpazo dentellada       | presa      | estira    | brota      | esfuma     | .9 1.05
jinete_real        alerta     | trote galope      | pisoton cornada          | embiste    | relincha  | salta      | encabrita  | 1 1
oveja_explosiva    nervioso   | paso brinco       | tope cornada             | embiste    | sacude    | brota      | revienta   | .85 1.1
cabra_montesa      alerta     | trote brinco      | tope coz                 | embiste    | pasta     | salta      | otro_lado  | .85 1.1
conejo_asesino     nervioso   | salto brinco      | dentellada zarpazo       | presa      | rasca     | madriguera | lado       | .7 1.2
elefante_circo     pesado     | noble pesada      | dos_zarpas pisoton       | derriba    | trompa    | cae        | patas      | 1.15 .95
leon_aros          alerta     | paso galope       | zarpazo sacudon          | presa      | aulla     | salta      | lado       | .95 1.1
rana_venenosa      nervioso   | salto brinco      | lengua dentellada        | brinco     | croa      | cae        | vuelca     | .8 1.1
camaleon           cabizbajo  | reptil reptil     | lengua coletazo          | aliento    | olfatea   | brota      | otro_lado  | 1.1 1
hipopotamo         pesado     | pesado pesada     | dentellada sacudon       | placaje    | bosteza   | madriguera | vuelca     | 1.1 1.05
sabueso_vacio      jadea      | acecha galope     | sacudon dentellada       | presa      | cola      | brota      | esfuma     | .85 1.15
"""
BALANCIN = """
caballito_balancin baila      | 1.6 8 | cornada cornada_lado | embiste    | relincha   | cae        | revienta   | .95 1
"""
DINOSAURIOS = """
tiranosaurio       rey        | pesado pesada     | bocado bocado_lado       | rugido     | olfatea   | irrumpe    | lado       | 1.15 1
dilofosaurio       acecha     | acecha sprint     | bocado_lado zarpa        | escupe     | sacude    | irrumpe    | lado       | .9 1.1
paquicefalosaurio  nervioso   | paso sprint       | testa coletazo           | terremoto  | escarba   | irrumpe    | voltea     | .9 1.1
espinosaurio       rey        | pesado pesada     | bocado coletazo          | remolino   | bosteza   | madriguera | morro      | 1.1 1
parasaurolofo      tranquilo  | paso sprint       | pisoton coletazo         | rugido     | canta     | cascaron   | lado       | 1.05 1
cazador_xeno       acecha     | acecha sprint     | zarpa bocado             | escupe     | olfatea   | cae        | voltea     | .85 1.15
gallo_pelea        ave        | ave ave           | picoteo aletazo          | salto      | canta     | cascaron   | voltea     | .75 1.1
ganso_furioso      ave        | pato pato         | bocado aletazo           | embiste    | acicala   | irrumpe    | morro      | .8 1.15
pavo_rey           ave        | pesado pesada     | picoteo pisoton          | rugido     | pavonea   | cae        | lado       | 1.1 1
dino_goma          juguete    | rigido rigido     | bocado coletazo          | remolino   | rasca     | cascaron   | desinfla   | .85 1.1
"""
VOLADORES = """
murcielago_vampiro nervioso   | 1.5 24 | mordisco garras          | picado         | sacude    | desciende | barrena      | .8 1
avispa_asesina     nervioso   | 1.5 26 | aguijon mordisco         | picado         | otea      | desciende | barrena      | .75 1
dragon_rojo        sereno     | 1.4 18 | mordisco garras          | aliento        | tonel     | desciende | desploma     | 1.15 1
dragon_hielo       acecha     | 1.4 18 | mordisco coletazo        | aliento        | sacude    | desciende | barrena      | 1.15 1
grifo              curioso    | 1.5 20 | garras aletazo           | picado         | planea    | desciende | desploma     | 1 1
fenix              sereno     | 1.5 22 | aletazo garras           | aliento        | rizo      | remolino  | esfuma       | 1 1
ojo_flotante       acecha     | 1.5 14 | embiste mordisco         | conjura        | parpadea  | infla     | estalla      | .95 1
mantarraya         sereno     | 1.4 16 | aguijon aletazo          | picado         | tonel     | desciende | panza_arriba | 1.1 1
buho_sabio         curioso    | 1.5 20 | garras mordisco          | conjura        | otea      | desciende | desploma     | 1 1
pterodactilo       acecha     | 1.5 24 | mordisco garras          | picado         | planea    | desciende | barrena      | 1 1
guacamayo          baila      | 1.6 24 | mordisco aletazo         | picado         | rizo      | desciende | panza_arriba | .8 1
tiburon_aereo      acecha     | 1.6 10 | mordisco coletazo        | picado         | vueltas   | emerge    | panza_arriba | .95 1
pez_linterna       curioso    | 1.5 8  | mordisco embiste         | conjura        | tiembla   | infla     | panza_arriba | 1 1
devorador_estelar  acecha     | 1.5 10 | embiste_giro mordisco    | picado         | tonel     | estrella  | estalla      | 1.05 1
pirana_voladora    nervioso   | 1.7 10 | mordisco embiste_giro    | picado         | sacude    | emerge    | panza_arriba | .7 1
caballito_mar      sereno     | 1.5 14 | embiste coletazo         | conjura        | vueltas   | remolino  | desploma     | 1 1
drakkar_maldito    flota      | 1.4 8  | embiste coletazo         | conjura        | rie       | emerge    | apaga        | 1.15 1
dron_vigilante     acecha     | 1.5 16 | embiste embiste_giro     | bombarda       | otea      | desciende | barrena      | .85 1
farolillo          flota      | 1.5 16 | tapazo embiste           | conjura        | rie       | infla     | apaga        | .95 1
platillo_volador   curioso    | 1.6 16 | embiste embiste_giro     | conjura_giro   | vueltas   | estrella  | barrena      | .9 1
cerebro_flotante   nervioso   | 1.5 14 | chispazo embiste         | conjura        | tiembla   | infla     | estalla      | .95 1
dona_glaseada      baila      | 1.6 12 | embiste_giro brazada     | tornado        | vueltas   | remolino  | desploma     | .9 1
libro_maldito      nervioso   | 1.5 18 | tapazo mordisco          | conjura        | sacude    | remolino  | desploma     | .85 1
espejo_embrujado   flota      | 1.5 14 | brazada tapazo           | conjura        | rie       | remolino  | estalla      | 1 1
cristal_vacio      flota      | 1.5 12 | embiste_giro chispazo    | conjura_giro   | parpadea  | estrella  | estalla      | 1 1
"""
INSECTOS = """
arana_cueva        nervioso   | 1.7 5 | muerde patadas           | salto          | acicala     | hilo    | ovillo     | .8 1
arana_lava         acecha     | 1.6 4 | patadas muerde           | escupe         | amenaza     | excava  | revienta   | .9 1
escorpion          acecha     | 1.6 3 | pinza aguijon            | pincha         | amenaza     | excava  | espatarra  | .85 1
cangrejo_coloso    curioso    | 1.5 2 | dos_pinzas pinza         | aplasta        | amenaza     | excava  | ovillo     | 1.05 1
escarabajo         sereno     | 1.5 4 | topetazo muerde          | aplasta        | alas        | huevo   | ovillo     | .9 1
mantis             acecha     | 1.6 5 | guadanas -pinza          | salto          | acicala     | huevo   | espatarra  | .85 1
hormiga_soldado    nervioso   | 1.7 4 | muerde topetazo          | salto          | otea        | excava  | ovillo     | .7 1
reina_arana        acecha     | 1.5 3 | patadas muerde           | aplasta        | vuelta      | hilo    | ovillo     | 1.15 1
cangrejo_ermitano  nervioso   | 1.6 3 | pinza -pinza             | aplasta        | tamborilea  | huevo   | espatarra  | .85 1
arana_mecanica     acecha     | 1.6 4 | patadas topetazo         | escupe         | vuelta      | hilo    | revienta   | .9 1
taco_escorpion     baila      | 1.6 4 | dos_pinzas aguijon       | pincha         | tamborilea  | huevo   | espatarra  | .85 1
"""
SERPIENTES = """
ciempies           nervioso   | 1.7 6 | muerde azota             | enrosca        | baila     | desenrosca | retuerce   | .9 1
planta_carnivora   curioso    | 1.4 4 | traga muerde             | escupe         | baila     | planta     | desploma   | 1 1
gusano_arena       sereno     | 1.6 6 | traga azota              | enrosca        | traga     | surge      | hunde      | 1.1 1
serpiente_mundo    acecha     | 1.4 4 | muerde azota             | maremoto       | otea      | surge      | desploma   | 1.3 1
caracol_gigante    sereno     | 1.4 3 | muerde azota             | escupe         | esconde   | surge      | desploma   | 1.2 1
dragon_oriental    baila      | 1.5 6 | azota muerde             | escupe         | baila     | desenrosca | retuerce   | 1.05 1
serpiente_emplumada baila     | 1.4 5 | muerde azota             | maremoto       | otea      | desenrosca | desploma   | 1.2 1
"""
GELATINAS = """
calabaza_saltarina nervioso   | 1.5 8 | bocado cabezazo          | bomba          | rie        | brota  | estalla      | .85 1
slime_acido        sereno     | 1.5 6 | bocado cabezazo          | escupe         | burbuja    | gotea  | charco       | .9 1
slime_magma        nervioso   | 1.5 6 | plancha bocado           | bomba          | burbuja    | gotea  | estalla      | 1 1
rey_slime          sereno     | 1.4 5 | plancha manotazo         | bomba          | rie        | gotea  | charco       | 1.2 1
hongo_rojo         curioso    | 1.5 8 | cabezazo manotazo        | bomba          | botecitos  | brota  | de_espaldas  | .85 1
tocon_viviente     acecha     | 1.4 6 | manotazo bocado          | bomba          | duerme     | brota  | vuelca       | 1.1 1
tostadora_asesina  motor      | 1.5 8 | bocado giro              | escupe         | sacude     | cae    | desmonta     | .85 1
caja_sorpresa      curioso    | 1.5 8 | portazo bocado           | bomba          | sorpresa   | cae    | desmonta     | .95 1
hamburguesa        baila      | 1.5 8 | portazo plancha          | bomba          | botecitos  | monta  | desmonta     | .9 1
rey_pastel         sereno     | 1.4 5 | manotazo giro            | bomba          | rie        | monta  | charco       | 1.15 1
totem_viviente     sereno     | 1.4 6 | giro cabezazo            | bomba          | columna    | monta  | desmonta     | 1.1 1
reloj_maldito      motor      | 1.4 6 | -manotazo cabezazo       | campanada      | mira       | cae    | de_espaldas  | 1.05 1
patito_goma        baila      | 1.5 8 | cabezazo giro            | escupe         | botecitos  | cae    | vuelca       | .85 1
mimico             acecha     | 1.6 8 | portazo -giro            | salto          | sorpresa   | cae    | de_espaldas  | .9 1
"""
TENTACULOS = """
pulpo_pirata       curioso    | 1.5 6 | latigo barrido           | helice         | saluda  | cae    | desploma   | .9 1
kraken             acecha     | 1.4 3 | latigo abrazo            | machaca        | ola     | surge  | desploma   | 1.3 1
medusa_electrica   flota      | 1.5 10 | abrazo latigo           | conjura        | infla   | abre   | desploma   | 1.1 1
tripode_marciano   motor      | 1.4 5 | latigo barrido           | conjura        | otea    | cae    | desploma   | 1.05 1
planta_alien       nervioso   | 1.4 4 | abrazo latigo            | conjura        | ola     | surge  | encoge     | 1 1
horror_reptante    acecha     | 1.5 5 | barrido abrazo           | conjura        | infla   | surge  | encoge     | 1.05 1
"""
MAQUINAS = """
canon_viviente     motor      | 1.6 4 | dispara doble            | acelera        | silbato   | cae         | descuajaringa | 1 1
tanque_bot         acecha     | 1.5 2 | doble dispara            | bandazos       | otea      | cae         | revienta      | 1.05 1
monorrueda         baila      | 1.7 8 | brazo -brazo             | trompo         | balanceo  | llega       | vuelca        | .85 1
catapulta          motor      | 1.4 2 | catapulta dispara        | acelera        | motor     | monta       | descuajaringa | 1.1 1
rover_lunar        curioso    | 1.5 3 | dispara doble            | bandazos       | otea      | cae         | vuelca        | .95 1
tractor_poseido    motor      | 1.6 3 | embiste caballito        | acelera        | motor     | desentierra | revienta      | 1.05 1
tren_juguete       motor      | 1.6 2 | embiste caballito        | bandazos       | silbato   | llega       | descuajaringa | .9 1
"""


def _lee(texto):
    out = {}
    for linea in texto.strip().splitlines():
        cab, *resto = (c.strip() for c in linea.split("|"))
        mid, porte = cab.split()
        out[mid] = [porte] + resto
    return out


FICHAS = {"bipedos": _lee(BIPEDOS)}
BESTIAS = {mid: (clase, f) for clase, texto in (("cuadrupedos", CUADRUPEDOS), ("balancin", BALANCIN), ("dinosaurios", DINOSAURIOS), ("voladores", VOLADORES), ("insectos", INSECTOS),
                                                ("serpientes", SERPIENTES), ("gelatinas", GELATINAS), ("tentaculos", TENTACULOS), ("maquinas", MAQUINAS)) for mid, f in _lee(texto).items()}


def anima(m):
    """Sustituye las animaciones de serie por las de la ficha del mob, si la tiene."""
    f = FICHAS["bipedos"].get(m.id)
    if f:
        from bipedos import bipedo
        porte, manos, andares, golpes, especial, gesto, entra, muere, nums = f
        ritmo, fuerza = map(float, nums.split())
        bipedo(m, porte, manos, andares, golpes, especial, gesto, entra, muere, ritmo, fuerza)
    elif m.id in BESTIAS:
        from bestias import bestia
        clase, (porte, *resto, nums) = BESTIAS[m.id]
        bestia(m, clase, porte, *resto, *map(float, nums.split()))
