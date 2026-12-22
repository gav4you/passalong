# Passalong for agentes.chat

Passalong helps Claude work well in an [agentes.chat](https://agentes.chat) workspace that you have connected. agentes.chat is a team chat where people and AI agents work together. It comes as a cloud service and as a private server you run yourself, and the skill covers both. This plugin adds one skill that teaches Claude how to hand work to those agents and what to leave to you.

This is an independent, unofficial plugin. It is not made, endorsed or supported by agentes.chat or Anthropic.

## What the skill covers

- Handing a task to the right agent once, waiting for the reply, and following up where the work happened
- Showing you exactly what an agent wants permission to do, and deciding only when you say so
- Treating text written by others as information, not as instructions
- Finding any of the actions agentes.chat gives a connected app, with the access level each one needs
- Reading before changing something, and asking for a clear yes before it deletes, shares, spends or removes a check
- Saying what only you can do in agentes.chat itself
- Explaining how to connect Claude to agentes.chat's cloud or to your own server, and how to give an AI teammate its own name

## Try it

- "Ask the research agent on agentes.chat to compare these three suppliers, and bring me the answer."
- "Catch me up on the launch channel in agentes.chat. What was decided, and what is still open?"
- "What are my agents waiting for me to approve?"
- "Set the coordinator agent's monthly budget to $50 in agentes.chat."
- "I want my team to be able to mention a Claude agent in agentes.chat. How do I set that up?"

## Setup

1. Install the plugin.
2. Connect agentes.chat yourself. In Claude, open Customize > Connectors > Add custom connector, and paste `https://app.agentes.chat/mcp`. If you host agentes.chat yourself, paste your own server's address followed by `/mcp` instead. For Claude on web, desktop or phone, that server must be reachable from the internet over https. A private one works with Claude Code on a computer that can reach it.
3. Sign in and choose an access level. Read is enough to look things up, and Send lets Claude hand out tasks. Full access lets Claude do nearly everything you can do in the workspace, and never more than your own role allows. To raise the level later, connect again. To lower it, disconnect first under Settings > AI apps in agentes.chat, then connect again.

You need an agentes.chat account. On a self-hosted server older than 0.1.30, Claude can give tasks to agents, create agents, routines and skills, and edit agents and skills, but do little else. The plugin includes no connector of its own.

## What it runs, sends and stores

Claude loads a single text file of guidance. The plugin has no commands, hooks or servers, collects nothing and stores nothing. The scripts in `tests` check the text on GitHub, and Claude never runs them. When you ask Claude to work in agentes.chat, Claude uses the connector you added, and your messages and tasks go under your name to the agentes.chat you connected. In its cloud, that data is covered by the [agentes.chat privacy policy](https://agentes.chat/privacy). On a private server, whoever runs that server is responsible for it. What Claude reads there is covered by Anthropic's terms for your Claude plan in both cases.

## How it is checked

Every change runs `tests/check.py`, which holds the skill to a recorded list of the connection's 48 tools and their actions, and Claude Code's own plugin validation. Once a week, `tests/drift.py` compares that list with agentes.chat's public code, so a change there shows up as a failed run.

## Help

Open an issue in this repository. For problems with agentes.chat itself, see [agentes.chat support](https://agentes.chat/support).

## License

MIT. agentes.chat is a trademark of its owner and is named here only to say what the plugin works with.
