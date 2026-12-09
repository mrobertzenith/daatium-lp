#!/usr/bin/env python3
"""Gera os decks DAATIUM v4.1 a partir do conteúdo do site (index.html).
Saída em _materiais/. Uso: python3 docs/pptx/build_decks.py"""
import os, re, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "docs", "skill-daatium-presentations", "scripts"))
from daatium_pptx import *
from bs4 import BeautifulSoup

SAIDA = os.path.join(RAIZ, "_materiais")
LOGOS = os.path.join(SAIDA, "deck_assets", "logos")
METIS = os.path.join(RAIZ, "docs", "skill-daatium-presentations", "assets", "metis_papel.png")
PORTRAIT = os.path.join(RAIZ, "assets", "MarioAlmeida_portrait_v4.jpg")
PALCO = [os.path.join(RAIZ, "assets", "palestras", f) for f in ("assinatura.jpg", "palco-01.jpg", "palco-02.jpg", "palco-03.jpg")]

b = BeautifulSoup(open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read(), "html.parser")
limpa = lambda e: re.sub(r"\s+", " ", e.get_text(" ", strip=True))

# temas das palestras
temas = []
for t in b.select("#temas .tema"):
    h3 = t.select_one("h3"); lead = t.select_one(".lead")
    dl = t.select_one("dl.ficha")
    ficha = {limpa(dt): limpa(dd) for dt, dd in zip(dl.select("dt"), dl.select("dd"))}
    tipo = t.select_one(".tipo, .tag, .kicker")
    temas.append(dict(titulo=limpa(h3), lead=limpa(lead), ficha=ficha))
assert len(temas) == 3, len(temas)

# depoimentos (íntegra)
deps = {}
for q in b.select("#depoimentos .quote"):
    p = q.select_one("p"); who = q.select_one(".who"); role = q.select_one(".role")
    txt = limpa(p).strip('"“” ')
    deps[limpa(who)] = (txt, limpa(who), limpa(role))
ordem_deps = ["André Rabelo", "Sany Silveira", "Thamila Zaher", "Arthur Trauczynski"]
citacoes = [deps[n] for n in ordem_deps]

# clientes na ordem do site
clientes = [os.path.splitext(i["src"].split("/")[-1])[0] + ".png" for i in b.select(".clients .client img")]
clientes = list(dict.fromkeys(clientes))

BIO = ("Começou aos vinte anos como gerente de restaurante e chegou a C-Level na TOTVS e no SEB Education, "
       "com passagem pela XP Investimentos. Nas palestras, discute o que a tecnologia consegue fazer e o que vale a pena fazer com ela.")
CARGOS = ["HEAD OF BUSINESS DEVELOPMENT & STRATEGIC PARTNERS · GRUPO ALUN", "PROFESSOR · ALUN BUSINESS",
          "C-LEVEL · TOTVS / SEB EDUCATION", "CO-FUNDADOR · ABSTARTUPS", "FUNDADOR COM EXIT"]
FORMACAO = ["PÓS-GRADUAÇÃO EM FILOSOFIA CONTEMPORÂNEA · PUC-RIO · EM CURSO", "GRADUAÇÃO EM INTELIGÊNCIA ARTIFICIAL · FIAP"]
CONTATOS = [("AGENDA", "calendar.app.google/qFcKdW56ehzAnmnGA"), ("E-MAIL", "mario@daatium.com"),
            ("SITE", "daatium.com"), ("LINKEDIN", "linkedin.com/in/mralmeida")]


def total_slides(prs):
    return len(prs.slides)


def numerar(prs, inicio=2):
    """Acrescenta número de página aos slides que ainda não têm (a partir do slide `inicio`)."""
    total = len(prs.slides)
    for i, s in enumerate(prs.slides, 1):
        if i < inicio:
            continue
        escuro = s._fundo == TINTA
        rotulo(s, LARGURA - MX - 2, ALTURA - 0.55, 2, f"{i:02d} / {total:02d}",
               cor=NEU_ESC if escuro else NEU, pt=9, alinha="r")


