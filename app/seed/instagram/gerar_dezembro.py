"""Gera o plano de dezembro/2026 do Instagram (ig_docs) a partir dos PDFs da estratégia.

Uso: python3 gerar_dezembro.py <pasta com os .txt extraídos dos PDFs> > dezembro-2026.json
Os textos dos roteiros aprovados vêm dos PDFs (Registros 08, 09, 11-16 e Posts fixados).
"""
import json, re, sys, glob, os

SRC = sys.argv[1]

def txt(key):
    f = glob.glob(os.path.join(SRC, f'*{key}*.txt'))[0]
    return open(f, encoding='utf-8').read()

def clean(s):
    """Tira rodapés e numeração de página e junta as linhas quebradas pelo PDF em parágrafos."""
    out = []
    for l in s.split('\n'):
        l = l.strip()
        if re.match(r'^(JÚLIA PONTIN|MARCA PESSOAL|REGISTRO \d+ /|Júlia Pontin \|)', l, re.I) and len(l) < 60:
            continue
        if re.fullmatch(r'\d{1,2}', l):
            continue
        out.append(l)
    paras, cur = [], ''
    for l in out:
        if not l:
            if cur: paras.append(cur); cur = ''
            continue
        if cur and (re.search(r'[.?!:”"…)]$', cur) or len(cur) < 45 or re.match(r'^(\d+[.)]|[-•■□\[]|[A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9 —/|·+]{6,}$)', l)):
            paras.append(cur); cur = l
        else:
            cur = (cur + ' ' + l).strip()
    if cur: paras.append(cur)
    return '\n'.join(paras).strip()

def between(s, a, b=None):
    i = s.index(a) + len(a)
    j = s.index(b, i) if b else len(s)
    return s[i:j]

def bloco(t, s): return {'titulo': t, 'texto': clean(s)}

R08, R09, R11, R12, R13, R14, R15, FIX = (txt(k) for k in ['Registro_08', 'Registro_09', 'Registro_11', 'Registro_12', 'Registro_13', 'Registro_14', 'Registro_15_16', 'Posts_fixados'])

ep1 = between(R08, 'EP. 01 — Como implementar', 'EP. 02 — Como cadastrar')
ep2 = between(R08, 'EP. 02 — Como cadastrar', 'EP. 03 — Como fazer')
ep3 = R08[R08.index('EP. 03 — Como fazer'):]
def ep(s, dir_mark):
    return {'texto': clean(between(s, 'Roteiro integral', 'AIDA') if s.index('AIDA') < s.index(dir_mark) else between(s, 'Roteiro integral', dir_mark)),
            'blocos': [bloco('Direção criativa, AIDA e pendências', s[min(s.index('AIDA'), s.index(dir_mark)):])]}

quem = between(FIX, '01 — Quem sou eu | Versão 02', '02 — Método UTI | Versão 03')
uti = between(FIX, '02 — Método UTI | Versão 03', '03 — Meus resultados')
copos = R12
miu = R13
lego = R14

def h_line(s, key):
    m = re.search(key + r':\s*(.+?[.?!])(?=\s|$)', s, re.S)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''

# Slides do carrossel Muse
slides = []
for m in re.finditer(r'SLIDE (\d+) — ([^\n]+)\nO FUTURO DO MARKETING • \d+/10\n(.*?)(?=\nJÚLIA PONTIN\n)', R09, re.S):
    raw = [l.strip() for l in m.group(3).split('\n') if l.strip()]
    k = 0
    while k < len(raw) - 1 and not re.search(r'[.?!:]$', raw[k]): k += 1
    slides.append({'etapa': m.group(2).title(), 'titulo': ' '.join(raw[:k + 1]), 'texto': clean('\n'.join(raw[k + 1:]))})

C = []
def add(**k): C.append(k)

ED = {'gravacao': 'gravado', 'edicao': 'editado'}
GR = {'gravacao': 'gravado', 'edicao': 'pendente'}
B1 = {'data': '2026-12-09', 'bloco': 'Bloco 01 — casa, falando com a câmera', 'local': 'Casa'}
EXT = {'data': '2026-12-11', 'bloco': 'Clientes + captação de Natal', 'local': 'Dona Preguiça, Vaccaro, pet shop e casa'}
CAL = {'data': '2026-12-12', 'bloco': 'Calesa', 'local': 'Centro de distribuição da Calesa'}
B2 = {'data': '2026-12-14', 'bloco': 'Bloco 02 — casa, conteúdos elaborados', 'local': 'Casa'}

