#!/usr/bin/env python3
"""DAATIUM · biblioteca de slides (Manual de Marca v4.1, seção 10.1).

Uso:
    from daatium_pptx import *
    prs = nova_apresentacao()
    s = slide_capa(prs, ...)
    prs.save("saida.pptx")

Requer: python-pptx, Pillow. Fontes instaladas na máquina que abre o arquivo:
Archivo Black (manchete), Archivo (texto), IBM Plex Mono (rótulos).
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(AQUI, "..", "assets")

# ── tokens (manual, seção 4) ──
PAPEL, TINTA, COBALTO = "F7F6F1", "121419", "2B32FF"
LUZ, NEU, NEU_ESC = "7C82FF", "5A5E6B", "9CA1B0"
LINHA_CLARA = "D9D8D2"   # filete suave sobre papel (derivado do papel)

# ── fontes (manual, seção 3) ──
MANCHETE = "Archivo Black"   # equivalente instalável de Archivo 900 expandida
TEXTO = "Archivo"
MONO = "IBM Plex Mono"

LARGURA, ALTURA = 13.333, 7.5
MX = 0.75  # margem lateral

_FONTES_MEDIDA = {}


def rgb(h):
    return RGBColor.from_string(h)


def nova_apresentacao():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(LARGURA), Inches(ALTURA)
    return prs


def _fonte_arquivo(nome):
    cand = {
        MANCHETE: os.path.expanduser("~/Library/Fonts/ArchivoBlack-Regular.ttf"),
        MONO: os.path.expanduser("~/Library/Fonts/IBMPlexMono-Medium.ttf"),
    }
    return cand.get(nome)


def largura_texto(texto, fonte, pt, tracking_em=0.0):
    """Largura aproximada do texto, em polegadas (para dimensionar blocos)."""
    f = _fonte_arquivo(fonte)
    if f and os.path.exists(f):
        key = (f, pt)
        if key not in _FONTES_MEDIDA:
            _FONTES_MEDIDA[key] = ImageFont.truetype(f, pt * 10)
        w = _FONTES_MEDIDA[key].getlength(texto) / 10 / 72
    else:
        w = len(texto) * pt * 0.6 / 72
    return w + len(texto) * tracking_em * pt / 72


# ── primitivas ──
def novo_slide(prs, fundo=PAPEL):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = rgb(fundo)
    s._fundo = fundo
    return s


def retangulo(s, x, y, w, h, cor, rot=0, linha=None):
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.solid()
    r.fill.fore_color.rgb = rgb(cor)
    if linha:
        r.line.color.rgb = rgb(linha)
        r.line.width = Pt(1)
    else:
        r.line.fill.background()
    r.shadow.inherit = False
    r.rotation = rot
    return r


def filete(s, x, y, w, cor=TINTA, espessura=2):
    return retangulo(s, x, y, w, espessura / 72, cor)


def texto(s, x, y, w, h, conteudo, fonte=TEXTO, pt=18, cor=TINTA, negrito=False,
          alinha="l", ancora="t", tracking_em=0.0, entrelinha=1.0, caixa_alta=False,
          espaco_depois=0):
    """conteudo: str (\n separa parágrafos) ou lista de parágrafos; cada parágrafo
    pode ser str ou lista de runs (texto, {opções}) com opções fonte/pt/cor/negrito."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[ancora]
    paras = conteudo.split("\n") if isinstance(conteudo, str) else conteudo
    for i, par in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[alinha]
        p.line_spacing = entrelinha
        p.space_after = Pt(espaco_depois)
        runs = [(par, {})] if isinstance(par, str) else par
        for t, o in runs:
            r = p.add_run()
            r.text = t.upper() if caixa_alta else t
            f = r.font
            f.name = o.get("fonte", fonte)
            f.size = Pt(o.get("pt", pt))
            f.bold = o.get("negrito", negrito)
            f.color.rgb = rgb(o.get("cor", cor))
            rpr = r._r.get_or_add_rPr()
            tr = o.get("tracking_em", tracking_em)
            if tr:
                rpr.set("spc", str(int(tr * o.get("pt", pt) * 100)))
            for tag in ("a:latin", "a:ea", "a:cs"):
                pass
    return tb


