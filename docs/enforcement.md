# Connecting guidance to enforcement

Astack SDD does not install a test runner, add CI to application repositories, or grant permissions. Establish enforcement once per repository, with its maintainers.

1. Inspect existing test and CI configuration. Reuse it; add a framework only with approval. For database changes use isolated test databases or fixtures; never production credentials. Start with one critical regression test that fails on the defective code and passes on the fix.
2. Expose a reproducible verification command (for example `npm run verify` **only if** implemented in that project). Include applicable tests, type checks and build. Deal with legacy failures explicitly rather than masking them.
3. Configure existing CI to run that command on PRs and updates. Use a lockfile, pinned or approved actions, least-privilege workflow permissions and no production secrets. Verify in a test PR that a deliberately failing check fails CI; remove the deliberate failure before merge.
4. Ask an administrator to require the passing checks and independent human approval in branch protection/rulesets. Restrict bypass and force pushes according to policy. Verify a failing required check blocks merge without attempting an unauthorized merge.
5. Use least-privilege Claude Code permissions and separate credentials for development versus production. Add hooks only to address concrete gaps. Agent instructions are not security boundaries; enforce access at the underlying systems.

The package's own CI tests the package structure, not the user's application. Do not copy it as application CI expecting regression coverage.
