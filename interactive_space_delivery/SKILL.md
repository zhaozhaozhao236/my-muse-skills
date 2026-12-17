---
name: interactive-space-delivery
description: 交互空间交付：照参考和真实数据做，手机尺寸逐页逐流程自检再交付。触发：做个空间、照这个做小程序。
---

# Interactive Space Delivery

## Match the reference and the real data first

- Watch or open the reference the user gave and write a screen by screen comparison list before you build, covering layout, controls, data shown and the order of each flow.

- Open the reference images and screenshots themselves, not only the post text around them, and record the visual layout, proportions, theme and density you see, since a Space built from the text alone drifts from the shared design.

- Lock fidelity to the reference before you add any innovation, and keep an added idea off the first screen unless the user asked for it there.

- Cover the full area the user asked for instead of one demo city or a short sample list, and say plainly when a data source cannot cover it.

- Give every place or item its real address, distance and walking time when the task is about nearby choices, and search widely enough that the list is not a handful of repeats.

- Deduplicate brands, items and images across lists, wheels and cards, and check that every item sits in the category its label claims.

- Show a rating, price or score only when a source gives it, and leave the field out or mark it unknown instead of inventing a number.

- Make location work with a manual city or area picker as the fallback, and test the denied permission and no signal paths, since a nearby tool that cannot locate is unusable.

## Build in small pieces

- Build one tab or flow at a time and keep the editable source in the project folder.

- Finish the controls for a flow before you move to the next flow.

- Keep saved records separate from temporary on screen state so a tab switch cannot erase saved work.

## Walk every flow at mobile size

- Open the Space in `browser.browse` at a phone sized viewport before you deliver it.

- Visit every tab and exercise every control such as draw flip save recalculate and pair selection.

- Check the browser console and fix every error before you count a flow as passed.

- Replace a native control that breaks at phone size with an in app panel and walk it again.

- Switch tabs mid flow and confirm saved records still open and unsaved state behaves as you will describe.

- Exercise every filter, category, wheel, map and list with real looking data and look for duplicates, wrong categories, repeated images and empty states before the user sees them.

- Screenshot each screen at phone size and compare it against the reference list, then fix every mismatch you can find in one pass instead of delivering for the user to spot them one by one.

## Fix and rewalk

- Fix each defect you find and then walk the full set of tabs and flows again from the start.

- Do not deliver a Space with a tab or control you have not walked at phone size.

- Treat a flow that only works on a desktop viewport as not yet delivered.

## Deliver with evidence

- Report the tabs and flows you walked and the result for each one.

- Name any known limit such as a tab switch resetting unsaved state.

- Offer the Space only after the full walk passes with no console errors.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Walk the smallest phone viewport first because it exposes layout and control defects earliest.

- Keep a short checklist file in the project folder so a later session can resume the walk from the exact flow that failed.
