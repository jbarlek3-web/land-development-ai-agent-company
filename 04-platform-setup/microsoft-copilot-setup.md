# Microsoft Copilot Setup

Use Microsoft Copilot Studio to build the chosen company size as Copilot agents. Create one agent per role. If your tenant instead uses Microsoft 365 Copilot declarative agents, use the same agent cards, location protocol, approval rules, and assigned skills as the agent instructions and knowledge, within your tenant policy.

## Before you start

- Complete the company profile, buy criteria, underwriting model, and approval rules in `00-start-here/`.
- Confirm with your Microsoft 365 or Power Platform admin which environment, channels, knowledge sources, connectors, and publishing routes are allowed.
- Decide the company size and open its agent cards in `02-agent-cards/`.

## Build each agent

1. Sign in to Copilot Studio and create a new agent.
2. Name it for the agent role, for example "Land Acquisition Manager", and write a short description of its one job.
3. Put the agent card, location protocol, and approval rules in the agent instructions. Behavioral rules belong in instructions, not only in a knowledge file.
4. Add knowledge for that agent only: its assigned skills from `03-skills/`, the reference files it needs, and the company files the Human Owner approves for that role.
5. To upload files as knowledge, open the agent, select Add knowledge, upload the files, give each source a clear name and detailed description, then add it to the agent.
6. Add tools or connectors only where the role needs them and the admin allows them. Require human approval in the flow before any send, payment, filing, record change, or external commitment.
7. Test in the test pane with one checkable task. The agent must ask for the project or deal location if none is recorded, cite sources with dates, mark unverified items, and stop before outreach or any offer.
8. Publish only to the approved channel and audience after testing. Start with an internal audience.

## Knowledge limits to plan around

Copilot Studio file knowledge supports common document types including Word, PDF, text, Markdown, and CSV. Encrypted or password-protected files are not supported as uploaded knowledge. Keep each agent knowledge set narrow and current; remove stale sources instead of adding more.

## Safety notes

- Uploaded knowledge may not carry the original document permissions. Upload only files approved for that agent and audience.
- Keep secrets out of instructions, knowledge files, and trackers. Use approved connectors and secret storage.
- Official Microsoft guidance: https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-get-started?source=recommendations
- File knowledge guidance: https://learn.microsoft.com/en-ie/microsoft-copilot-studio/knowledge-add-file-upload
