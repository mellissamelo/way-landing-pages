# -*- coding: utf-8 -*-
"""
Gera as landing pages de serviço da Way Group a partir de template.html + servicos.py.

Uso (na pasta do projeto):   python _gerador/gerar.py
Cada serviço vira a pasta  <slug>/index.html .
"""
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from servicos import SERVICOS, WHATSAPP, FOTOS_HERO, HERO, EQUIPE, CONSULTORES  # noqa: E402

NUM_EXTENSO = {4: "Quatro", 5: "Cinco", 6: "Seis"}
TAGS_PASSOS = ["Diagnóstico", "Planejamento", "Implantação", "Acompanhamento"]
I = "          "  # indentação base
SEP = chr(10)


def dores(itens):
    return SEP.join(f'{I}<div class="pain reveal"><span class="pain__icon">!</span><p>{t}</p></div>' for t in itens)


def lista(itens, ind):
    return SEP.join(f"{ind}<li>{t}</li>" for t in itens)


SEP = chr(10)


def entregas(itens):
    """Itens da linha do tempo: cada frente tem uma bolinha na linha central, que acende quando a linha chega nela."""
    out = []
    for n, (t, p) in enumerate(itens, 1):
        lado = "left" if n % 2 else "right"
        partes = [
            f'{I}  <article class="tl-item tl-item--{lado}">',
            f'{I}    <span class="tl-item__dot" aria-hidden="true"></span>',
            f'{I}    <div class="tl-item__card">',
            f'{I}      <span class="tl-item__label">Frente {n:02d}</span>',
            f"{I}      <h3>{t}</h3>",
            f"{I}      <p>{p}</p>",
            f"{I}    </div>",
            f"{I}  </article>",
        ]
        out.append(SEP.join(partes))
    return SEP.join(out)


def equipe(pessoas, ind="          "):
    linhas = []
    for foto, nome, cargo in pessoas:
        alt = f"{nome}, {cargo} da Way Group" if nome else f"{cargo} da Way Group"
        legenda = (f"<strong>{nome}</strong>" if nome else "") + f"<span>{cargo}</span>"
        linhas.append(
            f'{ind}<figure class="member reveal">' + SEP
            + f'{ind}  <div class="member__photo"><img src="../assets/img/{foto}" alt="{alt}" width="700" height="875" loading="lazy"></div>' + SEP
            + f"{ind}  <figcaption>{legenda}</figcaption>" + SEP
            + f"{ind}</figure>"
        )
    return SEP.join(linhas)


def passos(itens):
    out = []
    for n, ((t, p), tag) in enumerate(zip(itens, TAGS_PASSOS), 1):
        out.append(
            f'            <li class="step reveal">\n'
            f'              <span class="step__n">{n}</span>\n'
            f'              <div><span class="step__tag">{tag}</span><h3>{t}</h3><p>{p}</p></div>\n'
            f"            </li>"
        )
    return "\n".join(out)


def faq(itens):
    out = []
    for n, (q, a) in enumerate(itens):
        aberto = " open" if n == 0 else ""
        out.append(f"{I}<details{aberto}>\n{I}  <summary>{q}</summary>\n{I}  <p>{a}</p>\n{I}</details>")
    return "\n".join(out)


SITE_SERVICOS = [
    ("Consultoria em Gestão Comercial", "https://waygrp.com/gestao-comercial-e-de-vendas"),
    ("Consultoria em Gestão de Pessoas", "https://waygrp.com/gestao-de-pessoas"),
    ("Consultoria em Gestão Financeira", "https://waygrp.com/gestao-financeira"),
    ("Consultoria em Gestão Estratégica", "https://waygrp.com/gestao-estrategica"),
    ("Consultoria em Gestão de Processos", "https://waygrp.com/gestao-de-processos"),
    ("Consultoria em Gestão de Operações", "https://waygrp.com/operacao-e-industrial"),
]


def outros(atual):
    """Coluna "Serviços" do rodapé, com as páginas oficiais do site."""
    return SEP.join(f'            <li><a href="{url}">{nome}</a></li>' for nome, url in SITE_SERVICOS)


