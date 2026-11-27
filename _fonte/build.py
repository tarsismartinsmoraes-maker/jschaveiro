# -*- coding: utf-8 -*-
"""Gera o site estático em ../site. Uso:  python _fonte/build.py
Textos, serviços e SEO são editados aqui; imagens saem de _fonte/imagens.py."""
import json, datetime, html
from pathlib import Path
from urllib.parse import quote
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
SITE = RAIZ / "site"
DOM = "https://chaveirojsoceanico.com.br"
FONE = "5521970190911"
FONE_VIS = "(21) 97019-0911"
GMAPS = "https://www.google.com/maps/search/?api=1&query=Chaveiro+JS+Oceanico+Niteroi"
HOJE = datetime.date.today().isoformat()
CSS = (RAIZ / "_fonte" / "estilo.css").read_text(encoding="utf-8")

ZAP = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C8.8 3 3 8.8 3 16c0 2.3.6 4.500 1.7 6.4L3 29l6.8-1.700c1.9 1 4 1.600 6.2 1.600 7.200 0 13-5.8 13-13S23.200 3 16 3zm0 23.600c-2 0-3.900-.5-5.500-1.500l-.4-.2-4 1 1.100-3.900-.3-.4A10.500 10.500 0 1 1 16 26.600zm5.800-7.900c-.3-.2-1.900-.9-2.200-1s-.5-.2-.7.2-.8 1-1 1.200-.4.2-.7.1c-.3-.2-1.300-.5-2.500-1.600-.9-.8-1.600-1.900-1.700-2.200-.2-.3 0-.5.1-.6l.5-.6c.2-.2.2-.3.3-.5.1-.2.1-.4 0-.6l-1-2.400c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.200 1.100-1.200 2.800s1.200 3.200 1.400 3.500c.2.2 2.400 3.700 5.800 5.100.8.4 1.400.6 1.900.7.8.3 1.500.2 2.100.1.6-.1 1.900-.8 2.200-1.500.3-.7.3-1.400.2-1.500-.1-.2-.3-.3-.6-.4z"/></svg>'

LOGO = ('<svg class="marca" viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="12" fill="#ffc91a"/>'
        '<text x="24" y="25" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="21" fill="#d81f26">JS</text>'
        '<g fill="#111826"><circle cx="13" cy="35" r="6"/><circle cx="12" cy="35" r="2.200" fill="#ffc91a"/><path d="M18 33h23v4h-3v3h-4v-3h-3v3h-4v-3h-9z"/></g></svg>')

def zap(msg):
    return f"https://wa.me/{FONE}?text={quote(msg)}"

def botao(msg, texto="Chamar no WhatsApp", extra=""):
    return f'<a class="btn {extra}" href="{zap(msg)}" target="_blank" rel="noopener">{ZAP}<span>{texto}</span></a>'

def img(nome, alt, sizes="(max-width:760px) 100vw, 33vw", prioridade=False, cls=""):
    arqs = sorted((SITE / "img").glob(f"{nome}-*.webp"), key=lambda p: int(p.stem.rsplit("-", 1)[1]))
    if not arqs:
        raise SystemExit(f"imagem ausente: {nome}")
    w, h = Image.open(arqs[-1]).size
    srcset = ", ".join(f"/img/{a.name} {a.stem.rsplit('-',1)[1]}w" for a in arqs)
    meio = arqs[min(1, len(arqs) - 1)].name
    carga = 'fetchpriority="high"' if prioridade else 'loading="lazy" decoding="async"'
    return (f'<img src="/img/{meio}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{html.escape(alt)}" {carga} class="{cls}">')

# ---------------------------------------------------------------- blocos
def cartao(foto, titulo, texto, msg, alt):
    return (f'<article class="card">{img(foto, alt)}<div><h3>{titulo}</h3><p>{texto}</p>'
            f'<a class="link" href="{zap(msg)}" target="_blank" rel="noopener">Pedir orçamento &rarr;</a></div></article>')

def secao(titulo, sub, corpo, cls="", ident=""):
    i = f' id="{ident}"' if ident else ""
    return f'<section class="sec {cls}"{i}><div class="wrap"><header class="tit"><h2>{titulo}</h2><p>{sub}</p></header>{corpo}</div></section>'

