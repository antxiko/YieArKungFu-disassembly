# Por dentro

## Empezar

Desensamblado comentado de **Yie Ar Kung-Fu**, el RC-725 de Konami para MSX,
un cartucho de 16 KB en la página 1 (0x4000–0x7FFF). Vuelve a ensamblar dando
la ROM exacta, byte a byte, y sus 16.384 bytes están todos explicados.

### El cartucho no está aquí

Ningún repositorio distribuye el juego. Pon tu propio volcado en la raíz como
`yiear.rom`, 16384 bytes, sha256

    644c78c7d20bb30802888b513b384cf0ce4f9d8b6fd490f30e6211ac92274848

`make comprueba` lo verifica.

De este cartucho circulan **dos volcados**, que los archivos llaman *easy* y
*hard*. El listado es el de la versión fácil, la de arriba. Si tienes también
la otra, ponla como `yiear_hard.rom` y `tools/coteja_builds.py` las compara;
el resultado está en [Hallazgos](CURIOSIDADES.html).

### Qué hace cada orden

    make            traza el flujo, monta el listado, lo reensambla y pasa los tests
    make verify     la prueba que decide: reensamblar tiene que devolver la ROM
    make sanity     que no quede un byte sin explicar, y que ningún dato salga como código
    make densidad   cuánto está comentado, rutina por rutina
    make imagenes   dibuja los bloques de datos gráficos, para mirarlos
    make web        rehace este sitio desde la ROM y las notas

### Cómo está montado

El listado no se edita a mano: `tools/mkasm.py` lo genera a partir de un trazado
del flujo y de un fichero de notas ancladas a direcciones, así que los
comentarios sobreviven a un retrazado. El trazador sigue el flujo desde los
puntos de entrada; los que no puede deducir solo —el gancho de la interrupción
y las quince tablas de despacho— están declarados en `src/yiear.entries`, cada
uno con su justificación.

Las imágenes de la portada no son capturas. Las dibuja `tools/pantallas.py`
ejecutando en Python los pasos del propio cartucho: el intérprete de guiones de
0x442C, el de listas de tiles de 0x44A6, los rellenos y el espejo de 0x4C46. Y
no se dan por buenas: `tools/omsx_vram.tcl` vuelca la VRAM de openMSX durante
una partida y se compara byte a byte. La tabla de color sale con **cero
diferencias de 6.144 bytes** y la de patrón con **cero de 6.144**.

### Las herramientas

    tools/z80trace.py        el trazado del flujo, con las tablas declaradas
    tools/mkasm.py           el listado, desde el trazado y las notas
    tools/guiones.py         el intérprete de guiones de 0x442C, en Python
    tools/textos.py          el alfabeto de tiles y el intérprete de listas
    tools/pantallas.py       las pantallas, montadas paso a paso
    tools/cierra_datos.py    dónde acaba cada bloque, ejecutando su intérprete
    tools/apunta_a.py        quién apunta a un rango, buscando en los 16 KB
    tools/coteja_builds.py   las dos compilaciones, cotejadas por instrucción
    tools/presupuesto.py     el reparto de los 16.384 bytes
    tools/densidad.py        cuánto está comentado, rutina por rutina

## El cartucho

16.384 bytes en la página 1, de 0x4000 a 0x7FFF. La BIOS lee la cabecera `AB`
y llama a INIT.

### La cabecera

Los diez primeros bytes son `41 42 10 40 00 00 00 00 00 00`: declara **solo
INIT**, y aquí INIT está pegado a la cabecera, en 0x4010. Ni STATEMENT, ni
DEVICE, ni TEXT.

### El reparto de los 16.384 bytes

| | bytes | |
|---|---|---|
| código trazado | 7.494 | 45,7 % |
| datos identificados | 8.890 | 54,3 % |
| **sin explicar** | **0** | **0,0 %** |

Lo cuenta `tools/presupuesto.py`, que cruza el trazado del flujo con los rangos
declarados en las notas. La comprobación no es que las cifras cuadren: es que
**cada rango tenga nombre y explicación**.

### El mapa de VRAM