def pub(d, dest=None):
    p = {'data': d}
    if dest: p['destino'] = dest
    return p

# Semana 1 — estoque e série TikTok Shop
add(titulo='Trend: não dá pra competir com quem tá se divertindo', tipo='reel', pilar='lifestyle', formato='Trend adaptada', status=ED, publicacao=pub('2026-12-08', 'feed'))
add(titulo='Vlog do evento no Brás', tipo='reel', pilar='estrategia', formato='Mini vlog', status=ED, publicacao=pub('2026-12-08', 'feed'))
add(titulo='Casa Nova EP. 1 — procurando apartamento', serie='Casa Nova', tipo='reel', pilar='lifestyle', formato='Série', status=ED, publicacao=pub('2026-12-09', 'feed'))
add(titulo='Fotos do evento TikTok Shop', tipo='carrossel', pilar='validacao', formato='Photo dump', status={'gravacao': 'nao', 'edicao': 'editado'}, publicacao=pub('2026-12-09', 'feed'))
add(titulo='Trend cantando no evento', tipo='reel', pilar='lifestyle', formato='Trend adaptada', status=ED, publicacao=pub('2026-12-10', 'teste'))
add(titulo='Vlog do evento TikTok Shop', tipo='reel', pilar='lifestyle', formato='Mini vlog', status=ED, publicacao=pub('2026-12-10', 'feed'))
add(titulo='Casa Nova EP. 2 — apartamento escolhido', serie='Casa Nova', tipo='reel', pilar='lifestyle', formato='Série', status=ED, publicacao=pub('2026-12-11', 'feed'))
add(titulo='TikTok Shop EP. 01 — Zerando o estoque até o Natal', serie='TikTok Shop para marcas', tipo='reel', pilar='uti', formato='Escrevendo no vidro', gravacao=B1, publicacao=pub('2026-12-11', 'feed'),
    roteiro={'tipo': 'integral', 'versao': 'V04 aprovada', 'duracao': '2 a 2min30', 'headline': h_line(ep1, 'Headline'), 'capa': h_line(ep1, 'Capa'),
             'cta': 'Me segue e comenta TikTok Shop que eu te mando a calculadora de precificação no direct.',
             'materiais': [{'txt': t} for t in ['Vidro e canetas', 'Cálculo de precificação conferido', 'Taxas do TikTok Shop reconfirmadas', 'Calculadora compartilhável pronta (para o direct)']], **ep(ep1, 'Direção criativa')},
    alertas=['Reconfirmar as taxas do TikTok Shop antes de gravar. A estratégia não garante zerar estoque.'])
add(titulo='Muse e o futuro do consumo', tipo='carrossel', pilar='estrategia', formato='Carrossel editorial', status={'gravacao': 'nao'}, publicacao=pub('2026-12-11', 'feed'),
    roteiro={'tipo': 'slides', 'headline': 'Você vai precisar convencer duas pessoas a comprar seu produto. E uma delas nem é humana.', 'slides': slides,
             'blocos': [bloco('Direção criativa e verificação', between(R09, 'Direção criativa', 'Oportunidade de um segundo conteúdo'))]},
    alertas=['Verificar a fonte da Meta (03/12) e os nomes das marcas integradas antes de publicar.'])
add(titulo='Trend comendo no chão', tipo='reel', pilar='lifestyle', formato='Trend adaptada', status=ED, publicacao=pub('2026-12-12', 'teste'))
add(titulo='TikTok Shop EP. 02 — Cadastro de produtos', serie='TikTok Shop para marcas', tipo='reel', pilar='uti', formato='Tela dividida + tutorial', gravacao=B1, publicacao=pub('2026-12-12', 'feed'),
    roteiro={'tipo': 'integral', 'versao': 'V01 aprovada', 'duracao': '2 a 2min30', 'headline': h_line(ep2, 'Headline'), 'capa': h_line(ep2, 'Capa'),
             'materiais': [{'txt': t} for t in ['Seller Center aberto', 'Produto de exemplo', 'Gravação de tela', 'Trecho da calculadora do EP01']], **ep(ep2, 'Direção criativa')},
    alertas=['Testar em conta real e confirmar os campos do cadastro.'])
