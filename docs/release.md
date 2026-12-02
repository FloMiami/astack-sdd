# Release checklist — v0.1.0

Before tagging a release:
- Confirm project name, repository owner, license and any employer IP restrictions; these skills are a clean public reconstruction, not an export of anyone's local files.
- Review every file for private paths, credentials and company identifiers. Check that README and the launch post use the actual public repository URL.
- Run `python3 -m unittest discover -s tests -v`.
- With Claude Code installed, run `claude plugin validate ./astack-sdd/plugins/astack-sdd` and `claude plugin validate ./astack-sdd` from the parent directory (adjust paths to cwd).
- In a disposable project launch `claude --plugin-dir ./astack-sdd/plugins/astack-sdd`. Confirm all five namespaced commands are visible, manual-only, and do not shadow unrelated skills. Confirm no automatic workflow instructions appear in an unrelated session.
- Smoke-test a toy bug with an existing test framework: draft and approve spec; draft and approve plan; execute a regression test and fix; verify evidence; feed back a synthetic reviewer finding; reverify; run learn and ensure it requests approval. Test that missing approval blocks execution and a failing test blocks readiness. Test fresh-session resume. Do not claim these behaviors tested until observed.
- Validate the marketplace installation from the public repository, then tag v0.1.0 and create a release. Only then share the launch post.

Release candidate limitations: no Claude Code runtime was available during initial packaging. Approval checks in the skills are model-guided; they are not deterministic policy enforcement. The package has no automated reviewer integration. Tests shipped here are static structural checks only.
