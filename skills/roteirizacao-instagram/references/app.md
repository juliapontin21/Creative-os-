# Ler e gravar roteiros no app Creative OS (espaço Instagram)

Tabela `ig_docs` do Supabase, projeto `imvdabzogrdhjjgfvvob`, com a ferramenta `execute_sql`. Esta skill só mexe na coleção `conteudos` (campo `roteiro`, `status` e `alertas`) e em `pedidos`. Nunca toque em `mc_docs` (TikTok Shop).

## Ler os pendentes

```sql
-- roteiros pendentes, na ordem de gravação (o que grava primeiro vem primeiro)
select id, data->>'titulo' t, data->>'pilar' p, data->>'tipo' tipo, data->>'formato' f,
       data->'gravacao'->>'data' grava, data->'gravacao'->>'local' cenario,
       data->'publicacao'->>'data' posta, data->'roteiro' roteiro, data->'alertas' alertas, data->>'ideia' ideia
from ig_docs
where col='conteudos' and data->'status'->>'roteiro'='pendente' and coalesce((data->>'arquivado')::bool,false)=false
order by coalesce(data->'gravacao'->>'data', data->'publicacao'->>'data') nulls last;

-- um conteúdo específico
select id, data from ig_docs where col='conteudos' and id='IG036';

-- matéria-prima: a ideia original no banco
select data from ig_docs where col='ideias' and id='B059';

-- pedidos de ajuste de roteiro feitos no app
select id, data from ig_docs where col='pedidos' and data->>'tipo'='ajuste_roteiro' and data->>'status'='novo';
```

O `roteiro` que veio do planejamento traz `tipo` e `objetivo`. Leia também `formato`, `pilar` e `alertas`: eles são o briefing.

## Gravar o roteiro aprovado

A função `ig_merge` junta só o **primeiro nível**, então mande o objeto `roteiro` **inteiro** e o `status` **inteiro** (leia antes o status atual e troque só `roteiro`).

```sql
select ig_merge('conteudos','IG036', $j${
  "roteiro": {
    "tipo": "integral",
    "versao": "V02 aprovada",
    "duracao": "1min30 a 2min",
    "objetivo": "…",
    "gancho": "…",
    "texto": "linha 1\nlinha 2\n## Reflexão central\n…",
    "blocos": [{"titulo": "Estrutura AIDA", "texto": "…"}, {"titulo": "Direção criativa e inserções", "texto": "…"}],
    "materiais": [{"txt": "Print do press kit"}, {"txt": "Vídeos das influenciadoras"}],
    "headline": "…", "capa": "…", "cta": "…", "legenda": "…"
  },
  "status": {"roteiro": "aprovado"},
  "alertas": ["Confirmar detalhes do press kit com as referências originais."]
}$j$::jsonb);
```

- **Use `$j$ … $j$`** (dollar quoting) em volta do JSON. Assim as aspas simples do texto ("d'água") não quebram o SQL. Dentro do JSON, as quebras de linha são `\n` e as aspas duplas são `\"`.
- **`status`**: se o conteúdo já tinha outros campos (por exemplo `{"gravacao":"gravado"}`), mande todos: `{"roteiro":"aprovado","gravacao":"gravado"}`.
- **`alertas`**: mande a lista final completa. Tire os alertas resolvidos pela pesquisa e mantenha os que continuam valendo.
- **Voice-over antes da captação:** grave só a parte de captação no `roteiro` e deixe `status.roteiro` como `pendente`.
- **Mudou o formato ou o tipo** (por exemplo, de tela verde para carrossel)? Grave também `"formato"` e `"tipo"` no mesmo `ig_merge`, e avise que isso muda o fluxo no app (carrossel não tem gravação).
- **Data de gravação ou publicação mudou?** Isso é com a skill de Planejamento. Aqui, só sugira a mudança.

## Fechar um pedido de ajuste
```sql
select ig_merge('pedidos','<id do pedido>', $j${"status":"feito","resposta":"Gancho trocado e CTA encurtada (V03)."}$j$::jsonb);
```

## Conferir depois de gravar
```sql
select id, data->'status'->>'roteiro' st, data->'roteiro'->>'versao' v, length(data->'roteiro'->>'texto') chars
from ig_docs where col='conteudos' and id in ('IG036','IG037');
```
Diga à Júlia em uma linha que o roteiro já está no app ("Já está no app, na página do IG036").
