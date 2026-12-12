#!/usr/bin/env python3
"""Gera os índices tema → páginas da literatura dentro das skills de cada papel.

O texto integral das obras fica no repositório privado AI-Agents-Literatura
(pasta textos/, uma marca [[página N]] por página do PDF). Este script lê esse
acervo, conta em cada página as ocorrências dos termos de cada tema e grava, no
SKILL.md da skill do papel, as páginas onde o tema mais aparece em cada obra.
Nenhum trecho das obras é copiado: só números de página.

Uso:
  python3 scripts/build_literature_index.py ../AI-Agents-Literatura
  python3 scripts/sync_claude.py

Requer Python 3.9+ e nenhuma dependência externa.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / ".agents" / "skills"
BEGIN = "<!-- literatura:inicio (gerado por scripts/build_literature_index.py; não editar à mão) -->"
END = "<!-- literatura:fim -->"
TOP_PAGES = 6  # páginas por obra e tema
MIN_HITS = 2  # ocorrências mínimas numa página para ela entrar no índice

WORKS = {
    "dutra": ("Dutra, Dominando a Prática de Testes de Software", "dutra-dominando-a-pratica-de-testes-de-software.txt"),
    "myers": ("Myers, The Art of Software Testing (3ª ed., EN)", "myers-the-art-of-software-testing-3ed-en.txt"),
    "beizer": ("Beizer, Software Testing Techniques (2ª ed., EN)", "beizer-software-testing-techniques-2ed-en.txt"),
    "hetzel": ("Hetzel, The Complete Guide to Software Testing", "hetzel-the-complete-guide-to-software-testing-2ed.txt"),
    "crispin": ("Crispin e Gregory, Agile Testing", "crispin-gregory-agile-testing.txt"),
    "pressman": ("Pressman, Engenharia de Software (7ª ed.)", "pressman-engenharia-de-software-7ed.txt"),
    "sommerville": ("Sommerville, Engenharia de Software (10ª ed.)", "sommerville-engenharia-de-software-10ed.txt"),
    "boehm": ("Boehm, Software Engineering Economics", "boehm-software-engineering-economics.txt"),
    "google": ("Winters et al., Software Engineering at Google", "winters-software-engineering-at-google.txt"),
    "cohn": ("Cohn, Desenvolvimento de Software com Scrum", "cohn-desenvolvimento-de-software-com-scrum.txt"),
    "crosby": ("Crosby, Quality Is Free", "crosby-quality-is-free.txt"),
    "kt": ("Kepner e Tregoe, The New Rational Manager", "kepner-tregoe-the-new-rational-manager.txt"),
    "ieee730": ("IEEE Std 730-2026", "ieee-730-2026-software-quality-assurance.txt"),
}

# tema: expressão regular (português e inglês), sem diferenciar maiúsculas
T = {
    "particionamento equivalente": r"particionamento equivalente|classes? de equival|equivalence (class|partition)",
    "análise do valor limite": r"valor(es)? limite|boundary[- ]value",
    "gráfico de causa e efeito": r"causa[- ]e[- ]efeito|cause[- ]effect",
    "tabela de decisão": r"tabelas? de decis|decision tables?",
    "adivinhação de erros": r"adivinha\w* (de )?erros?|error guessing",
    "caixa-preta": r"caixa[- ]preta|black[- ]box",
    "caixa-branca e cobertura lógica": r"caixa[- ]branca|white[- ]box|(statement|decision|condition|branch) coverage|cobertura de (comando|decis|condi)",
    "teste de caminhos e fluxo de dados": r"path testing|teste de caminhos?|data[- ]flow testing|fluxo de dados",
    "teste de domínio": r"domain testing|teste de dom[ií]nio",
    "máquinas de estado": r"state (machine|graph|transition)s?|m[aá]quinas? de estados?|transi[cç][aã]o de estados?",
    "teste de unidade": r"unit test|module test|teste de unidade|testes? unit[aá]rios?",
    "teste de integração": r"integration test|teste de integra|testes de integra",
    "teste de sistema e categorias": r"system test|teste de sistema|testes de sistema",
    "teste de aceitação": r"acceptance test|teste de aceita|testes de aceita",
    "regressão": r"regression|regress[aã]o",
    "smoke": r"smoke test|teste de fuma",
    "desempenho, carga e estresse": r"performance test|load test|stress test|teste de (desempenho|performance|carga|estresse)",
    "segurança": r"security test|teste de seguran|penetration",
    "usabilidade e interface do usuário": r"usabilit|usabilidade|user interface|interface do usu",
    "inspeções, walkthroughs e revisões": r"inspe[cç][oõ]es|inspections?|walkthroughs?|revis[oõ]es t[ée]cnicas|technical reviews?",
    "depuração": r"debugg|depura",
    "plano de teste e critérios de conclusão": r"test plan|plano de testes?|completion criteria|crit[ée]rios? de (conclus|t[ée]rmino|sa[ií]da)",
    "automação de testes": r"test automation|automated test|automa[cç][aã]o de testes?|testes? automatizad",
    "testes em times ágeis": r"agile test|testes? [aá]geis|quadrants?|quadrantes?",
    "TDD": r"test[- ]driven|\bTDD\b|desenvolvimento (orientado|dirigido) (a|por) testes?",
    "aplicações móveis e web": r"mobile|m[oó]ve(l|is)|internet applications?|web ?apps?|aplica[cç][oõ]es web",
    "garantia da qualidade": r"quality assurance|garantia d[ae] qualidade|\bSQA\b",
    "custo da qualidade": r"cost of quality|custo d[ae] qualidade|price of nonconformance",
    "análise de problema e causa raiz": r"problem analysis|root cause|causa raiz|an[aá]lise de problemas?",
    "métricas": r"metrics?|m[ée]tricas?",
    "engenharia de requisitos": r"engenharia de requisitos|requirements engineering",
    "elicitação de requisitos": r"elicita",
    "especificação de requisitos": r"especifica[cç][aã]o de requisitos|requirements specification|\bSRS\b",
    "requisitos não funcionais": r"n[aã]o funciona(l|is)|non[- ]functional",
    "validação de requisitos": r"valida[cç][aã]o de requisitos|requirements validation|testing requirements",
    "casos de uso": r"casos? de uso|use cases?",
    "histórias de usuário": r"hist[oó]rias? de usu[aá]rio|user stor",
    "backlog e priorização": r"backlog|prioriza",
    "critérios de aceitação": r"crit[ée]rios? de aceita|acceptance criteria",
    "rastreabilidade": r"rastreab|traceab",
    "gerenciamento de mudanças": r"gerenciamento de mudan|change management|controle de mudan|change control",
    "prototipação": r"prot[oó]tip|prototyp",
    "regras de negócio": r"regras? de neg[oó]cio|business rules?",
    "estimativa de custo e esforço": r"estimativas?|estimat|COCOMO",
    "risco": r"\brisks?\b|\briscos?\b",
    "arquitetura de software": r"arquitetura de software|software architecture|projeto (da )?arquitet|architectural design",
    "padrões de projeto": r"padr[oõ]es de projeto|design patterns?",
    "projeto de componentes": r"projeto (de|no n[ií]vel de) componentes|component[- ]level design",
    "refatoração": r"refatora|refactor",
    "revisão de código": r"revis[aã]o de c[oó]digo|code review",
    "integração contínua": r"integra[cç][aã]o cont[ií]nua|continuous integration",
    "controle de versão e configuração": r"controle de vers|version control|gerenciamento de configura|configuration management",
    "manutenção, evolução e legado": r"legad|legacy|reengenharia|reengineering|evolu[cç][aã]o de software|software evolution",
    "dependências": r"depend[eê]ncias|dependency management",
    "dívida técnica": r"d[ií]vida t[ée]cnica|technical debt",
    "confiabilidade": r"confiabilidade|reliability",
    "projeto de dados e modelagem": r"modelagem de dados|modelo de dados|data model|projeto de dados|data design|entidade[- ]relacionamento|entity[- ]relationship",
    "banco de dados": r"bancos? de dados|databases?",
    "transações e integridade": r"transa[cç][oõ]es|transactions?|integridade|integrity",
    "migração e conversão de dados": r"migra[cç][aã]o de dados|data migration|convers[aã]o de dados|data conversion",
}

ROLES = {
    "design-manual-software-tests": {
        "papel": "qualidade e testes manuais (qa_myers)",
        "works": ["dutra", "myers", "beizer", "hetzel", "ieee730", "crosby", "kt", "boehm"],
        "themes": ["particionamento equivalente", "análise do valor limite", "gráfico de causa e efeito", "tabela de decisão",
                   "adivinhação de erros", "caixa-preta", "caixa-branca e cobertura lógica", "teste de caminhos e fluxo de dados",
                   "teste de domínio", "máquinas de estado", "teste de unidade", "teste de integração", "teste de sistema e categorias",
                   "teste de aceitação", "regressão", "smoke", "desempenho, carga e estresse", "segurança",
                   "usabilidade e interface do usuário", "inspeções, walkthroughs e revisões", "depuração",
                   "plano de teste e critérios de conclusão", "aplicações móveis e web", "garantia da qualidade",
                   "custo da qualidade", "análise de problema e causa raiz", "métricas", "risco"],
    },
    "automate-software-tests": {
        "papel": "automação de testes (qa_automacao)",
        "works": ["dutra", "myers", "crispin", "beizer", "google", "boehm"],
        "themes": ["automação de testes", "testes em times ágeis", "TDD", "regressão", "smoke", "teste de unidade",
                   "teste de integração", "teste de sistema e categorias", "teste de aceitação", "desempenho, carga e estresse",
                   "segurança", "aplicações móveis e web", "particionamento equivalente", "análise do valor limite",
                   "caixa-preta", "caixa-branca e cobertura lógica", "integração contínua", "métricas", "risco"],
    },
    "analyze-software-requirements": {
        "papel": "requisitos e regras de negócio (po_requisitos)",
        "works": ["sommerville", "pressman", "cohn", "hetzel", "boehm"],
        "themes": ["engenharia de requisitos", "elicitação de requisitos", "especificação de requisitos", "requisitos não funcionais",
                   "validação de requisitos", "casos de uso", "histórias de usuário", "backlog e priorização",
                   "critérios de aceitação", "rastreabilidade", "gerenciamento de mudanças", "prototipação",
                   "regras de negócio", "usabilidade e interface do usuário", "estimativa de custo e esforço", "risco"],
    },
    "audit-software-development": {
        "papel": "desenvolvimento (7 agentes de linguagem)",
        "works": ["pressman", "sommerville", "google", "beizer", "boehm"],
        "themes": ["arquitetura de software", "padrões de projeto", "projeto de componentes", "usabilidade e interface do usuário",
                   "refatoração", "revisão de código", "teste de unidade", "teste de integração", "caixa-branca e cobertura lógica",
                   "TDD", "integração contínua", "controle de versão e configuração", "manutenção, evolução e legado",
                   "dependências", "dívida técnica", "segurança", "confiabilidade", "aplicações móveis e web",
                   "estimativa de custo e esforço", "risco"],
    },
    "validate-databases": {
        "papel": "banco de dados (5 agentes de banco)",
        "works": ["pressman", "sommerville", "google", "boehm"],
        "themes": ["projeto de dados e modelagem", "banco de dados", "transações e integridade",
                   "migração e conversão de dados", "confiabilidade", "segurança", "desempenho, carga e estresse"],
    },
}

PAGE = re.compile(r"^\[\[página (\d+)\]\]$", re.M)


def pages_of(path: Path) -> list[tuple[int, str]]:
    text = path.read_text(encoding="utf-8")
    marks = list(PAGE.finditer(text))
    out = []
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        out.append((int(m.group(1)), text[m.end():end]))
    return out


def top_pages(pages: list[tuple[int, str]], pattern: re.Pattern) -> list[int]:
    hits = [(len(pattern.findall(body)), n) for n, body in pages]
    best = sorted((h for h in hits if h[0] >= MIN_HITS), key=lambda h: (-h[0], h[1]))[:TOP_PAGES]
    return sorted(n for _, n in best)


def build(corpus: Path) -> None:
    cache: dict[str, list[tuple[int, str]]] = {}
    for skill, role in ROLES.items():
        lines = [
            BEGIN,
            "## Índice da literatura",
            "",
            f"Papel: {role['papel']}. Para cada tema, as páginas do PDF onde cada obra mais trata do assunto, "
            f"no acervo `AI-Agents-Literatura/textos/` (marcas `[[página N]]`). Abrir só as páginas do tema do pedido, "
            "ler a página inteira e citar autor, obra e página. O índice aponta onde ler; ele não substitui o texto.",
            "",
            "Obras: " + "; ".join(f"`{k}` = {WORKS[k][0]} (`{WORKS[k][1]}`)" for k in role["works"]) + ".",
            "",
        ]
        for theme in role["themes"]:
            pattern = re.compile(T[theme], re.I)
            refs = []
            for key in role["works"]:
                if key not in cache:
                    cache[key] = pages_of(corpus / "textos" / WORKS[key][1])
                pages = top_pages(cache[key], pattern)
                if pages:
                    refs.append(f"{key} " + ", ".join(map(str, pages)))
            lines.append(f"- **{theme}**: " + ("; ".join(refs) if refs else "sem ocorrência relevante no acervo"))
        lines.append(END)
        block = "\n".join(lines)

        skill_md = SKILLS / skill / "SKILL.md"
        text = skill_md.read_text(encoding="utf-8")
        if BEGIN in text:
            text = text[: text.index(BEGIN)].rstrip("\n") + "\n\n" + block + text[text.index(END) + len(END):]
        else:
            text = text.rstrip("\n") + "\n\n" + block + "\n"
        skill_md.write_text(text, encoding="utf-8")
        print(f"{skill}: {len(role['themes'])} temas, {len(role['works'])} obras")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python3 scripts/build_literature_index.py <caminho do AI-Agents-Literatura>")
    build(Path(sys.argv[1]))
