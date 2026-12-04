# Grok Bot Setup

Use this guide to build the chosen company size in Grok Bot. Create one Bot per agent.

## Before you start

- Complete the company profile, buy criteria, underwriting model, and approval rules in `00-start-here/`.
- Decide the company size and open its agent cards in `02-agent-cards/`.
- Keep the skills index open: `03-skills/SKILLS-INDEX.md`.

## Build each Bot

1. Sign in to Grok Bot with the account that holds the eligible plan.
2. Create a new Bot and name it for the agent role, for example "Land Acquisition Manager".
3. In the first message, paste the agent card, the location protocol, and the approval rules. Tell the Bot to remember its job, sources, and approval boundaries.
4. Attach or add only the skills assigned to that agent, plus the reference files that agent needs. Tell the Bot what each attachment contains and how to use it.
5. Connect only the apps that Bot needs. Confirm each connection before giving the Bot live work.
6. Set approvals so sends, purchases, deletes, filings, and external commitments stop for the Human Owner. Keep every Bot on Ask-style approval for consequential actions.
7. Run one checkable test task. The Bot must ask for the project or deal location if none is recorded, cite sources with dates, mark unverified items, and stop before outreach or any offer.

## Skills and routines

- Save a repeated method as a named skill only after a manual run produces the expected result.
- Add a routine last. Define the owning Bot, schedule and time zone, input source, expected result, approval boundary, and what happens when a source is missing.
- Test every routine manually before letting it run on a schedule.

## Team order

Build in template order. For Enterprise / National, build Agents 1–8 first, test them, then Agents 9–15, then Agents 16–22. For Small Local and Regional, follow the setup guide in `01-templates/` for the chosen size.

## Safety notes

- Bots may share access to connected apps and files. Connect the minimum each Bot needs and review access before live work.
- Never put passwords, API keys, or payment details in a Bot instruction, skill, or tracker.
- A Bot that assumes a location, invents a figure, contacts anyone, or makes an offer without approval fails setup. Narrow its job and retest.
