#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'Yie Ar Kung-Fu'
EDITOR = 'Konami'
ANIO = 1985
REPOSITORIO = 'https://github.com/antxiko/YieArKungFu-disassembly'

CODIGO = 7494
COMPARTIDAS = 3798
DATOS = 8890
DENSIDAD = '44,0'
DENSIDAD_EN = '44.0'
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
ESTILO_DOS = 'table.dos{width:100%;border-collapse:collapse;margin:1.2em 0}table.dos th,table.dos td{border:1px solid rgba(255,255,255,.18);padding:.45em .7em;text-align:left;font-size:.95em;vertical-align:top}table.dos th{color:var(--oro)}table.dos td:first-child{opacity:.75}'
INSTRUCCIONES = 3917
RUTINAS = 569

PIE_LEGAL = {'es': '<em>Yie Ar Kung-Fu</em> lo publico Konami para MSX; su numero de catalogo es RC-725 y son 16 KB. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen del cartucho no se distribuye.', 'en': '<em>Yie Ar Kung-Fu</em> was published by Konami for the MSX; its catalogue number is RC-725 and it is 16 KB. All rights in the game remain with their holders. This is preservation, study and documentation work, and the cartridge image is not distributed.'}

PORTADA = {
    'es': dict(
        titulo='Yie Ar Kung-Fu - desensamblado comentado',
        claim='El fondo del templo escrito como TILES por un guion, el oponente dibujado con tiles y el jugador con sprites, y las dos compilaciones del cartucho cotejadas instruccion a instruccion.',
        ficha=['Konami - <b>(c) Konami 1985</b>', 'Cartucho <b>RC-725</b>, 16 KB', 'MSX1 - <b>pagina 1</b>', 'Volcado <b>644c78c7...</b>'],
        h_num='El cartucho en cifras',
        cifras=[("100 %", "del binario explicado"),
                ("569", "rutinas con nombre"),
                ("44,0 %", "del listado comentado"),
                ("7.494", "bytes de codigo"),
                ("8.890", "bytes de datos"),
                ("0", "bytes sin identificar")],
        pie_leg='Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la ROM</b>, ejecutando en Python los mismos interpretes que corre el Z80, y comprobadas contra la VRAM del emulador: <b>cero diferencias en las tablas de color y de patron</b>, 12.288 bytes. El listado y las cifras se reproducen con <code>make</code>.',
    ),
    'en': dict(
        titulo='Yie Ar Kung-Fu - a commented disassembly',
        claim="The temple backdrop written as TILES by a script, the opponent drawn with tiles and the player with sprites, and the cartridge's two builds collated instruction by instruction.",
        ficha=['Konami - <b>(c) Konami 1985</b>', 'An <b>RC-725</b> 16 KB cartridge', 'MSX1 - <b>page 1</b>', 'Dump <b>644c78c7...</b>'],
        h_num='The cartridge in numbers',
        cifras=[("100%", "of the binary explained"),
                ("569", "named routines"),
                ("44.0%", "of the listing commented"),
                ("7,494", "bytes of code"),
                ("8,890", "bytes of data"),
                ("0", "bytes unidentified")],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso="<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the ROM</b>, by running in Python the same interpreters the Z80 runs, and checked against the emulator's VRAM: <b>zero differences across the colour and pattern tables</b>, 12,288 bytes. The listing and the numbers are reproducible with <code>make</code>.",
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador'),
     ('THE-BUILDS.html', 'LAS-COMPILACIONES.html', 'The Two Builds', 'Las dos compilaciones',
      'the two builds of the cartridge, collated',
      'las dos compilaciones del cartucho, cotejadas')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'rotulo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('protagonista{}.png',
  '<b>El protagonista, montado.</b> No es un sprite: son <b>SEIS</b>, y sus seis numeros de patron '
  '-04 08 0C 10 14 18, los de 0x50A6- no cambian nunca. Lo que cambia en cada pose es DONDE va '
  'cada uno y QUE dibujo tiene dentro, y las dos cosas las dice la receta de 0x50AC. Los '
  'desplazamientos y los colores de aqui estan comprobados contra la tabla de atributos de sprites '
  'de una maquina en marcha: <b>doce volcados, doce poses reconocidas</b>',
  '<b>The player, assembled.</b> He is not one sprite: he is <b>SIX</b>, and his six pattern '
  'numbers -04 08 0C 10 14 18, the ones at 0x50A6- never change. What changes in each pose is '
  'WHERE each goes and WHAT it holds, and the recipe at 0x50AC says both. The offsets and colours '
  'here are checked against the sprite attribute table of a running machine: <b>twelve dumps, '
  'twelve poses recognised</b>'),
 ('titulo.png',
  '<b>La pantalla del titulo</b>, montada con los pasos del propio cartucho: el color plano de los '
  'dieciseis primeros tiles (0x560f), el guion de la fuente en la VRAM 0x2080, el relleno de 0xF0 '
  'y los dos guiones del rotulo, y encima las listas de tiles de 0x5909 y 0x559b, que traen el '
  'logotipo, el PUSH SPACE KEY y el copyright',
  "<b>The title screen</b>, built with the cartridge's own steps: the flat colour of the first "
  'sixteen tiles (0x560f), the font script into VRAM 0x2080, the 0xF0 fill and the two wordmark '
  'scripts, and on top the tile lists at 0x5909 and 0x559b, which bring the logo, the PUSH SPACE '
  'KEY and the copyright'),
 ('video_cartridge.png',
  'El mismo fondo con la <b>otra lista</b>, la de 0x55c8: el <b>VIDEO CARTRIDGE</b> que la escena '
  '0 dibuja uno de cada dos cuadros antes de dar paso al logotipo',
  'The same backdrop with the <b>other list</b>, the one at 0x55c8: the <b>VIDEO CARTRIDGE</b> '
  'that scene 0 draws one frame in two before handing over to the logo'),
 ('combate_0.png',
  '<b>La pantalla de combate</b>. El templo -las columnas, las lamparas, el cartel, el gong, las '
  'ventanas y el ladrillo- lo escribe como tiles el guion de 0x5da4 en la tabla de NOMBRES; los '
  'patrones y los colores vienen de 0x605b y 0x6207. Comparada con la VRAM del emulador a los 120 '
  'segundos de partida: <b>cero diferencias</b> en color y en patron',
  '<b>The fighting screen</b>. The temple -the columns, the lanterns, the sign, the gong, the '
  'windows and the brickwork- is written as tiles by the script at 0x5da4 into the NAME table; the '
  "patterns and colours come from 0x605b and 0x6207. Compared against the emulator's VRAM 120 "
  'seconds into a game: <b>zero differences</b> in colour and pattern'),
 ('oponente_wang.png',
  '<b>WANG</b>, el primer oponente, con sus siete poses. Los oponentes NO son sprites como el '
  'protagonista: son <b>tiles</b> escritos en la tabla de nombres, y cada pose es un RECTANGULO de '
  'alto por ancho con sus tiles comprimidos dentro del propio bloque. La de reposo de WANG es '
  '<code>00 10 E3 FF 11</code>: un hueco, la cabeza, tres huecos y quince tiles correlativos. '
  'Veinte, que es 5 x 4',
  '<b>WANG</b>, the first opponent, in his seven poses. The opponents are NOT sprites like the '
  'player: they are <b>tiles</b> written into the name table, and each pose is a RECTANGLE of '
  'height by width with its tiles compressed inside the pose block itself. WANG&rsquo;s idle is '
  '<code>00 10 E3 FF 11</code>: a gap, the head, three gaps and fifteen consecutive tiles. Twenty, '
  'which is 5 x 4'),
 ('oponente_tao.png',
  '<b>TAO</b>, el segundo. Cada oponente tiene su propia anchura de pose -TAO 4 tiles, WANG 5, '
  'CHEN y LANG 5, WU 4-, y por eso ponerlos todos a cuatro por fila, que es lo que hacia esta web '
  'hasta el 2026-09-04, partia las figuras',
  '<b>TAO</b>, the second. Each opponent has his own pose width -TAO 4 tiles, WANG 5, CHEN and '
  'LANG 5, WU 4- which is why laying them all four to a row, as this site did until 2026-09-04, '
  'cut the figures to pieces'),
 ('oponente_chen.png',
  '<b>CHEN</b>, el tercero, el de la cadena. Es el unico al que la version dificil le cambia '
  'constantes -cinco-, todas de su arma larga',
  '<b>CHEN</b>, the third, the one with the chain. He is the only one whose constants the hard '
  'build changes -five of them- all belonging to his long weapon'),
 ('oponente_lang.png',
  '<b>LANG</b>, el cuarto, con ocho poses',
  '<b>LANG</b>, the fourth, with eight poses'),
 ('oponente_wu.png',
  '<b>WU</b>, el quinto y ultimo, tambien con ocho. Su tabla de poses tiene VEINTE entradas, dos '
  'mas que la de los otros cuatro',
  '<b>WU</b>, the fifth and last, also with eight. His pose table has TWENTY entries, two more '
  'than the other four')]
