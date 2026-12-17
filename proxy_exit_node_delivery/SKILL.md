---
name: proxy-exit-node-delivery
description: 代理出口节点交付：按纯净度速度目标筛选，间隔复测，配置校验后双端交付。触发：抽节点、换出口。
---

# Proxy Exit Node Delivery

## Set the target before drawing

- Confirm the country, purity target, speed need and intended use before you draw or replace a node.

- Restate the current criteria in full whenever the user asks what standard you are running or amends one part of it, and carry every unamended part forward unchanged.

- Keep the current working node as the fallback until the user explicitly agrees to delete that named node.

- Treat consent to delete an older node as consent for that node only and ask again before deleting a different fallback.

- Work only inside accounts and services the user authorized and keep credentials out of chat, memory, ledgers and this skill.

- Do the setup and testing yourself when you have the tools and report results instead of handing the user a tutorial.

## Warn before deleting the only slot

- Say plainly before any redraw that deletes the only active slot that the current node will stop working at once and that global routing through it will break ordinary browsing until the new node is imported.

- Tell the user to switch routing back to direct or to a named fallback and to quit competing proxy clients before you delete, and confirm that switch before you proceed.

- Warn that drawing again may not recover the deleted node or its score, and get explicit consent to that outage and that risk before you delete.

- Never present a redraw as a harmless refresh when the account holds only one active slot.

## Check the address family before the user touches settings

- Inspect the tunnel config for the address families it actually carries, covering the interface address, the allowed ranges and the DNS servers, and treat an IPv6 only tunnel as a different product from one that carries IPv4 traffic.

- Confirm the user network and client can use that family before you hand the node over, including whether the phone or router exposes the setting that would need to change, since some phones cannot change carrier APN settings at all.

- Say plainly that the node is unusable on the user's current network when the family cannot be carried, and offer the working alternative instead of walking the user through settings that cannot fix it.

- Treat connected with no traffic as a failed node, and check the address family and DNS path first before you blame the client or ask the user to toggle anything.

## Test through the real chain

- Measure the exit through the same proxy chain the delivered config will use and reject any test that bypasses part of that chain.

- Load at least two ordinary web pages in full through that exact chain before you call a node usable, choosing pages the user actually needs such as a search page and a code host or the intended service.

- Treat an exit address lookup, a ping, a small HTTP response or a header only check as a candidate signal and never as proof that pages open, because a high purity score does not mean the node is usable.

- When a direct connection to the provider is blocked, test the chain proxy route explicitly and name the prerequisite node, the exact algorithm value you tested and the routing mode the delivery depends on.

- Record the exit address, country, provider, network type and the time of each check.

- Judge residential or datacenter status from provider and network evidence across more than one source and never from a single label.

- Measure latency and throughput through the chain and never present an advertised or estimated bandwidth figure as measured speed.

- Report every candidate with the same full set of measured fields, covering purity, download, upload, latency, country, provider and residential or datacenter status, and never omit a weak upload or latency figure from a comparison.

- When a check fails, inspect your own request parameters and config fields before you blame expiry, region or the provider.

## Recheck before calling it finished

- Call a node a candidate until it passes three spaced checks that return the same exit address with no empty or failed result between them.

- Recheck the purity score after an interval and report the latest score and any change from the first score.

- Withdraw an earlier score as soon as a recheck replaces it and do not keep quoting the better number.

- Label a node that passes local checks but has not connected on the user device as ready to test and not as a finished delivery.

- Keep drawing or keep the fallback when the candidate misses the agreed target and say plainly which target it missed.

- State the shortfall honestly when no candidate reaches the target, keep the best usable candidate only under the rule the user agreed, and never describe a below target score or the wrong country as meeting the target or as fit for an identity use it cannot serve.

## Deliver both client forms

- Generate the desktop config file and the phone field set from the same tested values so the two forms cannot drift apart.

- Validate that the generated file parses, then reload or reimport it and assert that each required field sits at the expected path with the expected value, because a file can parse while a misindented password or nested field means the node never loads.

- Check that an authentication field the client requires is not left blank and that the protocol, method and algorithm values match the chain you actually tested, with no silent substitution such as an automatic algorithm where the tested chain needed a specific one.

- Send credential bearing config as a file rather than pasted chat text, and give installer only files to other people's devices with no config that carries the user credentials.

- Report the measured exit, latest purity score, measured speed, check times, page load results and known limits with the delivery.

- Confirm the user device connects and opens a page before you retire the fallback or close the task.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefer a slightly lower scoring node that stays stable across spaced checks over a higher scoring node that drops or changes exit address.

- Schedule the interval recheck instead of blocking on it and deliver the candidate label with the recheck time stated.
