# Landing pages das consultorias — Way Group

Seis landing pages, uma por serviço da Way Group (Comercial, Pessoas, Financeira, Estratégica, Processos e Operações), mais uma página inicial com links para todas.

**Site no ar:** https://mellissamelo.github.io/way-landing-pages/

## Como o projeto está organizado

```
_gerador/
  servicos.py     ← TEXTOS de cada página (títulos, dores, frentes, FAQ, WhatsApp, fotos do topo…)
  template.html   ← ESTRUTURA da página (seções, ordem, HTML) — vale para as 6 páginas
  gerar.py        ← script que junta textos + template e cria as páginas
assets/
  css/way-lp.css  ← visual (cores, tamanhos, espaçamentos, responsivo)
  js/way-lp.js    ← animações (caminho dourado, rolagem suave, WhatsApp, menu…)
  img/            ← fotos e logos usados nas páginas
gestao-comercial/index.html, gestao-de-pessoas/index.html, …   ← páginas GERADAS
index.html        ← página inicial GERADA
```

> ⚠️ **Não edite os `index.html` direto.** Eles são recriados toda vez que o gerador roda, e a edição se perde.
> Mude `servicos.py` (textos) ou `template.html` (estrutura) e gere de novo.
> Já o CSS e o JS em `assets/` podem ser editados direto.

## Passo a passo para editar

1. **Baixe o projeto** (precisa do [Git](https://git-scm.com/) e do [Python 3](https://www.python.org/downloads/)):
   ```
   git clone https://github.com/mellissamelo/way-landing-pages.git
   cd way-landing-pages
   ```
2. **Faça a alteração**
   - texto de um serviço → `_gerador/servicos.py` (cada serviço é um bloco com `"slug": "gestao-…"`)
   - algo que vale para todas as páginas (uma seção nova, a ordem das seções) → `_gerador/template.html`
   - cores, tamanhos, espaçamentos → `assets/css/way-lp.css`
   - animações → `assets/js/way-lp.js`
3. **Gere as páginas:**
   ```
   python _gerador/gerar.py
   ```
4. **Veja no navegador antes de publicar:**
   ```
   python -m http.server 8000
   ```
   e abra http://localhost:8000 (Ctrl+C no terminal para parar).
5. **Publique:**
   ```
   git add -A
   git commit -m "descreva o que mudou"
   git push
   ```
   O GitHub Pages atualiza o site em cerca de 1 minuto. Para enviar (`git push`), sua conta do GitHub precisa ter acesso de colaboradora ao repositório.

## Edições comuns

| Quero mudar… | Onde |
|---|---|
| Título grande do topo ("Consultoria Comercial") e a frase abaixo | `HERO` em `servicos.py` |
| Foto do topo de cada página e o ponto de foco | `FOTOS_HERO` em `servicos.py` |
| Número do WhatsApp | `WHATSAPP` em `servicos.py` |
| As frentes de "O que entregamos" | lista `"entregas"` do serviço em `servicos.py` |
| Perguntas do FAQ | lista `"faq"` do serviço em `servicos.py` |
| Rodapé (telefones, endereço, CNPJ, redes) | final do `template.html` |
| Grossura e posição do caminho dourado | `.journey__road` no CSS e a função `montar()` no JS |

## Regras da marca

- Cores oficiais: marinho `#1B2D3F` e dourado `#C6970C`. Fontes: Montserrat (títulos) e Inter (textos).
- **Fotos:** use só fotos que estão no site oficial (waygrp.com). As fotos geradas por IA foram recusadas pelos sócios.
- Mantenha a seção "Quem somos" com os 3 sócios no layout atual (3 retratos à esquerda, texto à direita).
