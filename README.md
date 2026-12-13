# Shotline — AI video prompt generator

Create editable English shot lists for AI video tools. The app works offline in one HTML file without accounts, remote scripts, tracking or API keys. It uses hand-written templates and timing rules. It does not run an AI model, translate inputs, or render video.

## Run

Download index.html and open the file in a modern browser. No build step is required. Alternatively run `python -m http.server 8000 --bind 127.0.0.1` and open http://127.0.0.1:8000.

1. Replace the example with a subject, setting and action in English.
2. Pick a target tool, style, duration, aspect ratio, resolution and camera. Presets are writing suggestions. Check the tool's own supported clip limits and settings.
3. Add a final reveal. For more control, expand the continuity section and write one action per line. These lines replace the default beats. A supplied ending adds one more beat. Allow at least two seconds per beat.
4. Choose Generate prompt, edit the result, then copy or download TXT. If clipboard access is unavailable, manually copy the selected text.

## Example

For a 15-second DIY repair, enter "A maker fills a chip in a walnut tabletop." Lock the same wood grain, chip position and lighting. Use three action lines (inspect the chip, apply the filler, smooth the surface) and a final reveal of the same area in side light.

## Tests

Run `node test.cjs` for timeline coverage. For browser tests install Python Playwright with `python -m pip install playwright`, run `python -m playwright install chromium`, then `python test_shotline.py`. Set CHROMIUM to use an existing Chromium executable.

## Development

Edit index.html directly. Each style has a look, six ordered actions and a sound cue. Keep the duration tests passing when changing the timeline. Report issues with the chosen settings and a minimal non-sensitive example.
