# Dec 14 status (written Dec 13, 11:45 HKT, scheduled run)
Asked owner for approval (Telegram msg 37 + chat). NOTHING rendered or uploaded yet.

1. Starik 07:00 ET Dec 14 (20:00 HKT): "The Bubble That Froze" -> script drafts/1213-starik-frozen-bubble.md (carried over; images t2i-bubble/bubble2 exist, animation missing).
2. Starik 16:00 ET Dec 14 (05:00 HKT Dec 15): "The Surprise Shovel Crew" -> drafts/1213-starik-shovel-crew.md. Gemini 5/10 (slow). Its hook idea "Theo buried upside down" rejected for kids safety (imitable); keep Pebble sneezing out of the snow pile but make it funnier/faster.
3. EFS 14:30 ET Dec 14 (03:30 HKT Dec 15): "The Earliest Sunset of 2026 Already Happened" -> drafts/1214-efs-earliest-sunset.md.

Blocker: no GPU for Starik animation. HF ZeroGPU quota exceeded (t2i gpucheck 02:45 UTC Dec 13, i2v-bub0). Kaggle T4 bub-i2v: CUDA OOM at 81 frames -> next try: enable_model_cpu_offload / vae tiling, 33-49 frames, 480x832.
Fix in plan/us-events.md: solstice is 3:50 p.m. EST Dec 21 2026 (9:42 p.m. was 2027).
