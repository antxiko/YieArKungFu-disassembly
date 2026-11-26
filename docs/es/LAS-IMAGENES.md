# Lo que el cartucho dibuja

Debajo de cada imagen esta de donde sale y que se esta viendo.

![El protagonista, montado. No es un sprite: son SEIS, y sus seis numeros de patron -04 08 0C 10 14 18, los de 0x50A6- no cambian nunca. Lo que cambia en cada pose es DONDE va cada uno y QUE dibujo tiene dentro, y las dos cosas las dice la receta de 0x50AC. Los desplazamientos y los colores de aqui estan comprobados contra la tabla de atributos de sprites de una maquina en marcha: doce volcados, doce poses reconocidas](../imagenes/protagonista.png)

*<b>El protagonista, montado.</b> No es un sprite: son <b>SEIS</b>, y sus seis numeros de patron -04 08 0C 10 14 18, los de 0x50A6- no cambian nunca. Lo que cambia en cada pose es DONDE va cada uno y QUE dibujo tiene dentro, y las dos cosas las dice la receta de 0x50AC. Los desplazamientos y los colores de aqui estan comprobados contra la tabla de atributos de sprites de una maquina en marcha: <b>doce volcados, doce poses reconocidas</b>*

![La pantalla del titulo, montada con los pasos del propio cartucho: el color plano de los dieciseis primeros tiles (0x560f), el guion de la fuente en la VRAM 0x2080, el relleno de 0xF0 y los dos guiones del rotulo, y encima las listas de tiles de 0x5909 y 0x559b, que traen el logotipo, el PUSH SPACE KEY y el copyright](../imagenes/titulo.png)

*<b>La pantalla del titulo</b>, montada con los pasos del propio cartucho: el color plano de los dieciseis primeros tiles (0x560f), el guion de la fuente en la VRAM 0x2080, el relleno de 0xF0 y los dos guiones del rotulo, y encima las listas de tiles de 0x5909 y 0x559b, que traen el logotipo, el PUSH SPACE KEY y el copyright*

![El mismo fondo con la otra lista, la de 0x55c8: el VIDEO CARTRIDGE que la escena 0 dibuja uno de cada dos cuadros antes de dar paso al logotipo](../imagenes/video_cartridge.png)

*El mismo fondo con la <b>otra lista</b>, la de 0x55c8: el <b>VIDEO CARTRIDGE</b> que la escena 0 dibuja uno de cada dos cuadros antes de dar paso al logotipo*

![La pantalla de combate. El templo -las columnas, las lamparas, el cartel, el gong, las ventanas y el ladrillo- lo escribe como tiles el guion de 0x5da4 en la tabla de NOMBRES; los patrones y los colores vienen de 0x605b y 0x6207. Comparada con la VRAM del emulador a los 120 segundos de partida: cero diferencias en color y en patron](../imagenes/combate_0.png)

*<b>La pantalla de combate</b>. El templo -las columnas, las lamparas, el cartel, el gong, las ventanas y el ladrillo- lo escribe como tiles el guion de 0x5da4 en la tabla de NOMBRES; los patrones y los colores vienen de 0x605b y 0x6207. Comparada con la VRAM del emulador a los 120 segundos de partida: <b>cero diferencias</b> en color y en patron*

![WANG, el primer oponente, con sus siete poses. Los oponentes NO son sprites como el protagonista: son tiles escritos en la tabla de nombres, y cada pose es un RECTANGULO de alto por ancho con sus tiles comprimidos dentro del propio bloque. La de reposo de WANG es 00 10 E3 FF 11: un hueco, la cabeza, tres huecos y quince tiles correlativos. Veinte, que es 5 x 4](../imagenes/oponente_wang.png)

*<b>WANG</b>, el primer oponente, con sus siete poses. Los oponentes NO son sprites como el protagonista: son <b>tiles</b> escritos en la tabla de nombres, y cada pose es un RECTANGULO de alto por ancho con sus tiles comprimidos dentro del propio bloque. La de reposo de WANG es <code>00 10 E3 FF 11</code>: un hueco, la cabeza, tres huecos y quince tiles correlativos. Veinte, que es 5 x 4*

![TAO, el segundo. Cada oponente tiene su propia anchura de pose -TAO 4 tiles, WANG 5, CHEN y LANG 5, WU 4-, y por eso ponerlos todos a cuatro por fila, que es lo que hacia esta web hasta el 2026-09-04, partia las figuras](../imagenes/oponente_tao.png)

*<b>TAO</b>, el segundo. Cada oponente tiene su propia anchura de pose -TAO 4 tiles, WANG 5, CHEN y LANG 5, WU 4-, y por eso ponerlos todos a cuatro por fila, que es lo que hacia esta web hasta el 2026-09-04, partia las figuras*

![CHEN, el tercero, el de la cadena. Es el unico al que la version dificil le cambia constantes -cinco-, todas de su arma larga](../imagenes/oponente_chen.png)

*<b>CHEN</b>, el tercero, el de la cadena. Es el unico al que la version dificil le cambia constantes -cinco-, todas de su arma larga*

![LANG, el cuarto, con ocho poses](../imagenes/oponente_lang.png)

*<b>LANG</b>, el cuarto, con ocho poses*

![WU, el quinto y ultimo, tambien con ocho. Su tabla de poses tiene VEINTE entradas, dos mas que la de los otros cuatro](../imagenes/oponente_wu.png)

*<b>WU</b>, el quinto y ultimo, tambien con ocho. Su tabla de poses tiene VEINTE entradas, dos mas que la de los otros cuatro*
