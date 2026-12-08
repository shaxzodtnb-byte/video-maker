# video-maker

Makes narrated videos from freely licensed Pexels clips. No paid services.

- `search/<name>.json`: queries. Result: a picture sheet of matching clips.
- `jobs/<name>.json`: scenes, narration, text. Result: a 1080p MP4, a small preview and a check sheet.

Pushing a file to `main` starts the work. Results appear under **Releases**, named after the file.
Voice: Kokoro (Apache-2.0). Music: made by `music.py`. Clips: Pexels, credit the authors in the description.
`PEXELS_API_KEY` goes into Settings > Secrets and variables > Actions, never into a file.
