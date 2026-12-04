# -*- coding: utf-8 -*-
"""
Conteúdo de cada landing page de serviço da Way Group.

Para alterar um texto: edite aqui e rode  python _gerador/gerar.py
Para colocar o vídeo de um serviço: preencha "youtube" com o link.
Trechos entre <span class="hl">...</span> ficam em dourado.
"""

WHATSAPP = "558591666520"

# Foto do topo de cada página (fotos oficiais do site waygrp.com).
# O segundo valor é o "foco" horizontal: onde a pessoa está na foto (0% = esquerda, 100% = direita).
FOTOS_HERO = {
    "gestao-comercial": ("hero-socio-1.jpg", "66%"),
    "gestao-de-pessoas": ("hero-socio-2.jpg", "64%"),
    "gestao-financeira": ("hero-socio-3.jpg", "72%"),
    "gestao-estrategica": ("hero-socio-2.jpg", "64%"),
    "gestao-de-processos": ("hero-socio-1.jpg", "66%"),
    "gestao-de-operacoes-e-industrial": ("hero-socio-3.jpg", "72%"),
}

# Time que aparece em "Quem somos" (todas as páginas). Para incluir um consultor:
# coloque a foto em assets/img/ e acrescente uma linha (arquivo, nome, cargo).
EQUIPE = [
    ("retrato-socio-3.jpg", "Henrique Thé", "Sócio-fundador"),
    ("retrato-socio-2.jpg", "Leonardo Amed", "Sócio · Financeiro e BPO"),
    ("retrato-socio-1.jpg", "Octávio Memória", "Sócio · Estratégia e operações"),
]

# Time de consultores (linha abaixo dos sócios). Nome vazio = mostra só o cargo.
CONSULTORES = [
    ("consultor-1.jpg", "", "Consultora"),
    ("consultor-2.jpg", "", "Consultor"),
    ("consultor-3.jpg", "", "Consultora"),
    ("consultor-4.jpg", "", "Consultor"),
    ("consultor-5.jpg", "", "Consultora"),
    ("consultor-6.jpg", "", "Consultor"),
]

# Hero enxuto: "Consultoria <destaque>" + uma frase curta
HERO = {
    "gestao-comercial": ("Comercial", "Para a sua empresa vender todo mês, e não só nos meses bons."),
    "gestao-de-pessoas": ("de Pessoas", "Para o seu time saber o que se espera dele, e ter motivo para ficar."),
    "gestao-financeira": ("Financeira", "Para você saber quanto a empresa lucra, e para onde vai o dinheiro."),
    "gestao-estrategica": ("Estratégica", "Para decidir para onde a empresa vai, e fazer o time inteiro remar junto."),
    "gestao-de-processos": ("de Processos", "Para o trabalho sair certo da primeira vez, sem depender de quem está de plantão."),
    "gestao-de-operacoes-e-industrial": ("de Operações", "Para produzir mais com a estrutura que você já tem, sem atrasar pedido."),
}

