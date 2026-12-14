# SayMore

[简体中文](README.md) · [More examples in Chinese](examples/README.md)

You can usually explain what you want in a conversation. Writing a complete prompt for an AI that wasn't part of that conversation is harder. You know what would make the result disappointing, but you don't want to write a full spec or prescribe every implementation detail.

SayMore gives you a prompt you can hand to another AI. Start with your own words, even if they're rough. The useful part is making clear what counts as done and what would make the finished result wrong.

## 3D example: “Make it look real, not like a game”

**What you might say:** “Model an old watch repair shop in Blender. It has just stopped raining, and the shop hasn't opened yet. I don't know how to describe it beyond ‘less like a game, more like footage.’ I want the full 3D space so I can shoot from another angle later. Give me the Blender project and an edited short. Show me a small preview first.”

**What you could hand off:**

> Build a complete watch repair shop in Blender, just after the rain and before opening time. The short should feel like someone filmed a real shop from the doorway and then stepped inside. You don't need to show anyone. Use believable signs of regular use: a well-worn front edge on the workbench, a cabinet corner that isn't worn the same way, daylight reflected near the wet entrance but falling off farther inside. Use the details that make sense, not a checklist.
>
> The film can show just part of the shop, but the editable project must hold up from viewpoints that weren't in the film too. Start with a short preview from the entrance to the workbench. Check the same materials and lighting from outside and inside. If the bench still looks like new plastic or everything looks placed for an ad, work on the scene before rendering the whole film. Once the preview is right, finish the space and deliver the Blender project and edited short. Choose the modeling workflow, shot order, and render settings yourself.

That gives the model something you can check without prescribing how it must build every detail.

## A shorter product example

**What you might say:** “Make a signup page for our neighborhood event. People will use their phones. No accounts. They should know when they've signed up, and nobody should be able to sign up once it's full.”

**What you could hand off:**

> Build a mobile signup page residents can use without creating an account. After a successful submission, show a clear confirmation rather than just clearing the form. Once capacity is reached, stop accepting submissions and explain why.
>
> If the event name, time, location, or capacity hasn't been supplied, leave it as replaceable information rather than making it up. Deliver a working page. On a phone, try one signup while spots are available and another when the event is full. The first should succeed and be visibly confirmed; the second should be blocked with a clear explanation. Use whatever layout and framework best fit that outcome.

A complete prompt isn't always a long one. If all you need is the latest version of a project, SayMore should ask for the missing project if necessary, not turn the request into a release audit. It writes the brief; another AI does the work.

Download the [release ZIP](https://github.com/Waylightlabs/SayMore/releases), or copy the whole [saymore/](saymore/) directory into a host that supports [Agent Skills](https://agentskills.io/specification). Keep `SKILL.md` and `references/` together. The skill has no runtime scripts, packages, or API keys.

[Contribute](CONTRIBUTING.md) · [Acceptance cases](evals/acceptance.md) · [MIT License](LICENSE)
