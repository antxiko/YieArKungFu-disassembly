#!/usr/bin/env python3
"""Comprobaciones sobre el listado generado.

Ninguna necesita el cartucho: se hacen sobre src/yiear.asm y
src/yiear.notes. Vigilan que el listado no se degrade sin que nadie se
entere: que no desaparezcan comentarios, que no vuelvan a aparecer bloques de
datos sin identificar, y que las cifras publicadas sean las del arbol.
"""
import json
import os
import re
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASM = os.path.join(RAIZ, "src", "yiear.asm")
NOTES = os.path.join(RAIZ, "src", "yiear.notes")
TRACE = os.path.join(RAIZ, "work", "yiear.trace.json")
DOCS = os.path.join(RAIZ, "docs")
ORG, FIN = 0x4000, 0x8000

# Los demas juegos de la serie. Que el nombre de otro aparezca en una pagina de
# este es casi siempre un copia y pega. Los dos hermanos de armazon -Hyper
# Olympic y Hyper Sports- pueden nombrarse en la pagina de hallazgos, donde el
# asunto es JUSTO cuanto codigo se comparte.
OTROS_JUEGOS = ("Pitfall", "Temptations", "Stardust", "Ale Hop", "Colt 36",
                "Middle Earth", "Monkey", "F-1 Spirit", "Athletic",
                "Antarctic", "Pippols", "Frogger", "Time Pilot",
                "Super Cobra", "Billiards", "Mahjong", "Hyper Rally",
                "Hyper Olympic", "Hyper Sports", "Cabbage Patch",
                "Demonia", "Nemesis", "Sky Jaguar", "Golf", "Tennis",
                "Baseball", "Hole in One", "Casio World Open")

# La seccion del codigo compartido con los otros Konami de la serie los
# nombra a proposito: la escribe pon_en_webs.py, de MSX-disassembly-database.
_COMPARTIDO = re.compile(
    r"(?:^## |<h2[^>]*>)(?:Code shared with other Konami cartridges|"
    r"C\u00f3digo compartido con otros cartuchos de Konami)"
    r".*?(?=^## |<h2|</main>|<footer|\Z)", re.S | re.M)


def sin_compartido(texto):
    """El texto sin la seccion del codigo compartido."""
    return _COMPARTIDO.sub("", texto)


def asm():
    with open(ASM, encoding="utf-8") as f:
        return f.read()


def notas():
    with open(NOTES, encoding="utf-8") as f:
        return f.read().splitlines()


def directivas(clave):
    return [l for l in notas() if l.startswith(clave + " ")]


