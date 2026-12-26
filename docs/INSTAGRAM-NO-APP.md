# Instagram (marca pessoal) dentro do Creative OS

O Instagram é um **espaço separado** do TikTok Shop. Ao abrir o app, a Júlia escolhe onde vai trabalhar (TikTok Shop ou Instagram). Ela troca de espaço tocando no nome dele, no topo de qualquer tela. Os dados ficam em outra tabela (`ig_docs`). Nada do Meu Criativo aparece no Instagram, e o contrário também vale.

## Como funciona

**Planejamento e roteiros acontecem na conversa**, com duas skills:

1. **Planejamento Instagram** (`skills/planejamento-instagram/`): estratégia (pilares 40/30/15/15, Método UTI, dois calendários), banco de ideias, plano do mês, datas de gravação e de publicação.
2. **Roteirização Instagram** (`skills/roteirizacao-instagram/`): a metodologia de 8 etapas, os 7 tipos de roteiro (integral, tópicos, captação, voice-over, edição, slides e stories) e a biblioteca de 61 formatos. Ela lê os pendentes no app, na ordem de gravação, e atende os pedidos de ajuste de roteiro.

Quando a Júlia **aprova o plano do mês**, a skill grava os conteúdos no app, mesmo os que ainda não têm roteiro: eles aparecem com **✎ roteiro pendente**, e a tela Hoje lembra quantos faltam. A skill de Roteirização lê esses pendentes no app e, quando o roteiro é aprovado, muda `status.roteiro` para `aprovado`. A partir daí o app mostra só **execução**, com 4 abas:

| Aba | O que tem |
|---|---|
| **Hoje** | O que postar (feed, Reels de teste, stories, live), o que gravar no dia (por cenário), edições para revisar, testes para avaliar, atrasados e o medidor do feed do mês |
| **Produção** | Gravar (por dia e cenário, com filtro Externos / Internos / cada cenário, materiais e botão Subir para o Drive) · Editar (mandar para a fila do Claude, revisar, aprovar) · Postar (prontos e testes para avaliar) |
| **Calendário** | Dias sem post (de hoje em diante) aparecem tracejados como **vazio**, com um aviso no topo; na página do dia vazio, **Trazer para este dia** lista os conteúdos de dias com 2 ou mais (sem fixados e sem passar da data comemorativa, por exemplo Natal até 24/12). Mês com a capa de cada dia (ou bolinhas por pilar, se ainda não tem capa) e 🎥 nos dias de gravação. Tocar no dia abre a página do dia: cada post com status, capa e o editado tocando ali. A visão **Como o feed fica** mostra a grade do perfil com as capas (fixados primeiro). Medidor do feed |
| **Mais** | Plano do mês, banco de ideias (só leitura), compromissos, ajustes, trocar para o TikTok Shop |

Cada conteúdo abre uma página com as etapas, a capa e o editado (play), gravação e publicação (data da gravação, cenário interno ou externo, formato de gravação, data e horário da publicação e onde entra, tudo editável), o roteiro (falas, gancho, slides, stories e blocos de direção criativa), os materiais (checklist), headline, capa, CTA e legenda (com botão copiar), os arquivos e o botão **Pedir ajuste ao Claude**.

## Configuração (uma vez)

1. **Supabase → SQL Editor**: rode o trecho "Instagram" do `supabase/schema.sql` (tabela `ig_docs`, função `ig_merge` e atualização ao vivo).
2. **Plano de dezembro**: no app, ⚙ Ajustes → Conta → **Importar plano do Instagram**, com o arquivo `app/seed/instagram/dezembro-2026.json`. Ele traz 35 conteúdos, 102 pautas e o plano. O Claude também pode gravar direto pelo conector do Supabase.

## Contrato de dados (para as skills)

Tabela `ig_docs` (`col`, `id`, `data` jsonb), no mesmo padrão do `mc_docs`:

