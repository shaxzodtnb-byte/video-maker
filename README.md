# video-maker

Makes narrated videos from freely licensed stock clips. No paid services.

- `search/<name>.json`: queries. Result: a picture sheet of matching clips.
- `jobs/<name>.json`: scenes, narration, text. Result: a 1080p MP4, a small preview and a check sheet.

Pushing a file to `main` starts the work. Results appear under **Releases**, named after the file.
Voice: Kokoro (Apache-2.0). Music: made by `music.py`. Clips: Pixabay (search) or Pexels, credit the authors in the description.
`PIXABAY_API_KEY` goes into Settings > Secrets and variables > Actions, never into a file.

## HyperFrames

`hyper/<name>/index.html` is a [HyperFrames](https://github.com/heygen-com/hyperframes) video (HTML, Apache-2.0). Pushing it renders a 1080p MP4 into the release `hyper-<name>`, with a preview and a check sheet.
Optional `voice.json` (same beats as a story, plus `music`) adds the Kokoro voice and music, and fills `{{total}}`, `{{beat.at}}`, `{{beat.end}}`, `{{beat.dur}}` in `index.html`. See `hyper/demo`.