def chips(itens):
    return '<ul class="chips">' + "".join(f"<li>{x}</li>" for x in itens) + "</ul>"

def faq(perguntas):
    return '<div class="faq">' + "".join(f"<details><summary>{p}</summary><p>{r}</p></details>" for p, r in perguntas) + "</div>"

def chamada(titulo, texto, msg):
    return f'<section class="cta"><div class="wrap"><div><h2>{titulo}</h2><p>{texto}</p></div>{botao(msg, "Falar agora no WhatsApp", "grande")}</div></section>'

def hero(foto, alt, olho, h1, texto, msg, cls=""):
    return f'''<section class="hero{cls}">{img(foto, alt, "100vw", True, "fundo")}
<div class="wrap"><p class="selo"><i></i>{olho}</p><h1>{h1}</h1><p class="lead">{texto}</p>
{botao(msg, "Chamar no WhatsApp", "grande")}
<ul class="provas"><li><b>24h</b>todos os dias</li><li><b>+20</b>anos de experiência</li><li><b>5,0 ★</b>12 avaliações no Google</li></ul></div></section>'''

SERVICOS = [
    ("fechadura", "Abertura e troca de fechadura", "Porta travada ou chave perdida? Abertura, troca de miolo e de segredo.", "Olá! Preciso de abertura/troca de fechadura.", "Chaveiro trocando o miolo de uma fechadura em porta de madeira"),
    ("chave-codificada", "Chave codificada", "Cópia e programação de chaves automotivas com chip e controle.", "Olá! Preciso de uma chave codificada para o meu carro.", "Programação de chave codificada automotiva dentro do carro"),
    ("abertura-carro", "Abertura de carro", "Chave trancada dentro do veículo? Vamos até você.", "Olá! Preciso abrir meu carro.", "Abertura de porta de carro sem danificar o veículo"),
    ("copia-chave", "Cópia de chaves", "Chaves residenciais, comerciais e automotivas na loja.", "Olá! Quero fazer cópia de chave.", "Máquina de copiar chaves em funcionamento"),
    ("fechadura-digital", "Fechadura digital", "Instalação e reparo de fechaduras eletrônicas e smart lock.", "Olá! Quero instalar uma fechadura digital.", "Instalação de fechadura digital com teclado numérico"),
    ("porta-noite", "Emergência 24 horas", "Trancado do lado de fora de madrugada, no fim de semana ou feriado.", "Olá! É uma emergência, preciso de um chaveiro agora.", "Chaveiro abrindo a porta de uma casa à noite"),
]
OUTROS = ["Conserto de alarme original", "Cópia de controle remoto", "Abertura de cofres", "Extração de chave quebrada",
          "Instalação e reparo de travas", "Fechadura de porta de garagem", "Cadeado de caixa de correio", "Afiação / cutelaria"]

def grade(lista):
    return '<div class="grade">' + "".join(cartao(*s) for s in lista) + "</div>"

AVAL = [
    ("Sônia Dumont", "Teve que vir em minha residência para retirar o miolo da fechadura e fazer outra chave. Serviço rápido, confiável e preço justo. Grata!"),
    ("William Schutz", "Muito bom sempre, o dono é uma pessoa de toda confiança…"),
    ("Eduardo R.", "Ótimo profissional, atendimento rápido, de qualidade e preço justo. Recomendo!!"),
]

def avaliacoes():
    c = "".join(f'<figure><div class="estrelas" aria-label="5 de 5 estrelas">★★★★★</div><blockquote>{t}</blockquote><figcaption>{n} · Google</figcaption></figure>' for n, t in AVAL)
    return secao("Quem chamou, recomenda", "Nota 5,0 no Google.", f'<div class="aval">{c}</div><p class="centro"><a class="link" href="{GMAPS}" target="_blank" rel="noopener">Ver todas no Google &rarr;</a></p>')

def loja(destaque=True):
    grande = img("loja-carro", "Loja JS Chaveiro e carro de atendimento 24 horas em Niterói", "(max-width:760px) 100vw, 66vw", cls="larga") if destaque else ""
    fotos = (f'<div class="galeria{"" if destaque else " dupla"}">{grande}'
             f'{img("loja", "Fachada da loja JS Chaveiro e Relojoeiro", "(max-width:760px) 50vw, 33vw")}'
             f'{img("carro", "Carro de emergência do Chaveiro JS 24 horas", "(max-width:760px) 50vw, 33vw")}</div>')
    return secao("Loja física e carro de atendimento", "Fotos reais. Venha à loja ou chame que vamos até você.", fotos, "clara", "loja")

