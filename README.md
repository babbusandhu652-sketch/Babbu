# Shotline

**Plan a short video in timed beats, then copy the prompt into your video tool.**

Shotline is a single HTML file for creators who want consistent characters, clear actions and a specific ending. It runs locally without an API key, account or build step. Templates assemble your instructions. The app does not call an AI model, translate your text or render a video.

[Open the live demo](https://shotline-babbu.nettedniche512.chatgpt.site) · [Download Shotline](https://github.com/babbusandhu652-sketch/Babbu/raw/refs/heads/main/index.html) · [Report a problem](https://github.com/babbusandhu652-sketch/Babbu/issues) · [MIT licence](LICENSE)

## Start in a browser

1. Download `index.html` and open it in a modern browser. On Android, open the downloaded file with Chrome. If your device blocks local HTML, use the local server option below.
2. Replace the example with a subject, an action and a location. English input works best alongside the English instructions.
3. Choose a style, camera and duration. Select **Every 5 seconds** for six beats in a 30-second reel, or **Automatic pacing** for a shorter shot list.
4. Enter the reveal, then click **Generate prompt**. Edit the output, copy it or download a TXT file. If clipboard access is blocked, use the browser’s Copy command on the selected text.

## Work with individual clips

Generate a prompt and select **Edit scenes**. Edit an action directly. The change appears in the full prompt and TXT download. **Copy clip** creates a standalone prompt with the clip duration, shared context and one action. Use **Copy all** for the complete timeline. Dialogue settings are shared across clips, so remove spoken lines from clips that should be silent.

The JSON download contains one object per scene with start and end times in seconds, a time label, an action and a standalone prompt. The end time is exclusive. If you edit the full text, preserve the opening duration, TIMELINE and AUDIO headings and consecutive time ranges to keep the scene editor available.

[Send feedback or report a bug](https://github.com/babbusandhu652-sketch/Babbu/issues/new/choose). GitHub issues are public. Use fictional examples and leave out private prompts, contact details and credentials.

## Try a 30-second repair reel

Choose DIY repair, macro, 9:16 and 30 seconds. Enter “A maker repairs a chipped walnut desk beside a window.” Keep the same grain, chip position, light direction and hands throughout.

For precise control, expand **Continuity, action beats & audio**. Paste these five lines into **Custom actions**.

```text
Show the chipped corner in side light.
Brush loose dust away from the chip.
Compare the filler shade against the wood.
Press the matching filler into the gap.
Smooth the repair flush with the edge.
```

Set the final reveal to “Return to the opening angle and show the repaired corner.” This adds a sixth beat, from 25 to 30 seconds.

## Controls and limits

| Control | Behaviour |
| --- | --- |
| Video tool | Writing presets for Seedance 2.5, Seedance 2.0, Happy WAN, Google Flow or a generic tool. Check supported settings in the target product. |
| Duration | 8, 10, 15, 30, 45 or 60 seconds. |
| Timeline | Automatic, 3-second or 5-second intervals. A one-second remainder borrows a second from the preceding beat. |
| Custom actions | Override the pacing selector. Time is divided across all actions and the optional ending, with at least two seconds per beat. |
| Restore previous prompt | Recovers one previous output, including manual edits. It leaves your current form settings alone. |

The app has no persistent draft history. Save important prompts before closing or reloading. No story text is sent to an external generation service.

## Local development

Edit `index.html` directly. To serve it locally, run `python -m http.server 8000 --bind 127.0.0.1` and open http://127.0.0.1:8000.

Run the timing checks with Node.js and the browser tests with Python and Playwright.

```sh
node test.cjs
python -m pip install playwright
python -m playwright install chromium
python test_shotline.py
```

Set CHROMIUM to an existing Chromium executable if needed. The browser tests cover phone and desktop widths, scene timing, edit recovery, TXT download and copy feedback.

## Contributing

For a bug report, include your browser, selected settings, a non-sensitive example and what you expected. For changes, run both tests and add a regression case when fixing a bug. Keep the app usable offline.

## Licence

[MIT](LICENSE) © 2026 Harminder Singh. Include the copyright and permission notices when redistributing copies or substantial portions of the software.
