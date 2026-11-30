# Video to Shorts Clipper

## Understand the source video

- Ask the user for the source video file and the goal of the Shorts.

- Read the duration, width, height and audio track with `ffprobe` before you choose any clip.

- Refuse a source with no video track or no audio track and ask for a usable file.

- Keep the original language and topic in every clip and do not invent quotes that are not in the source.

## Choose the clips

- Ask for timestamps when the user knows the best moments and use those first.

- When the user gives no timestamps, pick moments with a clear hook in the first 3 seconds, one idea per clip and a natural ending.

- Keep each clip between 15 and 59 seconds and keep the total to 1 to 5 clips per run.

- Give every clip a working title and one sentence that states what the viewer learns.

- Drop a clip when the hook is weak, the idea needs more than 59 seconds or the audio is unclear.

## Cut and format each Short

- Run the helper script at `~/workspace/custom-skills/video-shorts-clipper/scripts/clip_shorts.py` with the source file and the clip list.

- Use crop mode for a talking head or a single subject and use blur background mode when on screen text must stay readable.

- Export each clip at 1080 by 1920, 30 frames per second, H264 video and AAC audio.

- Add a 0.3 second fade in and a 0.3 second fade out to video and audio.

- Keep burned in captions short, on one or two lines, high contrast and centred in the safe area.

- Name each file with the clip number and a short slug from its title.

## Write titles and packaging

- Write one title under 70 characters for each clip and put the hook first.

- Write one description of 2 to 3 sentences that states the idea and the source video.

- Add 3 to 5 hashtags that match the topic and the audience, with Shorts and the topic among them.

- Write the title and description in the language of the source video unless the user asks for another language.

- Return a manifest with the file name, start time, end time, duration, title, description and hashtags for every clip.

## Check before delivery

- Check every output with `ffprobe` and confirm the height is 1920, the width is 1080 and the duration is under 60 seconds.

- Watch the first 3 seconds and the last 3 seconds of each clip and fix a cut that starts mid word or ends mid sentence.

- Check that captions do not cover faces or key on screen text.

- Report any clip you dropped and the reason, and offer one replacement clip when the user wants it.

- Deliver the video files and the manifest together and do not claim a clip is ready before the check passes.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube Shorts](https://www.youtube.com/shorts/) for the Shorts format and current length limits. Carry the source topic and the clip length into any check and verify the limit on the page.

- [YouTube Studio](https://studio.youtube.com/) for uploading Shorts and reading Shorts performance. Carry the channel name and the upload date into the browser task and verify the upload status there.

## Alternatives for better results

- Ask for the strongest 3 moments first when the source is longer than 20 minutes and the user has limited time to review.

- Use the blur background mode when the source is a wide screen recording with small text.

- Suggest a series when one source gives 5 strong clips on the same topic and the user posts more than once per week.