SERVICOS = [
    # ==================================================================
    {
        "slug": "gestao-comercial",
        "nome": "Gestão Comercial",
        "youtube": "https://youtu.be/tmrwxSTenxc",
        # texto que aparece no Google
        "meta_desc": "Consultoria em gestão comercial da Way Group: metas que fazem sentido, time com funções definidas, canais organizados e regras de desconto. Converse com a gente.",
        "og_desc": "Para a sua empresa vender todo mês, e não só nos meses bons.",
        # mensagem que já vem escrita no WhatsApp
        "mensagem": "Olá! Vi a página de Consultoria em Gestão Comercial e queria conversar sobre o comercial da minha empresa.",
        # botão do topo
        "hero_cta": "Quero organizar meu comercial",
        # seção "Você se identifica?"
        "dores_h2": "Tem mês que vende bem. Tem mês que <span class=\"hl\">ninguém sabe o que aconteceu.</span>",
        "dores_p": "Veja se alguma dessas cenas acontece aí:",
        "dores": [
            "A meta do mês sai de um número redondo, e não dos números da empresa.",
            "Cada vendedor atende do seu jeito, e o cliente percebe.",
            "O cliente chamou no WhatsApp, ninguém respondeu, e ele comprou do concorrente.",
            "Toda negociação termina em desconto, porque o cliente só compara preço.",
            "Desconto, prazo e brinde saem conforme o humor do dia.",
            "Venda grande só fecha se você entrar na conversa.",
        ],
        "dores_fecho": "Dá para mudar isso sem virar a empresa de cabeça para baixo.",
        # fim da frase da seção "Quem somos"
        "sobre_fim": "um comercial que roda mesmo quando você não está olhando.",
        # seção "O que entregamos" (o título precisa começar com Quatro/Cinco/Seis)
        "entregas_h2": "Seis frentes de trabalho <span class=\"hl\">no seu comercial</span>",
        "entregas_p": "Dá para começar por uma e seguir para as outras. A gente indica a ordem depois de entender o seu cenário.",
        "entregas": [
            ("Planejamento comercial e definição de metas", "Metas calculadas a partir do que a empresa vende de verdade, separadas por mês, canal e vendedor."),
            ("Estruturação do time com papéis claros", "Fica claro quem prospecta, quem atende, quem fecha e quem cuida do cliente depois da venda."),
            ("Desenvolvimento e organização dos canais de venda", "Loja, WhatsApp, Instagram, representante, indicação. Cada canal ganha um dono e um jeito certo de atender."),
            ("Análise da concorrência e diferenciação competitiva", "Descobrimos por que o cliente escolhe você (ou o concorrente) e usamos isso para parar de brigar só por preço."),
            ("Padronização do atendimento e da abordagem", "Roteiro de atendimento, etapas da venda e respostas para as objeções que mais aparecem."),
            ("Políticas comerciais e regras de negociação", "Quem pode dar desconto, quanto e em que condição. Tudo combinado antes, para não queimar margem."),
        ],
        # seção "Para quem é": (título, texto)
        "publico": [
            ("Empresas que já vendem", "Mas veem o faturamento subir e descer sem entender o motivo."),
            ("Quem vai crescer o time", "Vai contratar vendedores, abrir um canal novo ou outra unidade e quer começar do jeito certo."),
            ("Donos que vendem tudo sozinhos", "E querem um time que feche negócio sem precisar deles em cada conversa."),
        ],
        # dúvidas frequentes: (pergunta, resposta)
        "faq": [
            ("Em quanto tempo eu vejo diferença?", "Os primeiros sinais aparecem quando as metas e a rotina começam a valer: o time sabe o que fazer e você passa a acompanhar os números. O prazo depende de como a empresa está hoje, e isso a gente levanta no diagnóstico."),
            ("Funciona no meu segmento?", "O plano é feito a partir dos seus números e do seu jeito de vender, seja varejo, serviço, indústria ou venda para outras empresas."),
            ("Preciso ter um time grande de vendas?", "Não. Muita empresa começa com um ou dois vendedores, ou com o próprio dono vendendo. Organizar cedo é o que deixa você contratar depois sem perder o controle."),
            ("Vocês só entregam um plano?", "Não. A gente treina o time, coloca roteiros e indicadores para rodar e acompanha os resultados com você, ajustando no caminho."),
            ("Posso contratar só uma parte?", "Pode. Tem empresa que precisa primeiro de meta e regra de desconto; outras, de atendimento. Depois do diagnóstico a gente indica por onde começar."),
        ],
        # chamada final, antes do rodapé
        "final_h2": "Vamos conversar sobre o seu comercial?",
        "final_p": "Conta pra gente como está a sua empresa hoje. Um especialista da Way responde no WhatsApp e indica um primeiro caminho.",
    },
    # ==================================================================
    {
        "slug": "gestao-de-pessoas",
        "nome": "Gestão de Pessoas",
        "youtube": "",
        # texto que aparece no Google
        "meta_desc": "Consultoria em gestão de pessoas da Way Group: cargos e salários, remuneração, avaliação de desempenho e formação de líderes. Converse com a gente.",
        "og_desc": "Para o seu time saber o que se espera dele, e ter motivo para ficar.",
        # mensagem que já vem escrita no WhatsApp
        "mensagem": "Olá! Vi a página de Consultoria em Gestão de Pessoas e queria conversar sobre o time da minha empresa.",
        # botão do topo
        "hero_cta": "Quero cuidar do meu time",
        # seção "Você se identifica?"
        "dores_h2": "Seu time é bom. <span class=\"hl\">Mas vive apagando incêndio.</span>",
        "dores_p": "Veja se alguma dessas cenas é familiar:",
        "dores": [
            "Alguém pergunta “o que eu preciso fazer pra crescer aqui?” e ninguém sabe responder.",
            "Dois funcionários no mesmo cargo ganham diferente, e os dois sabem disso.",
            "Seu melhor profissional pediu demissão, e você só soube o motivo na saída.",
            "O aumento sai para quem pede com mais insistência, não para quem entrega mais.",
            "Feedback, só quando dá problema.",
            "Você promoveu o melhor técnico a gerente e perdeu um ótimo técnico.",
        ],
        "dores_fecho": "Dá para resolver, e não leva anos. A gente começa entendendo como o seu time funciona hoje.",
        # fim da frase da seção "Quem somos"
        "sobre_fim": "uma gestão de pessoas que o seu time sente no dia a dia.",
        # seção "O que entregamos" (o título precisa começar com Quatro/Cinco/Seis)
        "entregas_h2": "Seis frentes de trabalho <span class=\"hl\">com o seu time</span>",
        "entregas_p": "Você não precisa fazer tudo de uma vez. Depois do diagnóstico, a gente mostra por onde começar.",
        "entregas": [
            ("Plano de cargos, carreiras e salários", "Cada cargo com o que faz, quanto ganha e o que precisa para subir."),
            ("Políticas de remuneração fixa e variável", "Salário, bônus e comissão com regra combinada, que cabem no caixa da empresa."),
            ("Planos de participação nos resultados", "PLR e incentivos para o time ganhar mais quando a empresa vai bem."),
            ("Processos de avaliação de desempenho", "Critérios que todo mundo conhece, datas certas e conversas de feedback que ajudam de verdade."),
            ("Avaliações de competências", "O que cada função precisa saber fazer, para contratar, treinar e promover com menos chute."),
            ("Práticas de gestão e liderança", "Rotinas e treinamento para os líderes saberem conduzir o time, e não só cobrar."),
        ],
        # seção "Para quem é": (título, texto)
        "publico": [
            ("Empresas que cresceram rápido", "O time aumentou e as regras de cargo e salário ficaram para trás."),
            ("Quem vai contratar ou abrir unidade", "E precisa formar líderes e combinar as regras antes de crescer mais."),
            ("Donos que resolvem tudo de equipe", "Conflito, aumento, demissão: tudo passa por você, e você quer líderes que assumam isso."),
        ],
        # dúvidas frequentes: (pergunta, resposta)
        "faq": [
            ("Em quanto tempo eu vejo diferença?", "As primeiras mudanças aparecem quando cargos, critérios e feedback são apresentados ao time: as pessoas passam a entender o que se espera delas. O prazo depende do tamanho da equipe e de como ela está hoje, e isso a gente levanta no diagnóstico."),
            ("Funciona para empresa pequena?", "Funciona, e quanto antes melhor. Organizar isso com um time pequeno evita dor de cabeça quando ele crescer. A gente ajusta cada frente ao tamanho da sua empresa."),
            ("Vocês substituem o RH?", "Não. A gente trabalha junto com quem cuida das pessoas hoje, seja um RH ou o próprio dono, e deixa ferramentas e rotinas que a empresa consegue tocar sozinha."),
            ("Vocês só entregam um plano?", "Não. A gente ajuda a apresentar as mudanças ao time, treina os líderes e acompanha os primeiros ciclos de avaliação para ajustar o que precisar."),
            ("Posso contratar só uma parte?", "Pode. Tem empresa que precisa primeiro de cargos e salários; outras, de avaliação ou de formar líderes. Depois do diagnóstico a gente indica por onde começar."),
        ],
        # chamada final, antes do rodapé
        "final_h2": "Vamos conversar sobre o seu time?",
        "final_p": "Conta pra gente o que está pegando hoje. Um especialista da Way responde no WhatsApp e indica um primeiro caminho.",
    },
    # ==================================================================
    {
        "slug": "gestao-financeira",
        "nome": "Gestão Financeira",
        "youtube": "",
        # texto que aparece no Google
        "meta_desc": "Consultoria em gestão financeira da Way Group: fluxo de caixa, DRE, análise de resultados, processos do financeiro e acompanhamento. Converse com a gente.",
        "og_desc": "Para você saber quanto a empresa lucra, e para onde vai o dinheiro.",
        # mensagem que já vem escrita no WhatsApp
        "mensagem": "Olá! Vi a página de Consultoria em Gestão Financeira e queria conversar sobre o financeiro da minha empresa.",
        # botão do topo
        "hero_cta": "Quero entender meus números",
        # seção "Você se identifica?"
        "dores_h2": "Vende bem, trabalha muito, <span class=\"hl\">e o dinheiro não sobra.</span>",
        "dores_p": "Veja se alguma dessas cenas acontece aí:",
        "dores": [
            "O faturamento cresce, mas no fim do mês a conta está no zero.",
            "Você não sabe dizer qual produto ou cliente dá lucro de verdade.",
            "O cartão da empresa paga conta de casa, e vice-versa.",
            "O relatório do contador chega um mês depois, e ninguém abre.",
            "Só uma pessoa sabe o que já foi pago e o que falta cobrar.",
            "Preço e investimento saem no feeling.",
        ],
        "dores_fecho": "Com os números em ordem, decidir fica bem mais fácil. E isso começa mais rápido do que parece.",
        # fim da frase da seção "Quem somos"
        "sobre_fim": "um financeiro que você entende e usa para decidir.",
        # seção "O que entregamos" (o título precisa começar com Quatro/Cinco/Seis)
        "entregas_h2": "Quatro frentes de trabalho <span class=\"hl\">no seu financeiro</span>",
        "entregas_p": "Dá para começar por uma delas. A gente indica a ordem depois de olhar os seus números.",
        "entregas": [
            ("Organização das informações financeiras e contábeis", "Plano de contas, fluxo de caixa, DRE e conciliação em dia, batendo com a contabilidade."),
            ("Análise de resultados históricos e tendências", "Olhamos os últimos meses para entender de onde vem e para onde vai o dinheiro."),
            ("Mapeamento de processos críticos do financeiro", "Contas a pagar, a receber e cobrança com dono, rotina e conferência."),
            ("Auditoria e acompanhamento", "Revisões periódicas e alguns indicadores acompanhados de perto, para o susto não chegar no fim do mês."),
        ],
        # seção "Para quem é": (título, texto)
        "publico": [
            ("Empresas que faturam bem", "Mas não sabem quanto sobra, nem para onde o dinheiro está indo."),
            ("Quem vai investir ou pedir crédito", "Vai abrir unidade, comprar equipamento ou falar com o banco e precisa de números confiáveis."),
            ("Donos que cuidam do caixa sozinhos", "E querem uma rotina e relatórios que não dependam deles para existir."),
        ],
        # dúvidas frequentes: (pergunta, resposta)
        "faq": [
            ("Em quanto tempo eu vejo diferença?", "Assim que as informações ficam organizadas, você já passa a enxergar o caixa e o resultado com outra clareza. O prazo depende de como estão os controles hoje, e isso a gente levanta no diagnóstico."),
            ("Vocês substituem o contador?", "Não. A contabilidade continua com o seu contador. A gente cuida da gestão financeira e faz os números conversarem com a contabilidade, para você usar nas decisões."),
            ("Preciso ter um sistema financeiro?", "Não obrigatoriamente. A gente começa com o que a empresa já usa e, se fizer sentido, indica uma ferramenta do tamanho do seu negócio."),
            ("Vocês só entregam um plano?", "Não. A gente organiza as informações, monta as rotinas junto com o seu time e acompanha os resultados de tempos em tempos."),
            ("Posso contratar só uma parte?", "Pode. Tem empresa que precisa primeiro organizar as informações; outras, arrumar os processos ou ter acompanhamento. Depois do diagnóstico a gente indica por onde começar."),
        ],
        # chamada final, antes do rodapé
        "final_h2": "Vamos olhar os números da sua empresa?",
        "final_p": "Conta pra gente como está o financeiro hoje. Um especialista da Way responde no WhatsApp e indica um primeiro caminho.",
    },
    # ==================================================================
    {
        "slug": "gestao-estrategica",
        "nome": "Gestão Estratégica",
        "youtube": "",
        # texto que aparece no Google
        "meta_desc": "Consultoria em gestão estratégica da Way Group: objetivos de curto, médio e longo prazo, posicionamento, Balanced Scorecard, OKRs, Canvas e indicadores. Converse com a gente.",
        "og_desc": "Para decidir para onde a empresa vai, e fazer o time inteiro remar junto.",
        # mensagem que já vem escrita no WhatsApp
        "mensagem": "Olá! Vi a página de Consultoria em Gestão Estratégica e queria conversar sobre o rumo da minha empresa.",
        # botão do topo
        "hero_cta": "Quero definir o rumo da empresa",
        # seção "Você se identifica?"
        "dores_h2": "Todo mundo trabalha muito. <span class=\"hl\">Só não está claro para onde.</span>",
        "dores_p": "Veja se alguma dessas cenas acontece aí:",
        "dores": [
            "O dia a dia toma todo o tempo, e o futuro fica para depois.",
            "Comercial, financeiro e produção puxam cada um para um lado.",
            "O planejamento é feito em janeiro e esquecido em fevereiro.",
            "A empresa abraça toda oportunidade que aparece, e não se destaca em nenhuma.",
            "Ninguém consegue dizer se a estratégia está dando certo.",
            "O time faz as tarefas, mas não sabe para onde a empresa está indo.",
        ],
        "dores_fecho": "Estratégia não é coisa só de empresa grande. Dá para começar com o que você tem hoje.",
        # fim da frase da seção "Quem somos"
        "sobre_fim": "uma estratégia que vira rotina, e não um documento na gaveta.",
        # seção "O que entregamos" (o título precisa começar com Quatro/Cinco/Seis)
        "entregas_h2": "Seis frentes de trabalho <span class=\"hl\">na estratégia da empresa</span>",
        "entregas_p": "Nem toda empresa precisa de todas. No diagnóstico a gente mostra quais fazem sentido agora.",
        "entregas": [
            ("Objetivos estratégicos de curto, médio e longo prazo", "Onde a empresa quer estar daqui a um, três e cinco anos, e o que precisa acontecer em cada etapa."),
            ("Posicionamento estratégico e direcionamento competitivo", "Em que mercado jogar, para quem vender e por que o cliente deveria escolher você."),
            ("Estruturação do Balanced Scorecard", "Objetivos de finanças, clientes, processos e pessoas ligados entre si, num painel só."),
            ("Desdobramento da estratégia em OKRs", "A estratégia dividida em objetivos e resultados por área, para cada time saber como ajuda."),
            ("Canvas do modelo de negócio", "Um mapa simples de como a empresa ganha dinheiro, e de onde estão as oportunidades."),
            ("Definição de indicadores estratégicos", "Poucos números, bem escolhidos, olhados toda semana ou todo mês."),
        ],
        # seção "Para quem é": (título, texto)
        "publico": [
            ("Empresas que cresceram no improviso", "E agora precisam decidir o próximo passo com mais clareza."),
            ("Quem vai dar um passo grande", "Mercado novo, produto novo ou investimento à vista, e precisa de um plano que todos entendam."),
            ("Donos que guardam a estratégia na cabeça", "E querem um time que entenda o rumo e consiga executar sem eles."),
        ],
        # dúvidas frequentes: (pergunta, resposta)
        "faq": [
            ("Em quanto tempo eu vejo diferença?", "O alinhamento aparece logo que os objetivos são definidos e apresentados: as áreas passam a priorizar as mesmas coisas. Os resultados da estratégia dependem dos ciclos de acompanhamento e de como a empresa está hoje, e isso a gente levanta no diagnóstico."),
            ("Estratégia não é coisa de empresa grande?", "Empresa pequena e média precisa até mais, porque tem menos dinheiro e precisa escolher bem onde colocar. A gente ajusta as ferramentas ao seu tamanho."),
            ("Preciso usar Balanced Scorecard, OKRs e Canvas?", "Não precisa usar todos. Cada um resolve um problema diferente, e no diagnóstico a gente indica o que faz sentido para o seu momento."),
            ("Vocês só entregam um plano?", "Não. A gente divide a estratégia em metas por área, conduz as primeiras reuniões de acompanhamento e ajusta o rumo junto com a liderança."),
            ("Posso contratar só uma parte?", "Pode. Tem empresa que precisa primeiro definir objetivos e posicionamento; outras, transformar a estratégia em metas e indicadores. Depois do diagnóstico a gente indica por onde começar."),
        ],
        # chamada final, antes do rodapé
        "final_h2": "Vamos conversar sobre o rumo da sua empresa?",
        "final_p": "Conta pra gente onde a empresa está e onde quer chegar. Um especialista da Way responde no WhatsApp e indica um primeiro caminho.",
    },
    # ==================================================================
    {
        "slug": "gestao-de-processos",
        "nome": "Gestão de Processos",
        "youtube": "",
        # texto que aparece no Google
        "meta_desc": "Consultoria em gestão de processos da Way Group: processos prioritários, fluxos padronizados, escritório de processos, controles, indicadores e melhoria contínua. Converse com a gente.",
        "og_desc": "Para o trabalho sair certo da primeira vez, sem depender de quem está de plantão.",
        # mensagem que já vem escrita no WhatsApp
        "mensagem": "Olá! Vi a página de Consultoria em Gestão de Processos e queria conversar sobre os processos da minha empresa.",
        # botão do topo
        "hero_cta": "Quero organizar meus processos",
        # seção "Você se identifica?"
        "dores_h2": "Funciona. <span class=\"hl\">Desde que a pessoa certa esteja lá.</span>",
        "dores_p": "Veja se alguma dessas cenas acontece aí:",
        "dores": [
            "Cada um faz a mesma tarefa de um jeito.",
            "O mesmo erro aparece toda semana, e ninguém sabe onde ele nasce.",
            "Quando alguém tira férias, metade das coisas para.",
            "Na hora do problema, ninguém sabe dizer de quem era aquela etapa.",
            "Funcionário novo leva meses para pegar o jeito, e depende de quem ensina.",
            "Você precisa conferir tudo antes de sair, para ter certeza de que está certo.",
        ],
        "dores_fecho": "Processo bem feito não engessa. Tira peso do time e de você.",
        # fim da frase da seção "Quem somos"
        "sobre_fim": "processos simples, que o time segue sem precisar de lembrete.",
        # seção "O que entregamos" (o título precisa começar com Quatro/Cinco/Seis)
        "entregas_h2": "Cinco frentes de trabalho <span class=\"hl\">nos seus processos</span>",
        "entregas_p": "A gente começa pelo que mais dói. Depois do diagnóstico, você vê a ordem.",
        "entregas": [
            ("Definição de processos críticos e prioritários", "Achamos os processos que mais afetam o cliente, o custo e o resultado, e começamos por eles."),
            ("Padronização de fluxos e responsabilidades", "O passo a passo de cada processo no papel, com um responsável em cada etapa."),
            ("Estruturação do Escritório de Processos", "Uma pessoa ou área que cuida dos processos e mantém tudo atualizado."),
            ("Controles e indicadores por processo", "Indicadores simples e pontos de conferência para saber se cada processo está entregando."),
            ("Times de melhoria contínua", "Grupos e rotinas para achar problemas, testar melhorias e manter o que funcionou."),
        ],
        # seção "Para quem é": (título, texto)
        "publico": [
            ("Empresas que cresceram", "E o jeito de trabalhar de antes não dá mais conta do volume."),
            ("Quem vai abrir unidade ou contratar", "E precisa repetir o que funciona sem depender de cada pessoa."),
            ("Donos que conferem tudo", "E querem que o trabalho saia certo mesmo quando não estão olhando."),
        ],
        # dúvidas frequentes: (pergunta, resposta)
        "faq": [
            ("Em quanto tempo eu vejo diferença?", "Assim que os processos mais importantes são padronizados, os erros e o retrabalho começam a cair. O prazo depende de quantos processos são e de como estão hoje, e isso a gente levanta no diagnóstico."),
            ("Processo não vai engessar a empresa?", "Bem feito, não. A ideia é tirar das pessoas o peso das tarefas repetitivas, para sobrar tempo para pensar e atender melhor. A gente desenha fluxos simples, do tamanho do seu negócio."),
            ("Preciso de um sistema para isso?", "Não obrigatoriamente. A gente começa pelo processo e pelos responsáveis. Se valer a pena automatizar alguma etapa, indica uma ferramenta do tamanho da sua empresa."),
            ("Vocês só fazem o mapeamento?", "Não. A gente documenta os processos, treina as equipes, coloca os indicadores para rodar e acompanha as primeiras melhorias."),
            ("Posso contratar só uma parte?", "Pode. Tem empresa que precisa primeiro padronizar os processos críticos; outras, criar controles e indicadores. Depois do diagnóstico a gente indica por onde começar."),
        ],
        # chamada final, antes do rodapé
        "final_h2": "Vamos tirar esse peso das suas costas?",
        "final_p": "Conta pra gente o que mais trava no dia a dia. Um especialista da Way responde no WhatsApp e indica um primeiro caminho.",
    },
    # ==================================================================
    {
        "slug": "gestao-de-operacoes-e-industrial",
        "nome": "Gestão de Operações e Industrial",
        "youtube": "",
        # texto que aparece no Google
        "meta_desc": "Consultoria em gestão de operações e industrial da Way Group: planejamento de produção, PCP, compras, layout, qualidade e redução de desperdícios. Converse com a gente.",
        "og_desc": "Para produzir mais com a estrutura que você já tem, sem atrasar pedido.",
        # mensagem que já vem escrita no WhatsApp
        "mensagem": "Olá! Vi a página de Consultoria em Gestão de Operações e queria conversar sobre a operação da minha empresa.",
        # botão do topo
        "hero_cta": "Quero organizar minha operação",
        # seção "Você se identifica?"
        "dores_h2": "A fábrica não para. <span class=\"hl\">E mesmo assim o pedido atrasa.</span>",
        "dores_p": "Veja se alguma dessas cenas acontece aí:",
        "dores": [
            "Ninguém sabe quanto a produção aguenta de verdade, e o prazo vira promessa.",
            "Falta matéria-prima justo quando precisa, e sobra o que não gira.",
            "A ordem do dia é decidida por quem grita mais alto.",
            "Gente e material andam mais pelo galpão do que produzem.",
            "Um lote sai bom, o outro volta para retrabalho.",
            "Sobra de material, máquina parada e energia desperdiçada passam sem ninguém ver.",
        ],
        "dores_fecho": "Com planejamento e padrão, a mesma estrutura entrega bem mais.",
        # fim da frase da seção "Quem somos"
        "sobre_fim": "uma operação planejada, que não vive de urgência.",
        # seção "O que entregamos" (o título precisa começar com Quatro/Cinco/Seis)
        "entregas_h2": "Seis frentes de trabalho <span class=\"hl\">na sua operação</span>",
        "entregas_p": "Dá para começar pelo que mais atrasa. Depois do diagnóstico, a gente mostra a ordem.",
        "entregas": [
            ("Planejamento de produção e capacidade", "Descobrimos quanto a operação produz de verdade e planejamos a demanda para cumprir prazo sem correria."),
            ("Estruturação do PCP", "Ordens, sequência de produção e acompanhamento do que foi programado e do que saiu."),
            ("Plano de compras e suprimentos", "Compra planejada, estoque mínimo definido e fornecedor avaliado, para não faltar nem sobrar."),
            ("Revisão de layout e fluxo produtivo", "O espaço reorganizado para diminuir deslocamento, gargalo e máquina parada."),
            ("Padrões de qualidade", "Procedimentos, inspeção e critérios claros para todo lote sair igual."),
            ("Estratégias de redução de desperdícios", "Achamos onde se perde material, tempo e energia, e atacamos cada perda."),
        ],
        # seção "Para quem é": (título, texto)
        "publico": [
            ("Indústrias e operações de pequeno e médio porte", "Que produzem, mas sentem que dava para render bem mais com o que já têm."),
            ("Quem vai aumentar a produção", "Linha nova, turno novo ou unidade nova, e precisa de planejamento antes de crescer."),
            ("Donos que decidem a produção do dia", "E querem uma operação que rode com planejamento próprio."),
        ],
        # dúvidas frequentes: (pergunta, resposta)
        "faq": [
            ("Em quanto tempo eu vejo diferença?", "Assim que o planejamento e os controles começam a valer, os atrasos e as perdas costumam cair. O prazo depende do tamanho da operação e de como ela está hoje, e isso a gente levanta no diagnóstico."),
            ("Funciona só para indústria?", "Não. Serve para qualquer operação que produz ou entrega em volume: indústria, distribuidora, cozinha industrial, logística e serviços com operação montada."),
            ("Preciso de um ERP?", "Não obrigatoriamente. A gente começa organizando o planejamento e os controles. Se fizer sentido usar ou melhorar um sistema, indica o caminho do tamanho da sua empresa."),
            ("Vocês só entregam um plano?", "Não. A gente trabalha junto com os líderes da operação, coloca rotinas e controles para rodar e acompanha os indicadores, ajustando no caminho."),
            ("Posso contratar só uma parte?", "Pode. Tem empresa que precisa primeiro de PCP e capacidade; outras, de compras ou de reduzir desperdício. Depois do diagnóstico a gente indica por onde começar."),
        ],
        # chamada final, antes do rodapé
        "final_h2": "Vamos fazer sua operação render mais?",
        "final_p": "Conta pra gente onde a produção mais trava hoje. Um especialista da Way responde no WhatsApp e indica um primeiro caminho.",
    },
]
