---
name: daatium-presentations
description: >
  Cria apresentações PPTX na identidade DAATIUM v4.1 (Manchete): Archivo + IBM Plex Mono, papel,
  tinta e cobalto. Use sempre que o pedido envolver slides, decks, apresentações, teasers, portfólios
  ou materiais de palestra, mentoria executiva ou conselhos de Mário Almeida / DAATIUM. Define cores,
  tipografia, tipos de slide, regras de copy e o processo de geração e conferência. Leia antes de
  criar qualquer PPTX da marca, mesmo de um slide só.
---

# DAATIUM · Apresentações v4.1 (Manchete)

Fonte única da identidade: `docs/DAATIUM-manual-de-marca.md` no repositório da LP (seções 3, 4, 6, 8 e 10.1).
Esta skill é o recorte desse manual para slides. Em conflito, o manual vence. Esta versão **substitui**
as anteriores (azul `#004AAD`, Poppins, Playfair, Helvetica Now, dourado, A COSTURA, Newsreader).

## Posicionamento (o que as peças dizem)

DAATIUM é a plataforma pessoal de Mário Almeida: **palestras, mentoria executiva e conselhos**. Tese:
Filosofia da Tecnologia aplicada a decisões de IA. Âncora, nesta ordem:
1. Velocidade virou commodity.
2. Direção virou o ativo escasso.
3. Meu trabalho é direção.

Não é mais "advisory em IA para CEOs", "executive partner", "IA Sprint" ou "Advisory Mensal".
Números e cases só entram com fonte. Depoimentos entram na íntegra, sem edição.

Fatos canônicos: 30 anos de carreira, 20 de liderança; 300+ palestras em 15 anos de palco; C-Level na TOTVS e
no SEB Education, com passagem pela XP Investimentos (não destacar a XP como C-Level); co-fundador da
ABStartups; fundador com exit; Head of Business Development & Strategic Partners do Grupo ALUN e professor
na ALUN Business; graduado em IA pela FIAP; pós-graduando em Filosofia Contemporânea na PUC-Rio.
Newsletter: Métis (metis.daatium.com), quinzenal e gratuita.

## Identidade em uma tela

- **Cores:** papel `#F7F6F1`, tinta `#121419`, cobalto `#2B32FF`, cobalto-luz `#7C82FF` (texto pequeno sobre tinta),
  neu `#5A5E6B`, neu-esc `#9CA1B0`. Proporção 70% papel, 20% tinta, 10% cobalto. **Cobalto como texto sobre tinta é
  proibido** (2,63:1); use cobalto-luz. Nenhuma cor fora desses seis tokens.
- **Fontes:** *Archivo Black* para manchete (equivalente instalável de Archivo 900 expandida), *Archivo* para texto
  (400 a 800) e *IBM Plex Mono* para rótulos. Nenhuma terceira família. Única exceção: a assinatura "Métis" em
  Noto Serif 300, sempre como **imagem** (`assets/metis_papel.png`), para não depender de fonte instalada.
- **Caixa:** alta só em wordmark, manchete, títulos de até 4 palavras, rótulos mono, botões e números.
  O resto em caixa alta e baixa. "Daatium" em texto corrido; "DAATIUM" como marca.
- **Dispositivos:** filete de 2 px tinta; bloco cobalto invertido girado -1,2° (um por slide); faixa tinta para
  quebrar ritmo; sem sombra, sem gradiente, sem cantos arredondados, sem itálico, sem ornamento.
- **Fotos:** sempre preto e branco; moldura de 2 px tinta; sem cantos arredondados.
- **Copy:** frases curtas e afirmativas; sem travessões, exclamações, emojis, superlativos, linguagem motivacional
  ou preços; português do Brasil natural, sem calques do inglês e sem frase de efeito no fim.

Leia `references/brand.md` (tokens e regras) e `references/layouts.md` (tipos de slide com medidas).

## Processo

1. Ler este arquivo e as referências.
2. Fontes instaladas na máquina que abre o PPTX: **Archivo Black, Archivo, IBM Plex Mono** (Google Fonts, OFL).
   Sem elas o PowerPoint troca por Arial. Se for enviar a terceiros, exportar PDF.
3. Gerar com `scripts/daatium_pptx.py` (python-pptx + Pillow). Cada tipo de slide é uma função:
   `slide_capa`, `slide_tese`, `slide_secao`, `slide_temas`, `slide_tema`, `slide_numeros`, `slide_citacoes`,
   `slide_perfil`, `slide_fotos`, `slide_texto`, `slide_clientes`, `slide_assinatura`, `slide_fechamento`.
   Exemplo completo: `docs/pptx/build_decks.py` do repositório (lê o conteúdo do site).
4. Conferir: `docs/pptx/preview.py arquivo.pptx pasta` gera um PNG por slide pelo Chrome (sem PowerPoint).
5. Checklist (manual, seção 12): só Archivo e Plex Mono; caixa alta só onde permitido; só os seis tokens;
   cobalto nunca como texto sobre tinta; no máximo um bloco cobalto por slide; fotos P&B; zero travessões,
   exclamações, emojis e preços; nenhuma cor ou fonte aposentada; dados com fonte no rodapé em mono.
6. Entregar o PPTX. Se pedirem PDF, exportar pelo PowerPoint (fontes instaladas) ou pelo Chrome.

## Logo: regra de uso

- **Hexágono sozinho = rubrica da marca.** Vale como assinatura, avatar, favicon ou elemento sobreposto. Só dos arquivos `assets/simbolo_*`; nunca desenhado à mão.
- **O nome DAATIUM como marca gráfica nunca aparece sozinho.** Em todo slide, capa e cabeçalho o logo é completo: símbolo e wordmark lado a lado, espaço de 0,35 da altura do símbolo. Use `logo_completo()` da biblioteca.
- "DAATIUM" ou "daatium.com" em rótulo mono, URL e linha de contato é texto, não logo.

## Estrutura de cada slide

Topo: logo completo à esquerda, rótulo da seção em mono à direita, filete de 2 px abaixo. Rodapé em mono:
endereço (ou cliente e "CONFIDENCIAL") à esquerda, número "03 / 18" à direita. Fundo papel por padrão; tinta
para número, tese, seção e fechamento.

## Arquivos

- `scripts/daatium_pptx.py`: biblioteca de slides.
- `assets/simbolo_tinta.*`, `assets/simbolo_papel.*`: símbolo do hexágono (SVG e PNG). O logo completo é o símbolo
  mais o wordmark em Archivo, nunca os arquivos antigos com Newsreader.
- `assets/metis_papel.png`: assinatura "Métis" em papel, para fundo tinta.
- `references/brand.md`, `references/layouts.md`.