- **Gravar ou juntar campos**: `select ig_merge('conteudos', 'IG036', '{"titulo":"…"}'::jsonb);`. A junção vale só para o primeiro nível: para mudar `status`, `publicacao`, `gravacao` ou `roteiro`, mande o objeto inteiro.
- **Ler**: `select id, data from ig_docs where col = 'conteudos' and data->>'plano' = '2026-12';`

### `conteudos` (ids `IG001`, `IG002`…)

| Campo | Valores |
|---|---|
| `titulo`, `serie`, `fixado` (bool), `plano` (`AAAA-MM`), `origem`, `obs` | Identificação |
| `tipo` | `reel`, `carrossel`, `estatico`, `storie`, `live` |
| `pilar` | `lifestyle`, `estrategia`, `validacao`, `uti` (um pilar principal; a contagem 40/30/15/15 usa só ele) |
| `formato` | Nome do formato da biblioteca de 61 (ex.: "Tela verde", "Escrevendo no vidro") |
| `gravacao` | `{data, local, ambiente, bloco}`: `local` é o cenário e `ambiente` é `interno` ou `externo`; o app agrupa e filtra as gravações por data e cenário (`bloco` fica só como nome do bloco do plano) |
| `publicacao` | `{data, hora, destino, em, link}`. `destino`: `teste` (Reel de teste), `feed`, `stories` ou `live`. Reels sem destino entram como `teste` |
| `status` | `{gravacao, edicao, publicacao}` (ver abaixo) |
| `feed` | Depois de postado como teste: `sim` (vai pro feed) ou `nao` (fica só no teste) |
| `roteiro` | `{tipo, versao, duracao, objetivo, gancho, texto, slides:[{etapa,titulo,texto}], telas:[{tipo,texto}], blocos:[{titulo,texto}], materiais:[{txt,ok}], headline, capa, cta, legenda}` |
| `alertas` | Lista de avisos ("a confirmar", "verificar dados") que aparecem em destaque |
| `drive` | `{pasta, link, sub:{brutos, insercoes, brolls, capa, aprovado}}`: ids das pastas no Drive (ver "Pasta de cada conteúdo") |
| `arquivos` / `insercoes` / `brolls` / `editado` | `[{nome, driveId, link, data, tipo}]`: o conteúdo das subpastas Brutos, Inserções, B-rolls e Aprovado. `tipo` é o mime (`video/mp4`, `image/jpeg`): vídeo toca no app, imagens viram carrossel. Ter arquivo em Aprovado marca a edição como pronta |
| `capa` | `{nome, driveId, link, data, tipo}`: a capa (subpasta `Capa`; vale a mais recente) |
| `thumb` / `thumbDe` | miniatura JPEG de 360 px em data URL, feita pelo app a partir da capa (`thumbDe: capa`) ou de um quadro do vídeo editado (`video`). É o que aparece no calendário e na grade do feed, sem baixar nada do Drive. Quem grava o editado por fora (skill de edição) pode deixar sem: o app gera ao tocar o vídeo pela primeira vez |
| `arquivado` / `excluidoEm` | `true` tira das filas (na conversa, a skill também devolve a pauta ao banco). É o que o botão **Excluir publicação** do app grava; dá para restaurar em **Mais → Excluídos**. O Drive não é tocado |

**`roteiro.tipo`**: `integral`, `topicos`, `captacao`, `voiceover`, `edicao`, `slides` (carrossel e estático) e `stories`. No `texto` e nos `blocos`, uma linha que começa com `## ` vira título e uma que começa com `- ` vira item de lista.

**Status e etapas** (o app calcula a próxima etapa):

| Campo | Valores | Padrão |
|---|---|---|
| `status.roteiro` | `pendente` (escrever na skill de Roteirização), `aprovado`, `nao` (não precisa) | sem o campo: considerado pronto |
| `status.gravacao` | `pendente`, `gravado`, `nao` (não precisa) | carrossel/estático: `nao`; demais: `pendente` |
| `status.edicao` | `pendente`, `fila`, `em_edicao`, `em_revisao`, `editado`, `nao` | stories/live: `nao`; demais: `pendente` (em carrossel e estático, "edição" = arte) |
| `status.publicacao` | `pendente`, `programado`, `publicado` | `pendente` |