Los ocho valores de 0x4503, de R0 a R7, son `02 E2 0E 7F 07 76 03 E0`, y de ahí
sale el mapa entero:

| | dónde | de qué registro |
|---|---|---|
| COLOR | 0x0000 | R3 = 0x7F |
| PATRONES DE SPRITE | 0x1800 | R6 = 0x03 |
| PATRONES | 0x2000 | R4 = 0x07 |
| NOMBRES | 0x3800 | R2 = 0x0E |
| ATRIBUTOS DE SPRITE | 0x3B00 | R5 = 0x76 |

R3 y R4 **no son direcciones**: son un bit de base y una máscara. Lo que dicen
es color abajo y patrón arriba, al revés de lo habitual. Y R1 = 0xE2, con el bit
1 puesto y el 0 a cero, quiere decir **sprites de 16x16 sin ampliar**.

Estos ocho valores son los mismos que los de otros dos cartuchos de la misma
familia salvo R7, el color de borde.

### Los dos intérpretes de dibujo

El cartucho no guarda volcados de VRAM: guarda programas cortos que se
interpretan. Hay dos, y conviene no confundirlos.

**GUIONES** (el intérprete de 0x442C). Escriben por el **puerto de datos** del
VDP, byte a byte, con dos comandos:

    0x00           fin
    0x80           encadena: los dos bytes siguientes son una dirección
                   de VRAM nueva, BYTE BAJO PRIMERO
    n (bit 7 a 0)  relleno: el byte siguiente, repetido n veces
    n (bit 7 a 1)  copia cruda de (n and 0x7F) bytes

**LISTAS DE TILES** (el de 0x44A6). Escriben en la tabla de **nombres** con
WRTVRM, un tile por byte, pasándolo por una máscara que decide si se dibuja o
se borra:

    0xFF   fin
    0xFE   encadena, igual que el 0x80 del otro
    resto  el byte es un tile

Y toda lista empieza por su dirección, porque 0x449E —la puerta normal— solo
pone la máscara y **cae dentro** de 0x44A0, que es el cuerpo del comando 0xFE:
lo primero que hace es leerse dos bytes. La única entrada que se salta eso es
0x449A.

### El alfabeto

No es ASCII. La A es el tile **0x21** y de ahí seguidas hasta la Z en 0x3A; los
dígitos van del 0x10 al 0x19, el espacio es el 0x20 —y el 0x00, el tile vacío,
hace el mismo papel— y el círculo del copyright es el 0x1A.

No hace falta suponerlo: KONAMI, PERFECT y GAME OVER se leen solas con ese
reparto y ninguna otra alineación las da.

### Las quince tablas de despacho

El cartucho despacha de dos maneras. La primera, 0x4071, tiene **la tabla
escrita detrás del propio `call`**: `pop hl` la coge de la pila, A por dos entra
en ella, y el puntero que salga se ejecuta con `jp (hl)`. Como el retorno se ha
sacado de la pila, eso no vuelve.

La segunda, 0x7375, indexa una tabla de tablas por el oponente y despacha la que
salga.

Sin declarar las quince, el trazado estático se queda muy corto: solo las seis
del reparto por oponente esconden **315 bytes de código**.

### Las dos compilaciones

**Hay dos cartuchos distintos de Yie Ar Kung-Fu**, y no se juegan igual. Esto
es lo que lleva cada uno:

|  | fácil | difícil |
|---|---|---|
| sha256 | `644c78c7…` | `61c86ad4…` |
| cada cuánto reacciona el oponente | siempre **1 cuadro de cada 32** | **1 de cada 32, 16 u 8**, según el nivel |
| el arma larga de CHEN | dura 18 cuadros y crece hasta 8 | dura 22 y crece hasta 10 |
| los tres umbrales de altura | tres `cp` en línea | una tabla de tres bytes, con un valor cambiado |
| la marca oculta de Konami | **no la lleva** | **la lleva**: RC-725 y el título en katakana |
| este repositorio | **es el que está desensamblado** | cotejada instrucción a instrucción |

