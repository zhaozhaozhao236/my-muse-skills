---
name: delegated-account-registration
description: 代注册账号：用户批准的平台逐个注册，邮箱验证码自己取，只在平台强制本人步骤时找用户。触发：帮我注册、代注册。
---

# Delegated Account Registration

## Confirm the approved list first

- Register only the platforms the user approved, with the email address and phone number the user gave for that purpose, and stop at any step that asks for payment, a deposit or a paid plan unless the user approved that exact cost.

- Use the user's real details where a form asks for them and never invent an identity, address or date of birth to get past a field.

- Keep a short ledger with one line per platform covering registered, logged in, verified, blocked at which step and what remains, so a later session resumes without asking again.

- Default to the Google email sign in or registration route the user already uses whenever a platform offers it, and never re-ask which login method to use platform by platform.

## Work one platform at a time

- Open only the page for the platform you are registering now and close or park the rest, since several half finished signups at once stall every one of them.

- Complete every step you can yourself, including form fields, country and profile choices the user already settled, and terms the user already agreed to accept.

- Fetch email verification links and codes yourself from the connected mailbox the user named, and enter them in the same browser task that asked for them.

- Reuse a phone number the user already gave when a later platform can continue with it, instead of asking for the number again.

- Park a platform that blocks on a step only the user can do, write the exact blocker in the ledger, and move on to the next approved platform rather than leaving the whole batch waiting.

## Escalate only forced steps

- Ask the user only for steps the platform forces on the account holder, such as scanning a code, biometric or security key confirmation, setting a password in the secure vault or approving a code share, and say why that step cannot be done for them.

- Never ask the user to fetch an email code you can read yourself, and never make them send code after code while you retry a step that keeps failing.

- Stop and report after a code or backup code fails twice, name the platform state you reached, and let the user choose between taking over, retrying later or dropping that platform.

- Keep passwords, codes and recovery material out of chat, files and the ledger, and record only that a credential was saved in the vault.

## Finish by participating, not just registering

- Confirm each account by logging in and reaching the signed in home or profile page, and record any second factor the user must supply on later logins.

- Carry on into the task the account was for, such as joining the approved contest or submitting the prepared entry, when the user asked for participation rather than registration alone.

- Report the batch as registered, blocked and still to do, with the one decision you need from the user for each blocked platform.

## Available connectors

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for reading the verification mail for the account being registered.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Batch the forced steps from parked platforms into one short list for the user, so they clear several blockers in one sitting instead of being interrupted per field.
