---
name: videoaula
description: Cria uma videoaula narrada em português (animação sincronizada com a fala, voz clonada com autorização) sobre um tema, link, PDF ou texto. Use para "videoaula", "vídeo aula", "aula em vídeo", "explica em vídeo" ou "faz um vídeo sobre…", e para explicar em vídeo um sistema, app ou processo criado pela própria equipe.
---

Gera um vídeo que explica **um conceito** com uma cena animada contínua, sincronizada palavra por palavra com a narração. Funciona no Windows e no Mac, com Python 3.10+ e Google Chrome, sem ffmpeg. Tudo vai para `lessons/<slug>/`.

Nos comandos, `S` é a pasta desta skill. Rode com `python -X utf8 S/scripts/videoaula.py <etapa> lessons/<slug>`; no Mac e no Linux, use `python3` no lugar de `python`.

## Etapas

1. **Roteiro** → `script.json`, no formato de `exemplo/o-que-e-um-llm/script.json`.
   - Se o tema for vago, pesquise antes em 1 a 3 fontes primárias. Se a sigla for ambígua, pergunte.
   - Escreva para o ouvido: uma frase curta por linha. Cenário real → o que dá errado → exemplo concreto passo a passo → por quê → só então o nome → resumo em uma frase.
   - Cada linha tem `id` (letra do bloco + número: `a1`, `a2`, `b1`…) e `text`. `"concept": true` na linha que fecha um conceito cria uma pausa maior.
   - Cada linha deve ter menos de 190 caracteres. Números por extenso no `text`. Cerca de 2.500 caracteres dão 3 minutos.
   - `falar`: troca usada só na pronúncia (siglas e nomes estrangeiros). A ordem importa: termos maiores primeiro (`tokens` antes de `token`).
   - `num`: pares `[por extenso, em algarismos]`, para a conferência automática não reprovar números.
   - Mostre o roteiro ao usuário antes de gerar a voz: mudar depois obriga a refazer a narração.

2. **Voz** → rode `pacote`, que cria `narracao-entrada.zip`. **Você mesmo gera a voz no Colab**, pelo navegador; não passe essa tarefa ao usuário. Siga "Gerar a voz no Colab", abaixo. Sem Colab, `narrar` gera neste PC; sem placa de vídeo, conte uns 15 s de espera por segundo de áudio.

3. **Montar** → `montar lessons/<slug> <narracao-pronta.zip>` (com o arquivo que o Colab baixou, ou sem o zip se usou `narrar`; `montar` recusa narração de outro roteiro). Cria `audio.wav`, `words.json` e `data.js`. Trechos marcados com ATENÇÃO precisam ser ouvidos.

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

## Gerar a voz no Colab

Medido em dezembro de 2026: uns 7 a 11 minutos para 3 minutos de vídeo, metade disso instalando o programa.

1. **Peça uma vez, em uma mensagem só:** permissão para usar o Chrome do usuário (Claude in Chrome); se ele não tiver, use o navegador do aplicativo. Peça também o OK para enviar o roteiro e a gravação da voz ao Google Colab, se ainda não foi dado nesta conversa. Explique que o resto você faz sozinho.
2. Abra https://colab.research.google.com. Se pedir login, peça ao usuário para entrar na conta Google; nunca digite a senha.
3. Clique em **Fazer upload de notebook** e coloque `S/colab/gerar-narracao.ipynb` no campo de arquivo da janela (procure `type="file"`; não clique em "Procurar", que abre a janela do Windows). O notebook já pede GPU T4.
4. Abra o painel **Arquivos** (ícone de pasta, à esquerda) e coloque `narracao-entrada.zip` no campo de arquivo do painel. Feche o aviso de arquivos temporários com OK. O notebook usa esse arquivo e não espera o botão "Escolher arquivos".
5. Clique em **Executar tudo**. Se o Colab avisar que o notebook não é do Google, confira se é o `gerar-narracao.ipynb` que você enviou e clique em Executar mesmo assim. Se faltar GPU, mude em Ambiente de execução > Alterar o tipo > T4.
6. Acompanhe a saída da etapa 3 a cada 1 ou 2 minutos, até aparecer `PRONTO`. Nota abaixo de 0,96 é normal: o programa tenta de novo sozinho.
7. A etapa 4 baixa `narracao-pronta.zip`. No Chrome dele, o arquivo vai direto para Downloads. No navegador do aplicativo, abre a janela "Salvar como" do Windows: peça ao usuário para clicar em Salvar na pasta Downloads. Para saber quando chegou, procure em Downloads o `narracao-pronta*.zip` mais novo, criado depois que você começou e com `check.json` dentro.
8. Siga para `montar` sem perguntar nada. Se algo travar por mais de 5 minutos, tire um print, diga o que viu e proponha `narrar` como alternativa.

O usuário só faz login, se pedido, e o clique em Salvar, se aparecer. Não feche a aba do Colab antes de o arquivo chegar.

## Voz

`voz/voz.wav` é a gravação de referência e vem no repositório com a autorização da pessoa gravada. Se for trocada por outra voz, não envie a nova ao Git sem a autorização de quem foi gravado. Leia `voz/LEIA-ME.md`: use a voz só dentro do que a pessoa autorizou e avise no vídeo ou na página que a narração foi gerada por IA.
