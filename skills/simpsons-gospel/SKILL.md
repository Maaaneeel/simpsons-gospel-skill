---
name: simpsons-gospel
description: Roteirizar e produzir comédias bíblicas e do cotidiano gospel em desenho 2D, com câmera, vozes por personagem, clipes sequenciais e thumbnails chamativas no estilo aprovado. Usar para Simpsons Gospel, seus episódios e capas; não aplicar automaticamente a documentários ou animação infantil.
---

# Simpsons Gospel

Transforme uma história bíblica em uma pequena sitcom animada com personagens próprios. O nome identifica este projeto independente; não exige personagens de Os Simpsons, pele amarela nem vínculo com uma franquia. As referências de linguagem são comédia televisiva 2D e o ritmo dos exemplos de Dr. Clown: situações absurdas, reações legíveis e cortes motivados pela piada.

## Direção vigente

- Contorno escuro limpo, formas simples, cores chapadas, sombras discretas, olhos e poses expressivos. Pele humana natural. Evitar deriva para 3D, pintura realista, estética infantil ou cores amareladas artificiais.
- Humor na situação e na atuação. Sotaque não é a piada. Personagens humanos podem falar nordestino; defina a voz de cada um. No exemplo João: sotaque nordestino marcado e reclamação engraçada. Anjo: cínico, seco, com sotaque nordestino leve. Narrador: brasileiro neutro.
- Sempre apresentar duração, cenário, fala literal, ação corporal, câmera e som em cada cena. Dizer de onde a câmera olha, o que enquadra, quando corta e por quê.
- O pedido atual determina duração, proporção e ferramenta. Ponto de partida econômico: clipes de aproximadamente 5s em 480p. O piloto de João tem 35s e proporção 3:4; esses valores não são obrigatórios para outros episódios.
- Vídeo: preferência de trabalho Seedance 2.0 Mini pelo Higgsfield, se disponível e permitido na sessão. Áudio final: ElevenLabs direto. Não enviar falas, referências vocais ou cópias de conferência ao Higgsfield. Se o usuário vetar outro provedor, respeitar o veto em todo o escopo indicado.
- Dublagem padrão, atualizada em 02/12/2026: gerar os vídeos; o usuário grava a interpretação acompanhando cada cena; converter essa gravação para a voz do personagem no **ElevenLabs Voice Changer (speech-to-speech)**. A atuação, cadência, sotaque e pausas vêm da gravação humana. Não substituir por TTS a partir da transcrição nem clonar automaticamente a voz do usuário.
- Sem legendas de fala por padrão. Interface de rede social, quando pedida, é uma camada de edição legível, não texto desenhado pelo modelo de vídeo.
- Capas: usar o estilo aprovado de “ERA SÓ UM CAFÉ!” — [direção e imagem de referência](references/thumbnails.md). A capa tem close, expressão exagerada, texto grande e contraste mais intenso que o episódio. Não aplicar automaticamente esse acabamento à animação inteira.

## Roteamento

Leia apenas o necessário para a etapa atual:

0. **Analisar um novo canal ou comparar modelos:** [analise-e-comparacao.md](references/analise-e-comparacao.md).
1. **Roteiro:** [roteiro-e-camera.md](references/roteiro-e-camera.md). Use o [exemplo de João](examples/joao-patmos-35s.md) para entender a encenação, sem reaproveitar a mesma piada em toda história.
2. **Referências e vídeo:** [producao.md](references/producao.md) e [modelo de prompt](templates/prompt-cena.md).
3. **Vozes ou correção de falas:** [audio-elevenlabs.md](references/audio-elevenlabs.md).
4. **Montagem, revisão e exportação:** [edicao-e-entrega.md](references/edicao-e-entrega.md). O utilitário [media.py](scripts/media.py) exporta vídeo mudo e organiza arquivos locais.
5. **Retomada, custos e revisões:** [estado-e-custos.md](references/estado-e-custos.md). Inicie pelo [modelo de episódio](templates/episodio.json) e adapte-o.
6. **Thumb/capa:** abrir a [imagem aprovada](assets/joao-thumb-aprovada.png), ler [thumbnails.md](references/thumbnails.md) e adaptar o [prompt de capa](templates/prompt-thumbnail.md) à piada do episódio.

## Fluxo de trabalho

1. Recuperar roteiro, decisões atuais e arquivos existentes. Resolver instruções contraditórias pela versão mais recente, preservando o histórico fora da especificação vigente.
2. Propor roteiro filmável. Se o usuário pedir aprovação antes de gerar, entregar o roteiro e aguardar. Se já autorizou a produção, não criar nova confirmação obrigatória.
3. Criar as referências autonomamente com os meios autorizados. Fixar personagem, roupa, pele e cenário. Conferir antes de multiplicar clipes.
4. Planejar as janelas de fala e gerar uma guia de dublagem com texto e tempos. O roteiro deve caber em fala natural; a voz final será gravada pelo usuário sobre os vídeos gerados. A estratégia anterior de gerar TTS antes do vídeo passa a ser uma alternativa somente quando solicitada.
5. Gerar **uma cena por vez**, acompanhar o job, salvar, revisar e entregar a cena no chat antes de iniciar a próxima. A entrega intermediária não exige nova aprovação salvo pedido do usuário. Mudança completa de cenário pede outra geração; mudança de ângulo pode ocorrer dentro do clipe.
6. Entregar a guia/vídeo para o usuário gravar cada personagem em faixa separada. Quando os áudios chegarem, converter com Voice Changer no ElevenLabs para vozes autorizadas e estáveis por personagem. Preservar o offset e conferir palavras, pausas, duração e sincronismo; não supor que conversão garante lip sync.
7. Montar na ordem do roteiro. Ajustar as pausas à piada, preservar falas aprovadas e revisar os pontos de corte.
8. Entregar o que foi pedido: episódio, clipes, vídeo mudo, áudios individuais e/ou ZIP organizado. Nunca substituir arquivos aprovados silenciosamente.

## Integridade da produção

- Consultar modelos, parâmetros, vozes e preços reais antes de gastar. Não inventar IDs, créditos ou disponibilidade. A skill não fornece contas, créditos, MCPs ou acesso às APIs.
- Persistir intenção e job antes/depois da submissão. Em timeout, reconciliar o pedido existente; não reenviar às cegas. Mudanças de provedor, resolução ou escopo precisam estar cobertas pelo pedido.
- Não gerar mídia para testar autenticação. Não colocar credenciais no chat, nos prompts, nos manifests ou nos arquivos públicos.
- Corrigir apenas o trecho afetado. Se outros áudios foram aprovados, entregá-los novamente sem gastar para regenerá-los.
- Não afirmar análise frame a frame, escuta, reprodução contínua, fidelidade bíblica ou lip sync perfeito sem a respectiva verificação. Diferenciar inspeção por quadros, ASR, escuta e checagem técnica.
- Sem ferramentas de mídia disponíveis, concluir roteiro, direção, prompts e plano de execução; informar o que falta para gerar. Não apresentar instruções ou placeholders como arquivos prontos.
