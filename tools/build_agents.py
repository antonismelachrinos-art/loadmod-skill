#!/usr/bin/env python3
"""Build the reviewer agent for each assistant from one source.

    python3 tools/build_agents.py           # write the agent files
    python3 tools/build_agents.py --check   # exit 1 if any agent file is out of date

The checks live in skills/loadmod/references/reviewer.md, so the skill can run them
itself where no subagent is installed. This script wraps the same text in each
tool's agent format:

- agents/loadmod-reviewer.md: Markdown with YAML frontmatter. Claude Code loads it
  from the plugin; Cursor, Grok Build and Claude Code also read it from
  .claude/agents/ in a project or ~/.claude/agents/.
- codex/agents/loadmod-reviewer.toml: Codex reads it from .codex/agents/ or
  ~/.codex/agents/.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'skills' / 'loadmod' / 'references' / 'reviewer.md'
NAME = 'loadmod-reviewer'
DESCRIPTION = ('Checks a draft reply written with the Loadmod skill before the designer sees it: '
               'invented facts and promises, harm and accessibility, missed parts of the request, '
               'the team context and the known failures. Returns what must change. '
               'Use when the loadmod skill asks for a review.')
BANNER = 'Generated from skills/loadmod/references/reviewer.md by tools/build_agents.py. Edit that file, not this one.'


def toml_string(text):
    # TOML literal multi-line strings take any text except three single quotes in a row.
    assert "'''" not in text
    return "'''\n" + text + "'''"


def outputs():
    body = SOURCE.read_text()
    claude = (
        '---\n'
        f'name: {NAME}\n'
        f'description: {DESCRIPTION}\n'
        'tools: Read, Grep, Glob, Bash\n'
        'model: inherit\n'
        '---\n\n'
        f'<!-- {BANNER} -->\n\n'
        + body
    )
    codex = (
        f'# {BANNER}\n'
        f'name = {json.dumps(NAME)}\n'
        f'description = {json.dumps(DESCRIPTION)}\n'
        'sandbox_mode = "read-only"\n'
        f'developer_instructions = {toml_string(body)}\n'
    )
    return {
        ROOT / 'agents' / f'{NAME}.md': claude,
        ROOT / 'codex' / 'agents' / f'{NAME}.toml': codex,
    }


def main():
    stale = []
    for path, text in outputs().items():
        rel = path.relative_to(ROOT)
        if '--check' in sys.argv[1:]:
            if not path.exists() or path.read_text() != text:
                stale.append(str(rel))
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        print(f'wrote {rel}')
    if stale:
        print('Agent files are out of date: run python3 tools/build_agents.py (' + ', '.join(stale) + ')')
        return 1
    if '--check' in sys.argv[1:]:
        print('Agent files are current')
    return 0


if __name__ == '__main__':
    sys.exit(main())