add(titulo='Vlog Campos do Jordão', tipo='reel', pilar='lifestyle', formato='Vlog', status=ED, publicacao=pub('2026-12-12', 'teste'))
add(titulo='Casa Nova EP. 3 — a mudança', serie='Casa Nova', tipo='reel', pilar='lifestyle', formato='Série', status=ED, publicacao=pub('2026-12-13', 'feed'))
add(titulo='TikTok Shop EP. 03 — Como fazer lives', serie='TikTok Shop para marcas', tipo='reel', pilar='uti', formato='Tutorial prático na Calesa', gravacao=CAL, publicacao=pub('2026-12-13', 'feed'),
    roteiro={'tipo': 'integral', 'versao': 'V01 aprovada', 'duracao': '2 a 2min30', 'headline': h_line(ep3, 'Headline'), 'capa': h_line(ep3, 'Capa'), **ep(ep3, 'Direção criativa e captação')},
    alertas=['Gravado no sábado e publicado no domingo: edição no mesmo dia da captação.'])
# Semana 2
add(titulo='Montando a árvore de Natal', tipo='reel', pilar='lifestyle', formato='Cinematográfico', gravacao=EXT, publicacao=pub('2026-12-14'),
    roteiro={'tipo': 'captacao', 'gancho': 'O primeiro Natal na nossa nova casa.', 'texto': 'Cinematográfico, só com música de fundo, sem fala nem narração.\nGancho escrito na tela. Alternativas: Construindo as tradições que sempre sonhei viver. / A magia de construir um lar.'})
add(titulo='Raio-X dos creators para o Natal', tipo='reel', pilar='estrategia', formato='Tela dividida + Miro', gravacao=B1, publicacao=pub('2026-12-14'),
    roteiro={'tipo': 'integral', 'materiais': [{'txt': 'Framework dos seis critérios no Miro'}]},
    alertas=['O roteiro deste conteúdo (Registro 10) não veio nos PDFs. Confirmar o pilar e trazer o roteiro.'])
add(titulo='Como ganhei R$ 1.500 com clipes de 10 segundos', tipo='reel', pilar='validacao', formato='Fala dinâmica', status=GR, publicacao=pub('2026-12-15'))
add(titulo='React ao meu portfólio UGC', tipo='reel', pilar='validacao', formato='React / tela dividida', gravacao=B1, publicacao=pub('2026-12-15'),
    roteiro={'tipo': 'topicos', 'gancho': 'Esse é o portfólio que eu fiz pra você, como marca, não conseguir me ignorar.',
             'texto': 'O restante é espontâneo, navegando pelo portfólio.\n- Curiosidade: apresentar o portfólio com entusiasmo\n- Versatilidade: nichos, marcas e estilos\n- Bastidores criativos: decisões de roteiro e estética\n- Validação: resultados e feedbacks\n- Diferenciação: a visão de estrategista no trabalho de creator\n- Interação: perguntar qual trabalho a pessoa mais gostou',
             'cta': 'Qual desses trabalhos foi o seu favorito?', 'materiais': [{'txt': 'Portfólio aberto'}, {'txt': 'Gravação de tela'}]})
add(titulo='Receita natalina EP. 01', serie='Receitas de Natal', tipo='reel', pilar='lifestyle', formato='Cinematográfico', gravacao=EXT, publicacao=pub('2026-12-16'),
    roteiro={'tipo': 'captacao', 'headline': 'Receitas para deixar o Natal ainda mais especial — EP. 01', 'texto': 'Cinematográfico, só música de fundo. Ingredientes, preparo em detalhes, texturas e apresentação final.'})
add(titulo='Press kit da Miu Miu', tipo='reel', pilar='estrategia', formato='Tela verde + falando com a câmera', gravacao=B2, publicacao=pub('2026-12-16'),
    roteiro={'tipo': 'integral', 'versao': 'V01', 'duracao': '2min30 a 3min30', 'headline': h_line(miu, 'Headline'), 'capa': h_line(miu, 'Capa'),
             'texto': clean(between(miu, '1. Roteiro integral', '2. Estrutura AIDA aplicada')), 'blocos': [bloco('AIDA, direção criativa e conhecimento autoral', miu[miu.index('2. Estrutura AIDA aplicada'):])],
             'materiais': [{'txt': 'Referências do press kit'}]})
