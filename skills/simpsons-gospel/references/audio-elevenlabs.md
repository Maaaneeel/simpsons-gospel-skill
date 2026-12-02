# Vozes — interpretação humana e ElevenLabs Voice Changer

## Fluxo vigente desde 02/12/2026

**Vídeos gerados → usuário grava acompanhando as cenas → ElevenLabs Voice Changer troca o timbre → conferência e montagem.** Este fluxo substitui o TTS como padrão das falas dos personagens. Não transformar a gravação em texto e sintetizar novamente: isso perde a atuação e pode mudar o timing.

O usuário interpreta o sotaque, emoção, velocidade, risadas e pausas desejadas. A conversão speech-to-speech busca conservar esses elementos enquanto muda a identidade vocal. Usar uma voz de destino autorizada por personagem, descoberta na conta, sem inventar IDs. Não é necessário clonar a voz do usuário para convertê-la em outra voz.

### Guia e gravação

1. Após revisar o vídeo, entregar texto e intervalos de fala por cena. Informar início e fim em relação ao clipe e à timeline; um clipe de 5s não implica 5s disponíveis para falar.
2. O usuário grava vendo o vídeo com fones, em ambiente quieto, sem captar a música/voz guia no microfone. Preferir uma faixa por personagem, mesmo quando contracena consigo próprio.
3. Receber WAV quando possível ou áudio limpo disponível. Preservar a gravação original. Não remover o silêncio inicial sem registrar o deslocamento temporal correspondente.
4. Identificar arquivo, personagem, tomada escolhida, tempo de entrada, texto e voz de destino. Se houver gravação única com vários personagens, segmentar e registrar offsets antes de converter.
5. Se a gravação ainda não existe, concluir guia e vídeo disponível e aguardar esse insumo; não inventar uma performance de substituição nem gastar com TTS sem pedido.

### Conversão e conferência

Consultar o modelo **de voice conversion**, não presumir que o modelo de TTS `eleven_v4` serve ao endpoint de conversão. Reconfirmar a documentação e os modelos compatíveis antes do envio. Registrar duração e cotação; conversão pode ser cobrada por duração, não pelo número de caracteres do roteiro.

Converter somente a tomada selecionada. Comparar gravação e saída: texto completo, ordem das palavras, entradas e finais, pausas da piada, sotaque, respirações e ruídos. Conferir também as consoantes mais visíveis contra a boca no vídeo. Descrever se houve escuta e reprodução sincronizada ou apenas medição/ASR.

A conversão não anima lábios e não corrige automaticamente uma gravação fora do tempo. Ajustar um deslocamento global quando resolver; se o desencaixe varia dentro da fala, regravar a interpretação ou usar sincronização labial autorizada. Não cortar palavras, aplicar aceleração grande ou dizer que está sincronizado porque a duração total coincide.

Entregar fonte e convertido separadamente quando solicitado, com nomes por cena/personagem e uma tabela de offsets. Gravações humanas ficam no projeto privado; nunca no GitHub público da skill. Áudio e conferência continuam fora do Higgsfield.

## Direção e escopo

Grave cada fala em arquivo separado. João: voz madura, sotaque nordestino marcado, cansaço teatral e reclamação divertida. Anjo: voz masculina cínica, provocadora, sotaque leve. Narrador: neutro. São decisões do piloto; em outro episódio defina uma ficha vocal por personagem.

Antes de gerar, classifique as falas em novas, corrigidas e aprovadas. “Os outros áudios estão bons” significa preservá-los. Ao entregar todas as falas, reúna as aprovadas com as novas e identifique quais foram regeneradas.

Use ElevenLabs diretamente por API, conector ou interface autorizada. Não use Higgsfield para gerar, trocar voz, subir amostras ou conferir áudio. Uma preferência de vídeo por Higgsfield não estende permissão ao áudio.

## Procedimento comum de acesso e persistência

1. Verifique conexão sem gerar mídia; descubra os modelos e vozes disponíveis na conta. Nunca invente `voice_id` nem publique IDs privados.
2. Reuse o ID do personagem quando já existir. O nome “Joel”, por exemplo, pode ser transcrição equivocada de “João”; esclarecer quando essa ambiguidade altera a escolha de voz.
3. Para preservar voz sintética do próprio projeto, uma clonagem autorizada pode usar amostras limpas do personagem. Não incluir outros falantes, música dominante ou silêncios longos. Respeitar verificação e limitações do provedor; não criar clones duplicados em um timeout.
4. Confirme texto, modelo, voz e direção; registre o pedido antes da chamada. Credencial somente no gerenciador de segredos ou variável de ambiente `ELEVENLABS_API_KEY`, nunca em arquivo público.
5. Converta uma tomada por fala autorizada e salve MP3 ou WAV conforme suporte do plano. Persistir request ID, caminho/hash da fonte e da saída, modelo, voz de destino, parâmetros e consumo reportado. Erro de rede após envio é resultado incerto, não permissão de duplicar cobrança.
6. Meça duração, confira texto por ASR quando disponível e escute quando o ambiente permitir. ASR não certifica sotaque, atuação, pronúncia exata ou ausência de artefatos.

## TTS: alternativa somente quando solicitada

As instruções abaixo documentam o método anterior e servem para narração ou falas que o usuário peça explicitamente para sintetizar a partir de texto. Não são aplicadas no lugar da gravação humana. No fluxo principal, a intenção expressiva deve estar na interpretação gravada.

Na produção de referência, `eleven_v4` aceitou tags de atuação. Reconfirmar suporte no catálogo/documentação ao usar outro modelo. Exemplos de intenção para a voz escolhida:

```text
[strong Northeastern Brazilian accent] [playfully complaining]
Ah, depois de tanta perseguição... o caba se acaba, meu irmão!

[slight Northeastern Brazilian accent] [mischievously]
Ei, mano, tu tá quieto demais, mano. Olha isso aqui!

[slight Northeastern Brazilian accent] [sarcastic]
E isso é só o começo.
```

Tags são experimentais; não garantem o resultado. Verificar se não foram lidas em voz alta. Usar poucas tags e pontuação intencional. Não acrescentar risadas, gritos e bordões a toda frase.

Configuração usada como referência, não padrão universal: estabilidade 0,45–0,65, similaridade 0,8–0,85, estilo 0,1–0,35 e velocidade 1,0–1,05. A combinação depende da voz e do modelo; não impor campos que a API não aceite.

## Pátmos e sincronização

Nome confirmado no episódio: **Pátmos**, com o “m”, tônica em “Pát”. Se o texto escrito correto não resolver, usar o mecanismo de pronúncia aceito pelo modelo e conferir o áudio. Uma transcrição “Pátimos” sugere presença do “m”, mas não prova a pronúncia pretendida.

Marcar primeiro a janela no vídeo e gravar acompanhando-a; medir fonte e conversão antes de montar. O áudio pode começar após a reação dos olhos; não cortar palavra para caber em cinco segundos. Trocar a trilha preserva o desenho, mas não gera novos movimentos labiais. Se o desencaixe for perceptível, usar sincronização autorizada ou revisar o clipe; não prometer lip sync perfeito apenas por alinhar começo e fim.

## Documentação oficial

- [Voice Changer: preservação de atuação, cadência e sotaque](https://elevenlabs.io/docs/eleven-creative/playground/voice-changer)
- [Modelos](https://elevenlabs.io/docs/api-reference/models/list)
- [Vozes e clonagem](https://elevenlabs.io/docs/api-reference/voices/ivc/create)
- [Gerar fala](https://elevenlabs.io/docs/api-reference/text-to-speech/convert)
- [Atuação, sotaques e pronúncia](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices)