def manchete(s, x, y, w, h, conteudo, pt=60, cor=TINTA, alinha="l", ancora="t"):
    """Manchete: Archivo Black, caixa alta, tracking -0,03 em, entrelinha 0,98."""
    return texto(s, x, y, w, h, conteudo, fonte=MANCHETE, pt=pt, cor=cor, alinha=alinha,
                 ancora=ancora, tracking_em=-0.03, entrelinha=0.98, caixa_alta=True)


def rotulo(s, x, y, w, texto_, cor=NEU, pt=11, alinha="l"):
    """Rótulo mono em caixa alta, tracking 0,14 em."""
    return texto(s, x, y, w, pt / 72 * 1.6, texto_, fonte=MONO, pt=pt, cor=cor,
                 alinha=alinha, tracking_em=0.14, caixa_alta=True)


def bloco_invertido(s, x, y, texto_, pt=60, h=None, cor_bloco=COBALTO, cor_texto=PAPEL):
    """Palavra-chave sobre bloco cobalto, girado -1,2°, padding 0,16 em. Uma por slide."""
    pad = 0.16 * pt / 72
    w = largura_texto(texto_.upper(), MANCHETE, pt, -0.03) + 2 * pad
    h = h or pt / 72 * 1.12
    r = retangulo(s, x, y, w, h, cor_bloco, rot=-1.2)
    tf = r.text_frame
    tf.margin_left = tf.margin_right = Inches(pad)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    run = p.add_run()
    run.text = texto_.upper()
    run.font.name, run.font.size, run.font.bold = MANCHETE, Pt(pt), False
    run.font.color.rgb = rgb(cor_texto)
    run._r.get_or_add_rPr().set("spc", str(int(-0.03 * pt * 100)))
    return r, w


def imagem(s, caminho, x, y, w=None, h=None):
    kw = {}
    if w: kw["width"] = Inches(w)
    if h: kw["height"] = Inches(h)
    return s.shapes.add_picture(caminho, Inches(x), Inches(y), **kw)