add(titulo='FIXADO — Método UTI', fixado=True, tipo='reel', pilar='uti', formato='Aula dinâmica + diagramas', gravacao=B1, publicacao=pub('2026-12-17', 'feed'),
    roteiro={'tipo': 'integral', 'versao': 'V03 aprovada', 'duracao': '2min40 a 3min10', 'gancho': 'Se você estivesse internado numa UTI e precisasse abrir mão de uma dessas três coisas, qual você escolheria?',
             'cta': 'Se eu fosse diagnosticar a sua marca hoje, qual seria o principal sintoma? Falta de reconhecimento, estoque parado ou uma equipe sobrecarregada?',
             'texto': clean(uti[uti.index('Se você estivesse'):uti.index('Duração estimada')]), 'blocos': [bloco('Direção criativa e universo do Método UTI', uti[uti.index('Direção criativa — Gancho'):])],
             'materiais': [{'txt': t} for t in ['Som de monitor cardíaco', 'Imagens de equipe médica, medicamentos e equipamentos', 'Gravações de tela dos seus agentes e apps', 'Prints de campanhas e lives', 'Diagrama animado do Método UTI']]})
add(titulo='Creator Army', tipo='reel', pilar='estrategia', formato='Fala dinâmica', status=GR, publicacao=pub('2026-12-17'),
    alertas=['Pilar a confirmar: aparece como Estratégia e como Método UTI nos registros.'])
add(titulo='Copos colecionáveis Starbucks e Cacau Show', tipo='reel', pilar='estrategia', formato='Tela verde', gravacao=B2, publicacao=pub('2026-12-18'),
    roteiro={'tipo': 'integral', 'versao': 'Versão final', 'duracao': '2min30 a 3min', 'headline': 'Enquanto você paga pra ser divulgada, essas marcas fazem os clientes pagarem pra divulgá-las.', 'capa': 'Eles pagam pra divulgar essas marcas.',
             'cta': 'Comenta aqui qual produto você vende que eu vou te dar uma ideia de edição exclusiva pra sua marca.',
             'texto': clean(between(copos, '1. Roteiro integral', '2. Estrutura AIDA aplicada')), 'blocos': [bloco('AIDA, inserções, framework e capa', copos[copos.index('2. Estrutura AIDA aplicada'):])],
             'materiais': [{'txt': 'Imagens dos copos Starbucks (Bearista)'}, {'txt': 'Vídeos das campanhas e unboxings'}, {'txt': 'Imagens da coleção natalina da Cacau Show'}]},
    alertas=['Não atribuir números de vendas às marcas sem verificar.'])
add(titulo='A marca que não vendia por falta de vídeos', tipo='reel', pilar='estrategia', formato='Fala dinâmica', status=GR, publicacao=pub('2026-12-18'))
add(titulo='Case Calesa: o que uma marca precisa ter para vender no TikTok Shop', tipo='reel', pilar='estrategia', formato='Lo-fi, caminhando e falando', gravacao=CAL, publicacao=pub('2026-12-19'),
    roteiro={'tipo': 'topicos', 'gancho': 'Hoje eu tô dentro do centro de distribuição de um dos grandes vendedores da Shopee e vou te mostrar algumas das estratégias que essa empresa utiliza pra vender dentro do TikTok Shop.',
             'texto': '- Profundidade de estoque\n- Margem para descontos e flash sales\n- Comunidade de creators e lives dentro do centro de distribuição\n- Condições diferenciadas para quem faz live\n- Lives autorais no perfil da marca\n- Volume de vídeos: muitos creators produzindo e vídeos na página da marca\n## Reflexão central\nUma operação de TikTok Shop não depende só de bons creators, mas de uma estrutura comercial que dá condições para eles venderem.',
             'cta': 'Me conta aqui nos comentários: quantas dessas estratégias você já aplica na sua marca?'},
    alertas=['Confirmar números e posição da Calesa nos rankings antes de afirmar "maior vendedor".'])
add(titulo='O que analiso em vídeos campeões de vendas', tipo='reel', pilar='estrategia', formato='Aula dinâmica', status=GR, publicacao=pub('2026-12-19'))
add(titulo='FIXADO — Quem sou eu', fixado=True, tipo='reel', pilar='lifestyle', formato='Storytelling cinematográfico', gravacao=B2, publicacao=pub('2026-12-20', 'feed'),
    roteiro={'tipo': 'integral', 'versao': 'V02 aprovada', 'gancho': 'Eu larguei uma faculdade pública de medicina, depois de cinco anos de cursinho, pra trabalhar fazendo videozinho pra internet.',
             'texto': clean(quem[quem.index('Eu larguei'):quem.index('Direção criativa — Abertura de impacto')]), 'blocos': [bloco('Direção criativa e checklist de imagens', quem[quem.index('Direção criativa — Abertura de impacto'):])],
             'materiais': [{'txt': t} for t in ['Fotos da época do cursinho e da aprovação', 'Primeiros conteúdos da loja de pijamas', 'Primeiros trabalhos de UGC', 'Bastidores de gestão, reuniões e gravações', 'Prints de GMV e lives', 'Ferramentas e apps de IA', 'Viagens e momentos de criatividade']]})
