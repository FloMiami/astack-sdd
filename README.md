# Astack SDD

**Five skills. Independent review. Automated verification. Continuous improvement.**

A lightweight, manually invoked Claude Code workflow for developers who want more rigor than conversational coding without a new orchestration platform. Astack SDD packages five skills and an optional short set of engineering rules. Start with a real task; use more structure only when the risk earns it.

**Status:** v0.1.0 release candidate. Static package checks are included; end-to-end Claude Code installation and behavioral evaluation are required before calling this production-ready. No external model integration, CI enforcement, or hooks are installed automatically.

## Install

Requires Claude Code with plugin support. Run in Claude Code:

```text
/plugin marketplace add FloMiami/astack-sdd
/plugin install astack-sdd@astack-sdd-marketplace
```

For a local checkout or extracted release archive, run from its parent directory:

```sh
claude --plugin-dir ./astack-sdd/plugins/astack-sdd
```

Or register the local marketplace using `/plugin marketplace add ./astack-sdd`, then install as above. Plugin commands use the namespace `/astack-sdd:` to avoid overriding existing personal or built-in skills. No need to remove your existing skills. Review the files before installation; this package does not change your global `CLAUDE.md`, project settings, permissions, or GitHub configuration.

## The workflow

```mermaid
flowchart TD
    I[Human intent] --> S[Write spec]
    S --> R[Independent spec review]
    R -->|Revise if needed| S
    R --> A[Human spec approval]
    A --> P[Write plan]
    P --> Q[Independent plan review]
    Q -->|Revise if needed| P
    Q --> B[Human plan approval]
    B --> E[Execute and add regression tests]
    E --> V[Verify with executable checks]
    V -->|Failed or unverified| E
    V --> D[Independent diff review]
    D -->|Actionable findings| E
    D --> G[PR and required CI checks]
    G --> H[Human merge and deployment approval]
    H --> L[Learn and propose improvements]
    L -.-> I
```

| Command | Result |
|---|---|
| `/astack-sdd:write-spec <idea>` | Draft spec with testable acceptance criteria |
| `/astack-sdd:write-plan <spec path>` | Technical plan with tasks and done checks |
| `/astack-sdd:execute <plan path>` | Scoped implementation, regression tests and task evidence |
| `/astack-sdd:verify <spec path>` | Criterion-by-criterion verification and reviewer handoff |
| `/astack-sdd:learn <work item path>` | Evidence-based improvement proposals |

### Example

1. Run `/astack-sdd:write-spec Fix the duplicate notification issue`. Answer blocking questions, optionally review with a separate authorized AI session, then explicitly approve the saved revision (`/astack-sdd:write-spec approve <path>`).
2. Run `/astack-sdd:write-plan <spec path>`. Review it and approve the current revision (`/astack-sdd:write-plan approve <path>`).
3. Run `/astack-sdd:execute <plan path>`, then `/astack-sdd:verify <spec path>`.
4. Give a permitted, sanitized packet to an independent reviewer (Grok, another Claude session, or a human). Return actionable findings with `/astack-sdd:execute review <findings>`. Reverify after edits. For earlier review, use `/astack-sdd:write-spec review` or `/astack-sdd:write-plan review`.
5. Follow your repository's PR, CI, merge and deployment policy. Run `/astack-sdd:learn <work item path>` and approve useful improvements only.

The package does not send anything to a reviewer. Obtain authorization before sharing proprietary material with any external service. The reviewer can be any independent tool or human.

## Context and scope

All five skills use `disable-model-invocation: true`; Claude Code does not automatically load their descriptions or bodies into ordinary sessions. Invoked skill content stays in the conversation, so start a fresh session when useful and resume from saved artifacts. No hooks, agents, MCP servers or tool auto-approvals are bundled. The optional [rules](docs/CLAUDE.example.md) are short and must be adopted manually. Respect existing project conventions first.

Use direct prompting and existing verification for trivial low-risk changes; a short spec and plan for routine work; full checkpoints and independent review for risky changes. Do not manufacture documentation for its own sake.

## Evidence and enforcement

Skills guide behavior; they do not enforce it. Add real repository tests, a stable verification command, CI and required branch checks with maintainer approval. See [enforcement guide](docs/enforcement.md). A green check proves only what it actually tests; reviewer agreement is not proof. No automatic production operations.

## Attribution

Inspired by **Alfonso Graziano, _AI-Native Software Engineering_ (O’Reilly Media), Chapter 6, “The SDD Workflow”**. The book's six-phase loop informs the architecture; Astack SDD is an independent implementation of that approach with manual Claude skills, optional cross-model review, and an emphasis on minimizing context overhead.

- [Book website](https://ainativesoftware.engineering/book)
- [Chapter 6 on O’Reilly](https://www.oreilly.com/library/view/ai-native-software-engineering/0642572352530/ch06.html)
- [Claude Code skills documentation](https://code.claude.com/docs/en/skills)
- [Claude Code plugin marketplace documentation](https://code.claude.com/docs/en/plugin-marketplaces)

No book text, proprietary application code, credentials or author endorsement is included or implied. This project is unrelated to other projects using the Astack name.

## Development

Run `python3 -m unittest discover -s tests -v` (Python 3, standard library only). See [release checklist](docs/release.md) for native Claude validation and a real workflow smoke test. MIT license; see [LICENSE](LICENSE).