class TestListado(unittest.TestCase):

    def test_ningun_bloque_de_datos_sin_identificar(self):
        n = asm().count("DATOS sin identificar")
        self.assertEqual(n, 0, "hay %d bloques de datos sin identificar" % n)

    def test_todas_las_rutinas_con_call_tienen_nombre(self):
        sueltas = sorted(set(re.findall(
            r"\bcall (?:n?[zc],|p[oe],|[mp],)?(L_[0-9A-F]{4})", asm())))
        self.assertEqual(sueltas, [], "rutinas llamadas y sin nombre: %s"
                         % " ".join(sueltas[:12]))

    def test_no_queda_ninguna_etiqueta_sin_bautizar(self):
        sueltas = sorted(set(re.findall(r"\bL_[0-9A-F]{4}\b", asm())))
        self.assertEqual(sueltas, [], "etiquetas sin nombre: %s"
                         % " ".join(sueltas[:12]))

    def test_ninguna_etiqueta_declarada_dos_veces(self):
        nombres = re.findall(r"^([A-Za-z_][\w]*):", asm(), re.M)
        repetidas = sorted({n for n in nombres if nombres.count(n) > 1})
        self.assertEqual(repetidas, [], "etiquetas repetidas: %s"
                         % " ".join(repetidas))

    def test_ningun_comentario_de_linea_repetido(self):
        dirs = [l.split()[1].upper() for l in directivas("C")]
        repes = sorted({d for d in dirs if dirs.count(d) > 1})
        self.assertEqual(repes, [], "comentarios repetidos en %s" % " ".join(repes))

    def test_ninguna_direccion_bautizada_dos_veces(self):
        dirs = [l.split()[1] for l in directivas("L")]
        repes = sorted({d for d in dirs if dirs.count(d) > 1})
        self.assertEqual(repes, [], "direcciones con dos nombres: %s"
                         % " ".join(repes))

    def test_todos_los_comentarios_llegan_al_listado(self):
        vivas = set(re.findall(r";([0-9a-f]{4})(?:\s|$)", asm(), re.M))
        perdidos = [l.split()[1] for l in directivas("C")
                    if l.split()[1][2:].lower() not in vivas]
        self.assertEqual(perdidos, [], "comentarios que no llegan: %s"
                         % " ".join(perdidos[:12]))

    def test_todas_las_cabeceras_llegan_al_listado(self):
        vivas = set(re.findall(r";([0-9a-f]{4})(?:\s|$)", asm(), re.M))
        perdidas = sorted({l.split()[1] for l in directivas("B")
                           if l.split()[1][2:].lower() not in vivas})
        self.assertEqual(perdidas, [], "cabeceras que no llegan: %s"
                         % " ".join(perdidas[:12]))

    def test_todas_las_etiquetas_llegan_al_listado(self):
        texto = asm()
        perdidas = [l.split()[2] for l in directivas("L")
                    if not re.search(r"^%s:" % re.escape(l.split()[2]), texto, re.M)
                    and not re.search(r"^%s:\s+equ" % re.escape(l.split()[2]),
                                      texto, re.M)]
        self.assertEqual(perdidas, [], "etiquetas que no llegan: %s"
                         % " ".join(perdidas[:12]))

    def test_los_rangos_no_se_solapan(self):
        rangos = sorted((int(l.split()[1], 16), int(l.split()[2], 16),
                         l.split()[3]) for l in directivas("D"))
        for (a1, b1, n1), (a2, b2, n2) in zip(rangos, rangos[1:]):
            self.assertLessEqual(b1, a2, "%s (%04X-%04X) pisa a %s (%04X-%04X)"
                                 % (n1, a1, b1, n2, a2, b2))

    def test_todos_los_rangos_van_al_derecho_y_dentro(self):
        for l in directivas("D"):
            a, b, nombre = int(l.split()[1], 16), int(l.split()[2], 16), l.split()[3]
            self.assertLess(a, b, "%s va del reves" % nombre)
            self.assertGreaterEqual(a, ORG, "%s empieza fuera" % nombre)
            self.assertLessEqual(b, FIN, "%s acaba fuera" % nombre)

    def test_todos_los_rangos_estan_explicados(self):
        pelados = [l.split()[3] for l in directivas("D") if len(l.split()) < 5]
        self.assertEqual(pelados, [], "rangos sin explicacion: %s"
                         % " ".join(pelados))

    def test_cada_anchura_cae_en_un_rango(self):
        inicios = {l.split()[1].lower() for l in directivas("D")}
        sueltas = [l.split()[1] for l in directivas("F")
                   if l.split()[1].lower() not in inicios]
        self.assertEqual(sueltas, [], "anchuras sin rango: %s"
                         % " ".join(sueltas[:12]))

    def test_el_listado_lo_genera_la_herramienta(self):
        self.assertIn("Generado por tools/mkasm.py", asm())

    def test_no_queda_nada_por_repartir(self):
        pendientes = [l for l in notas()
                      if "formato pendiente" in l or "reparto por" in l]
        self.assertEqual(pendientes, [], "quedan %d zonas por repartir"
                         % len(pendientes))

    # Los dos cartuchos con los que este comparte armazon. Nombrarlos en el
    # listado NO es un copia y pega: es el hallazgo de que los tres arrancan
    # igual -el 0xC3 en H.KEYI, la pila en 0xE400, el mismo ldir- y de que los
    # ocho valores de registro del VDP son los mismos salvo el color de borde.
    # Cualquier OTRO juego de la serie en el listado si es un descuido.
    HERMANOS_DE_ARMAZON = ("Baseball", "King's Valley")

    def test_el_listado_no_habla_de_otro_juego(self):
        for juego in OTROS_JUEGOS:
            if juego in self.HERMANOS_DE_ARMAZON:
                continue
            self.assertNotIn(juego, asm(), "el listado nombra %s" % juego)

    def test_los_hermanos_de_armazon_se_nombran_donde_toca(self):
        """Y solo donde toca: comparando el arranque o los registros del VDP.

        Se mira el .notes y no el listado porque mkasm parte los comentarios
        largos en varias lineas, y entonces la palabra que justifica la
        comparacion puede caer en una linea distinta de la del nombre.
        """
        for juego in self.HERMANOS_DE_ARMAZON:
            for linea in notas():
                if juego not in linea:
                    continue
                self.assertTrue(
                    any(k in linea for k in ("armazon", "patron", "MISMOS",
                                             "como en", "igual que",
                                             "el mismo", "la misma")),
                    "%s se nombra sin comparar nada: %s" % (juego, linea[:80]))

    def test_la_raiz_no_habla_de_otro_juego(self):
        for fichero in ("README.md", "README.es.md", "AVISO-LEGAL.md",
                        "LEGAL-NOTICE.md", "LICENSE"):
            ruta = os.path.join(RAIZ, fichero)
            if not os.path.exists(ruta):
                continue
            with open(ruta, encoding="utf-8") as f:
                texto = f.read()
            for juego in OTROS_JUEGOS:
                self.assertNotIn(juego, texto, "%s nombra %s" % (fichero, juego))


