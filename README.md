# Simpsons Gospel · skill para Claude e GPT

Um processo reutilizável para criar **comédias bíblicas curtas em desenho 2D**: roteiro, câmera, referências, clipes, vozes, edição e entrega organizada. Desenvolvido a partir de pilotos de Balaão, Jonas e João em Pátmos.

Personagens próprios, pele natural, contornos limpos, sombras discretas e humor de situação. “Simpsons Gospel” é o nome deste projeto independente, sem afiliação às franquias citadas como referências de linguagem.

## Baixar

- [Skill pronta em ZIP](https://github.com/Maaaneeel/simpsons-gospel-skill/releases/latest/download/simpsons-gospel.zip)
- [Manual completo para conhecimento de GPT](https://github.com/Maaaneeel/simpsons-gospel-skill/releases/latest/download/simpsons-gospel-gpt-knowledge.md)
- [Instruções para GPT personalizado](adapters/gpt-instructions.md)
- [Entrada principal da skill](skills/simpsons-gospel/SKILL.md)

## O que ela faz

| Etapa | Resultado |
| --- | --- |
| Roteiro | Falas, ações, câmera, duração e função cômica de cada cena |
| Referências | Identidade consistente de personagens e composições por cenário |
| Vídeo | Geração sequencial, revisão e entrega de cada clipe antes do próximo |
| Áudio | Você grava sobre o vídeo; ElevenLabs Voice Changer troca a voz, conservando a interpretação |
| Edição | Cortes, timing, feed de celular legível e encaixe das falas |
| Entrega | Vídeo final, vídeo mudo, áudios separados e ZIP quando solicitado |
| Thumbnails | Capa expressiva com referência visual aprovada, texto grande e composição legível no celular |

## Estilo aprovado de capa

![ERA SÓ UM CAFÉ — referência de estilo aprovada](skills/simpsons-gospel/assets/joao-thumb-aprovada.png)

Referência aprovada em 02/12/2026: close exagerado, objeto narrativo em destaque, fundo roxo, luz dourada, acento ciano e letras brancas/amarelas com contorno preto. A imagem está incluída no ZIP. Para um GPT com arquivos de conhecimento, anexe também esta imagem ao manual para fornecer referência visual. [Direção completa de thumbnails](skills/simpsons-gospel/references/thumbnails.md).

Preferência do fluxo: Seedance 2.0 Mini/480p para vídeo quando autorizado; ElevenLabs para áudio. Modelos e preços são consultados a cada produção. As falas **não passam pelo Higgsfield**, nem para conferência. Não há credenciais, IDs de voz, amostras vocais ou vídeos privados neste repositório.

**Dublagem atualizada em 02/12/2026:** vídeos primeiro, interpretação humana acompanhando as cenas, conversão speech-to-speech e revisão do sincronismo. TTS fica como alternativa solicitada, não substituto da performance. A troca de voz não anima a boca nem garante lip sync perfeito.

## Claude

**Claude.ai / Cowork:** baixe o ZIP e importe em **Customize → Skills**, onde a função estiver disponível. O pacote contém `simpsons-gospel/SKILL.md` e seus recursos. [Guia oficial](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

**Claude Code:** copie `skills/simpsons-gospel` para `~/.claude/skills/simpsons-gospel` (pessoal) ou `.claude/skills/simpsons-gospel` (projeto). Use `/simpsons-gospel`. [Documentação oficial](https://code.claude.com/docs/en/skills).

## GPT / Codex / ChatGPT

**Codex:** copie a pasta para `.agents/skills/simpsons-gospel` no projeto ou `~/.agents/skills/simpsons-gospel`. Use `$simpsons-gospel`. Em instalações com o `skill-installer`, também é possível pedir a instalação deste repositório, caminho `skills/simpsons-gospel`; o instalador escolhe seu diretório suportado. [Documentação oficial](https://learn.chatgpt.com/docs/build-skills).

**ChatGPT com Skills:** use a opção de importar skill da sua conta, quando disponível, com o ZIP. Disponibilidade e ferramentas dependem do workspace.

**GPT personalizado existente ou criação disponível:** cole [gpt-instructions.md](adapters/gpt-instructions.md) no campo de instruções e adicione o manual `simpsons-gospel-gpt-knowledge.md` aos arquivos de conhecimento. O manual é material de referência, não uma instalação de MCP. [Configuração oficial de GPTs](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts).

Um GPT de texto pode escrever roteiros e prompts com este pacote. Para gerar mídia, precisa de conectores/ações autorizados. A skill não instala ferramentas, compra créditos nem transforma o conhecimento do GPT em acesso à API. O adaptador não inclui uma Action pronta de geração.

## Exemplo de uso

```text
Use Simpsons Gospel para criar um roteiro de 35 segundos sobre João em Pátmos.
Descreva a câmera em cada cena. João bem nordestino; anjo cínico com sotaque leve.
Primeiro me mande o roteiro para aprovar. Não gere mídia ainda.
```

Depois da aprovação: “Gere as referências e produza cena a cena, entregando cada resultado.” Para áudio: “Refaça só estas falas no ElevenLabs e entregue todas separadas, preservando as aprovadas.”

## Ferramentas locais e verificação

Python 3.10+; FFmpeg e ffprobe para exportar vídeo. O roteiro não exige dependências. A geração depende de contas externas. O utilitário local não acessa rede nem gasta créditos.

```bash
python3 skills/simpsons-gospel/scripts/media.py silent --input final.mp4 --output sem-audio.mp4
python3 skills/simpsons-gospel/scripts/media.py pack --output entrega.zip sem-audio.mp4 fala.mp3
python3 -m unittest discover -s tests -v
python3 tools/build_release.py
```

Os testes usam mídia sintética, verificam exportação realmente sem áudio, preservação do stream de vídeo e organização segura do ZIP. O pacote foi validado estruturalmente; isso não substitui uma avaliação de comportamento no Claude/GPT de destino nem garante sotaque ou consistência visual.

## Conteúdo e licença

O exemplo de João distingue relato bíblico de adaptação cômica. O pacote inclui o método e um roteiro demonstrativo; cada produção fornece ou gera suas próprias imagens e vozes.

Instruções e scripts sob [licença MIT](LICENSE). Modelos, serviços, marcas e mídia gerada têm suas próprias condições. Não há autorização para redistribuir vozes de terceiros implícita nesta skill.