def apresentacao():
    prs = nova_apresentacao()
    slide_capa(prs, ["Velocidade virou", "commodity.", "Direção virou o"], "ativo escasso",
               "Palestras, mentoria executiva e conselhos sobre inteligência artificial, decisão e liderança.",
               "MÁRIO ALMEIDA · DAATIUM.COM", "2027")
    slide_tese(prs, ["Velocidade virou commodity.", "Direção virou o ativo escasso.", "Meu trabalho é"], "direção")
    slide_perfil(prs, PORTRAIT, "Mário Almeida", CARGOS, BIO, FORMACAO)
    slide_numeros(prs, [("300+", "Palestras em 15 anos de palco"), ("30", "Anos entre varejo, finanças e tecnologia"),
                        ("27", "Marcas no portfólio de clientes"), ("C-Level", "TOTVS · SEB Education")],
                  titulo="EM NÚMEROS")
    slide_secao(prs, "01", "Palestras", "Para convenções, conselhos e diretorias. Três temas, 45 a 60 minutos, mais perguntas.")
    leads = [(f"{i+1:02d}", t["titulo"], t["lead"]) for i, t in enumerate(temas)]
    slide_temas(prs, "Três palestras", leads)
    tipos = ["PALESTRA-ASSINATURA", "PALESTRA", "PALESTRA"]
    for i, t in enumerate(temas):
        f = t["ficha"]
        slide_tema(prs, f"{i+1:02d}", tipos[i], t["titulo"], t["lead"], f["A plateia sai com"],
                   f["Indicada para"], f["Formato"])
    slide_fotos(prs, PALCO[:3], "PALCO", "Palestras para convenções, conselhos e diretorias.")
    slide_secao(prs, "02", "Mentoria executiva", "Liderança não escala por improviso.")
    slide_texto(prs, "MENTORIA EXECUTIVA", "Liderança não escala por improviso",
                "Mentoria executiva é um acelerador de desenvolvimento, e desenvolvimento não acontece por inspiração. "
                "Acontece por método: sessões quinzenais, blocos de competência, OKRs de evolução, em conversa reservada e contínua. "
                "Tudo lapidado em mais de 20 anos liderando e formando executivos.",
                [("Ciclo Travessia", "SEMESTRAL · 12 SESSÕES"), ("Ciclo Consolidação", "ANUAL · 24 SESSÕES"),
                 ("Programas corporativos", "SOB DEMANDA")])
    slide_texto(prs, "CONSELHOS", "Governar a decisão mais cara da década",
                "A era da IA criou um desafio novo para os conselhos: tecnologia deixou de ser pauta técnica e passou a definir "
                "competitividade, risco e alocação de capital. Visão de tecnologia com olhar de negócio, a prática de quem "
                "construiu empresas do zero e a vivência executiva no C-Level de TOTVS e do SEB Education, com passagem pela XP.",
                [("Conselhos de administração", "CONSELHEIRO CONSULTIVO"), ("Comitês consultivos", "EMPRESAS DE EDUCAÇÃO, TECNOLOGIA E IMPACTO")])
    slide_citacoes(prs, citacoes[:2])
    slide_citacoes(prs, citacoes[2:])
    slide_clientes(prs, LOGOS, clientes)
    slide_assinatura(prs, METIS, "Uma newsletter sobre Filosofia da Tecnologia e as decisões que continuam sendo suas. Quinzenal e gratuita.", "metis.daatium.com")
    slide_fechamento(prs, "Vamos", "conversar.", CONTATOS)
    numerar(prs)
    prs.save(os.path.join(SAIDA, "DAATIUM_Apresentacao_v4.1.pptx"))
    return prs


def teaser():
    prs = nova_apresentacao()
    slide_capa(prs, ["Velocidade virou", "commodity.", "Direção virou o"], "ativo escasso",
               "Palestras, mentoria executiva e conselhos com Mário Almeida.", "DAATIUM.COM", "2027")
    slide_tese(prs, ["Velocidade virou commodity.", "Direção virou o ativo escasso.", "Meu trabalho é"], "direção")
    slide_perfil(prs, PORTRAIT, "Mário Almeida", CARGOS, BIO, FORMACAO)
    leads = [(f"{i+1:02d}", t["titulo"], t["lead"]) for i, t in enumerate(temas)]
    slide_temas(prs, "Três palestras", leads)
    slide_citacoes(prs, citacoes[:2])
    slide_clientes(prs, LOGOS, clientes)
    slide_fechamento(prs, "Vamos", "conversar.", CONTATOS)
    numerar(prs)
    prs.save(os.path.join(SAIDA, "DAATIUM_Teaser_v4.1.pptx"))


def clientes_slide():
    prs = nova_apresentacao()
    slide_clientes(prs, LOGOS, clientes, titulo="EMPRESAS QUE JÁ TRABALHARAM COM O MÁRIO")
    prs.save(os.path.join(SAIDA, "DAATIUM_Clientes_Slide_v4.1.pptx"))


def template():
    """Um slide de cada tipo, com texto de exemplo entre colchetes. Duplicar e editar."""
    prs = nova_apresentacao()
    slide_capa(prs, ["[Manchete em", "até três linhas]", "[com a última]"], "[palavra-chave]",
               "[Subtítulo ou contexto, em uma ou duas linhas.]", "[NOME · DAATIUM.COM]", "[ANO]")
    slide_tese(prs, ["[Uma frase em", "caixa alta, com a]"], "[palavra-chave]", "TESE")
    slide_secao(prs, "01", "[Título da seção]", "[Frase de apoio ou contexto da seção.]")
    slide_temas(prs, "[Lista de temas]", [("01", "[Título do tema]", "[Descrição em uma ou duas linhas.]"),
                                          ("02", "[Título do tema]", "[Descrição em uma ou duas linhas.]"),
                                          ("03", "[Título do tema]", "[Descrição em uma ou duas linhas.]")], "[SEÇÃO]")
    slide_numeros(prs, [("[00]", "[Descrição do número]"), ("[00%]", "[Descrição do número]"),
                        ("[0×]", "[Descrição do número]")], titulo="[DADO COM FONTE]",
                  fonte_txt="[FONTE: PESQUISA, ANO]")
    slide_citacoes(prs, [("[Citação na íntegra, sem edição.]", "[Nome]", "[CARGO · EMPRESA]")], "[CITAÇÃO]")
    slide_perfil(prs, PORTRAIT, "[Nome]", ["[CARGO ATUAL]", "[CREDENCIAL]"], "[Parágrafo curto de biografia, em caixa alta e baixa.]",
                 ["[FORMAÇÃO]"], "[PERFIL]")
    slide_texto(prs, "[SEÇÃO]", "[Título de oferta]", "[Texto de apoio, em frases curtas e afirmativas.]",
                [("[Item]", "[DETALHE]"), ("[Item]", "[DETALHE]")])
    slide_fotos(prs, PALCO[:3], "[FOTOS]", "[LEGENDA]")
    slide_clientes(prs, LOGOS, clientes[:12], "[CLIENTES]")
    slide_fechamento(prs, "[Frase de", "fechamento.]", [("[RÓTULO]", "[contato]"), ("[RÓTULO]", "[contato]")])
    numerar(prs)
    prs.save(os.path.join(SAIDA, "DAATIUM_Template_v4.1.pptx"))


if __name__ == "__main__":
    apresentacao(); teaser(); clientes_slide(); template()
    print("ok")
