# agente-newpay

## Skill `videoaula`

Cria videoaulas narradas em português, com animação sincronizada à fala e voz clonada.

**Precisa de:** Claude Code, Python 3.10+, Google Chrome e uma conta Google. O Claude gera a voz sozinho no Colab, que é grátis; com a extensão [Claude in Chrome](https://claude.ai/chrome) ele usa o seu Chrome, e você só faz login no Google se for pedido.

1. Clone este repositório e abra a pasta no Claude Code.
2. A voz de referência já vem em `.claude/skills/videoaula/voz/voz.wav`, com a autorização da pessoa gravada. Para usar outra, substitua o arquivo.
3. Digite `/videoaula` e o tema. Exemplo: `/videoaula o que é um LLM?`

Para usar em qualquer pasta, copie `.claude/skills/videoaula` para `~/.claude/skills/`. No Mac, no Terminal: `mkdir -p ~/.claude/skills && cp -R ~/agente-newpay/.claude/skills/videoaula ~/.claude/skills/`

No Windows, se o clone falhar com "Filename too long", use `git clone -c core.longpaths=true <endereço>`.

Baseada na skill `video-lesson` de [ganeko-skills](https://github.com/YudiG12/ganeko-skills), de Yudi Ganeko (licença MIT, em `.claude/skills/videoaula/LICENSE-ganeko-skills`). A voz usa o [Chatterbox](https://github.com/resemble-ai/chatterbox).
