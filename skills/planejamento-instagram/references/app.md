# Ler e gravar no app Creative OS (espaço Instagram)

Tudo fica na tabela `ig_docs` do Supabase (projeto `imvdabzogrdhjjgfvvob`), separada do TikTok Shop (`mc_docs`, que esta skill **nunca** toca). Use a ferramenta `execute_sql` do conector do Supabase.

## Ler (no começo do planejamento)

```sql
-- planos já feitos
select id, data->>'status' st, data->>'resumo' resumo, data->'notas' notas from ig_docs where col='planos' order by id desc limit 2;

-- como está o mês anterior (troque 2026-12)
select id, data->>'titulo' t, data->>'pilar' p, data->>'tipo' tipo, data->>'formato' f,
       data->'publicacao'->>'data' pub, data->'publicacao'->>'destino' dest,
       data->'status' st, data->>'feed' feed, (data->>'arquivado')::bool arq
from ig_docs where col='conteudos' and data->>'plano'='2026-12' order by pub nulls last;

-- banco de ideias que ainda não viraram conteúdo (J primeiro)
select id, data->>'status' s, data->>'pilar' p, data->>'titulo' t, data->>'grupo' g, data->>'obs' obs
from ig_docs where col='ideias' and data->>'status' in ('J','B') order by data->>'status' desc, id;

-- pedidos em aberto
select id, data from ig_docs where col='pedidos' and data->>'status'='novo';

-- próximos ids livres
select coalesce(max(substring(id from 3)::int),0)+1 prox_ig from ig_docs where col='conteudos' and id ~ '^IG[0-9]+$';
select coalesce(max(substring(id from 2)::int),0)+1 prox_b from ig_docs where col='ideias' and id ~ '^B[0-9]+$';
```

O que o mês anterior diz:
- `status.publicacao = publicado` com `feed = sim` quer dizer que foi para o feed. Com `feed = nao`, ficou só no teste. O destino planejado não prova o que aconteceu.
- Conteúdo **não publicado e não arquivado** ainda está pendente: leve para o novo mês (com nova data) ou pergunte à Júlia se volta para o banco.
- Conte os posts de feed por pilar no mês anterior para compensar no novo.

## Gravar (só depois que a Júlia aprovar o plano)

A função `ig_merge(col, id, patch)` cria ou junta o **primeiro nível** do JSON. Para mudar `status`, `publicacao`, `gravacao` ou `roteiro`, mande o objeto inteiro.

**Grave em lotes**: um `insert … on conflict` por chamada, com até uns 10 conteúdos, ou vários `select ig_merge(...)` na mesma chamada. Dentro dos textos, troque aspas simples por `''`, ou envolva o JSON em `$j$ … $j$` em vez de aspas simples (assim o apóstrofo de "d'água" não quebra o SQL).

```sql
insert into public.ig_docs (user_id,col,id,data)
select public.mc_owner(), v.col, v.id, v.data from (values
 ('conteudos','IG036','{...}'::jsonb),
 ('conteudos','IG037','{...}'::jsonb)
) as v(col,id,data)
on conflict (user_id,col,id) do update set data = public.ig_docs.data || excluded.data, updated_at = now();
```

### Conteúdo (`conteudos`, ids `IG036`, `IG037`… seguindo a numeração)
```json
{
  "titulo": "Copos colecionáveis Starbucks e Cacau Show",
  "tipo": "reel",
  "pilar": "estrategia",
  "formato": "Tela verde",
  "serie": "Casa Nova",
  "fixado": false,
  "gravacao": {"data": "2027-01-11", "bloco": "Bloco 01 — casa, falando com a câmera", "local": "Sala de casa", "ambiente": "interno"},
  "publicacao": {"data": "2027-01-14", "destino": "teste"},
  "roteiro": {"tipo": "integral", "objetivo": "Mostrar que produto também é mídia"},
  "status": {"roteiro": "pendente"},
  "alertas": ["Confirmar dados antes de roteirizar."],
  "plano": "2027-01",
  "ideia": "B059",
  "origem": "Planejamento de janeiro 2027"
}
```

