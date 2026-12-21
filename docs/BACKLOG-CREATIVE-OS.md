# Ideias e ajustes pendentes do Creative OS

Pedidos da Júlia que ainda não viraram código. Cada um com a data e o contexto.

## 1. Sinalizar na gravação que o gancho mudou (17/12/2026)
Contexto: roteirização do P12 (kit de potes) para TikTok Shop.
- Na hora de gravar, ela pode falar o gancho de um jeito diferente, achar um gancho melhor ou gravar ganchos a mais.
- O app precisa de um jeito rápido de ela marcar isso no take (ex.: "falei diferente", "gancho novo", com nota ou áudio curto), para quem edita saber.
- Gancho a mais vira um take novo ligado ao mesmo produto e aos mesmos corpos, e gera vídeos extras na combinação.
- O roteiro continua válido mesmo com palavras diferentes; o que ela falou na gravação vale como a versão final.

## 2. Aprender o jeito de falar dela a partir dos vídeos gravados (17/12/2026)
- O jeito que ela fala na gravação é o mais natural para ela.
- Depois da edição, transcrever o que ela realmente falou e comparar com o roteiro escrito.
- As diferenças (palavras, expressões, ritmo, tom) viram aprendizado: vão para "Como eu falo" e "Meu ritmo de fala" no meu-estilo.md da skill de roteiro, para os próximos roteiros ficarem mais parecidos com ela.
- Pode virar um passo fixo do fluxo (ex.: botão "analisar minha fala" no vídeo editado, ou rotina semanal).

## 3. Takes de narração e "como gravar" mais visíveis (17/12/2026)
- Hoje o tipo do take (falado / narração / encenado) aparece só como etiqueta pequena. Dar destaque (ícone/cor) e agrupar os takes do corpo por corpo (A, B, C).
- A aba Narrações só lista narração por vídeo (`narracao.precisa`). As narrações compartilhadas por corpo (takes "Narração (só voz)") deveriam aparecer lá também.
- Semana nova (2026-S51) ainda não existe em `semanas`, então o painel da semana no Início não conta esses vídeos.

## Feito em 21/12: bloco e preparo no take
- Os takes ganharam dois campos: `bloco` (ex.: "Bloco 1 · você sozinha", "Bloco 2 · ceia") e `preparo` (a comida e em qual panela).
- No cartão do take, o bloco aparece como etiqueta amarela e o preparo numa caixa amarela "🍲 Preparar".
- Na tela de um produto em Gravação, há abas para filtrar por bloco e um quadro "O que preparar", que junta o preparo dos takes que ainda faltam gravar.

## 4. Takes extras por produto (pedido em 21/12)
- Na tela de gravação do produto, um botão **"Subir material extra"**, para cenas ou falas que surgiram na hora e não estão no roteiro. Os arquivos vão para a pasta do produto, marcados como extra.
- A skill de edição (edicao-tiktokshop) precisa listar e aproveitar esses extras, encaixando onde fizer sentido mesmo que não batam com a cena prevista. Ela não pode recusar material por divergência com o roteiro.

## 5. Ver a fala junto com o take encenado (pedido em 21/12; rever no final)
- No cartão do take encenado (imagem para a narração), mostrar o trecho da narração que aquela imagem acompanha, com um botão para **mostrar ou ocultar a fala**. Oculto, o cartão fica limpo, só com a cena. Visível, ela entende o contexto e pode ter ideias de takes melhores.
- Os dados já começaram a ser gravados: a partir do P44, cada take encenado tem o campo `trechoFala`. Os produtos anteriores (P12 a P41) precisam ser preenchidos.
- Hoje o app NÃO mostra isso: o cartão mostra só o que fazer e a fala dos takes falados ou narrados.

## 6. Janela de postagem por data comemorativa (21/12)
- O campo `janelaPostagem` (`de`, `ate`, `motivo`) já está gravado nos vídeos com data: ceia, Natal, fim de ano, virada e "janeiro chegando". A skill de agendamento já confere esse campo.
- No app: mostrar um selo "⏰ postar até DD/MM" no card do vídeo e um alerta na fila "Para programar" quando a janela estiver acabando.

## 7. Plano de edição com os "só falta editar" (21/12)
- Quando a Júlia avisar que a gravação desta leva acabou, o plano de edição junta, numa leva só, os vídeos gravados agora e os que estão marcados como "só falta editar" (lote `editar`, já gravados). Eles entram juntos na edição e no agendamento.
