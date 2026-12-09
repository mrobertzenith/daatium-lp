"""Gera docs/portfolio/palestras.html. PDF: ver docs/portfolio/LEIAME.md"""
import re, pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[2]
index = (RAIZ/'index.html').read_text(encoding='utf-8')
A = '../../assets'
SIM = re.search(r'<g id="dsym">(.*?)</g>', index, re.S).group(1)
AGENDA = 'https://calendar.app.google/qFcKdW56ehzAnmnGA'

def marca(): return f'<div class="marca"><svg viewBox="27.8 143.6 76.1 87.8">{SIM}</svg><span>DAATIUM</span></div>'

paginas = []
def pagina(rotulo, corpo, classe=''):
    n = len(paginas)+1
    paginas.append(f'''<section class="p {classe}"><header>{marca()}<span class="rot">{rotulo}</span></header>
<main>{corpo}</main><footer><span>Portfólio de palestras 2027</span><span>daatium.com · {n:02d}</span></footer></section>''')

# 1 capa
pagina('Mário Almeida', '''
<h1>Palestras sobre<br><span class="o">IA,</span> decisão<br>e <span class="hl">liderança</span></h1>
<p class="sub">Para convenções, conselhos e diretorias.</p>
<p class="meta">Mário Almeida · 300+ palestras · 30 anos entre varejo, finanças e tecnologia</p>''', 'capa')

# palestras
T = [
 dict(n='01', tag='Palestra-assinatura', nome='A IA acelera. Para onde?',
  lead='Antes de decidir onde usar IA, é preciso saber o que a sua empresa está amplificando.',
  problema='A empresa adota IA mais rápido do que decide para quê.',
  aborda='Os dados recentes sobre IA ao lado da pergunta que os clássicos passaram 2.400 anos refinando. Velocidade virou commodity; direção virou o ativo escasso.',
  sai='Um critério para decidir onde usar IA e onde não usar.',
  para='Convenções de liderança e eventos executivos',
  curto='Liderança e eventos executivos'),
 dict(n='02', tag='Governança', nome='O board à prova de IA',
  lead='Conselhos aprovam hoje propostas de tecnologia que não sabem interrogar.',
  problema='Tecnologia virou pauta de capital e risco, e o conselho não tem repertório para questionar.',
  aborda='Repertório de governança para decisões com IA dentro: capital, risco e competitividade.',
  sai='As perguntas certas a fazer, as respostas a exigir e os sinais de alerta em qualquer proposta com IA.',
  para='Conselhos, acionistas e formação de conselheiros',
  curto='Conselhos e acionistas'),
 dict(n='03', tag='Liderança e estrutura', nome='Todo mundo virou gestor',
  lead='Um profissional com agentes de IA entrega o que era de um time.',
  problema='A IA vai redesenhar o organograma com ou sem planejamento.',
  aborda='O que muda em hierarquia, carreira e no próprio significado de liderar quando cada pessoa coordena agentes.',
  sai='Um mapa de como a IA muda hierarquia, carreira e liderança, e o que decidir agora.',
  para='RH estratégico e convenções de liderança',
  curto='RH e liderança'),
]
linhas = ''.join(f'<div class="linha"><span class="num">{t["n"]}</span><div><h3>{t["nome"]}</h3><p>{t["problema"]}</p></div><span class="quem">{t["curto"]}</span></div>' for t in T)
pagina('Visão geral', f'<h2>Três palestras</h2><div class="indice">{linhas}</div>')

for t in T:
    pagina(f'Palestra {t["n"]} de 03', f'''
<div class="duas"><div class="esq"><span class="tag">{t["tag"]}</span><h2 class="nome">{t["nome"]}</h2><p class="lead">{t["lead"]}</p></div>
<dl><div><dt>O que aborda</dt><dd>{t["aborda"]}</dd></div>
<div><dt>A plateia sai com</dt><dd>{t["sai"]}</dd></div>
<div><dt>Indicada para</dt><dd>{t["para"]}</dd></div>
<div><dt>Formato</dt><dd>45 a 60 minutos, mais 20 de perguntas. Presencial ou online.</dd></div></dl></div>''', 'tinta' if t['n']=='01' else '')

pagina('No palco', f'''<h2>300+ palestras</h2>
<div class="fotos"><img src="palco1.jpg"><img src="palco2.jpg"><img src="palco3.jpg"></div>
<p class="meta">Google · NRF Retail's Big Show · TV Senado · Amcham · CNI · Sebrae · Cubo Itaú · Brasscom · FBN</p>''')

