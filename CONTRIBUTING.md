# Como contribuir

O que mais ajuda é exemplo real. Abra uma issue com:

- **Sinal que falta:** o trecho com cara de IA, como você escreveria e um caso em que a mesma
  construção é normal.
- **Alarme falso:** o trecho bom que a skill quis mudar.

Tire nome, telefone e qualquer dado pessoal antes de colar.

## Pull request

1. Sinal novo entra em `referencias/catalogo.md` com "Antes", "Depois" e, quando houver uso
   legítimo, "Manter". Se já existe um parecido, melhore o que está lá.
2. O "Depois" não pode trazer fato que não estava no "Antes".
3. Mudou `scripts/conferir.py`? Inclua um teste que falha sem a mudança e rode:

   ```bash
   python -X utf8 -m unittest discover tests
   ```

4. O `SKILL.md` é lido inteiro a cada uso. Detalhe e exemplo vão para `referencias/`.