add(titulo='Depois desse vídeo vou ser contratada pela LEGO', tipo='reel', pilar='estrategia', formato='Cinematográfico + falando com a câmera', gravacao=B2, publicacao=pub('2026-12-20'),
    roteiro={'tipo': 'integral', 'versao': 'V02', 'headline': 'Depois desse vídeo, eu vou ser contratada pela LEGO.',
             'texto': clean(between(lego, 'Roteiro integral aprovado', '02 / Estrutura AIDA e retenção')), 'blocos': [bloco('AIDA, direção cinematográfica, conceitos e inserções', lego[lego.index('02 / Estrutura AIDA e retenção'):])],
             'materiais': [{'txt': 'Propaganda da LEGO'}, {'txt': 'Peças de LEGO'}, {'txt': 'Protótipos feitos com IA'}]},
    alertas=['Edição mais longa (protótipos com IA): começar cedo.'])
# Semana 3 e 4
add(titulo='Receita natalina EP. 02', serie='Receitas de Natal', tipo='reel', pilar='lifestyle', formato='Cinematográfico', gravacao={'data': '2026-12-18', 'bloco': 'Receita natalina EP. 02', 'local': 'Casa'}, publicacao=pub('2026-12-22'),
    roteiro={'tipo': 'captacao', 'headline': 'Receitas para deixar o Natal ainda mais especial — EP. 02', 'texto': clean(between(R15, '16 — Receita natalina EP. 02', 'Banco editorial'))})
add(titulo='Meus critérios para aprovar amostras', tipo='reel', pilar='estrategia', formato='Fala dinâmica', status=GR, publicacao=pub('2026-12-22'))
add(titulo='FIXADO — Bonito é ver resultado', fixado=True, tipo='carrossel', pilar='validacao', formato='Carrossel de comprovação', status={'gravacao': 'nao'}, publicacao=pub('2026-12-23', 'feed'),
    roteiro={'tipo': 'slides', 'headline': 'Bonito é ver resultado.', 'slides': [
        {'etapa': 'Capa', 'titulo': 'Bonito é ver resultado.'}, {'titulo': 'GMV em vídeos', 'texto': 'TikTok Shop'}, {'titulo': 'GMV em lives', 'texto': 'TikTok Shop'},
        {'titulo': 'Resultados em UGC', 'texto': 'Conversão e performance'}, {'titulo': 'O que dizem sobre meu trabalho', 'texto': 'Feedbacks de clientes'}, {'titulo': 'Resultados que geram confiança', 'texto': 'Feedbacks de clientes'}],
        'texto': 'Os números são os protagonistas: textos mínimos e prints que comprovem.',
        'materiais': [{'txt': t} for t in ['Prints de GMV em vídeos', 'Prints de GMV em lives', 'Resultados atribuídos ao UGC', 'Feedbacks de clientes de TikTok Shop', 'Feedbacks de clientes de UGC', 'Feedbacks de clientes de IA']]})
add(titulo='Natal antecipado com Michelangelo', tipo='reel', pilar='lifestyle', formato='Cinematográfico', gravacao={'data': '2026-12-17', 'bloco': 'Natal antecipado', 'local': 'Casa'}, publicacao=pub('2026-12-24'),
    roteiro={'tipo': 'captacao', 'headline': 'Nosso Natal chegou mais cedo.', 'texto': clean(between(R15, '15 — Natal antecipado com Michelangelo', '16 — Receita natalina EP. 02'))})
add(titulo='Casa nova: recebendo e montando os móveis', serie='Casa Nova', tipo='reel', pilar='lifestyle', formato='Série', gravacao=B2, publicacao=pub('2026-12-25'),
    roteiro={'tipo': 'captacao', 'texto': 'Gancho já gravado com os móveis embalados.\nFalta: móveis montados, organização dos ambientes, detalhes e resultado final.\nPreservar a história real de como os móveis chegaram, sem inventar narrativa comercial.'},
    alertas=['Gravação parcial: falta complementar.'])
