# humanizer-ptbr

![Um parágrafo com cara de IA todo riscado; sobra só a frase "a entrega foi adiada para 12/03", marcada em amarelo](assets/capa.png)

[![testes](https://github.com/guilhermevargas51/humanizer-ptbr/actions/workflows/testes.yml/badge.svg)](https://github.com/guilhermevargas51/humanizer-ptbr/actions/workflows/testes.yml)
[![licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green.svg)](LICENSE)

Skill para o Claude Code que tira a cara de IA de textos em português do Brasil sem mudar o
que o texto diz. Serve para e-mail, ofício, recurso, WhatsApp, post, roteiro, legenda, livro
e documentação.

*English: a Claude Code skill that removes AI writing patterns from Brazilian Portuguese text
without changing what it says. For English text, see
[blader/humanizer](https://github.com/blader/humanizer).*

**Antes**

> Ótima pergunta! Vale ressaltar que a entrega foi adiada para 12/03, garantindo mais
> qualidade. Não é apenas um atraso, é um compromisso com você.

**Depois**

> A entrega foi adiada para 12/03.

## O que ela faz

- Reconhece 35 sinais de texto de IA, cada um com exemplo de antes e depois. A maioria
  traz também o caso em que o "sinal" é uso normal e deve ficar.
- Cobre problemas do português: tradução literal do inglês, português de Portugal no meio do
  texto, gerúndio vazio, conector de redação do ENEM.
- Ajusta o tom ao gênero. Ofício continua formal, conversa continua conversa.
- Tem modo oficial para ofício e e-mail de órgão público, com base no Manual de Redação da
  Presidência da República.
- Copia o jeito de quem escreve, se você mandar uma amostra.
- Confere o resultado com um script que barra citação ou número diferente do original.

## Instalar

macOS, Linux ou Git Bash:

```bash
git clone https://github.com/guilhermevargas51/humanizer-ptbr ~/.claude/skills/humanizer
```

PowerShell:

```powershell
git clone https://github.com/guilhermevargas51/humanizer-ptbr "$HOME\.claude\skills\humanizer"
```

Se já existir uma pasta `humanizer` ali, mova a antiga antes. O script de conferência pede
Python 3 e não instala mais nada. Para atualizar, rode `git pull` dentro da pasta.

## Usar

```
/humanizer

[cole o texto]
```

Ou peça na conversa: "humaniza esse e-mail", "isso tem cara de IA?", "escreve no meu jeito,
segue uma amostra".

Para conferir um texto à mão:

```bash
python -X utf8 scripts/conferir.py novo.txt --original antigo.txt
```

Em ofício ou e-mail de órgão público, acrescente `--oficial`. O script passa a bloquear gíria,
emoji, exclamação e abreviação de conversa.

```
BLOQUEIO  sobra de chatbot: Ótima pergunta!
BLOQUEIO  citação alterada ou ausente: O prazo é de 30 dias.
BLOQUEIO  número sumiu: 12, 30
BLOQUEIO  número que não estava no original: 40
OLHAR     não apenas X, mas Y (1x): Não apenas subiu, mas
4 bloqueio(s), 1 para olhar
```

## Limites

- O script acha palavras, números e citações. Ritmo, moral no fim e frase genérica dependem
  da leitura do modelo.
- Ele compara números escritos com algarismos. "30" que vira "trinta" aparece como número que
  sumiu, e quem decide é você.
- O objetivo é um texto bom para quem lê. Passar em detector de IA não é meta.
- Texto em inglês: use [blader/humanizer](https://github.com/blader/humanizer).

## O que tem aqui

| Arquivo | Conteúdo |
|---|---|
| `SKILL.md` | as regras que o Claude carrega |
| `referencias/catalogo.md` | os 35 sinais com exemplos |
| `referencias/formatos.md` | tom por formato e espaço para os seus perfis |
| `scripts/conferir.py` | o conferidor |
| `tests/` | testes do conferidor |

## Créditos

Parte do trabalho de Siqi Chen em [blader/humanizer](https://github.com/blader/humanizer) e de
Gabriel Freitas em [freitasbtw/brazilian-humanizer](https://github.com/freitasbtw/brazilian-humanizer),
os dois com licença MIT, e do guia
[Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), da Wikipédia.

## Contribuir

Achou um sinal que falta ou um exemplo ruim? Abra uma
[issue](https://github.com/guilhermevargas51/humanizer-ptbr/issues/new/choose) com o trecho. O
[guia](CONTRIBUTING.md) é curto, e as mudanças ficam no [histórico](CHANGELOG.md).

Licença [MIT](LICENSE).
