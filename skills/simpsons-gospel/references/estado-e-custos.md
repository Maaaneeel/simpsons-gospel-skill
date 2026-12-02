# Estado, custo e revisões

Use um diretório por episódio. A especificação vigente contém somente decisões atuais; versões antigas ficam arquivadas. Um elogio geral não aprova automaticamente cada componente como padrão para a série.

Registro mínimo por cena:

- ID estável, tempo inicial/final, duração alvo e duração real;
- texto, câmera, cenário, personagens, voz e referência;
- gravação humana, tomada escolhida, voz de destino, offsets e durações da fonte/saída na conversão speech-to-speech;
- modelo/provedor/resolução/proporção, prompt e parâmetros;
- cotação datada e unidade: créditos, caracteres ou moeda;
- status: planned, quoted, submitting, pending, completed, failed ou submission_unknown;
- job/request ID, caminhos locais e revisão realizada;
- quais componentes foram aprovados e quais estão em teste.

IDs e URLs de produção ficam no estado privado, não no pacote público da skill. No modelo de episódio, campos `null` indicam dados ainda não obtidos, nunca um ID inventado.

## Custos

Contabilizar imagens, clipes, regenerações, conversão de voz, TTS quando solicitado, eventual clone, sincronização e upscale separadamente. Voice Changer pode cobrar pela duração da tomada; consultar a tabela do canal/API escolhido. Cotação não é débito comprovado. Falha não significa cobrança zero nem estorno automático. Não somar créditos de Higgsfield a caracteres de ElevenLabs como se fossem a mesma unidade.

Para estimar um mês:

```text
clipes_base = arredondar_para_cima(duracao_episodio / duracao_clipe)
custo_video = soma das cotações dos clipes necessários
custo_episodio = vídeo + imagens + áudio + edição paga + revisões previstas
custo_mes = episodios_no_mes × custo_episodio
```

Mostrar premissas, margem de tentativas e aproveitamento de referências. Em reais, obter câmbio datado e explicar se é conversão aproximada ou cobrança efetiva; não ignorar plano, impostos ou diferença entre franquia e créditos avulsos. A preferência histórica por um modelo não é ranking atual de preço.

## Retomada segura

Leia o estado antes de gerar. Reuse arquivos concluídos. Salve intenção antes do envio e resposta logo após. Se o processo morrer depois de `submitting`, consulte histórico/job antes de tentar de novo. Não interpretar falta de arquivo local como falta de geração remota.

Uma correção de texto invalida aquele áudio e o encaixe dependente. Uma correção de desenho não invalida automaticamente vozes aprovadas. Mudanças de âncoras podem exigir outros clipes; explique a dependência antes de ampliar o custo além do autorizado.

## Exemplo de decisão consolidada

“João nordestino forte; anjo nordestino leve e cínico; narrador neutro. A orientação anterior de anjo totalmente neutro foi substituída. Falas aprovadas ficam preservadas. Áudio somente ElevenLabs, inclusive conferência.”

Não acumule essa decisão ao lado da antiga como se ambas fossem vigentes.
