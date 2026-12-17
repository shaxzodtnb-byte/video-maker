# Dec 18 status (written Dec 17, ~11:30 HKT, scheduled run)
Dec 17 topics (mice lights, Ruby mail, Christmas Seals) got no approval in this chat -> not uploaded by this routine.
Stats Dec 17: EFS 8 subs, 8,399 views, 32 videos. Best recent: solar-storm Shorts l7J3OIEPZlg 188, gPpYdLrZAoE 161; bank/money story Shorts 16-51; long videos HB6pwtsvmeY 12, S8L9kcoymCo 5, JzeFNqJf7SU 3, Freedom's Eve 2, harvest-now 0. Starik: 0 videos.

Proposed Dec 18 (ET):
1. Starik 07:00 ET (12:00 UTC, 20:00 HKT): "Tiny Mice Fix the Christmas Lights" drafts/1217-starik-mice-lights.md. Competition recheck: 0. Gemini 6/10 (was 8.5).
2. Starik 16:00 ET (21:00 UTC, 05:00 HKT Dec 19): NEW "A Christmas Tree for the Birds" drafts/1218-starik-bird-tree.md. Competition: 2 unrelated. Gemini 7/10.
3. EFS 14:30 ET (19:30 UTC, 03:30 HKT Dec 19): "How a One-Cent Sticker Helped Fight Tuberculosis" drafts/1217-efs-christmas-seals.md (script, v1/v2 renders, thumbnails exist). Competition: old/small + 1 Short (Dec 8 2026). Gemini 3/10 as a long video (channel long-form gets ~0 views), suggests a Short too.
Dropped: Shovel Crew -> near-identical Short "He Shoveled Her Driveway in Secret All Winter" (Little America Tales, Dec 15 2026).
Nothing rendered or uploaded in this run.

## Update Dec 17 (later, user approved starting; each video judged against plan/quality-rubric.md)
- Rubric agreed with Gemini: plan/quality-rubric.md (S>=90 upload; A 75-89 fix; B 60-74 rewrite; C drop).
- EFS long "LA plague 1924": v1 rendered (story/la-plague-v1.json, release la-plague-v1, 3:17). Gemini 55/100 = C (visuals: modern stock mismatched, clips repeated). My own score ~55. NOT uploadable.
- Fix in progress: 28 vintage-style illustrations via Kaggle SDXL (kaggle/plague-il.json -> release kg-plague-il, files p1_0.png..p28_0.png). Hugging Face ZeroGPU daily quota was exhausted (t2i-plague-il only 5/28 images; Pollinations returns 402).
- When kg-plague-il is ready: cp drafts/la-plague-v2.story.json story/la-plague-v2.json and push (renders ~4.3 min video with sounds). Then view check sheets, ask Gemini to score, cut 3 vertical Shorts (own vertical edit, not center crops), thumbnail 1280x720, upload only if S.
- Starik (mice lights, bird tree): NOT started. Needs FLUX + Wan 2.2 on HF ZeroGPU: blocked until the quota resets, or use Kaggle (kaggle/starik-img3.json, bub-i2v.json are the earlier examples).
- Notes: Gemini suggested "anti-Mexican scapegoating" angle: not sourced, not used. Free-source facts only (Anderson 1978 PHR, CDC stats page, USC Dornsife, Homestead Museum).