En el nivel más alto, el oponente del cartucho difícil reacciona **cuatro veces
más a menudo** que el del fácil, y en el fácil eso no pasa en ningún nivel. Lo
demás son cinco constantes y un cambio de forma.

Byte a byte las dos difieren en 15.618 de 16.384, el 95,3 %. Esa cifra no vale
nada: las dos están relocalizadas. Por instrucción comparten el **97,0 %**. El
detalle de cada diferencia está en [Hallazgos](CURIOSIDADES.html), y lo produce
`tools/coteja_builds.py`.

## El código

### Todo pasa dentro de la interrupción

INIT (0x4010) engancha el manejador a mano: pone un `0xC3` —o sea un `jp`— en
H.KEYI (0xFD9A) y la dirección 0x4043 detrás, deja la pila en 0xE400, borra
0xE000–0xE3FF con un `ldir`, carga los gráficos y se planta en un salto a sí
mismo. A partir de ahí **el juego entero corre dentro de la interrupción**.

El manejador de 0x4043 lee el estado del VDP, le da un cuadro al motor de
sonido, y con el candado de 0xE006 abierto lee los mandos y hace el cuadro de
juego. Al salir vuelve a mirar el estado: si hay otra interrupción pendiente,
le da otro cuadro al sonido.

### El reparto por escenas

0xE000 es la **escena** —de 0 a 8, la tabla de 0x409F— y 0xE001 el **paso**
dentro de ella. Cada escena empieza con una cadena de `djnz`, que es la manera
más corta de escribir un `switch`: B entra valiendo el paso, y cada `djnz` lo
baja uno y salta si todavía no ha llegado a cero.

La escena 0 es la portada: el paso 0 monta la pantalla entera, el 1 dibuja el
VIDEO CARTRIDGE, el 2 lo borra y el 3 pinta el logotipo y el PUSH SPACE KEY.

### Los mandos

Se leen el joystick y el teclado por separado y se juntan con un `or`, así que
da igual con qué se juegue. La clave es que los dos acaban en la misma
disposición de bits, la del puerto A del PSG:

    bit 0  arriba        bit 3  derecha
    bit 1  abajo         bit 4  disparo A
    bit 2  izquierda     bit 5  disparo B

Para llegar ahí desde el teclado hacen falta **cinco rotaciones encadenadas**,
que es lo que hace 0x453F. Que las cinco cuadran no es una suposición: con el
reparto normal de la matriz del MSX —fila 8 con SPACE en el bit 0, LEFT en el 4,
UP en el 5, DOWN en el 6 y RIGHT en el 7— cada `and` cae exactamente en su
sitio.

Con el bit 6 de 0xE002 a cero no hay nadie jugando y 0x4564 se inventa los
mandos: es como corre la secuencia de atracción, avanzando por la lista de
0x55DE una posición cada 0x20 cuadros.

### Cómo se monta el jugador

El jugador es **de sprites**. 0x4FBE reparte los seis patrones de 0x50A6 por el
campo de patrón de los seis primeros sprites —de dos en dos, para no tocar
coordenadas ni color— y luego ejecuta la receta que 0xE154 elija en la tabla de
0x50AC.

Una receta es una tira de campos con el **nibble alto por marca**:

| marca | qué hace |
|---|---|
| 0x7- | el nibble bajo va a 0xE174, el mapa de bits que consultan los golpes |
| 0x8- | el nibble bajo va a 0xE172, la pose con la que se comprueba el golpe; y en medio del bucle, cierra la lista |
| 0xF- | el nibble bajo sirve para calcular la X del golpe, 0xE171 |
| resto | bytes de sprite: el primero se suma a la Y y el segundo a la X |

Y hay **dos cuerpos**, no uno. Mirando a la derecha se usa 0x5064, que suma
directamente. Mirando a la izquierda, 0x5021 se lee del propio dato un puntero
a otra receta y ejecuta 0x5028, que además **espeja** la segunda coordenada con
`ld a,010h / add a,(hl) / neg / add a,b`.

### Cómo se monta el oponente

