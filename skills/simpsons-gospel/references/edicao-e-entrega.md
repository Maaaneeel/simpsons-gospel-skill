# Edição, revisão e entrega

## Montagem

Monte os clipes na ordem editorial; normalize dimensões e fps quando necessário, preservando proporção. Uma tela final 720p não transforma clipes gerados em 480p em geração nativa 720p. Não esticar pessoas para preencher o quadro.

Use cortes secos nos diálogos e na reação. Faça transições apenas quando a ação pedir: deslize vertical para feed, corte de detalhe para o celular, mudança abrupta de som junto ao close dos olhos. Ajuste silêncio pela função da piada; uma pausa curta útil é melhor que cortar toda respiração.

## Feed de celular

Gere as visões como cenas limpas e componha a interface em editor ou código. Isso mantém letras e ícones nítidos. Componentes possíveis: aba “Para você”, perfil fictício, curtida, comentário, salvar, compartilhar, legenda curta, linha de som e navegação inferior.

O aparelho aparece na cena anterior; o zoom motivado leva ao feed em tela cheia. Faça deslizes curtos entre conteúdos, em vez de manter um mosaico inteiro. Preserve áreas de leitura e não tape a ação principal. Use contas e métricas fictícias no contexto da piada, sem insinuar postagem real.

Para anciãos, cavaleiros e cidade, verificar que não sobraram faixas da prancha de referência. Não usar a interface para esconder defeitos que comprometem a narrativa.

## Ferramentas

- FFmpeg: cortes, áudio, composição, normalização, concatenação e exportação mudo.
- Remotion/Hyperframes: interfaces e animações determinísticas quando houver runtime disponível e isso ajudar a tarefa; não são provedores de geração de personagens.
- CapCut: montar em timeline quando solicitado e com integração realmente disponível. Um MP4 final não equivale a um projeto editável do CapCut. Não alegar importação ou montagem no app sem confirmação.
- Upscaler: etapa opcional autorizada; não necessária por padrão.

## Revisão verificável

Verificar duração por stream, orientação, áudio presente/ausente, cortes de fala, pele, roupa, personagens, estilo e ponto de retorno ao rosto. Verificar gags visuais na mídia efetiva. Fazer pranchas de começo/meio/fim e das transições; reprodução contínua e escuta são verificações adicionais distintas.

Se o usuário pedir frame a frame, só descrever a cobertura como completa quando todos os frames tiverem sido efetivamente inspecionados. Amostragem por segundo deve ser chamada de amostragem.

## Arquivos separados

Exemplo de entrega:

```text
episodio-final.mp4
episodio-sem-audio.mp4
audios/
  01-narrador-localizacao.mp3
  02-joao-perseguicao.mp3
  03-joao-cafezinho.mp3
  04-anjo-olha-isso.mp3
  05-joao-vou-escrever.mp3
  06-anjo-so-o-comeco.mp3
  07-joao-sossego-curto.mp3
```

Áudios individuais de TTS não contêm necessariamente ambiente e efeitos da versão completa. Se o pedido exigir reconstruir a mixagem, entregar também as trilhas disponíveis e explicar quais efeitos estão incorporados. Não prometer stems extraídos perfeitamente de uma mixagem única.

Utilitário local, Python 3.10+ e FFmpeg/ffprobe:

```bash
python3 scripts/media.py silent --input episodio-final.mp4 --output episodio-sem-audio.mp4
python3 scripts/media.py probe episodio-sem-audio.mp4
python3 scripts/media.py pack --output entrega.zip episodio-sem-audio.mp4 audios/02-joao-perseguicao.mp3
```

Executar a partir da pasta da skill ou usar o caminho absoluto do script. `silent` copia o stream de vídeo e valida a ausência de áudio. `pack` aceita somente arquivos explícitos, detecta nomes repetidos e não percorre pastas do projeto. Não sobrescreve um destino existente. O ZIP não concede autorização para publicar os arquivos.
