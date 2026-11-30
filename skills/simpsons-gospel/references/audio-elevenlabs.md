# Vozes — ElevenLabs direto

## Direção e escopo

Grave cada fala em arquivo separado. João: voz madura, sotaque nordestino marcado, cansaço teatral e reclamação divertida. Anjo: voz masculina cínica, provocadora, sotaque leve. Narrador: neutro. São decisões do piloto; em outro episódio defina uma ficha vocal por personagem.

Antes de gerar, classifique as falas em novas, corrigidas e aprovadas. “Os outros áudios estão bons” significa preservá-los. Ao entregar todas as falas, reúna as aprovadas com as novas e identifique quais foram regeneradas.

Use ElevenLabs diretamente por API, conector ou interface autorizada. Não use Higgsfield para gerar, trocar voz, subir amostras ou conferir áudio. Uma preferência de vídeo por Higgsfield não estende permissão ao áudio.

## Procedimento

1. Verifique conexão sem gerar mídia; descubra os modelos e vozes disponíveis na conta. Nunca invente `voice_id` nem publique IDs privados.
2. Reuse o ID do personagem quando já existir. O nome “Joel”, por exemplo, pode ser transcrição equivocada de “João”; esclarecer quando essa ambiguidade altera a escolha de voz.
3. Para preservar voz sintética do próprio projeto, uma clonagem autorizada pode usar amostras limpas do personagem. Não incluir outros falantes, música dominante ou silêncios longos. Respeitar verificação e limitações do provedor; não criar clones duplicados em um timeout.
4. Confirme texto, modelo, voz e direção; registre o pedido antes da chamada. Credencial somente no gerenciador de segredos ou variável de ambiente `ELEVENLABS_API_KEY`, nunca em arquivo público.
5. Gere uma versão por fala autorizada e salve MP3 ou WAV conforme suporte do plano. Persistir request ID, caminho, hash, modelo, parâmetros e consumo reportado. Erro de rede após envio é resultado incerto, não permissão de duplicar cobrança.
6. Meça duração, confira texto por ASR quando disponível e escute quando o ambiente permitir. ASR não certifica sotaque, atuação, pronúncia exata ou ausência de artefatos.

## Direção expressiva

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

Medir primeiro, encaixar depois. O áudio pode começar após a reação dos olhos; não cortar palavra para caber em cinco segundos. Trocar a trilha preserva o desenho, mas não gera novos movimentos labiais. Se o desencaixe for perceptível, usar sincronização autorizada ou revisar o clipe; não prometer lip sync perfeito apenas por alinhar começo e fim.

## Documentação oficial

- [Modelos](https://elevenlabs.io/docs/api-reference/models/list)
- [Vozes e clonagem](https://elevenlabs.io/docs/api-reference/voices/ivc/create)
- [Gerar fala](https://elevenlabs.io/docs/api-reference/text-to-speech/convert)
- [Atuação, sotaques e pronúncia](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices)
