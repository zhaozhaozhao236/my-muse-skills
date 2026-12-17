---
name: reference-video-replication
description: 参考视频复刻：先逐秒拆原片，能力边界先说清，成片逐帧自检。触发：照这个视频做、一比一复刻。
---

# Reference Video Replication

## Classify the request before generating

- Treat a link, an uploaded video or a request to copy as an exact replica unless the user explicitly asks for a second creation or a style change.

- Keep the original order, duration, music, actions and content in an exact replica and change only what the user named.

- Restructure around the strongest hook only after the user explicitly asks for a second creation or a new style.

- Treat identical content in the user's own style as a style conversion, keeping the full structure and facts while using the user's visual style and own narration and dropping the original author name and funnel lines.

- Ask one short question when the request could mean either an exact replica or a second creation and the choice changes the result.

## Dissect the original first

- Open or download the reference before you generate anything and work through it second by second.

- Record the shot order, timing, camera movement, subject action, spoken lines, on screen text and music cues in a short breakdown.

- Try another access route when the first route cannot open the reference and report the blocker only after the available routes fail.

- Keep the breakdown beside the project files so a later session can resume from the same shot list.

## Check capability before producing

- Match each required motion against what the available tools can actually accept and produce before you start.

- State the limit before generating when a tool cannot read reference motion or cannot transfer an action exactly.

- Offer the real choices in that case and let the user pick between a labeled approximation, a replication pack for an external motion tool or a local edit that preserves the original motion.

- Check local editing routes such as frame by frame face replacement, retiming and recompositing before you declare a request impossible.

- Never label an approximation as an exact replica in the delivery note or the file name.

## Preserve the full content

- Keep every section of the source content by default even when narration, music or picture lengths do not line up.

- Present the mismatch and the available fixes before delivery when fitting the audio would require cutting content.

- Cut, shorten or replace a section only after the user chooses that option.

- Disclose any synthesized narration, replaced voice or regenerated section in the delivery note.

## Keep a locked template locked

- Treat a style the user approved as a template as fixed, covering background, card colors, chapter order, animation, subtitle placement and safe margins.

- Extract frames from the approved sample and record its layout proportions, subject and card placement, text sizes and hierarchy before you build the next episode, then compare your finished frames against those sample frames, since matching the theme alone still misses the layout.

- Record the sample motion spec beside the layout, covering cuts per 15 seconds, whether the subject moves continuously, camera push, pull and orbit moves, how cards enter and flip, and how much of the frame the main title occupies, then build to those numbers instead of a still image with small captions.

- Show a sample frame and get approval before you change any part of a locked template, and never swap in a new color scheme or layout on your own.

- Build sequenced animation with chapters and cards entering in order when the template calls for it, and reject a static slide deck with page flips as a failed delivery.

- Show both the difficulty and the fix on screen when the video teaches a problem, speaking to the pain from the user side and answering as the person who verified the fix.

- Keep text and cards inside safe margins at the delivery aspect ratio and check extracted frames for cropped edges and heavy outlines before delivery.

## Clean the audio before delivery

- Probe the source audio sample rate, channels and bit rate before you reuse any narration, and never lay a low bit rate or hissy track into the remake raw.

- Clean reused and synthesized narration alike with a high pass at 80 Hz, noise reduction and a low pass at 12 kHz, then loudness normalization to about -16 LUFS with true peak at -1.5, then resample to 48000 Hz and encode AAC at 192 kbps, keeping the resample after normalization because normalizing later can push the output sample rate back up.

- Verify the finished file probes at 48 kHz and about 192 kbps with the expected duration, and listen to a spoken segment yourself, since frame checks cannot catch crackle.

- Run a silence check on the finished audio and treat any unintended silent stretch longer than about half a second inside narration as a defect, because an aggressive denoise chain can press whole spoken passages down to silence.

- Measure integrated loudness on the finished file and rebuild when it lands well under about -16 LUFS, instead of trusting the settings you passed in.

- Rebuild from a clean narration source with a lighter chain, high pass at 80 Hz, low pass at 10 kHz, gentle noise reduction and loudness normalization, when cleaning has eaten voice or left electric hum.

- State the source bit rate and the cleaning you applied in the delivery note, and if crackle remains after cleaning, name the source limit and offer a clean re-record with the same words instead of silently replacing the voice.

## Gate every video before delivery

- Apply this gate to replica, template, original and edited videos alike, since pacing, subtitle and cover card defects fail original episodes the same way.

- Watch the finished file end to end and extract frames at about one frame per second, then read every frame for cropped or garbled title text, black cover cards, wrong overlays and faces or hands that break.

- Compare each second against the narration timeline and confirm the picture, title and subtitle change when the spoken line changes, with no hook frame lingering into the next point.

- Check the core action itself and confirm the moving limbs, hands, face and camera movement read as real motion rather than a camera push over a still subject.

- Check duration and aspect ratio against the reference or the approved plan before delivery.

- Check pacing before delivery, covering dead pauses between lines, missing music or room tone under dialogue, subtitle size and bar weight at phone size, and exaggerated expressions the plan did not call for.

- Fix every defect the gate finds and rerun the whole gate on the new file, since a fix in one segment routinely shifts timing or leaves a cover card in another.

- Never deliver a file with a known defect to ask whether it is acceptable, and never ask the user to pinpoint what is wrong, since finding defects is the gate job and not the user job.

- Name a defect in the delivery note only when it cannot be fixed with the available tools, say exactly where it is and what route would fix it, and never claim a check passed when you did not watch the result.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Build a replication pack with the reference, first frame, shot breakdown and prompts when exact motion needs an external motion control tool.

- Preserve the original motion with a local edit and change only the face, background or framing when that reaches the goal.

- Generate one short test segment first when the motion is complex and continue only after the test passes the core action check.