- **`tipo`**: `reel`, `carrossel`, `estatico`, `storie` ou `live`.
- **`pilar`**: `lifestyle`, `estrategia`, `validacao` ou `uti`. Só um por conteúdo.
- **`formato`**: da biblioteca de 61, ou o nome próprio que a Júlia usa. `serie` e `fixado` são opcionais.
- **`publicacao.destino`**: `teste`, `feed`, `stories` ou `live`. Reel sem destino entra como teste. Use `feed` só para fixados, carrosséis, fotos e séries urgentes.
- **`gravacao.local`** é o **cenário** onde ela grava ("Sala de casa", "Centro de distribuição da Calesa", "Rua, Centro"). O app mostra e agrupa as gravações por data e cenário: escreva igual para os conteúdos que gravam no mesmo lugar. É obrigatório em todo conteúdo que tem gravação.
- **`gravacao.ambiente`** é `"interno"` ou `"externo"`. Ela filtra por isso na Produção para gravar os externos quando estiver na rua. Sempre preencha. Se um conteúdo mistura lugares e um deles é na rua, é `externo`.
- **`gravacao.bloco`** continua guardando o nome do bloco do plano ("Bloco 01 — casa, falando com a câmera"), mas o app não mostra mais esse nome.
- **`formato`** aparece no app como "Formato de gravação": escreva de um jeito que diga como gravar ("Falando com a câmera + tela verde", "Vlog + voice-over").
- **`status.roteiro`**:
  - `pendente`: o roteiro ainda vai ser escrito na skill de Roteirização. O app mostra "✎ roteiro pendente" e avisa na tela Hoje.
  - `nao`: não precisa de roteiro (seleção de fotos, trend já editada, conteúdo pronto).
  - `aprovado`: o roteiro já existe (por exemplo, reaproveitado de outro mês).
- **`roteiro.tipo`**: defina já no plano, porque orienta a skill de Roteirização.
  - `integral`: aulas, cases, opinião.
  - `topicos`: desabafo, caixinha, conversa espontânea.
  - `captacao`: lifestyle, receitas, viagens.
  - `voiceover`: vlogs (grava antes, narra depois).
  - `edicao`: trends e material já gravado.
  - `slides`: carrossel e estático.
  - `stories`.
- **`roteiro.objetivo`**: uma frase dizendo por que o conteúdo existe (o que a marca precisa entender).
- **Status inicial de quem já existe**:
  - Já editado: `{"roteiro":"nao","gravacao":"gravado","edicao":"editado"}`.
  - Já gravado: `{"roteiro":"nao","gravacao":"gravado","edicao":"pendente"}`.
  - Carrossel e estático não têm gravação (o app considera `nao`).

### Plano (`planos`, id `AAAA-MM`)
```json
{"titulo": "Janeiro 2027", "status": "aprovado", "aprovadoEm": "2027-01-02",
 "resumo": "3 a 5 linhas: objetivo do mês, ordem de prioridade, destaques",
 "metas": {"feedDia": 1, "testesDia": 3, "gravacaoHorasSemana": "4 a 5"},
 "notas": ["pendências e decisões a confirmar"]}
```

### Ideias (`ideias`)
- Entrou no plano: `select ig_merge('ideias','B059','{"status":"D","conteudo":"IG036"}');`
- Fica para o mês seguinte: `"status":"J"`. Volta para o banco: `"status":"B"`.
- Ideia nova que surgiu na conversa e não entrou no plano: crie com o próximo id `B`, no formato `{"titulo","status":"B","pilar","grupo","obs"}`. **Nenhuma ideia é apagada.**

## Mudanças no meio do mês
- **Trocar datas:** mande o objeto `publicacao` (ou `gravacao`) inteiro.
- **Tirar um conteúdo do mês:** marque `{"arquivado": true}` no conteúdo e devolva a ideia ligada para `"status":"B"` (ou `J`). O app tira das filas e nada se perde.
- **Conteúdo novo (oportunidade):** próximo id IG, mesma estrutura, com o `plano` do mês atual.

## Conferir depois de gravar
```sql
select data->>'pilar' p, count(*) from ig_docs where col='conteudos' and data->>'plano'='2027-01' and coalesce((data->>'arquivado')::bool,false)=false group by 1;
```
Compare com o plano aprovado e diga à Júlia quantos conteúdos entraram no app.