PASSOS = ('<ol class="passos"><li><b>1</b><h3>Chame no WhatsApp</h3><p>Conte o problema e mande sua localização.</p></li>'
          '<li><b>2</b><h3>Combine o valor</h3><p>Orçamento grátis, informado antes do serviço.</p></li>'
          '<li><b>3</b><h3>Resolvido</h3><p>O chaveiro vai até você ou atende na loja.</p></li></ol>')

OCEANICA = ["Itaipu", "Piratininga", "Camboinhas", "Itacoatiara", "Engenho do Mato", "Maravista", "Serra Grande", "Cafubá", "Jacaré", "Santo Antônio"]

# ---------------------------------------------------------------- páginas
def negocio():
    return {
        "@type": "Locksmith", "@id": DOM + "/#negocio", "name": "JS Chaveiro", "alternateName": "Chaveiro JS Oceânico",
        "url": DOM + "/", "telephone": "+" + FONE, "image": [DOM + "/img/og.jpg", DOM + "/img/loja-carro-1600.webp"],
        "logo": DOM + "/apple-touch-icon.png",
        "description": "Chaveiro 24 horas em Niterói e Região Oceânica: residencial, comercial e automotivo.",
        "address": {"@type": "PostalAddress", "addressLocality": "Niterói", "addressRegion": "RJ", "addressCountry": "BR"},
        "areaServed": [{"@type": "City", "name": "Niterói"}] + [{"@type": "Place", "name": f"{b}, Niterói - RJ"} for b in OCEANICA],
        "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "00:00", "closes": "23:59"},
        "sameAs": [GMAPS],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[1]}} for s in SERVICOS],
    }

MENU = [("/", "Início"), ("/chaveiro-automotivo-niteroi/", "Automotivo"), ("/chaveiro-residencial-niteroi/", "Residencial"), ("/chaveiro-regiao-oceanica/", "Região Oceânica")]