class TestWeb(unittest.TestCase):
    """La web es bilingue y se genera: lo que se vigila es que no se separe."""

    PAGINAS = [("GETTING-STARTED.md", "EMPEZAR.md"),
               ("THE-GAME.md", "EL-JUEGO.md"),
               ("THE-CARTRIDGE.md", "EL-CARTUCHO.md"),
               ("THE-CODE.md", "EL-CODIGO.md"),
               ("FINDINGS.md", "HALLAZGOS.md"),
               ("IN-THE-EMULATOR.md", "EN-EL-EMULADOR.md"),
               ("OPEN-QUESTIONS.md", "PREGUNTAS-ABIERTAS.md")]
    PUEDEN_COMPARAR = ("FINDINGS.md", "HALLAZGOS.md")

    def test_cada_pagina_tiene_su_pareja_en_el_otro_idioma(self):
        for en, es in self.PAGINAS:
            self.assertTrue(os.path.exists(os.path.join(DOCS, en)),
                            "falta docs/%s" % en)
            self.assertTrue(os.path.exists(os.path.join(DOCS, "es", es)),
                            "falta docs/es/%s" % es)

    def test_las_paginas_no_hablan_de_otro_juego(self):
        for raiz, _, ficheros in os.walk(DOCS):
            for fn in ficheros:
                if not fn.endswith(".md") or fn in self.PUEDEN_COMPARAR:
                    continue
                with open(os.path.join(raiz, fn), encoding="utf-8") as f:
                    texto = sin_compartido(f.read())
                for juego in OTROS_JUEGOS:
                    self.assertNotIn(juego, texto,
                                     "%s nombra %s" % (fn, juego))

    def test_las_herramientas_de_la_web_no_hablan_de_otro_juego(self):
        for fn in ("make_web.py", "md2html.py", "pantallas.py"):
            with open(os.path.join(RAIZ, "tools", fn), encoding="utf-8") as f:
                texto = f.read()
            for juego in OTROS_JUEGOS:
                self.assertNotIn(juego, texto, "tools/%s nombra %s"
                                 % (fn, juego))

    def test_la_portada_publica_las_cifras_del_arbol(self):
        with open(os.path.join(RAIZ, "tools", "make_web.py"),
                  encoding="utf-8") as f:
            texto = f.read()
        traza = json.load(open(TRACE, encoding="utf-8"))
        codigo = traza["report"]["code_bytes"]
        datos = FIN - ORG - codigo
        self.assertIn("CODIGO = %d" % codigo, texto,
                      "la portada no publica CODIGO = %d" % codigo)
        self.assertIn("DATOS = %d" % datos, texto,
                      "la portada no publica DATOS = %d" % datos)

    def test_los_readme_publican_las_cuentas_de_las_notas(self):
        cuentas = {clave: len(directivas(clave)) for clave in "LCD"}
        for fichero, filas in (
                ("README.md", (("named labels", "L"),
                               ("anchored comments", "C"),
                               ("explained data ranges", "D"))),
                ("README.es.md", (("etiquetas con nombre", "L"),
                                  ("comentarios anclados", "C"),
                                  ("rangos de datos con explicación", "D")))):
            with open(os.path.join(RAIZ, fichero), encoding="utf-8") as f:
                texto = f.read()
            for rotulo, clave in filas:
                fila = re.search(r"\|\s*%s\s*\|\s*([0-9.,]+)\s*\|"
                                 % re.escape(rotulo), texto)
                self.assertIsNotNone(fila, "%s no publica '%s'"
                                     % (fichero, rotulo))
                dice = int(fila.group(1).replace(".", "").replace(",", ""))
                self.assertEqual(dice, cuentas[clave],
                                 "%s dice %d %s y en las notas hay %d"
                                 % (fichero, dice, rotulo, cuentas[clave]))

    # 0x462F es la excepcion, y esta aqui porque es un HALLAZGO, no un
    # descuido: el `jr z` de 0x4625 tiene desplazamiento 8 y aterriza justo
    # ahi, que es el tercer byte del `jp 0x46cf` de 0x462d. O sea que la web
    # cita a proposito una direccion que NO es arranque de instruccion. Si
    # algun dia deja de estar en las paginas, esta lista se queda vacia.
    DENTRO_DE_OTRA_INSTRUCCION = {0x462F}

    def test_las_paginas_no_inventan_direcciones(self):
        """Cada 0xNNNN del cartucho que se cite tiene que existir de verdad:
        arranque de instruccion o dentro de un rango de datos declarado."""
        with open(TRACE, encoding="utf-8") as f:
            traza = json.load(f)
        import sys
        sys.path.insert(0, os.path.join(RAIZ, "tools"))
        from z80trace import Tracer
        with open(os.path.join(RAIZ, "yiear.rom"), "rb") as f:
            rom = f.read()
        t = Tracer(rom, ORG)
        arranques, datos = set(), set()
        for k, a, b in traza["blocks"]:
            if k == "c":
                p = a
                while p < b:
                    n = t.ilen(p)
                    if n == 0:
                        break
                    arranques.add(p)
                    p += n
            else:
                datos.update(range(a, b))
        cita = re.compile(r"0x([0-9A-Fa-f]{4})")
        for raiz, _, ficheros in os.walk(DOCS):
            for fn in ficheros:
                if not fn.endswith(".md"):
                    continue
                with open(os.path.join(raiz, fn), encoding="utf-8") as f:
                    pagina = f.read()
                for m in cita.finditer(pagina):
                    v = int(m.group(1), 16)
                    if not ORG <= v < FIN:
                        continue
                    if v in self.DENTRO_DE_OTRA_INSTRUCCION:
                        continue
                    self.assertTrue(v in arranques or v in datos or v == FIN - 1,
                                    "%s nombra 0x%04X y no existe" % (fn, v))

    def test_la_excepcion_de_la_direccion_sigue_siendo_una_excepcion(self):
        """Que 0x462F siga cayendo DENTRO de una instruccion, no al principio.

        Sin esto, la lista de excepciones podria tapar un error de verdad el
        dia que un retrazado cambie los limites: si algun dia 0x462F pasara a
        ser arranque de instruccion, la excepcion sobraria y habria que
        quitarla, y el hallazgo que la web cuenta dejaria de ser cierto.
        """
        import sys
        sys.path.insert(0, os.path.join(RAIZ, "tools"))
        from z80trace import Tracer
        with open(os.path.join(RAIZ, "yiear.rom"), "rb") as f:
            rom = f.read()
        t = Tracer(rom, ORG)
        with open(TRACE, encoding="utf-8") as f:
            traza = json.load(f)
        arranques = set()
        for k, a, b in traza["blocks"]:
            if k != "c":
                continue
            p = a
            while p < b:
                n = t.ilen(p)
                if n == 0:
                    break
                arranques.add(p)
                p += n
        for v in self.DENTRO_DE_OTRA_INSTRUCCION:
            self.assertNotIn(v, arranques,
                             "0x%04X ya es arranque de instruccion: sobra la "
                             "excepcion" % v)


