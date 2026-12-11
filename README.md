# journey-tactic-skill

An Agent Skill for planning single-destination and multi-city trips in China. It gathers preferences in one message, checks live sources, and produces an editable Chinese travel guide and a matching PDF in the caller’s workspace.

Keep the folder together in your agent’s skills directory, or point the agent to [SKILL.md](SKILL.md). For example, ask `Plan a <season> trip to <destination> using journey-tactic-skill.`

The planning agent needs web access. The TeX build uses Python 3 and XeLaTeX with ctex, Fandol fonts, geometry, xcolor and hyperref. The agent compiles the PDF automatically on first delivery. To rebuild it after editing, replace the placeholders and run the following from the current directory.

```sh
python3 "<skill-directory>/scripts/build.py" "<guide-name>.tex"
```

Without XeLaTeX or its required packages, the agent also creates a standalone HTML guide and builds the PDF with Chrome, Edge or Chromium. To rebuild from HTML:

```sh
python3 "<skill-directory>/scripts/build_html.py" "<guide-name>.html"
```

[中文说明](README_zh.md)
