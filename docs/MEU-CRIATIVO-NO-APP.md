# Meu Criativo dentro do Creative OS

Os roteiros, produtos, takes, inserções, ideias e pedidos do Meu Criativo passam a morar no banco do Creative OS (Supabase, tabela `mc_docs`). O antigo painel (artefato "Meu Criativo") fica só como arquivo.

## Como o app ficou

| Aba | O que tem |
|---|---|
| **Início** | **Seu dia** (navega por data): postagens do dia × meta, publicar, takes a gravar, edições, narrações, estoque e alertas (amostra a vencer, atrasados, estoque baixo, viralizou). Embaixo, lembretes, agenda do dia e a visão da semana (recolhida) |
| **Mais → Pendências** | Central do que trava cada conteúdo: produto sem informações ou sem roteiro, roteiro a aprovar, takes/narração/inserções pendentes (por produto), edição, pronto sem data, publicação atrasada. Cada item leva ao lugar de resolver |
| **Roteiros** | Lista com busca e filtros, revisão em sequência (aprovar, pedir ajuste, ditar), produtos com os dois bancos |
| **Produção** | **Sessões de gravação** (takes pendentes agrupados por cenário e por com fala/sem fala, de todos os produtos) e gravação por cenário (casa/externas → cenário → blocados/contínuos → produto → takes), narrações, inserções, edição. Botão **Subir** envia direto ao Drive; ⟳ confere os envios |
| **Notas** | Ideias rápidas e vídeos de referência (como antes), **Ideias de produto** (do Meu Criativo) e plano do mês |
| **Agenda** | Postagens e compromissos, agora com os rascunhos enviados ao TikTok e as datas de publicação dos roteiros |
| **⚙ Ajustes** | TikTok (rascunhos) e Conta (backup, importar roteiros do painel) |

Saíram: Captar agora e Projetos.

## Configuração (uma vez)

1. **Supabase → SQL Editor**: rode o trecho "Meu Criativo" do `supabase/schema.sql` (tabela `mc_docs`, funções `mc_owner` e `mc_merge`, atualização ao vivo).
2. **Importar os dados do painel**: no app, ⚙ Ajustes → Conta → **Importar roteiros do painel** e escolha o arquivo `meu-criativo-dados.json` que o Claude enviou.
3. **Conectar o Supabase ao Claude** (claude.ai → Configurações → Conectores → Supabase). Assim as conversas do Meu Criativo leem e gravam direto no app.
4. **Atualizar as skills** "Meu Criativo · Roteiros" e "Edição TikTokShop" com o texto abaixo.

## Texto para as skills (substitui a parte "Painel")