def _lee(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


class TestImagenes(unittest.TestCase):
    """Lo que la web tiene que ensenar."""

    def test_el_protagonista_esta_en_los_dos_idiomas(self):
        """Guardian del fallo del 2026-09-04: faltaba el protagonista."""
        for fn in ("protagonista.png", "protagonista_en.png"):
            self.assertTrue(
                os.path.exists(os.path.join(DOCS, "imagenes", fn)),
                "falta docs/imagenes/%s" % fn)

    def test_estan_los_cinco_oponentes_montados(self):
        """Los cinco, y montados a la anchura que dice su bloque de pose.

        Se publicaron con una anchura SUPUESTA -cuatro por fila- y salian
        partidos. Ahora la anchura sale del cartucho, asi que se exige que
        esten los cinco y que se les nombre en la pagina.
        """
        for quien in ("wang", "tao", "chen", "lang", "wu"):
            fn = os.path.join(DOCS, "imagenes", "oponente_%s.png" % quien)
            self.assertTrue(os.path.exists(fn), "falta %s" % fn)
            for pagina in ("index.html", os.path.join("es", "index.html")):
                self.assertIn(quien.upper(),
                              _lee(os.path.join(DOCS, pagina)),
                              "%s no sale en %s" % (quien, pagina))

    def test_lo_que_falta_de_los_oponentes_esta_dicho(self):
        """Los bloques cortos no estan descifrados, y eso se publica."""
        for pagina, marca in (("OPEN-QUESTIONS.md", "seven bytes"),
                              (os.path.join("es", "PREGUNTAS-ABIERTAS.md"),
                               "siete bytes")):
            self.assertIn(marca, _lee(os.path.join(DOCS, pagina)),
                          "%s no dice lo que falta" % pagina)

    def test_las_dos_versiones_salen_en_la_portada(self):
        """Que hay dos cartuchos distintos tiene que verse, no deducirse."""
        for pagina, marca in (("index.html", "THE TWO BUILDS"),
                              (os.path.join("es", "index.html"),
                               "LAS DOS COMPILACIONES")):
            texto = _lee(os.path.join(DOCS, pagina))
            self.assertIn(marca, texto, "%s no explica las dos" % pagina)
            self.assertIn("#builds", texto,
                          "%s no lleva el enlace en el menu" % pagina)

    def test_ya_no_se_publica_la_hoja_cruda_de_sprites(self):
        """figuras.png era el volcado sin montar: lo sustituye el protagonista."""
        self.assertFalse(
            os.path.exists(os.path.join(DOCS, "imagenes", "figuras.png")),
            "docs/imagenes/figuras.png ha vuelto")


if __name__ == "__main__":
    unittest.main()
