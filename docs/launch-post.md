# Launch post (publish after repository and installation smoke test)

I've been experimenting with a question: how do we move beyond vibe coding without turning AI-assisted development into bureaucracy?

After reading Alfonso Graziano's *AI-Native Software Engineering* (O'Reilly), especially Chapter 6 on Spec-Driven Development, I started putting its ideas into practice with Claude Code and independent reviews from another AI model.

The result is **Astack SDD** — a lightweight, open-source Claude Code plugin built around five manually invoked skills (installed commands use the `/astack-sdd:` prefix):

- `/write-spec` — turn an idea into testable requirements.
- `/write-plan` — make technical decisions before writing code.
- `/execute` — implement the approved plan and add regression tests.
- `/verify` — run real checks and map evidence to acceptance criteria.
- `/learn` — turn discoveries into better rules, tests and workflows.

The idea is simple: let AI do the work, let another reviewer challenge it, let executable checks provide evidence, and keep humans in control of meaningful decisions.

All five skills are opt-in, so unrelated Claude Code sessions don't load the whole workflow. No new orchestration server, no automatic external model calls, and no giant prompt to paste every time. The plugin guides the process; your own tests, CI and permissions enforce it.

This is an early release and an experiment in practical AI-native engineering, not a claim that AI can write flawless software. I'd love feedback, especially from engineers working with existing production systems.

GitHub: https://github.com/FloMiami/astack-sdd

Credit and inspiration: Alfonso Graziano — https://ainativesoftware.engineering/book

#AIEngineering #ClaudeCode #SpecDrivenDevelopment #SoftwareEngineering #OpenSource