El oponente es **de tiles**. 0x5374 escribe números de tile en la tabla de
nombres: baja hasta la fila que diga 0xE182, coloca la columna con 0xE183 y
copia el bloque fila a fila con LDIRVM.

Lo que tiene de particular son las cuentas de 0x5387 a 0x53C1, que **recortan**:
si la figura se sale por la izquierda o por la derecha de las treinta y dos
columnas, se acorta la anchura y se corre el origen, en vez de dibujar encima
de la fila siguiente.

Y las poses vienen comprimidas. 0x541D las descomprime a 0xE280 con tres
comandos —`0xF-` para tiles correlativos, `0xE-` para huecos y cualquier otro
byte para un tile suelto— y, si la pose es impar, 0x5454 vuelve a escribirlas
al revés en 0xE2D0 cambiando cada tile por su gemelo.

### Las cajas de golpe

0x52F5 coge de la receta del oponente cuatro bytes, les suma la X de 0xE16E y
con cada uno escribe una **pareja** en 0xE198: el valor y el valor más 10, más
8, más 6 y más 6. Son cuatro tramos horizontales, cada uno con su principio y
su final, de mayor a menor anchura.

Y 0x4A0F es quien los usa: coge la X del golpe en 0xE171 y mira si cae dentro
de uno. Antes hay tres cortes —el bit de 0xE173 que toca a la pose, que la pose
del oponente no sea de 0x0E para arriba, y que la Y del jugador haya llegado a
0x72—.

La altura del golpe la lleva aparte la tabla de 0x4B54: tres valores, 0x84, 0x91
y 0x9F, o sea alto, medio y bajo.

### El motor de sonido

Tres voces, con la tabla de canales en RAM y **ocho bytes por canal**. Hay dos
zonas: 0xE01A para la música y 0xE032 para los efectos, y el número de melodía
decide en cuál va —por debajo de 8 es efecto, de 8 para arriba música, y de 0x0C
para arriba se usan tres canales en vez de dos—.

Los seis bits bajos del número son el índice de la tabla de punteros de 0x7DB6,
que tiene veintiuna entradas. La primera no apunta a ninguna parte, así que el
reparto útil va de la 1 a la 20, y esas veinte van a **dieciséis melodías
distintas**: varias comparten la de 0x7FEF, que es un solo 0xFF, o sea la
melodía que no suena.

Hay dos formatos de melodía. El corto trae duración, envolvente y notas. El
largo, que se usa cuando el bit 7 del número está puesto, añade la unidad de
duración, el decaimiento, la **octava** y el medio tono.

**Las notas.** La tabla de 0x7DAC tiene diez valores: 106, 100, 95, 89, 84, 80,
75, 71, 67 y 63. La razón entre cada uno y el siguiente es 1,06, que es justo la
del semitono (2 elevado a 1/12 = 1,0595): son **diez semitonos seguidos**. Y son
un **divisor** del PSG, no una velocidad ni una frecuencia: cuanto más bajo, más
aguda la nota. La octava se aplica duplicando el divisor, que es bajar una
octava cada vez.

**La prioridad.** Cuando se entra por 0x7BCC con D a cero —que es como entra
todo el juego— la melodía se toca sin más. Pero desde dentro del propio motor se
entra con D = 1, y entonces 0x7BF3 compara con la que ya suena en ese canal y
**no la pisa** si la de ahora es igual o más alta.

## En el emulador

Las imágenes de este sitio no son capturas: las monta `tools/pantallas.py`
ejecutando en Python los pasos del propio cartucho. Mirarlas no basta para
darlas por buenas, así que se comparan **byte a byte** con la VRAM de verdad.

### Cómo se saca la VRAM de verdad

`tools/omsx_vram.tcl` deja correr el juego en openMSX y, en varios instantes,
vuelca los 16 KB de VRAM, los ocho registros del VDP y las variables que dicen
qué se estaba dibujando:

    "C:/Program Files/openMSX/openmsx.exe" -machine Philips_VG_8020 \
        -cart yiear.rom -script tools/omsx_vram.tcl

