# Modelo de prompt de cena

Preencher os campos com a cena autorizada. Não enviar o template vazio.

```text
STYLE: Original adult 2D sitcom animation. Clean bold outlines, simple expressive shapes,
flat colors, restrained cel shadows, natural human skin tones. Preserve the approved design.

REFERENCES: Explain each input image and its role. State whether it is a character,
environment, start frame or composition guide. Do not display reference-sheet grids.

CINEMATOGRAPHY: [aspect ratio], [duration]. At [time], [shot size, camera position,
height, axis, subject screen position]. At [time], [hard cut / motivated move].

CHARACTERS: [identity, wardrobe, proportions, expression, pose].
SCENERY: [geometry, light, props, door/table positions].
ACTION: [one principal action, gestures, comic reaction, chronological sequence].
DIALOGUE: [speaker and exact approved text, or no speech].
AUDIO: [voice reference if supported/authorized, accent per speaker, sound cues].
CONTINUITY: [start state, end state, reference assets, next shot connection].
CONSTRAINTS: [only constraints needed by this scene; no extra speech/characters,
no unintended style change; no generated UI text when it will be added in editing].
```

Se a voz final vier do ElevenLabs, registrar se o vídeo terá guia vocal, áudio nativo a substituir ou nenhuma fala. Não enviar áudio ao Higgsfield quando o escopo o proibir; nesse caso, planejar encaixe local ou ferramenta autorizada de lip sync.
