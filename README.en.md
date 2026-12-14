# SayMore

[简体中文](README.md) · [Five complete examples in Chinese](examples/README.md)

“Make it look less like a video game.” You know what bothers you when you see the render. Finding the words to fix it is harder. If the rain just stopped, why is the pavement under the awning as wet as the street? Why is every inch of a decades-old counter equally worn?

SayMore turns a rough request into a prompt you can hand to another AI. It spells out what to look for in the finished work, asks when a decision really belongs to you, and leaves room for the person or model doing the work to choose how to get there.

## See what changed

The [Chinese README](README.md) shows all five exchanges with the complete final prompts. We tried SayMore v0.4.2 in separate conversations using fictional requests. These are the actual prompts, not claims that the projects were built.

- [Blender: a watch shop after the rain](examples/blender.md). Compare the first prompt with the revision after the user asks to move the camera later.
- [A book from family recordings](examples/memoir.md). Keep the speaker’s voice when two memories of the same event disagree.
- [A shift handoff tool](examples/handoff.md). Two repair tickets say “waiting for parts.” Only one needs an order.
- [Rent or buy an office coffee machine?](examples/coffee.md) Find the point at which the answer changes without guessing how many cups the team drinks.
- [A few words for Dad at his retirement dinner](examples/speech.md). A small memory instead of a formal speech.

Select SayMore and describe the job in your own words. It writes the prompt, not the final product. For a simple question, a short prompt may be all you need.

Download the [release ZIP](https://github.com/Waylightlabs/SayMore/releases), or copy the whole [saymore/](saymore/) directory into a host that supports [Agent Skills](https://agentskills.io/specification). Keep `SKILL.md` and `references/` together. The skill needs no runtime scripts, packages, or API keys.

[Contribute](CONTRIBUTING.md) · [Acceptance cases](evals/acceptance.md) · [MIT License](LICENSE)