pagina('Quem', f'''<div class="bio"><img src="{A}/MarioAlmeida_portrait_v4.jpg">
<div><h2>Mário Almeida</h2>
<p class="cred">Head of Business Development &amp; Strategic Partners · Grupo Alun<br>Professor · ALUN Business</p>
<p class="cred ant">C-Level · TOTVS / SEB Education<br>Passagem · XP Investimentos<br>Co-fundador · Abstartups<br>Fundador com exit</p>
<p class="cred ant">Pós-graduação em Filosofia Contemporânea · PUC-Rio · em curso<br>Graduação em Inteligência Artificial · FIAP</p>
<p class="txt">Começou aos vinte anos como gerente de restaurante e chegou a C-Level na TOTVS e na SEB Education, com passagem pela XP Investimentos. É graduado em Inteligência Artificial pela FIAP e faz pós-graduação em Filosofia Contemporânea na PUC-Rio. Nas palestras, discute o que a tecnologia consegue fazer e o que vale a pena fazer com ela.</p></div></div>''')

# depoimentos: texto copiado do site, sem alteração
deps = re.findall(r'<div class="quote">.*?<p>(.*?)</p>\s*<footer><div class="who">(.*?)</div><div class="role">(.*?)</div>', index, re.S)
esc = {d[1]: d for d in deps}
cards = ''.join(f'<blockquote><p>{esc[n][0]}</p><cite><b>{n}</b>{esc[n][2]}</cite></blockquote>' for n in ['André Rabelo','Sany Silveira','Thamila Zaher','Arthur Trauczynski'])
pagina('Depoimentos', f'<h2>Quem já trabalhou comigo</h2><div class="deps">{cards}</div>')

bloco = re.search(r'<div class="clients">(.*?)</section>', index, re.S).group(1)
logos = ''.join(f'<div><img src="{A}/logos/{f}" alt="{a}"></div>' for f,a in re.findall(r'src="assets/logos/([^"]+)" alt="([^"]+)"', bloco))
pagina('Clientes', f'<h2>Clientes</h2><div class="logos">{logos}</div>')

itens = [('Conversa','Alinhamento sobre público, momento da empresa e objetivo do evento.'),
 ('Ajuste','O conteúdo é adaptado ao público e ao objetivo.'),
 ('Duração','45 a 60 minutos de conteúdo, mais 20 de perguntas.'),
 ('Alcance','Presencial em todo o país ou online. Keynotes, workshops e painéis.'),
 ('Sob medida','Palestras dedicadas, construídas para o desafio da empresa.')]
pagina('Contratação', '<h2>Como funciona</h2><dl class="larga">'+''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in itens)+'</dl>')

pagina('Contato', f'''<div class="fim"><div><h1>Vamos <span class="o">conversar</span></h1>
<p class="contato"><a href="{AGENDA}" class="btn">Consultar agenda</a></p>
<p class="contato"><a href="mailto:mario@daatium.com">mario@daatium.com</a><br><a href="https://www.daatium.com">daatium.com</a><br><a href="https://www.linkedin.com/in/mralmeida">linkedin.com/in/mralmeida</a></p></div>
<a href="{AGENDA}" class="qr"><img src="qr.png"><span>Agenda para eventos</span></a></div>''', 'tinta')

