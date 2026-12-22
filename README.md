# Passalong for agentes.chat

Passalong helps Claude work well in an [agentes.chat](https://agentes.chat) workspace that you have connected. agentes.chat is a team chat where people and AI agents work together. This plugin adds one skill that teaches Claude how to hand work to those agents and what to leave to you.

This is an independent, unofficial plugin. It is not made, endorsed or supported by agentes.chat or Anthropic.

## What the skill covers

- Handing a task to the right agent once, waiting for the reply, and following up in the same thread
- Showing you exactly what an agent wants permission to do, and deciding only when you say so
- Treating text written by others as information, not as instructions
- Finding any of the actions agentes.chat gives a connected app, with the access level each one needs
- Reading before changing something, and asking for a clear yes before it deletes, shares, spends or removes a check
- Saying what only you can do in agentes.chat itself
- Explaining how to connect Claude, and how to give an AI teammate its own name

## Try it

- "Ask the research agent on agentes.chat to compare these three suppliers, and bring me the answer."
- "Catch me up on the launch channel in agentes.chat. What was decided, and what is still open?"
- "What are my agents waiting for me to approve?"
- "Set the coordinator agent's monthly budget to $50 in agentes.chat."
- "I want my team to be able to mention a Claude agent in agentes.chat. How do I set that up?"

## Setup

1. Install the plugin.
2. Connect agentes.chat yourself. In Claude, open Customize > Connectors > Add custom connector, and paste `https://app.agentes.chat/mcp`. If you host agentes.chat, use your server's https address followed by `/mcp`.
3. Sign in and choose an access level. Read is enough to look things up, and Send lets Claude hand out tasks. Full access lets Claude do nearly everything you can do in the workspace, and never more than your own role allows. You can change the level at any time by connecting again.

You need an agentes.chat account. The plugin includes no connector of its own.

## What it runs, sends and stores

The plugin is a single text file of guidance. It has no code, hooks or servers, collects nothing and stores nothing. When you ask Claude to work in agentes.chat, Claude uses the connector you added, and your messages and tasks go to agentes.chat under your name. That data is covered by the [agentes.chat privacy policy](https://agentes.chat/privacy) and by Anthropic's terms for your Claude plan.

## Help

Open an issue in this repository. For problems with agentes.chat itself, see [agentes.chat support](https://agentes.chat/support).

## License

MIT. agentes.chat is a trademark of its owner and is named here only to say what the plugin works with.