> **Painel = app Creative OS.** Os dados ficam no Supabase do Creative OS (projeto `imvdabzogrdhjjgfvvob`), tabela `mc_docs` (`col`, `id`, `data` jsonb). Use o conector do Supabase (`execute_sql`). As coleções e os campos são os mesmos de antes: `videos`, `takes`, `produtos`, `ideias`, `pedidos`, `semanas`, `insercoes`, `linguagem`, `estado` (`continuar`), `config` (`geral`).
>
> - **Ler**: `select id, data from mc_docs where col = 'videos' and id in ('V001','V002');` (leituras seletivas; filtre por campos com `data->>'produto' = 'P01'`).
> - **Gravar ou juntar campos** (cria se não existir): `select mc_merge('videos', 'V012', '{"linkEditado": "…"}'::jsonb);`. A junção é só no primeiro nível: para mudar um campo dentro de `status`, `narracao` etc., leia o objeto e mande ele inteiro (ex.: `'{"status": {"roteiro":"aprovado","captacao":"pendente","edicao":"editado","publicacao":"aprovado"}}'`).
> - **Vários de uma vez**: várias chamadas `mc_merge` no mesmo `execute_sql`, separadas por `;`.
> - **Apagar**: `delete from mc_docs where col = 'takes' and id = 'T000';`
> - **Vídeo excluído pela Júlia** (botão **Excluir publicação**): fica com `arquivado: true`, `excluidoEm` e `antesExcluir` (status e publicação de antes, usados pelo **Restaurar** em Mais → Excluídos). Não edite, programe nem conte vídeos com `arquivado = true`.
> - **Pedidos dos botões do app**: `select id, data from mc_docs where col = 'pedidos' and data->>'status' = 'novo';` Atenda e marque com `mc_merge('pedidos', '<id>', '{"status":"feito","resposta":"…"}'::jsonb)`.
> - O app mostra tudo na hora (atualização ao vivo). Não declarar pronto o que não foi gravado no banco.
> - **Envio de arquivos**: a Júlia sobe takes, narrações, contínuos e inserções pelo próprio app (Produção → Subir). Os nomes continuam `MeuCriativo T014 CORPO - …`, `MeuCriativo NAR-V012 - …`, `MeuCriativo VC-V012 - …`, `MeuCriativo X003 - …`, em `Meu Criativo / <produto> / <V012> / Takes brutos` ou `Inserções`. A antiga página de envio não é mais usada.
> - **Fila de edição**: depois de gravado, a Júlia escolhe no app quais vídeos mandar pra edição (botão **Mandar pra edição**, ou todos os gravados de uma vez). O vídeo fica com `status.edicao = "fila"` e nasce um pedido `editar_video` para o Claude. Quando ela pedir "edita a fila", edite os vídeos com `edicao = "fila"` em ordem (ao começar, `em_edicao`; prévia mandada, `em_revisao`; aprovado e salvo, `editado`). O painel **Edição da semana** (Produção → Edição) mostra quanto já foi editado e quanto falta, no total e por produto.
> - **TikTok**: o vídeo aprovado é salvo em `Editado` (com o arquivo `V012 - legenda.txt`). Nada vai sozinho para o TikTok: no app, a Júlia toca em **Programar** (`status.publicacao = "programar"`, com `publicacao.data` e `publicacao.hora`; a skill **Agendamento de Post** programa no TikTok Studio e muda para `agendado`) ou em **Mandar pro rascunho** (vai para a caixa de entrada do TikTok e muda para `rascunho`). Quando ela publica, `postado`.

## Produtos (aba Produtos) — campos para o Claude preencher

Cada produto é `mc_docs` com `col = 'produtos'` (ids `P01`, `P02`…). Além de `banco1`/`banco2`, a aba Produtos usa:

| Campo | O que é |
|---|---|
| `nome`, `marca`, `categoria` (Skincare, Beleza, Casa, Cabelo, Moda), `subcategoria` | Identificação |
| `foto` | Imagem pequena (data URL JPEG ~360 px) |
| `recebidoEm` (AAAA-MM-DD), `prazoOficial` | Prazo da amostra: recebimento + 15 dias, ou o oficial se vier antes. Com `origem = compra` não há prazo |
| `link` | Link no TikTok Shop |
| `preco`, `comissaoPct`, `promocao` (true/false), `precoPromo`, `origem` (amostra, compra, parceria) | Comercial; a comissão por venda é calculada no app |
| `obs`, `variacaoRecebida` | Observações livres (prioridade, onde gravar) e cor/tamanho recebido |
| `disponibilidade` | `disponivel`, `acabando` ou `acabou` |
| `arquivado` | true tira das filas, preserva o histórico |
| `roteiro` | `{descricao, composicao, beneficios, diferenciais, modoUso, dores, publico, objecoes, restricoes, narrativas}` |
| `referencias` | `[{link, criador, gancho, obs}]` — considerar ao roteirizar |
| `potencial` | `viral` ou `vendas` quando houver dado de performance (regravação indicada) |
| `metricas` | `{views, interacoes, vendas, gmv, comissao, atualizadoEm}` (fase Performance) |
| `historico` | `[{em, txt}]` — o app registra mudanças de preço, disponibilidade e arquivamento |

**Cadastro por foto e link (pela conversa):** a Júlia manda a foto e o link; o Claude lê, preenche os campos acima com `mc_merge('produtos','P09', …)` (próximo número livre) e **não inventa** o que não conseguir confirmar. Deixe vazio e diga o que faltou.

**Pedidos `roteirizar`** (botão "Pedir roteiros" na aba Produtos, para um ou vários produtos) trazem quantidade, aparição, estrutura, cenário, complexidade e observações no texto do pedido.

As regras (prazo, meta de 20, comissão alta, viral etc.) ficam em `config/regras` e são editáveis em Ajustes → Regras.