def foto_cortada(s, caminho, x, y, w, h, moldura=True, ancora_y=0.5):
    """Foto preenchendo w x h (recorte centralizado), com moldura de 2 px tinta."""
    from PIL import Image
    im = Image.open(caminho)
    iw, ih = im.size
    alvo = w / h
    atual = iw / ih
    pic = s.shapes.add_picture(caminho, Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    if atual > alvo:  # larga demais: corta laterais
        c = (1 - alvo / atual) / 2
        pic.crop_left = pic.crop_right = c
    else:             # alta demais: corta em cima/baixo
        c = 1 - atual / alvo
        pic.crop_top = c * ancora_y
        pic.crop_bottom = c * (1 - ancora_y)
    if moldura:
        pic.line.color.rgb = rgb(TINTA)
        pic.line.width = Pt(2)
    return pic


# ── estrutura comum ──
def logo_completo(s, x, y, escuro=False, h=0.34, pt=15):
    """Logo completo: símbolo (hexágono com núcleo) + wordmark DAATIUM lado a lado.
    Espaço entre eles = 0,35 da altura do símbolo (manual, seção 5). Nunca o wordmark
    sozinho em cabeçalhos e capas."""
    png = os.path.join(ASSETS, "simbolo_papel.png" if escuro else "simbolo_tinta.png")
    w = h * 600 / 693
    s.shapes.add_picture(png, Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    gap = 0.35 * h
    texto(s, x + w + gap, y, 3, h, "DAATIUM", fonte=MANCHETE, pt=pt,
          cor=PAPEL if escuro else TINTA, ancora="m", tracking_em=-0.01)



def moldura_slide(s, rotulo_secao="", n=None, total=None, rodape="daatium.com"):
    """Topo: filete 2 px, wordmark à esquerda, rótulo da seção em mono à direita.
    Rodapé em mono."""
    escuro = s._fundo == TINTA
    tinta = PAPEL if escuro else TINTA
    suave = NEU_ESC if escuro else NEU
    logo_completo(s, MX, 0.28, escuro)
    if rotulo_secao:
        rotulo(s, LARGURA - MX - 6, 0.41, 6, rotulo_secao, cor=suave, pt=10, alinha="r")
    filete(s, MX, 0.78, LARGURA - 2 * MX, cor=tinta)
    rotulo(s, MX, ALTURA - 0.55, 6, rodape, cor=suave, pt=9)
    if n:
        rotulo(s, LARGURA - MX - 2, ALTURA - 0.55, 2, f"{n:02d}" + (f" / {total:02d}" if total else ""),
               cor=suave, pt=9, alinha="r")


# ── tipos de slide (manual 10.1) ──
def slide_capa(prs, linhas, destaque, subtitulo, autor, data=""):
    """Manchete com a última palavra-chave em bloco cobalto."""
    s = novo_slide(prs, PAPEL)
    moldura_slide(s, "PORTFÓLIO", rodape="")
    y = 1.55
    pt = ajustar_pt(linhas, LARGURA - 2 * MX - 0.2, 66, destaque)
    for ln in linhas:
        manchete(s, MX, y, LARGURA - 2 * MX, pt / 72 * 1.05, ln, pt=pt)
        y += pt / 72 * 1.0
    bloco_invertido(s, MX, y + 0.04, destaque, pt=pt)
    texto(s, MX, ALTURA - 1.55, 8.5, 0.9, subtitulo, pt=18, cor=TINTA, entrelinha=1.25)
    rotulo(s, MX, ALTURA - 0.55, 7, autor, cor=NEU, pt=10)
    if data:
        rotulo(s, LARGURA - MX - 3, ALTURA - 0.55, 3, data, cor=NEU, pt=10, alinha="r")
    return s


def ajustar_pt(linhas, largura, pt_max=64, extra=None):
    """Maior tamanho (até pt_max) em que a mais larga das linhas cabe em `largura` polegadas."""
    todas = list(linhas) + ([extra] if extra else [])
    pt = pt_max
    while pt > 24 and max(largura_texto(l.upper(), MANCHETE, pt, -0.03) for l in todas) > largura:
        pt -= 2
    return pt


def slide_tese(prs, linhas, destaque=None, rotulo_secao="TESE", n=None, total=None, escuro=True):
    """Uma frase em Archivo 900 caixa alta; palavra-chave em bloco cobalto."""
    s = novo_slide(prs, TINTA if escuro else PAPEL)
    moldura_slide(s, rotulo_secao, n, total)
    cor = PAPEL if escuro else TINTA
    pt = ajustar_pt(linhas, LARGURA - 2 * MX - 0.2, 64, destaque)
    y = 1.7
    for ln in linhas:
        manchete(s, MX, y, LARGURA - 2 * MX, pt / 72 * 1.05, ln, pt=pt, cor=cor)
        y += pt / 72 * 1.0
    if destaque:
        bloco_invertido(s, MX, y + 0.04, destaque, pt=pt)
    return s


def slide_secao(prs, numero, titulo, frase, n=None, total=None):
    s = novo_slide(prs, TINTA)
    moldura_slide(s, "", n, total)
    texto(s, MX, 1.6, 4, 1.4, numero, fonte=MANCHETE, pt=96, cor=LUZ, tracking_em=-0.03)
    manchete(s, MX, 3.4, LARGURA - 2 * MX, 1.2, titulo, pt=54, cor=PAPEL)
    texto(s, MX, 4.9, 9, 1.2, frase, pt=20, cor=NEU_ESC, entrelinha=1.3)
    return s


def slide_temas(prs, titulo, temas, rotulo_secao="PALESTRAS", n=None, total=None):
    """temas: lista de (numero, titulo, lead). Numeração mono, título Archivo 700, descrição 400."""
    s = novo_slide(prs, PAPEL)
    moldura_slide(s, rotulo_secao, n, total)
    manchete(s, MX, 1.1, 9, 0.9, titulo, pt=36)
    y = 2.35
    for num, tit, lead in temas:
        filete(s, MX, y, LARGURA - 2 * MX, cor=TINTA, espessura=1)
        texto(s, MX, y + 0.2, 1.0, 0.4, num, fonte=MONO, pt=16, cor=COBALTO, tracking_em=0.05)
        texto(s, MX + 1.1, y + 0.17, 5.4, 1.0, tit, pt=24, cor=TINTA, negrito=True, entrelinha=1.05)
        texto(s, MX + 6.9, y + 0.2, LARGURA - 2 * MX - 6.9, 1.0, lead, pt=14, cor=NEU, entrelinha=1.3)
        y += 1.38
    return s


def slide_tema(prs, numero, rotulo_tipo, titulo, lead, sai_com, indicada, formato,
               n=None, total=None):
    s = novo_slide(prs, PAPEL)
    moldura_slide(s, f"PALESTRAS · {numero}", n, total)
    rotulo(s, MX, 1.15, 6, rotulo_tipo, cor=COBALTO, pt=11)
    manchete(s, MX, 1.55, 6.6, 2.2, titulo, pt=44)
    texto(s, MX, 3.95, 6.4, 1.6, lead, pt=20, cor=TINTA, entrelinha=1.3)
    x2 = 8.6
    larg = LARGURA - MX - x2
    y = 1.55
    for rot, val in (("A plateia sai com", sai_com), ("Indicada para", indicada), ("Formato", formato)):
        filete(s, x2, y, larg, cor=TINTA, espessura=1)
        rotulo(s, x2, y + 0.14, larg, rot, cor=NEU, pt=9)
        h = 1.55 if rot == "A plateia sai com" else 0.9
        texto(s, x2, y + 0.42, larg, h, val, pt=13, cor=TINTA, entrelinha=1.3)
        y += (2.05 if rot == "A plateia sai com" else 1.15)
    return s


def slide_numeros(prs, itens, titulo="EM NÚMEROS", fonte_txt="", n=None, total=None):
    """itens: lista de (valor, legenda). Valor em Archivo Black grande; fundo tinta."""
    s = novo_slide(prs, TINTA)
    moldura_slide(s, titulo, n, total)
    k = len(itens)
    larg = (LARGURA - 2 * MX) / k
    for i, (v, leg) in enumerate(itens):
        x = MX + i * larg
        if i:
            retangulo(s, x - 0.02, 2.1, 0.015, 3.2, NEU)
        texto(s, x + (0.25 if i else 0), 2.5, larg - 0.4, 1.5, v, fonte=MANCHETE, pt=60 if len(v) <= 5 else 38, cor=PAPEL,
              tracking_em=-0.03)
        texto(s, x + (0.25 if i else 0), 4.15, larg - 0.5, 1.2, leg, pt=15, cor=NEU_ESC, entrelinha=1.3)
    if fonte_txt:
        rotulo(s, MX, ALTURA - 0.95, 10, fonte_txt, cor=NEU_ESC, pt=9)
    return s


def slide_citacoes(prs, citacoes, rotulo_secao="DEPOIMENTOS", n=None, total=None, pt=17):
    """citacoes: 1 ou 2 itens (texto, nome, cargo). Aspas cobalto, texto Archivo 400."""
    s = novo_slide(prs, PAPEL)
    moldura_slide(s, rotulo_secao, n, total)
    k = len(citacoes)
    larg = (LARGURA - 2 * MX - (k - 1) * 0.6) / k
    for i, (txt, nome, cargo) in enumerate(citacoes):
        x = MX + i * (larg + 0.6)
        texto(s, x, 1.05, 1.2, 1.2, "“", fonte=MANCHETE, pt=96, cor=COBALTO)
        texto(s, x, 2.35, larg, 3.3, txt, pt=19 if k > 1 else 26, cor=TINTA, entrelinha=1.35)
        filete(s, x, 5.75, larg, cor=TINTA, espessura=1)
        texto(s, x, 5.9, larg, 0.35, nome, pt=14, cor=TINTA, negrito=True)
        rotulo(s, x, 6.25, larg, cargo, cor=NEU, pt=9)
    return s


def slide_perfil(prs, foto, nome, cargos, paragrafo, formacao, rotulo_secao="QUEM", n=None, total=None):
    s = novo_slide(prs, PAPEL)
    moldura_slide(s, rotulo_secao, n, total)
    foto_cortada(s, foto, MX, 1.15, 4.4, 5.5, ancora_y=0.2)
    x = MX + 4.4 + 0.7
    w = LARGURA - MX - x
    manchete(s, x, 1.15, w, 1.2, nome, pt=40)
    y = 2.15
    for c in cargos:
        rotulo(s, x, y, w, c, cor=COBALTO if c is cargos[0] else NEU, pt=10)
        y += 0.28
    texto(s, x, y + 0.2, w, 2.0, paragrafo, pt=16, cor=TINTA, entrelinha=1.35)
    y2 = 5.35
    filete(s, x, y2, w, cor=TINTA, espessura=1)
    for f in formacao:
        rotulo(s, x, y2 + 0.15, w, f, cor=NEU, pt=9)
        y2 += 0.27
    return s


def slide_fotos(prs, fotos, titulo="PALCO", legenda="", n=None, total=None):
    s = novo_slide(prs, PAPEL)
    moldura_slide(s, titulo, n, total)
    k = len(fotos)
    gap = 0.2
    larg = (LARGURA - 2 * MX - (k - 1) * gap) / k
    for i, f in enumerate(fotos):
        foto_cortada(s, f, MX + i * (larg + gap), 1.2, larg, 5.1)
    if legenda:
        rotulo(s, MX, 6.5, 11, legenda, cor=NEU, pt=9)
    return s


def slide_texto(prs, rotulo_secao, titulo, corpo, itens=None, n=None, total=None, pt_titulo=40):
    """Título de oferta + corpo + (opcional) lista de itens em cartões."""
    s = novo_slide(prs, PAPEL)
    moldura_slide(s, rotulo_secao, n, total)
    manchete(s, MX, 1.15, 10.5, 1.6, titulo, pt=pt_titulo)
    texto(s, MX, 3.15, 6.4, 3.0, corpo, pt=17, cor=TINTA, entrelinha=1.4)
    if itens:
        x = 8.0
        w = LARGURA - MX - x
        y = 3.15
        for rot, val in itens:
            filete(s, x, y, w, cor=TINTA, espessura=1)
            texto(s, x, y + 0.15, w, 0.4, rot, pt=15, cor=TINTA, negrito=True)
            rotulo(s, x, y + 0.55, w, val, cor=NEU, pt=9)
            y += 1.05
    return s


def slide_clientes(prs, pasta_logos, nomes, titulo="CLIENTES", n=None, total=None, colunas=6):
    """Grade de logos monocromáticos sobre papel, com filetes de célula."""
    from PIL import Image
    s = novo_slide(prs, PAPEL)
    moldura_slide(s, titulo, n, total)
    linhas = (len(nomes) + colunas - 1) // colunas
    gx, gy = MX, 1.2
    cw = (LARGURA - 2 * MX) / colunas
    ch = min(1.2, 5.3 / linhas)
    filete(s, gx, gy, LARGURA - 2 * MX, cor=TINTA, espessura=1)
    for r in range(linhas + 1):
        filete(s, gx, gy + r * ch, LARGURA - 2 * MX, cor=LINHA_CLARA, espessura=1)
    for i, nome in enumerate(nomes):
        r, c = divmod(i, colunas)
        p = os.path.join(pasta_logos, nome)
        im = Image.open(p)
        iw, ih = im.size
        maxw, maxh = cw - 0.5, ch - 0.45
        sc = min(maxw / iw, maxh / ih)
        w, h = iw * sc, ih * sc
        s.shapes.add_picture(p, Inches(gx + c * cw + (cw - w) / 2), Inches(gy + r * ch + (ch - h) / 2),
                             width=Inches(w), height=Inches(h))
    return s


def slide_fechamento(prs, frase, destaque, contatos, n=None, total=None):
    s = novo_slide(prs, TINTA)
    moldura_slide(s, "CONTATO", n, total, rodape="")
    manchete(s, MX, 1.9, LARGURA - 2 * MX, 1.2, frase, pt=72, cor=PAPEL)
    bloco_invertido(s, MX, 3.2, destaque, pt=72)
    y = 5.35
    for rot, val in contatos:
        rotulo(s, MX, y, 2.2, rot, cor=NEU_ESC, pt=10)
        texto(s, MX + 2.2, y - 0.03, 8, 0.4, val, fonte=MONO, pt=15, cor=LUZ)
        y += 0.42
    return s


def slide_assinatura(prs, imagem_papel, frase, contato, rotulo_secao="NEWSLETTER", n=None, total=None):
    """Fundo tinta, assinatura em imagem (Métis, Noto Serif 300 em papel), frase e endereço."""
    s = novo_slide(prs, TINTA)
    moldura_slide(s, rotulo_secao, n, total)
    imagem(s, imagem_papel, MX, 1.9, w=6.2)
    texto(s, MX, 4.45, 8.6, 1.4, frase, pt=22, cor=PAPEL, entrelinha=1.3)
    texto(s, MX, 5.85, 8, 0.4, contato, fonte=MONO, pt=15, cor=LUZ)
    return s
