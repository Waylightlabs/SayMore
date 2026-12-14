# SayMore

[简体中文](README.md) · [More examples in Chinese](examples/README.md)

You can usually explain what you want in a conversation. Writing a complete prompt for an AI that wasn't part of that conversation is harder. You know what would make the result disappointing, but you don't want to write a full spec or prescribe every implementation detail.

SayMore gives you a prompt you can hand to another AI. Start with your own words, even if they're rough. The useful part is making clear what counts as done and what would make the finished result wrong.

## Public examples: Original input → SayMore output

Both cases contain the full original request and the actual prompt produced by a run with SayMore v0.4.2. The examples are in Chinese; the optional notes explain which decisions the prompt made explicit and which choices it left open.

- [Blender project: A watch repair shop after the rain](examples/blender.md). The original request is for footage that doesn't look like a game. The full output says what to check in an early preview, what must still work from an unfilmed viewpoint, and what files and sound the final handoff needs.
- [Product development: Repair work someone else can pick up](examples/handoff.md). The request is a mobile handoff page. The full output turns “the next person can take it from here” into a small end-to-end test without inventing fields or adding approvals.

A complete prompt isn't always a long one. If all you need is the latest version of a project, SayMore should ask for the missing project if necessary, not turn the request into a release audit. It writes the brief; another AI does the work.

Download the [release ZIP](https://github.com/Waylightlabs/SayMore/releases), or copy the whole [saymore/](saymore/) directory into a host that supports [Agent Skills](https://agentskills.io/specification). Keep `SKILL.md` and `references/` together. The skill has no runtime scripts, packages, or API keys.

[Contribute](CONTRIBUTING.md) · [Acceptance cases](evals/acceptance.md) · [MIT License](LICENSE)
