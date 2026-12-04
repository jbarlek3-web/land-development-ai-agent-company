# OpenMausBot Setup

Use this guide to build the chosen company size in OpenMausBot. Create one bot per agent.

## Before you start

- Complete the company profile, buy criteria, underwriting model, and approval rules in `00-start-here/`.
- Install and sign in to one supported agent engine first, such as Claude Code, Codex, or the Grok command-line app. OpenMausBot does not include a model; each bot uses an engine and login you supply.
- Create one company working folder and copy this package into it, or keep the package where every bot can read the files assigned to it.

## Build each bot

1. Install OpenMausBot for your operating system and open it.
2. Create a bot and name it for the agent role, for example "Land Acquisition Manager".
3. Choose the engine and model for that bot.
4. Give the bot its agent card from `02-agent-cards/`, the location protocol, and the approval rules as its instructions. Point it to the company working folder.
5. Give the bot only its assigned skills from `03-skills/`. Copy or link the assigned skill folders where the engine can read them, and tell the bot when to use each skill.
6. Choose the least-power computer option that fits the job: cloud computer, isolated local VM, or host computer only where you explicitly opt in and understand the access.
7. Set permission and approval options so shell commands, sends, payments, deletes, filings, and external commitments stop for the Human Owner.
8. Run one checkable test task. The bot must ask for the project or deal location if none is recorded, cite sources with dates, mark unverified items, and stop before outreach or any offer.

## Schedules

Add a schedule only after a manual run produces the expected result. Bots on a laptop stop when the laptop sleeps or goes offline, so use an always-on machine or server only if the company needs scheduled work and the Human Owner approves that setup.

## Safety notes

- Local-first does not mean risk-free. A bot that can run commands or control a computer needs a permission setting you chose on purpose.
- Keep secrets in the engine or platform secret store, never in agent instructions, skills, or trackers.
- Review any skill script and its data flow before running it.
- Official project: https://github.com/pixelnerve/openmausbot/blob/HEAD/README.md