No pone ningún punto de ruptura. Todo el juego corre dentro de la interrupción
de 0x4043 y un `bp` ahí ahoga al emulador, así que los volcados van por reloj
emulado. Lleva además un perro guardián de tiempo real: un guion roto no puede
colgar el emulador indefinidamente.

### El resultado

Comparando la VRAM que monta `pantallas.py` con la que openMSX tiene a los 120
segundos de partida:

| tabla | bytes | distintos |
|---|---|---|
| COLOR (0x0000–0x17FF) | 6.144 | **0** |
| PATRONES (0x2000–0x37FF) | 6.144 | **0** |
| NOMBRES (0x3800–0x3AFF) | 768 | 43 |
| PATRONES DE SPRITE (0x1800–0x1FFF) | 2.048 | 520 |

Las dos tablas grandes salen **exactas**. Lo que no coincide es lo que el juego
reescribe cada cuadro y que el montaje no tiene por qué poner:

- en la tabla de nombres, las cifras del marcador, el nombre del oponente y los
  tiles con que está dibujado el luchador en ese instante;
- en los patrones de sprite, la pose del jugador en ese cuadro, que se redibuja
  encima de las figuras que dejó el arranque.

### La trampa de los buffers

Los patrones de sprite y una parte de los tiles se reutilizan varias veces por
cuadro. Si un volcado sale "todo distinto menos una cosa", el fallo no es el
formato: es el **momento** en que se ha volcado.

Por eso el volcado que vale para comparar es uno tomado con el combate en
marcha y estable, no uno del arranque ni uno de la transición entre escenas.

### Un fallo que solo cazó la comparación

El bucle de espejo de 0x4C46 se leyó al principio como si el origen avanzara un
tercio en cada vuelta. Los renders salían plausibles —se veía un templo— y
solo la comparación con la VRAM lo tumbó: **el origen no avanza**, y en cada
vuelta el cartucho hace `pop de / ld hl,00800h / add hl,de / ex de,hl / pop hl`,
que suma 0x800 al **destino** y recupera el HL de partida.

Con eso arreglado, la tabla de patrones pasó de 776 bytes distintos a **cero**.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**52** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Yie Ar Kung-Fu II](https://antxiko.github.io/YieArKungFu2-disassembly/es/) | 35 | 370 | `lee_el_teclado` (0x453F) = `lee_las_filas_7_y_8_del_teclado` |
| [Sky Jaguar](https://antxiko.github.io/SkyJaguar-disassembly/es/) | 26 | 356 | `un_cuadro_de_juego` (0x407B) = `PASO_DE_ESTADO` |
| [The Goonies](https://antxiko.github.io/Goonies-disassembly/es/) | 21 | 208 | `dibuja_la_lista` (0x449E) = `pinta_guion` |
| [Knightmare](https://antxiko.github.io/Knightmare-disassembly/es/) | 19 | 206 | `interrupcion` (0x4043) = `cada_cuadro` |
| [Mopi Ranger](https://antxiko.github.io/MopiRanger-disassembly/es/) | 18 | 247 | `suma_a_la_puntuacion` (0x4319) = `suma_al_marcador` |
| [Hyper Sports 3](https://antxiko.github.io/HyperSports3-disassembly/es/) | 17 | 205 | `lee_el_teclado` (0x453F) = `teclado_del_jugador_1` |
| [Konami's Ping Pong](https://antxiko.github.io/KonamisPingPong-disassembly/es/) | 17 | 185 | `lee_el_teclado` (0x453F) = `lee_teclado_1` |
| [Road Fighter](https://antxiko.github.io/RoadFighter-disassembly/es/) | 17 | 162 | `dibuja_la_lista` (0x449E) = `escribe_rotulo` |
| [Hyper Sports 2](https://antxiko.github.io/HyperSports2-disassembly/es/) | 16 | 217 | `empieza_tapando` (0x43AC) = `PINTA_CIFRAS_SIN_CEROS` |
| [Konami’s Soccer](https://antxiko.github.io/KonamisSoccer-disassembly/es/) | 16 | 165 | `dibuja_la_lista` (0x449E) = `escribe_un_rotulo` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
