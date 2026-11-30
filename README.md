# Video to Shorts Clipper - Capafy listing draft

## Agent Card

**What does it do?**
Turns one long video into 1 to 5 vertical Shorts, each 15 to 59 seconds, in 1080x1920, with a title, description, and hashtags for each clip.

**Who is it for?**
YouTubers, podcasters, coaches, and marketers who record long videos and want Shorts every week without editing each one by hand.

**What does the user provide?**
A video file (MP4, MOV, or MKV), and optionally timestamps for the best moments. If no timestamps are given, the skill picks moments with a clear hook and one idea per clip.

**What does the user receive?**
1 to 5 MP4 Shorts at 1080x1920, 30 fps, plus a manifest.json with file name, start, end, duration, title, description, and hashtags for every clip.

**Why is it worth paying for?**
It saves the manual crop, resize, cut, and packaging work for every video, and it applies the same Shorts rules every time: hook first, one idea per clip, under 60 seconds.

## How it works

1. Probe the source with ffprobe.
2. Use the user's timestamps, or auto-pick clips.
3. Cut with ffmpeg. Crop mode for talking head, blur-background mode for screen recordings.
4. Validate every output is 1080x1920 and under 60 seconds.
5. Deliver the clips and manifest.json.

## Files in this package

- SKILL.md - the method
- skill.yaml - name, title, description, category
- scripts/clip_shorts.py - ffmpeg cutter, no extra Python packages
- references/clipping-rules.md - picking, length, format, and packaging rules
- examples/clips.json - example clip list

## Tested

Tested 2026-11-30 on a 90 second 1280x720 test video.
Result: 3 clips, 30 seconds each, verified 1080x1920 with audio.
Command: python3 scripts/clip_shorts.py /tmp/test-long.mp4 --out /tmp/shorts-test --auto --max-clips 3 --clip-seconds 30 --mode crop

## Suggested pricing for Capafy

Start with Run on Capafy, monthly subscription, because buyers need new Shorts every week. Suggested starting price: $9.99 per month.
Also offer a one-time download at $29 for buyers who want the files locally and to run it themselves. Keep 80% of each transaction, before any Capafy sandbox fee on subscriptions. Check the latest Capafy Publisher Guide before you set the final price.

## How to publish on Capafy

1. Create a Capafy publisher account and complete Publisher Certification.
2. Upload this folder as a .zip, or use the Capafy Publisher Skill.
3. Fill in the Agent Card above, add a real example output, set the price, and submit for review.
4. Capafy handles the product page, payment, runtime, and delivery.

## Arabic summary

المهارة بتحول فيديو طويل لـ 1 لـ 5 شورتس عمودية 1080x1920، كل واحد 15 لـ 59 ثانية، مع عنوان ووصف وهاشتاجات. المستخدم بيبعت الفيديو، ولو عنده أوقات لأحسن اللحظات بيبعتها، ولو لأ المهارة بتختارها. السكربت متجرب وشغال بـ ffmpeg.