CSS = '''
@page{size:1280px 720px;margin:0}
*{margin:0;padding:0;box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
:root{--papel:#F7F6F1;--tinta:#121419;--cobalto:#2B32FF;--luz:#7C82FF;--neu:#5A5E6B;--neu-esc:#9CA1B0;--linha:rgba(18,20,25,.16)}
body{font-family:'Archivo',sans-serif;color:var(--tinta)}
a{color:inherit;text-decoration:none}
.p{width:1280px;height:720px;overflow:hidden;background:var(--papel);padding:40px 72px 32px;display:flex;flex-direction:column;break-after:page}
.p:last-child{break-after:auto}
header,footer{display:flex;justify-content:space-between;align-items:center}
header{padding-bottom:18px;border-bottom:2px solid var(--tinta)}
.marca{display:flex;align-items:center;gap:10px;font-weight:800;font-stretch:118%;font-size:18px}
.marca svg{width:20px;height:23px;fill:currentColor}
.rot,footer,.meta,.tag,dt,.num,.quem,.cred,cite,.qr span{font-family:'IBM Plex Mono',monospace;text-transform:uppercase;letter-spacing:.12em}
.rot{font-size:12px;color:var(--cobalto)}
footer{font-size:10.5px;color:var(--neu)}
main{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0}
h1,h2{font-weight:900;font-stretch:118%;text-transform:uppercase;letter-spacing:-.025em}
h1{font-size:78px;line-height:1}
h2{font-size:42px;line-height:1.05;margin-bottom:28px}
.o{color:var(--cobalto)}
.hl{background:var(--cobalto);color:var(--papel);display:inline-block;padding:0 .16em;transform:rotate(-1.2deg)}
.sub{font-size:26px;margin-top:34px}
.meta{font-size:12px;color:var(--neu);margin-top:22px;line-height:1.8}
.linha{display:grid;grid-template-columns:60px 1fr 270px;gap:24px;padding:24px 0;border-top:1px solid var(--linha);align-items:start}
.num{font-size:14px;color:var(--cobalto);padding-top:6px}
.linha h3{font-size:30px;font-weight:700;letter-spacing:-.02em;margin-bottom:6px}
.linha p{font-size:17px;color:var(--neu)}
.quem{font-size:11px;color:var(--neu);line-height:1.8;padding-top:8px}
.duas{display:grid;grid-template-columns:540px 1fr;gap:56px;align-items:center}
.tag{display:inline-block;background:var(--cobalto);color:var(--papel);font-size:11px;padding:6px 12px;transform:rotate(-1.2deg);margin-bottom:22px}
h2.nome{text-wrap:balance;text-transform:none;font-stretch:100%;font-weight:800;font-size:56px;line-height:1.04;margin-bottom:24px}
.lead{font-size:23px;line-height:1.4}
dl>div{display:grid;grid-template-columns:150px 1fr;gap:20px;padding:20px 0;border-top:1px solid var(--linha)}
dt{font-size:11px;color:var(--cobalto);padding-top:4px;line-height:1.6}
dd{font-size:17px;line-height:1.5}
dl.larga>div{grid-template-columns:220px 1fr;padding:19px 0}
dl.larga dd{font-size:21px}
.fotos{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.fotos img{width:100%;height:360px;object-fit:cover;filter:grayscale(1)}
.bio{display:grid;grid-template-columns:400px 1fr;gap:64px;align-items:center}
.bio>img{width:400px;height:500px;object-fit:cover;border:2px solid var(--tinta)}
.cred{font-size:12px;line-height:2;margin-bottom:14px}
.cred.ant{color:var(--neu)}
.txt{font-size:19px;line-height:1.55;margin-top:14px;max-width:640px}
.deps{display:grid;grid-template-columns:1fr 1fr;gap:0 48px}
blockquote{border-top:2px solid var(--tinta);padding:20px 0 22px}
blockquote p{font-size:17px;line-height:1.5}
cite{display:block;font-style:normal;font-size:10.5px;color:var(--neu);margin-top:12px}
cite b{color:var(--tinta);margin-right:12px}
.logos{display:grid;grid-template-columns:repeat(7,1fr);border-top:1px solid var(--linha);border-left:1px solid var(--linha)}
.logos div{height:96px;display:flex;align-items:center;justify-content:center;padding:18px;border-right:1px solid var(--linha);border-bottom:1px solid var(--linha)}
.logos img{max-width:100%;max-height:46px;filter:grayscale(1)}
.fim{display:flex;justify-content:space-between;align-items:center}
.contato{font-size:20px;line-height:1.9;margin-top:34px}
.btn{display:inline-block;background:var(--cobalto);color:var(--papel);font-family:'IBM Plex Mono',monospace;font-size:14px;letter-spacing:.14em;text-transform:uppercase;padding:6px 26px}
.qr{background:var(--papel);color:var(--tinta);padding:20px;text-align:center}
.qr img{width:230px;height:230px;display:block;image-rendering:pixelated}
.qr span{font-size:11px;display:block;margin-top:12px}
.tinta{background:var(--tinta);color:var(--papel)}
.tinta h1 .o{color:var(--luz)}
.tinta header{border-color:var(--papel)}
.tinta .rot,.tinta dt,.tinta .num{color:var(--luz)}
.tinta footer{color:var(--neu-esc)}
.tinta dl>div{border-color:rgba(247,246,241,.25)}
.capa h1{font-size:84px}
'''
html = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Portfólio de palestras · Mário Almeida</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(paginas)}</body></html>'''
(RAIZ/'docs/portfolio/palestras.html').write_text(html, encoding='utf-8')
print(len(paginas), 'páginas,', len(deps), 'depoimentos lidos')
