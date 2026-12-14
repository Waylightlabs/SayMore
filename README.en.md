# SayMore

[简体中文](README.md) · [More examples in Chinese](examples/README.md)

You can usually explain what you want in a conversation. Writing a complete prompt for an AI that wasn't part of that conversation is harder. You know what would make the result disappointing, but you don't want to write a full spec or prescribe every implementation detail.

SayMore gives you a prompt you can hand to another AI. Start with your own words, even if they're rough. The useful part is making clear what counts as done and what would make the finished result wrong.

**What you might say:** “Make a signup page for our neighborhood event. People will use their phones. No accounts. They should know when they've signed up, and nobody should be able to sign up once it's full.”

**What you could hand off:**

> Build a mobile signup page residents can use without creating an account. After a successful submission, show a clear confirmation rather than just clearing the form. Once capacity is reached, stop accepting submissions and explain why.
>
> If the event name, time, location, or capacity hasn't been supplied, leave it as replaceable information rather than making it up. Deliver a working page. On a phone, try one signup while spots are available and another when the event is full. The first should succeed and be visibly confirmed; the second should be blocked with a clear explanation. Use whatever layout and framework best fit that outcome.

A complete prompt isn't always a long one. If all you need is the latest version of a project, SayMore should ask for the missing project if necessary, not turn the request into a release audit. It writes the brief; another AI does the work.

Download the [release ZIP](https://github.com/Waylightlabs/SayMore/releases), or copy the whole [saymore/](saymore/) directory into a host that supports [Agent Skills](https://agentskills.io/specification). Keep `SKILL.md` and `references/` together. The skill has no runtime scripts, packages, or API keys.

[Contribute](CONTRIBUTING.md) · [Acceptance cases](evals/acceptance.md) · [MIT License](LICENSE)