def gerar():
    with open(os.path.join(AQUI, "template.html"), encoding="utf-8") as f:
        tpl = f.read()

    for s in SERVICOS:
        qtd = len(s["entregas"])
        assert len(s["passos"]) == 4, s["slug"]
        assert len(s["publico"]) == 3, s["slug"]
        assert s["entregas_h2"].startswith(NUM_EXTENSO[qtd]), f'{s["slug"]}: título de entregas não bate com {qtd} frentes'
        destaque, curto = HERO[s["slug"]]
        titulo = f"Consultoria em Gestão {destaque}"

        campos = {
            "nome": s["nome"],
            "titulo": titulo,
            "hero_destaque": destaque,
            "hero_curto": curto,
            "hero_longo": " hero__title--longo" if len(destaque) > 13 else "",
            "meta_desc": s["meta_desc"],
            "og_desc": s["og_desc"],
            "youtube": s["youtube"],
            "whatsapp": WHATSAPP,
            "mensagem": s["mensagem"],
            "hero_h1": s["hero_h1"],
            "hero_lead": s["hero_lead"],
            "hero_cta": s["hero_cta"],
            "frentes_n": str(qtd),
            "frentes_qtd": str(qtd),
            "dores_h2": s["dores_h2"],
            "dores_p": s["dores_p"],
            "dores_itens": dores(s["dores"]),
            "dores_fecho": s["dores_fecho"],
            "video_p": s["video_p"],
            "video_pontos": lista(s["video_pontos"], "            "),
            "sobre_fim": s["sobre_fim"],
            "entregas_h2": s["entregas_h2"],
            "entregas_p": s["entregas_p"],
            "entregas_itens": entregas(s["entregas"]),
            "metodo_passos": passos(s["passos"]),
            "antes_h2": s["antes_h2"],
            "antes_itens": lista(s["antes"], "              "),
            "depois_itens": lista(s["depois"], "              "),
            "faq_itens": faq(s["faq"]),
            "final_h2": s["final_h2"],
            "final_p": s["final_p"],
            "outros_servicos": outros(s["slug"]),
            "equipe": equipe(EQUIPE),
            "consultores": equipe(CONSULTORES),
            "equipe_qtd": str(len(EQUIPE)),
            "hero_foto": FOTOS_HERO[s["slug"]][0],
            "hero_foco": FOTOS_HERO[s["slug"]][1],
        }
        for i, (t, p) in enumerate(s["publico"], 1):
            campos[f"publico{i}_t"] = t
            campos[f"publico{i}_p"] = p

        html = re.sub(r"\{\{(\w+)\}\}", lambda m: campos[m.group(1)], tpl)
        destino = os.path.join(RAIZ, s["slug"])
        os.makedirs(destino, exist_ok=True)
        with open(os.path.join(destino, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f'ok  {s["slug"]}/index.html  ({qtd} frentes, vídeo: {"sim" if s["youtube"] else "pendente"})')

    pagina_inicial()


def pagina_inicial():
    """Página inicial do site (index.html na raiz) com um link para cada consultoria."""
    links = SEP.join(
        f'      <a class="card" href="{s["slug"]}/"><span>Consultoria em Gestão</span><strong>{HERO[s["slug"]][0]}</strong></a>'
        for s in SERVICOS
    )
    html = f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Consultorias | Way Group</title>
  <meta name="robots" content="noindex">
  <link rel="icon" href="assets/img/way-logo.svg">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Montserrat:wght@700;800&display=swap" rel="stylesheet">
  <style>
    body {{ margin: 0; min-height: 100vh; font-family: Inter, system-ui, sans-serif; background: #1B2D3F; color: #fff; display: grid; place-items: center; }}
    main {{ width: min(980px, 100% - 32px); padding: 56px 0; }}
    img {{ height: 46px; }}
    h1 {{ font-family: Montserrat, sans-serif; font-size: clamp(1.6rem, 3vw, 2.3rem); margin: 28px 0 8px; }}
    p {{ color: rgba(255,255,255,.72); margin: 0 0 32px; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; }}
    .card {{ display: block; text-decoration: none; color: inherit; background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.14); border-radius: 18px; padding: 24px; transition: background .25s, border-color .25s, transform .25s; }}
    .card:hover {{ background: #C6970C; border-color: #C6970C; transform: translateY(-3px); }}
    .card span {{ display: block; font-size: .8rem; letter-spacing: .14em; text-transform: uppercase; color: rgba(255,255,255,.7); }}
    .card strong {{ display: block; font-family: Montserrat, sans-serif; font-size: 1.35rem; margin-top: 6px; }}
  </style>
</head>
<body>
  <main>
    <img src="assets/img/way-logo-branco.svg" alt="Way Group">
    <h1>Páginas das consultorias</h1>
    <p>Escolha um serviço para abrir a landing page.</p>
    <div class="grid">
{links}
    </div>
  </main>
</body>
</html>
"""
    with open(os.path.join(RAIZ, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    # .nojekyll: o GitHub Pages publica os arquivos como estão (sem processar)
    open(os.path.join(RAIZ, ".nojekyll"), "w").close()
    print("ok  index.html (página inicial)")


if __name__ == "__main__":
    gerar()