def pagina(caminho, titulo, desc, corpo, perguntas=None, nome=None, preload="porta-noite", indexar=True):
    url = DOM + caminho
    grafo = [negocio(), {"@type": "WebPage", "@id": url, "url": url, "name": titulo, "description": desc, "inLanguage": "pt-BR", "about": {"@id": DOM + "/#negocio"}}]
    if nome:
        grafo.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": DOM + "/"},
            {"@type": "ListItem", "position": 2, "name": nome, "item": url}]})
    if perguntas:
        grafo.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in perguntas]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False, separators=(",", ":"))
    arqs = sorted((SITE / "img").glob(f"{preload}-*.webp"), key=lambda p: int(p.stem.rsplit("-", 1)[1]))
    pre = ", ".join(f"/img/{a.name} {a.stem.rsplit('-',1)[1]}w" for a in arqs)
    menu = "".join(f'<a href="{h}"{" aria-current=page" if h == caminho else ""}>{t}</a>' for h, t in MENU)
    canon = f'<link rel="canonical" href="{url}">' if indexar else ""
    robots = "index, follow, max-image-preview:large" if indexar else "noindex"
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
{canon}
<meta name="geo.region" content="BR-RJ">
<meta name="geo.placename" content="Niterói">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="JS Chaveiro">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOM}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a1020">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" as="image" imagesrcset="{pre}" imagesizes="100vw">
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="pular" href="#conteudo">Ir para o conteúdo</a>
<header class="topo"><div class="wrap"><a class="logo" href="/">{LOGO}<span>JS Chaveiro<small>Niterói · 24 horas</small></span></a>
<nav aria-label="Principal">{menu}</nav>{botao("Olá! Vim pelo site e preciso de um chaveiro.", "WhatsApp", "mini")}</div></header>
<main id="conteudo">
{corpo}
</main>
<footer class="rodape"><div class="wrap">
<div><a class="logo" href="/">{LOGO}<span>JS Chaveiro<small>Chaveiro JS Oceânico</small></span></a><p>Chaveiro 24 horas em Niterói e Região Oceânica. Residencial, comercial e automotivo.</p></div>
<div><h2>Páginas</h2>{"".join(f'<a href="{h}">{t}</a>' for h, t in MENU)}</div>
<div><h2>Contato</h2><a href="{zap("Olá! Vim pelo site.")}" target="_blank" rel="noopener">WhatsApp {FONE_VIS}</a><a href="{GMAPS}" target="_blank" rel="noopener">Ver no Google Maps</a><p>Aberto 24 horas, todos os dias.</p></div>
</div><p class="legal">© {datetime.date.today().year} JS Chaveiro · CNPJ 37.769.077/0001-30</p></footer>
<a class="flutua" href="{zap("Olá! Vim pelo site e preciso de um chaveiro.")}" target="_blank" rel="noopener" aria-label="Chamar no WhatsApp">{ZAP}<span>Chamar agora</span></a>
</body>
</html>
'''

def gravar(caminho, conteudo):
    destino = SITE / caminho.strip("/") / "index.html" if caminho.endswith("/") else SITE / caminho.lstrip("/")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(conteudo, encoding="utf-8", newline="\n")

# Início
F1 = [("O JS Chaveiro atende 24 horas em Niterói?", "Sim. O atendimento é 24 horas, todos os dias, inclusive fins de semana e feriados. Chame no WhatsApp (21) 97019-0911."),
      ("Quais bairros são atendidos?", "O foco é a Região Oceânica de Niterói: Itaipu, Piratininga, Camboinhas, Itacoatiara, Engenho do Mato, Maravista e vizinhança. Para outros bairros, envie sua localização pelo WhatsApp e confirme."),
      ("Quanto custa o serviço de chaveiro?", "O valor depende do tipo de fechadura ou veículo, do horário e do local. O orçamento é gratuito e informado antes do serviço."),
      ("Vocês fazem chave codificada de carro?", "Sim. Fazemos cópia e codificação de chaves automotivas e cópia de controle remoto. Informe marca, modelo e ano do veículo.")]
home = (hero("loja-carro", "Loja JS Chaveiro e carro de atendimento 24 horas em Niterói", "Atendendo agora · 24 horas",
             "Chaveiro em Niterói <em>24 horas</em>", "Residencial, comercial e automotivo na Região Oceânica. Venha à loja ou chame que vamos até você.", "Olá! Preciso de um chaveiro em Niterói.", " hero-loja")
        + secao("Serviços de chaveiro", "Escolha o que precisa e fale direto no WhatsApp.", grade(SERVICOS) + chips(OUTROS), "", "servicos")
        + secao("Como funciona", "Sem formulário e sem espera.", PASSOS, "escura")
        + loja(False) + avaliacoes()
        + secao("Chaveiro perto de você", "Atendimento a domicílio em toda a Região Oceânica de Niterói.", chips(OCEANICA) + '<p class="centro"><a class="link" href="/chaveiro-regiao-oceanica/">Ver atendimento na Região Oceânica &rarr;</a></p>', "clara")
        + secao("Dúvidas frequentes", "Respostas rápidas.", faq(F1))
        + chamada("Ficou trancado do lado de fora?", "Mande sua localização agora. Atendemos 24 horas.", "Olá! Estou trancado do lado de fora e preciso de um chaveiro."))
gravar("/", pagina("/", "Chaveiro em Niterói 24 Horas | JS Chaveiro (21) 97019-0911",
                   "Chaveiro 24 horas em Niterói e Região Oceânica: abertura de portas e carros, chave codificada e fechaduras. Orçamento grátis no WhatsApp.", home, F1, preload="loja-carro"))

# Automotivo
F2 = [("Perdi a chave do carro. Vocês conseguem fazer outra?", "Em muitos modelos é possível fazer uma nova chave. Envie marca, modelo e ano pelo WhatsApp para confirmar antes."),
      ("A abertura do carro danifica o veículo?", "O trabalho é feito com ferramentas próprias para abrir sem forçar a lataria, os vidros ou a fechadura."),
      ("Fazem atendimento no local?", "Sim, há carro de atendimento 24 horas. Envie sua localização pelo WhatsApp.")]
auto = (hero("abertura-carro", "Chaveiro automotivo abrindo carro em Niterói", "Chaveiro automotivo · 24 horas",
             "Chaveiro automotivo em <em>Niterói</em>", "Chave codificada, controle, alarme e abertura de veículos.", "Olá! Preciso de um chaveiro automotivo. Meu carro é:")
        + secao("Serviços para o seu carro", "Informe marca, modelo e ano para um orçamento mais rápido.",
                grade([SERVICOS[1], SERVICOS[2], SERVICOS[3]]) + chips(["Cópia de chave codificada", "Chave canivete", "Cópia de controle remoto", "Conserto de alarme original", "Extração de chave quebrada", "Bloqueio de veículos"]))
        + secao("Como funciona", "Três passos.", PASSOS, "escura") + loja()
        + secao("Dúvidas sobre chave de carro", "Chaveiro automotivo em Niterói.", faq(F2))
        + chamada("Problema com a chave do carro?", "Chame agora e diga onde o veículo está.", "Olá! Problema com a chave do meu carro. Estou em:"))
gravar("/chaveiro-automotivo-niteroi/", pagina("/chaveiro-automotivo-niteroi/", "Chaveiro Automotivo em Niterói 24h | Chave Codificada",
       "Chaveiro automotivo em Niterói: chave codificada, cópia de controle, conserto de alarme e abertura de carro 24 horas. Chame no WhatsApp.", auto, F2, "Chaveiro automotivo", "abertura-carro"))

# Residencial
F3 = [("Tranquei a porta com a chave dentro. O que fazer?", "Não force a fechadura. Chame pelo WhatsApp, informe o tipo de porta e envie uma foto se puder."),
      ("É preciso trocar a fechadura se perdi a chave?", "Muitas vezes basta trocar o segredo ou o miolo, o que costuma sair mais em conta que trocar a fechadura inteira."),
      ("Instalam fechadura digital?", "Sim, fazemos instalação e reparo de fechaduras eletrônicas e smart lock.")]
resid = (hero("fechadura", "Troca de fechadura residencial em Niterói", "Residencial e comercial · 24 horas",
              "Chaveiro residencial em <em>Niterói</em>", "Abertura de portas, troca de segredo e instalação de fechaduras para casas e lojas.", "Olá! Preciso de um chaveiro residencial.")
         + secao("Casa, condomínio e comércio", "Atendimento a domicílio.", grade([SERVICOS[0], SERVICOS[4], SERVICOS[5]])
                 + chips(["Troca de segredo", "Abertura de cofres", "Instalação de travas", "Porta de garagem", "Extração de chave quebrada", "Cópia de chaves"]))
         + secao("Como funciona", "Três passos.", PASSOS, "escura") + avaliacoes()
         + secao("Dúvidas sobre portas e fechaduras", "Chaveiro residencial em Niterói.", faq(F3))
         + chamada("Porta travada ou chave perdida?", "Chame agora. Atendemos de dia e de madrugada.", "Olá! Minha porta travou / perdi a chave. Estou em:"))
gravar("/chaveiro-residencial-niteroi/", pagina("/chaveiro-residencial-niteroi/", "Chaveiro Residencial em Niterói | Abertura de Portas 24h",
       "Chaveiro residencial e comercial em Niterói: abertura de portas, troca de fechadura e segredo, fechadura digital. Atendimento 24h no WhatsApp.", resid, F3, "Chaveiro residencial", "fechadura"))

# Região Oceânica
BAIRROS = [("Itaipu", "Chaveiro em Itaipu para casas, comércios e carros, a qualquer hora."),
           ("Piratininga", "Chaveiro em Piratininga com atendimento a domicílio 24 horas."),
           ("Camboinhas", "Chaveiro em Camboinhas para abertura de portas e fechaduras."),
           ("Itacoatiara", "Chaveiro em Itacoatiara, inclusive fins de semana e feriados."),
           ("Engenho do Mato", "Chaveiro no Engenho do Mato para emergências e cópias."),
           ("Maravista e Serra Grande", "Chaveiro em Maravista e Serra Grande, residencial e automotivo.")]
cartoes = '<div class="bairros">' + "".join(
    f'<a href="{zap(f"Olá! Preciso de um chaveiro em {b}.")}" target="_blank" rel="noopener"><h3>{b}</h3><p>{t}</p><span class="link">Chamar &rarr;</span></a>' for b, t in BAIRROS) + "</div>"
F4 = [("Atendem de madrugada na Região Oceânica?", "Sim, o atendimento é 24 horas, todos os dias."),
      ("Tem loja para cópia de chaves?", "Sim, há loja física. Peça a localização pelo WhatsApp antes de ir.")]
reg = (hero("porta-noite", "Chaveiro 24 horas abrindo a porta de uma casa à noite", "Região Oceânica · 24 horas",
            "Chaveiro na <em>Região Oceânica</em>", "Itaipu, Piratininga, Camboinhas, Itacoatiara e bairros vizinhos.", "Olá! Preciso de um chaveiro na Região Oceânica.")
       + secao("Onde atendemos", "Toque no seu bairro e fale no WhatsApp.", cartoes + chips(["Cafubá", "Jacaré", "Santo Antônio"]))
       + secao("Serviços na região", "Residencial, comercial e automotivo.", grade(SERVICOS[:3]), "clara")
       + avaliacoes() + secao("Dúvidas", "Atendimento local.", faq(F4))
       + chamada("Chaveiro perto de você", "Envie sua localização e peça atendimento.", "Olá! Segue minha localização, preciso de um chaveiro."))
gravar("/chaveiro-regiao-oceanica/", pagina("/chaveiro-regiao-oceanica/", "Chaveiro em Itaipu e Piratininga 24h | Região Oceânica",
       "Chaveiro 24 horas na Região Oceânica de Niterói: Itaipu, Piratininga, Camboinhas, Itacoatiara e Engenho do Mato. Chame no WhatsApp.", reg, F4, "Região Oceânica", "porta-noite"))

erro = ('<section class="sec erro"><div class="wrap"><header class="tit"><h1>Página não encontrada</h1><p>Mas o chaveiro está disponível.</p></header>'
        f'<p class="centro">{botao("Olá! Preciso de um chaveiro.")}</p><p class="centro"><a class="link" href="/">Voltar ao início</a></p></div></section>')
gravar("/404.html", pagina("/404.html", "Página não encontrada | JS Chaveiro", "Página não encontrada.", erro, indexar=False))

# ---------------------------------------------------------------- SEO técnico
gravar("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n")
FOTOS = {"/": ["loja-carro", "loja", "carro"], "/chaveiro-automotivo-niteroi/": ["abertura-carro", "chave-codificada"],
         "/chaveiro-residencial-niteroi/": ["fechadura", "fechadura-digital"], "/chaveiro-regiao-oceanica/": ["porta-noite"]}
def maior(n):
    return max((SITE / "img").glob(f"{n}-*.webp"), key=lambda p: int(p.stem.rsplit("-", 1)[1])).name
urls = "".join(f"<url><loc>{DOM}{c}</loc><lastmod>{HOJE}</lastmod>" + "".join(f"<image:image><image:loc>{DOM}/img/{maior(n)}</image:loc></image:image>" for n in f) + "</url>\n" for c, f in FOTOS.items())
gravar("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + urls + "</urlset>\n")
gravar("/favicon.svg", LOGO.replace('<svg class="marca"', '<svg xmlns="http://www.w3.org/2000/svg"').replace(' aria-hidden="true"', ""))
# redireciona as URLs do site antigo (Apache) e liga cache/compressão
gravar("/.htaccess", """ErrorDocument 404 /404.html
RewriteEngine On
RewriteCond %{HTTPS} !=on
RewriteCond %{HTTP:X-Forwarded-Proto} !https
RewriteRule ^ https://chaveirojsoceanico.com.br%{REQUEST_URI} [L,R=301]
RewriteCond %{HTTP_HOST} ^www\\.(.+)$ [NC]
RewriteRule ^ https://%1%{REQUEST_URI} [L,R=301]
RewriteRule ^(servicos|chaveiro-js|contato|copia-home-1)/?$ / [L,R=301]

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css text/plain application/xml image/svg+xml
</IfModule>
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/webp "access plus 1 month"
ExpiresByType image/jpeg "access plus 1 month"
ExpiresByType text/html "access plus 0 seconds"
</IfModule>
""")
print("ok")