add(titulo='Vlog — Meu dia na Calesa', tipo='reel', pilar='lifestyle', formato='Vlog + voice-over', gravacao=CAL, publicacao=pub('2026-12-27'),
    roteiro={'tipo': 'voiceover', 'texto': 'Captar primeiro; a narração é roteirizada depois, em cima dos takes.\nPreparação, deslocamento, chegada ao centro de distribuição, estrutura, preparação da live, bastidores, execução e resultados.'},
    alertas=['Voice-over a roteirizar depois da captação.'])
add(titulo='Vlog — Um dia gravando para três clientes', tipo='reel', pilar='lifestyle', formato='Vlog + voice-over', gravacao=EXT, publicacao=pub('2026-12-29'),
    roteiro={'tipo': 'voiceover', 'texto': 'Dona Preguiça (TikTok Shop), Vaccaro Odontologia (UGC) e pet shop (UGC).\nCaptar primeiro; a narração é roteirizada depois, em cima dos takes.'},
    alertas=['Voice-over a roteirizar depois da captação.'])

docs = []
for i, c in enumerate(C, 1):
    cid = f'IG{i:03d}'
    c.setdefault('status', {})
    c['plano'] = '2026-12'
    c['origem'] = 'Planejamento Operacional de Dezembro 2026'
    docs.append({'col': 'conteudos', 'id': cid, 'data': c})

# Banco de ideias (Registro 15-16): 102 pautas
SEC = {'Estoque de produção e fixados': None, 'Lifestyle e bastidores': 'lifestyle', 'Método UTI, gestão e vendas': 'uti', 'Estratégia, opinião e referências': 'estrategia', 'Playbooks de marcas': 'estrategia'}
banco = between(R15, 'Estoque de produção e fixados', 'Janeiro • Pontos de retomada')
sec = 'Estoque de produção e fixados'
lines = [l.strip() for l in ('Estoque de produção e fixados\n' + banco).split('\n') if l.strip() and not l.startswith('MARCA PESSOAL') and not re.fullmatch(r'\d', l.strip())]
i = 0
while i < len(lines):
    l = lines[i]
    if l in SEC: sec = l; i += 1; continue
    if re.fullmatch(r'\d{2,3}', l) and i + 2 < len(lines) and lines[i + 1] in ('D', 'J', 'B'):
        n, st, t = int(l), lines[i + 1], lines[i + 2]
        j = i + 3
        while j < len(lines) and not re.fullmatch(r'\d{2,3}', lines[j]) and lines[j] not in SEC:
            t += ' ' + lines[j]; j += 1
        pil = SEC[sec]
        if pil is None:
            pil = 'validacao' if n in (1, 12, 19) else 'uti' if n in (13, 18) else 'estrategia' if n in (14, 15, 16) else 'lifestyle'
        if sec.startswith('Método') and n in range(41, 57) and n not in (41, 42, 43, 57):
            pil = 'estrategia'
        docs.append({'col': 'ideias', 'id': f'B{n:03d}', 'data': {'titulo': t, 'status': st, 'pilar': pil, 'grupo': sec}})
        i = j; continue
    i += 1

docs.append({'col': 'planos', 'id': '2026-12', 'data': {
    'titulo': 'Dezembro 2026', 'status': 'aprovado', 'aprovadoEm': '2026-12-08',
    'resumo': 'Vitrine estratégica para marcas, intercalando os quatro pilares no feed (40/30/15/15).\nTodos os reels passam antes como Reel de teste; fixados, série TikTok Shop para marcas e carrosséis entram direto no feed.\nOrdem: publicar o estoque editado, editar os 5 gravados, produzir os fixados, captar o Natal nas datas reais e completar os pilares com inéditos.',
    'metas': {'feedDia': 1, 'testesDia': 3, 'gravacaoHorasSemana': '4 a 5'},
    'notas': ['Raio-X dos creators: roteiro (Registro 10) não veio nos PDFs.', 'Creator Army: confirmar pilar (Estratégia ou Método UTI).', 'Receita EP. 03 e noite de cookies ficaram no banco (reavaliar).', 'Caixas congeladas e Aura Beauty foram para janeiro.']}})

json.dump({'docs': docs}, sys.stdout, ensure_ascii=False, indent=1)
