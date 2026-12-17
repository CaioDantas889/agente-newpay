---
name: videoaula
description: Cria uma videoaula narrada em português (animação sincronizada com a fala, voz clonada com autorização) sobre um tema, link, PDF ou texto. Use para "videoaula", "vídeo aula", "aula em vídeo", "explica em vídeo" ou "faz um vídeo sobre…", e para explicar em vídeo um sistema, app ou processo criado pela própria equipe.
---

Gera um vídeo que explica **um conceito** com uma cena animada contínua, sincronizada palavra por palavra com a narração. Funciona no Windows, com Python 3.10+ e Google Chrome, sem ffmpeg. Tudo vai para `lessons/<slug>/`.

Nos comandos, `S` é a pasta desta skill. Rode com `python -X utf8 S/scripts/videoaula.py <etapa> lessons/<slug>`.

## Etapas

1. **Roteiro** → `script.json`, no formato de `exemplo/o-que-e-um-llm/script.json`.
   - Se o tema for vago, pesquise antes em 1 a 3 fontes primárias. Se a sigla for ambígua, pergunte.
   - Escreva para o ouvido: uma frase curta por linha. Cenário real → o que dá errado → exemplo concreto passo a passo → por quê → só então o nome → resumo em uma frase.
   - Cada linha tem `id` (letra do bloco + número: `a1`, `a2`, `b1`…) e `text`. `"concept": true` na linha que fecha um conceito cria uma pausa maior.
   - Cada linha deve ter menos de 190 caracteres. Números por extenso no `text`. Cerca de 2.500 caracteres dão 3 minutos.
   - `falar`: troca usada só na pronúncia (siglas e nomes estrangeiros). A ordem importa: termos maiores primeiro (`tokens` antes de `token`).
   - `num`: pares `[por extenso, em algarismos]`, para a conferência automática não reprovar números.
   - Mostre o roteiro ao usuário antes de gerar a voz: mudar depois obriga a refazer a narração.

2. **Voz** → `pacote` cria `narracao-entrada.zip`. O usuário então, no navegador dele:
   1. abre https://colab.research.google.com e envia `colab/gerar-narracao.ipynb` (Arquivo > Fazer upload de notebook);
   2. confere a GPU T4 e clica em Executar tudo;
   3. envia o `narracao-entrada.zip` quando for pedido e recebe o `narracao-pronta.zip`.

   Login e envio do arquivo são feitos pelo usuário. Medido uma vez, para 3 minutos de vídeo: cerca de 11 minutos no total.
   Sem Colab, `narrar` gera neste PC; sem placa de vídeo, conte uns 15 s de espera por segundo de áudio.

3. **Montar** → `montar lessons/<slug> <narracao-pronta.zip>` (sem o zip, se usou `narrar`). Cria `audio.wav`, `words.json` e `data.js`. Trechos marcados com ATENÇÃO precisam ser ouvidos.

4. **Cena** → `cena.js`. Leia antes o `exemplo/o-que-e-um-llm/cena.js` inteiro e as funções de `modelo/motor.html`.
   - Defina `function scene(t)` (limpa a tela e desenha o instante `t`, em 1920x1080) e `const CAPA=()=>tempo` para a capa.
   - A cena precisa depender só de `t`: nada de `Math.random()` nem estado entre quadros.
   - Todo tempo vem da fala: `w('b3','palavra',n)` é quando a palavra é dita (n = ocorrência, a partir de 0) e `s('b3')` é o início da linha. Nunca use segundos fixos.
   - Peças: `T` (texto), `box`, `wire` (setas com sinais), `icon` (nomes em `IC`), `rect`, `tr` (move um valor), `on` (aparece/some), `env` (destaque breve).
   - Uma cena contínua: os objetos se movem e se transformam. Fundo preto, pouco texto, sem repetir a narração na tela.

5. **Revisar** → `quadros` cria folhas em `revisao/`. Olhe todas: sobreposição, texto cortado, tela vazia, imagem fora da fala. Corrija e repita.

6. **Gravar** → `gravar` cria `video.mp4` e `poster.jpg`, em tempo real, e testa a sincronia. Não feche a tampa nem use o PC para tarefas pesadas durante a gravação.

7. **Página** → escreva `page.json` como no exemplo (resumo, capítulos, conceitos, 3 perguntas). Cada `at` é um trecho exato da narração. Depois rode `pagina`, que cria `video.html`.

Ao entregar, diga que você não ouviu o áudio e peça ao usuário para conferir a pronúncia de siglas e nomes.

## Explicar um sistema da equipe

O mesmo fluxo, com estas diferenças:

1. **Entender antes de escrever.** Leia o código, o README e os documentos do sistema, ou use o que o usuário contar. Cada afirmação do roteiro precisa vir daí ou do usuário; o que não der para confirmar, pergunte. Nunca invente função, número ou resultado.
2. **Perguntar o que falta**, de uma vez: para quem é o vídeo (cliente, equipe nova, diretoria), o que a pessoa deve saber fazer ou entender no fim, e quais telas mostrar.
3. **Roteiro:** o problema de antes → uma pessoa usando o sistema num caso concreto, passo a passo → o que acontece por trás, só no nível do público → o que muda no dia a dia → resumo. Um fluxo por vídeo; sistema grande vira uma série curta.
4. **Telas reais:** salve as capturas em `lessons/<slug>/imagens/` e use `foto(t,'tela.png',x,y,largura,de,ate,{zoom:[[tempo,x,y,largura]],marca:[[de,ate,x,y,larg,alt]]})`, com posições em frações de 0 a 1 da imagem. Aproxime no detalhe quando a narração falar dele.
5. **Sigilo:** use dados fictícios nas telas. Antes de gravar, confira cada imagem e o roteiro: nada de senhas, chaves, dados de clientes ou endereços internos. O roteiro vai para o Google quando a voz é gerada no Colab; se for confidencial, pergunte antes ou use `narrar`.
6. **Validar** o roteiro com quem conhece o sistema antes de gerar a voz.

## Voz

`voz/voz.wav` é a gravação de referência e vem no repositório com a autorização da pessoa gravada. Se for trocada por outra voz, não envie a nova ao Git sem a autorização de quem foi gravado. Leia `voz/LEIA-ME.md`: use a voz só dentro do que a pessoa autorizou e avise no vídeo ou na página que a narração foi gerada por IA.
