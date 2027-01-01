"""Confere um texto humanizado. Só lê, nunca altera.

Uso: python -X utf8 conferir.py novo.txt [--original antigo.txt]
BLOQUEIO (sai com 1): citação ou número diferente do original, caractere invisível, sobra de chatbot.
OLHAR: sinal achado por palavra; quem decide é a leitura.
"""
import re
import sys
from collections import Counter
from pathlib import Path

INVISIVEIS = {"\u200b": "espaço de largura zero", "\u200c": "ZWNJ", "\u2060": "word joiner",
              "\ufeff": "BOM no meio do texto", "\u00ad": "hífen oculto"}
SOBRA = r"\[cite:[^\]]*\]|turn\d+search\d+|oaicite|como (?:um )?modelo de linguagem|[óo]tima pergunta!|" \
        r"espero ter ajudado|voc[êe] tem toda (?:a )?raz[ãa]o!"
# Só com --oficial: não cabe em ofício nem em e-mail de órgão público.
INFORMAL = (r"\b(?:pra|pras|pro|pros|tá|tô|né|vc|vcs|pq|blz|obg|oi|olá|você|vocês|a gente|só que|"
            r"beleza|valeu|galera|abraços?|beijos?|beijão|kkk+|rs(?:rs)*)\b|\batt\b\.?|[\U0001F300-\U0001FAFF\u2600-\u27BF]|!")
FORMULA = (r"venho por meio dest[ea]|cumpre-me informar|tenho a honra|tenho o prazer|elevada estima|"
           r"dign[íi]ssim[oa]|ilustr[íi]ssim[oa]|\bilm[oa]\b")

OLHAR = [
    ("não apenas X, mas Y", r"\bn[ãa]o (?:é |se trata )?(?:apenas|só|somente)\b[^.!?\n]{0,120}?(?:\bmas\b|, é\b|\. É\b)", 1),
    ("aquecimento", r"\b(?:vale (?:ressaltar|destacar|lembrar)|é importante (?:destacar|ressaltar|notar)|cabe (?:notar|ressaltar)|vamos mergulhar|temos o prazer de)\b", 1),
    ("profundidade fingida", r"\b(?:em sua essência|o que realmente importa|no fim das contas|pense nisso|a verdadeira moeda)\b", 1),
    ("pergunta de palco", r"\b(?:o resultado|sabe o melhor|quer saber o segredo|e agora)\?", 1),
    ("autoridade sem nome", r"\b(?:especialistas (?:afirmam|dizem|apontam)|estudos (?:mostram|indicam|apontam))\b", 1),
    ("gerúndio vazio no fim", r", (?:garantindo|destacando|refletindo|promovendo|proporcionando|assegurando|demonstrando|reforçando|evidenciando)\b", 1),
    ("fórmula pronta de e-mail", r"\b(?:não hesite em|espero que (?:este|esta) (?:e-?mail|mensagem) o|fico à disposição caso)\b", 1),
    ("português de Portugal", r"\b(?:utilizador(?:es)?|ficheiros?|ecrãs?|telemóve(?:l|is)|equipas?|nomeadamente|est(?:ou|á|amos|ão) a (?!par\b)\w+[aei]r)\b", 1),
    ("calque do inglês", r"\b(?:no final do dia|endereçar (?:o|um|esse|este) problema|virada de jogo|mergulho profundo|na mesma página|sem costura|quando se trata de|o fato de que)\b", 1),
    ("número ou hora no padrão inglês", r"\b\d{1,2} ?[ap]m\b|R\$ ?\d{1,3}(?:,\d{3})+\.\d{2}", 1),
    ("palavra de IA acumulada", r"\b(?:crucia(?:l|is)|robust[oa]s?|holístic[oa]s?|imersiv[oa]s?|abrangentes?|jornadas?|ecossistemas?|paradigmas?|cenários?|potencializa\w*|alavanca\w*|fomenta\w*|aprimora\w*|otimiza\w*|impulsiona\w*)\b", 3),
    ("travessão", r"\s[—–]\s|\w—\w", 2),
    ("advérbio em -mente", r"\b\w{4,}mente\b", 4),
]
NUMERO = r"\d+(?:[.,:/]\d+)*"


def ler(p):
    return Path(p).read_text(encoding="utf-8-sig")


def prosa(t):
    return re.sub(r"`[^`\n]+`", " ", re.sub(r"```.*?```", " ", t, flags=re.S))


def citacoes(t):
    return [a or b or c for a, b, c in re.findall(r'"([^"\n]{12,})"|“([^”\n]{12,})”|«([^»\n]{12,})»', t)]


def frases_curtas(t):
    """Três ou mais frases seguidas de até 4 palavras no mesmo parágrafo."""
    saida = []
    for par in t.split("\n"):
        if re.match(r"\s*(?:[-*#>|]|\d+[.)])", par):
            continue
        fs = [f for f in re.split(r"(?<=[.!?])\s+", par.strip()) if f]
        seq = []
        for f in fs + [None]:
            if f and len(f.split()) <= 4:
                seq.append(f)
            else:
                if len(seq) >= 3:
                    saida.append(" ".join(seq))
                seq = []
    return saida


def conferir(novo, original=None, oficial=False):
    bloq, olhar = [], []
    for c, nome in INVISIVEIS.items():
        if c in novo:
            bloq.append(f"caractere invisível: {nome} ({novo.count(c)}x)")
    p = prosa(novo)
    for m in re.finditer(SOBRA, p, flags=re.I):
        bloq.append(f"sobra de chatbot: {m.group(0)}")
    if original is not None:
        for q in citacoes(original):
            if q not in novo:
                bloq.append(f"citação alterada ou ausente: {q[:80]}")
        a, b = Counter(re.findall(NUMERO, original)), Counter(re.findall(NUMERO, novo))
        if set(a) - set(b):
            bloq.append("número sumiu: " + ", ".join(sorted(set(a) - set(b))))
        if set(b) - set(a):
            bloq.append("número que não estava no original: " + ", ".join(sorted(set(b) - set(a))))
    sem_cit = p
    for q in citacoes(p):
        sem_cit = sem_cit.replace(q, " ")
    for nome, rx, minimo in OLHAR:
        achou = [m.group(0).strip() for m in re.finditer(rx, sem_cit, flags=re.I)]
        if len(achou) >= minimo:
            olhar.append(f"{nome} ({len(achou)}x): " + " | ".join(x[:60] for x in achou[:4]))
    if oficial:
        for m in re.finditer(INFORMAL, sem_cit, flags=re.I):
            # sigla em maiúsculas (RS, PRO) não é gíria
            if not (m.group(0).isalpha() and m.group(0).isupper()):
                bloq.append(f"informal em texto oficial: {m.group(0)}")
        olhar += [f"fórmula antiga: {m.group(0)}" for m in re.finditer(FORMULA, sem_cit, flags=re.I)]
    olhar += [f"frases minúsculas em série: {s[:90]}" for s in frases_curtas(sem_cit)]
    return bloq, olhar


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("-"):
        print(__doc__)
        return 2
    orig = ler(a[a.index("--original") + 1]) if "--original" in a else None
    bloq, olhar = conferir(ler(a[0]), orig, "--oficial" in a)
    for x in bloq:
        print("BLOQUEIO ", x)
    for x in olhar:
        print("OLHAR    ", x)
    print(f"{len(bloq)} bloqueio(s), {len(olhar)} para olhar" + ("" if orig else " (sem original: citação e número não conferidos)"))
    return 1 if bloq else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
