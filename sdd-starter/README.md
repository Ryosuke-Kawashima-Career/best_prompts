# Spec-driven starter · hotel search

Extract the archive and open this folder, including hidden directories. Run `python scripts/check.py` from here with Python 3.11+ (Windows can use `py -3.11 scripts/check.py`). No packages, credentials or network required. Checks cover spec structure, regression tests and synthetic ranking examples.

## First walkthrough

1. Read AGENTS.md and dev/strategy/milestones.md. Search is an implemented teaching example. Recommendations are a proposal.
2. Follow HS-01 from dev/specs/001-hotel-search/requirements.md to acceptance.md and tests/test_search.py. Try removing the availability check locally, run checks, then restore it.
3. For a new feature run `python scripts/new_spec.py 003-price-filter`. Complete the draft and define acceptance examples before coding. Replace the sample domain and checks together when adopting another product.
4. For GitHub, commit the hidden .github directory on your default branch. Open a parent feature issue and link its spec. Create sub-issues for independently reviewable slices. Set priority and iteration in Projects if used. Keep assignment and status in GitHub. Use dev/templates/handoff.md for session changes. Templates alone do not start an agent.
5. For a small bug use the bug form and a regression test. See dev/context/references/examples/issue-120.md. Use dev/workspace/issue-120/ only for longer investigations. Copy important findings into the issue before deleting scratch files. Offline, keep the handoff with the branch until shared.

## Design references

- [OpenAI on repository navigation and enforcement](https://openai.com/index/harness-engineering/)
- [Anthropic on shared instructions](https://code.claude.com/docs/en/memory)
- [GitHub Spec Kit workflow](https://github.com/github/spec-kit)
- [GitHub sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues)

This standalone layout borrows workflow ideas. It does not require Spec Kit or install an agent.
