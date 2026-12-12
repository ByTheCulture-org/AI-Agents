#!/usr/bin/env python3
"""Gera a camada Claude Code a partir da fonte única do pacote.

Fonte única (editar aqui):
  .codex/agents/*.toml   perfis dos agentes
  .agents/skills/        skills e referências

Gerado (não editar à mão):
  .claude/agents/*.md    subagentes do Claude Code
  .claude/skills/        cópia das skills

Uso:
  python3 scripts/sync_claude.py          # gera ou atualiza
  python3 scripts/sync_claude.py --check  # só verifica se está sincronizado (sai com 1 se não)

Requer Python 3.11+ (tomllib) e nenhuma dependência externa.
"""

from __future__ import annotations

import filecmp
import re
import shutil
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODEX_AGENTS = ROOT / ".codex" / "agents"
SHARED_SKILLS = ROOT / ".agents" / "skills"
CLAUDE_AGENTS = ROOT / ".claude" / "agents"
CLAUDE_SKILLS = ROOT / ".claude" / "skills"

ASSURE_SKILL = "assure-software-quality-process"
HEADER = (
    "# Gerado por scripts/sync_claude.py a partir de .codex/agents/{name}.toml.\n"
    "# Edite o TOML e rode o script; não edite este arquivo."
)


def skills_for(instructions: str, known: set[str]) -> list[str]:
    """Skills citadas nas instruções, na ordem em que aparecem, sem repetir."""
    found: list[str] = []
    for match in re.finditer(r"[a-z]+(?:-[a-z]+)+", instructions):
        name = match.group(0)
        if name in known and name not in found:
            found.append(name)
    return found


def render_agent(path: Path, known_skills: set[str]) -> tuple[str, str]:
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    name = data["name"]
    description = data["description"].strip()
    instructions = data["developer_instructions"].strip()

    skills = skills_for(instructions, known_skills)
    if ASSURE_SKILL not in skills:
        raise SystemExit(f"{path.name}: {ASSURE_SKILL} não foi citada nas instruções")
    missing = [s for s in skills if not (SHARED_SKILLS / s / "SKILL.md").is_file()]
    if missing:
        raise SystemExit(f"{path.name}: skills inexistentes {missing}")

    body = instructions.replace(".agents/skills", ".claude/skills")

    # O campo model fica de fora de propósito: assim a sessão principal escolhe
    # o modelo e o esforço ao delegar, conforme a tabela do AI-GUIDE.md.
    lines = [
        "---",
        HEADER.format(name=name),
        f"name: {name}",
        f"description: {yaml_str(description)}",
        "skills:",
        *[f"  - {s}" for s in skills],
        "---",
        "",
        body,
        "",
    ]
    return name, "\n".join(lines)


def yaml_str(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def expected_agents() -> dict[str, str]:
    known = {p.name for p in SHARED_SKILLS.iterdir() if p.is_dir()}
    out: dict[str, str] = {}
    for toml_path in sorted(CODEX_AGENTS.glob("*.toml")):
        name, text = render_agent(toml_path, known)
        out[f"{name}.md"] = text
    return out


def skills_in_sync() -> list[str]:
    problems: list[str] = []
    if not CLAUDE_SKILLS.is_dir():
        return [".claude/skills ausente"]

    def walk(cmp: filecmp.dircmp, rel: str) -> None:
        for n in cmp.left_only:
            problems.append(f".claude/skills/{rel}{n} ausente")
        for n in cmp.right_only:
            problems.append(f".claude/skills/{rel}{n} sobrando")
        for n in cmp.common_files:
            a, b = Path(cmp.left) / n, Path(cmp.right) / n
            if a.read_bytes() != b.read_bytes():
                problems.append(f".claude/skills/{rel}{n} diferente")
        for n, sub in cmp.subdirs.items():
            walk(sub, f"{rel}{n}/")

    walk(filecmp.dircmp(SHARED_SKILLS, CLAUDE_SKILLS), "")
    return problems


def check() -> int:
    problems = skills_in_sync()
    agents = expected_agents()
    existing = {p.name for p in CLAUDE_AGENTS.glob("*.md")} if CLAUDE_AGENTS.is_dir() else set()
    for fname, text in agents.items():
        target = CLAUDE_AGENTS / fname
        if not target.is_file():
            problems.append(f".claude/agents/{fname} ausente")
        elif target.read_text(encoding="utf-8") != text:
            problems.append(f".claude/agents/{fname} desatualizado")
    for fname in sorted(existing - agents.keys()):
        problems.append(f".claude/agents/{fname} sem TOML correspondente")

    if problems:
        print("Camada Claude fora de sincronia. Rode: python3 scripts/sync_claude.py")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"OK: {len(agents)} subagentes e skills sincronizados.")
    return 0


def sync() -> int:
    agents = expected_agents()
    CLAUDE_AGENTS.mkdir(parents=True, exist_ok=True)
    for old in CLAUDE_AGENTS.glob("*.md"):
        if old.name not in agents:
            old.unlink()
    for fname, text in agents.items():
        (CLAUDE_AGENTS / fname).write_text(text, encoding="utf-8")

    if CLAUDE_SKILLS.exists():
        shutil.rmtree(CLAUDE_SKILLS)
    shutil.copytree(SHARED_SKILLS, CLAUDE_SKILLS)
    print(f"Gerados {len(agents)} subagentes em .claude/agents e skills em .claude/skills.")
    return 0


if __name__ == "__main__":
    sys.exit(check() if "--check" in sys.argv[1:] else sync())