Fila de edição: a Júlia toca em **Mandar pra edição** (`edicao = fila`). A skill de edição do Instagram (nova, separada da de TikTok Shop) pega os conteúdos com `edicao = fila`, muda para `em_edicao` e, com a prévia pronta, para `em_revisao`. A Júlia aprova no app (`editado`) ou pede ajuste: nasce um pedido e o conteúdo volta para `fila`.

### Pasta de cada conteúdo no Drive

```
Creative OS / Instagram / IG036 Título /
  Brutos      ← o que ela grava (botão ⬆ Subir no card)
  Inserções   ← prints, telas e imagens que entram no vídeo
  B-rolls     ← imagens de apoio
  Capa        ← a foto de capa (card Capa no app)
  Aprovado    ← a versão final aprovada (a skill de edição sobe aqui)
```

- O app cria a pasta e as 5 subpastas no **primeiro envio** de qualquer arquivo do conteúdo e guarda os ids em `drive`.
- O app **espelha** essas pastas: ao abrir o Instagram, ao abrir o Calendário (no máximo a cada 2 min) e no botão ↻ do Calendário. O que ela ou a skill de edição colocar direto no Drive aparece no app sozinho; o que for apagado no Drive sai do app.
- **Skill de edição do Instagram:** lê os arquivos de `drive.sub.brutos`, `insercoes` e `brolls`, manda a prévia no chat e, depois da aprovação, sobe o vídeo final em `drive.sub.aprovado`. Não precisa gravar nada no banco: o app vê o arquivo, mostra no calendário e marca a edição como pronta. Se o conteúdo ainda não tem `drive`, a skill cria a mesma estrutura e grava `drive` com `ig_merge`.
- Capa nova na pasta `Capa` vira a miniatura do calendário e da grade do feed.

### Outras coleções

- **`ideias`** (`B001`…): `{titulo, status: D|J|B, pilar, grupo, formato, obs, conteudo}`. D = no plano do mês, J = próximo mês, B = banco. Nada é apagado.
- **`planos`** (`AAAA-MM`): `{titulo, status: rascunho|aprovado, aprovadoEm, resumo, metas, notas[]}`.
- **`pedidos`**: `{tipo: ajuste_roteiro|ajuste_edicao, ref: IG008, texto, status: novo|feito, resposta}`. Na conversa: "atende os pedidos do Instagram".

## Publicação automática (próxima etapa)

**Pesquisa (dezembro de 2026):**

- A **API oficial do Instagram** (Content Publishing) publica Reels, fotos, carrosséis e stories, e também aceita **Reels de teste** (`trial_params`). Limite: 50 posts a cada 24 h. **Live não pode** ser feita pela API.
- A **Muse** (Meta) não publica nem programa posts sozinha. Isso só funciona com conectores de terceiros (Postiz, xpost etc.). Por isso, o caminho é a API oficial, igual ao que já fizemos com o TikTok.

**O que vai ser preciso:**

1. Conta do Instagram **profissional** (criador ou empresa).
2. Um **app na Meta for Developers** com o produto "Instagram API with Instagram Login". Em modo de desenvolvimento ele funciona para a própria conta da Júlia, sem passar pela revisão da Meta.
3. Variáveis na Vercel (`IG_APP_ID`, `IG_APP_SECRET`) e um endpoint `web/api/instagram*.js` para login, token, criação do container e publicação.
4. O vídeo precisa estar num **link público** na hora de publicar. O app gera esse link temporário a partir do arquivo da subpasta Aprovado.

Com isso, o botão **Postei** vira **Publicar agora / Programar**, e os Reels de teste passam a sair como teste de verdade.
