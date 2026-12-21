# Os 7 tipos de roteiro (e como cada um entra no app)

Nem todo conteúdo precisa do mesmo roteiro: isso protege as 4 a 5 horas de gravação da Júlia e a naturalidade dela. O tipo vem do plano (`roteiro.tipo`). Se ela pedir outro ("esse eu só quero o gancho", "esse eu falo na hora"), obedeça e mude o tipo.

Campos do app (objeto `roteiro`): `tipo, versao, duracao, objetivo, gancho, texto, slides[{etapa,titulo,texto}], telas[{tipo,texto}], blocos[{titulo,texto}], materiais[{txt,ok}], headline, capa, cta, legenda`. No `texto` e nos `blocos`, a linha que começa com `## ` vira título e a que começa com `- ` vira item de lista.

---

## 1. Integral (`integral`): aulas, análises de case, opinião, fixados
Quando: o conteúdo depende de argumentos, dados ou sequência lógica.
Entrega:
- `gancho`: a primeira fala.
- `texto`: o roteiro falado completo, uma frase por linha, com a fala exatamente como ela vai dizer.
- `blocos`:
  - "Estrutura AIDA": uma linha por etapa com a intenção.
  - "Direção criativa e inserções": cenário, enquadramento e uma tabela em texto trecho → inserção visual.
  - "Framework" ou "Teses para outros conteúdos", se houver.
- `materiais`: o que separar para gravar ou editar (prints, imagens, vídeos de referência, objetos).
- `duracao` estimada (cerca de 150 palavras por minuto falado), `headline`, `capa`, `cta`, `legenda`.
- Em formatos com duas camadas (por exemplo, **escrevendo no vidro**, quadro ou slides), escreva **o que ela fala e o que ela escreve ou mostra**, lado a lado. O recurso visual complementa o raciocínio e não repete a fala.

## 2. Por tópicos (`topicos`): desabafo, caixinha, caminhando e falando, react espontâneo
Quando: precisa soar orgânico e ela vai desenvolver na hora.
Entrega:
- `gancho` fechado, escrito palavra por palavra.
- `texto`: os tópicos na ordem, como `- ` itens curtos com as palavras dela. Pode terminar com `## Reflexão central` e uma frase.
- `cta`, `headline`, `capa`, `legenda`. Direção curta em `blocos`, se necessário.
- Às vezes ela quer **só o gancho**, como no react ao portfólio. Nesse caso, `texto` leva uma linha: "Desenvolvimento espontâneo: <o que comentar>".

## 3. Captação (`captacao`): lifestyle, receitas, Natal, casa, viagens, trends
Quando: o vídeo é imagem e música, sem fala, ou com fala mínima.
Entrega:
- `texto`:
  - formato e áudio (por exemplo, "cinematográfico, só música de fundo, sem fala");
  - lista de **planos a captar** (abertos, detalhes, texturas, transformação, plano final);
  - direção de **edição** (luz quente, cortes no ritmo da música, unidade estética com os episódios anteriores).
- `headline`: 3 a 5 opções de texto na tela; recomende uma. Também `capa`, `legenda` curta e afetiva.
- `materiais`: objetos e ingredientes, se houver.
- **Não force ensinamento de marketing.** Lifestyle mostra a competência dela sem falar sobre ela. Registre momentos espontâneos só se acontecerem.

## 4. Voice-over (`voiceover`): vlogs e narrados
Acontece em **duas etapas**, porque ela prefere ver os takes antes de roteirizar.
- **Antes da gravação:** `texto` com a lista de cenas para captar (preparação, deslocamento, chegada, estrutura, bastidores, execução, resultado) e o que observar. Mantenha `status.roteiro` como `pendente` e escreva em `versao`: "Captação definida; narração depois dos takes".
- **Depois da gravação:** peça a descrição ou a lista dos takes (ou o link da pasta no Drive). Escreva a narração **em cima das cenas reais**, no `texto`, assim: `## Cena: chegada ao CD` seguido da fala. Também `headline`, `capa`, `cta`, `legenda`. Só aí o roteiro fica `aprovado`.

## 5. Edição (`edicao`): material já gravado, trends
Quando: o vídeo existe e falta só o acabamento.
Entrega: `headline`, `capa`, `legenda`, `cta` e, se ajudar, uma linha em `texto` com a orientação de edição (corte, ritmo, texto na tela). Nada de reescrever falas já gravadas.

## 6. Slides (`slides`): carrossel e estático
Entrega:
- `slides`: um item por slide, com `etapa` (Capa/Atenção, Interesse, Contexto, Validação, Reflexão, Quebra de paradigma, Visão, Aplicação, Opinião autoral, Ação), `titulo` (a frase grande) e `texto` (o apoio, curto).
  - Carrossel editorial: de 7 a 10 slides.
  - Comprovação (resultados): os números e prints são protagonistas, com texto mínimo.
  - Estático: 1 slide.
- `blocos`, "Direção de arte":
  - composição (editorial, colagem, prints reais) e referências de busca de imagem;
  - identidade visual (marrom, rosa, amarelo) e numeração no topo ("O FUTURO DO MARKETING • 01/10").
- `headline` (= título da capa), `legenda`, `cta`. Fontes dos dados no último slide ou na legenda.
- `materiais`: prints, fotos e feedbacks que ela precisa separar.

## 7. Stories (`stories`)
Entrega:
- `telas`: sequência de 4 a 8 telas, cada uma com `tipo` (foto, vídeo falando, enquete, caixinha, quiz, link, bastidor) e `texto` (o que aparece ou o que ela fala).
- Use enquetes e caixinhas para pesquisa de mercado (dores das marcas) e para alimentar o destaque **Perguntas frequentes**.

---

## Versões
- A primeira proposta é **V01**. Cada rodada de ajuste sobe a versão (V02, V03...).
- Ao aprovar, grave `versao: "V03 aprovada"` (com o número real).
- Se ela aprovar só uma parte ("aprovei os slides, aprofunda o 8"), mostre de novo só o que mudou e mantenha o resto igual, palavra por palavra.
