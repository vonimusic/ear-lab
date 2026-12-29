# Ear Lab

[English](README.md) · **Português**

**Treino diário de ouvido para DJs e produtores.** Vinte e cinco minutos por dia entre altura das notas, harmonia, espectro de frequências, decisões de mixagem e **mixagem harmônica na roda de Camelot**, com perguntas novas toda manhã, cinco níveis adaptativos por habilidade e uma aula visual curta antes de cada bloco.

**Experimente:** https://ear-lab.ear-lab.workers.dev/ (instala como app no celular e no computador e funciona offline).

O app tem português e inglês, com a troca de idioma no topo da tela. Ele detecta o idioma do seu aparelho e abre já no certo.

A maioria dos apps de treino de ouvido para em intervalos e acordes, e foi feita para quem estuda música clássica ou no conservatório. DJ precisa de mais: ouvir se duas faixas vão bater antes de emendar, saber qual movimento na roda de Camelot sobe a energia e qual atrita, diferenciar um boost em 250 Hz de um em 500 Hz numa mix de pista. O Ear Lab treina isso junto com a teoria, na mesma sessão diária.

## O que uma sessão treina

| Bloco | Minutos | O que você aprende a ouvir |
|---|---|---|
| Graus da escala | 4 | A função de uma nota no tom depois de uma cadência I–IV–V–I: 1-3-5, depois pentatônica, escala completa, notas emprestadas e cromáticas |
| Intervalos | 4 | De 3M / 5J / 8J até os 12, descendentes, harmônicos e compostos |
| Qualidade do acorde | 4 | De maior e menor até acordes com 13ª e dominantes alterados, em inversões, posições abertas e quatro timbres |
| Faixas de frequência | 6 | Descobrir a oitava com boost ou corte num **gráfico de EQ interativo**, de 3 bandas a +15 dB até 10 bandas a ±6 dB |
| Mixagem harmônica | 3 | **Movimentos na roda de Camelot** entre dois loops: mesmo tom, ±1, tom relativo (A↔B), diagonal, saltos de energia +2 / +7 e choques |
| Exercício de estúdio | 4 | Muda conforme o dia da semana: equilíbrio de volume (até 0,5 dB), posição no panorâmico (pan), compressão, saturação, afinação fina (até 5 cents), tempo de decaimento do reverb e, no domingo, um misto de tudo |

Todo som é sintetizado no navegador com a Web Audio API: voicings de acordes, um groove a 120 bpm, uma cama de teclas, loops de Camelot com cinco ideias de arranjo diferentes, reverbs de convolução e um compressor. As perguntas são geradas a partir da data, então todo mundo recebe um conjunto novo por dia e não precisa baixar nada.

## Como ele ensina

- **Uma aula visual antes de cada bloco.** Três ou quatro passos curtos ensinam o que o nível quer mostrar, cada um com um som e um desenho que acompanha. Depois, cada opção de resposta aparece como exemplo tocável (as opções novas vêm marcadas). Quando você já viu a aula daquele nível, o bloco abre com um lembrete de uma tela.
- **Feedback que explica.** Se você errar um grau da escala, o app mostra as duas notas, o intervalo entre elas e para onde cada uma quer resolver, com os botões "certa sobre o acorde I" e "a sua sobre o acorde I". Se errar um acorde, mostra as duas cifras, a posição e qual nota do acorde muda. Se errar na roda de Camelot, mostra as escalas dos dois tons, quantas notas elas têm em comum e por que o movimento combina ou atrita.
- **Aula de revisão quando você não bate a meta.** Um bloco abaixo da nota de subida de nível termina com as suas confusões mais frequentes lado a lado, cada uma tocável sozinha ou uma logo após a outra.
- **Níveis adaptativos.** Nos níveis 1 e 2, você sobe com 75%. A partir do nível 3, com 80% (10 de 12, 8 de 10). Os degraus entre níveis seguem a pesquisa pedagógica em `docs/pedagogy/`: uma ou duas novidades por nível. Abaixo de 50% (40% no nível 2), você volta um nível.
- **Progresso.** Uma sequência de dias seguidos, um calendário de prática de 8 semanas, níveis e acerto dos últimos 14 dias por habilidade e as suas confusões mais comuns por dia.

## Rodando localmente

Sem etapa de build e sem dependências. Sirva a pasta `app/` por HTTP:

```powershell
cd app
py -m http.server 8765 --bind 127.0.0.1
```

Abra http://127.0.0.1:8765/. Ou abra o `ear_lab.html` direto: é o mesmo app em um arquivo só.

## Estrutura do projeto

```
ear_lab.html       the whole app as one self-contained page (source of truth)
build_app.py       turns ear_lab.html into the installable app in app/
app/               the PWA: index.html (generated), manifest, service worker, icons, self-hosted fonts
wrangler.jsonc     Cloudflare static hosting for app/
DEVELOPING.md      run, build, deploy and ship-an-update steps
CLAUDE.md          how the project is developed with Claude Code (overseer + specialist agents)
.claude/agents/    the designer, pedagogy and sample-curator agents
brand/             VONI logo reference files (not MIT, all rights reserved; see brand/LICENSE.md)
docs/design/       design direction (DESIGN.md), the welcome prototype and screenshots
```

## Roadmap

- Material de áudio real junto com a síntese (vocais, mixes completas, loops no estilo de DJ), escolhido e liberado para uso.
- Mixagem harmônica com faixas completas: emendar duas mixes reais e julgar o movimento de tom de ouvido.
- Exercícios de beatmatching e fraseado (deriva de andamento, limites de frase, pontos de cue).
- Sincronização do progresso entre dispositivos no app instalado.
- Versões para as lojas (Android, Windows, iOS) a partir do mesmo código.

## Como é feito

O Ear Lab é desenvolvido com o [Claude Code](https://claude.com/claude-code). A sessão principal atua como supervisora e trabalha com três agentes especialistas definidos em `.claude/agents/`: um **designer** (interface, layout e acessibilidade), um **revisor de pedagogia** (mantém lições e feedback claros, corretos e no ritmo certo) e um **curador de samples** (procura e libera áudio real para exercícios futuros). Veja o `CLAUDE.md`.

## Licença

Código: [MIT](LICENSE). A fonte em `app/fonts/` (Sora) está sob a SIL Open Font License 1.1; veja `app/fonts/OFL.txt`. O nome e o logo da VONI (`brand/`, e a cópia desenhada direto na tela de boas-vindas) são marcas registradas, todos os direitos reservados, e não estão cobertos pela licença MIT; veja `brand/LICENSE.md`.
