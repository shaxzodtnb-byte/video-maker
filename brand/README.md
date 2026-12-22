# Everything for Science brand system

One module (`brand.py`) draws every branded asset from one config (`brand.json`): colours, fonts, sizes, safe areas.
Fonts: Montserrat ExtraBold/SemiBold (headlines), Inter Regular/Medium/Bold (body, labels), static instances in `fonts/`.

Run: `python brand/brand.py job.json` with `{"jobs":[{"make":"thumbnail", ...}, ...]}`. Words in `*stars*` take the category accent.

| make | size | what |
| --- | --- | --- |
| thumbnail | 1280x720 | photo graded to navy, 2-5 words left (max 3 lines), one accent word, accent bar. No logo, keeps clear of the timestamp corner |
| short_cover | 1080x1920 | category label + small mark at y=200, headline under it, subtitles centred at y=1260; safe: left 70, right 190, top 180, bottom 470 |
| subtitle_frame / ass_style | | burned-in subtitle look; `ass_style()` gives the same style line for ffmpeg |
| title_card | 1920x1080 | after the cold open, about 2 s |
| chapter_card | 1920x1080 | CHAPTER N, title, years |
| lower_third | 1920x1080 PNG | name + role on a navy plate with accent edge |
| end_card | 1920x1080 | last 20 s, two 740x416 slots + subscribe circle for YouTube end-screen elements |
| playlist_cover | 1280x720 | category, series name, episode count |
| watermark | 300x300 PNG | simplified mark (mono or colour) |
| banner | 2560x1440 | everything inside the 1546x423 all-devices area |

Categories: history (navy+gold), technology (navy+blue), world (navy+gold, red second), future (navy+blue, violet second).
Maps: water #0B1733, land #1B2F57, borders #B8C1D1 at 45%, highlighted territory in the category accent.
