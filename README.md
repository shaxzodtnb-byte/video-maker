# video-maker

Makes narrated videos from freely licensed stock clips. No paid services.

- `search/<name>.json`: queries. Result: a picture sheet of matching clips.
- `jobs/<name>.json`: scenes, narration, text. Result: a 1080p MP4, a small preview and a check sheet.

Pushing a file to `main` starts the work. Results appear under **Releases**, named after the file.
Voice: Kokoro (Apache-2.0). Music: made by `music.py`. Clips: Pixabay (search) or Pexels, credit the authors in the description.
`PIXABAY_API_KEY` goes into Settings > Secrets and variables > Actions, never into a file.

## Agentlar jamoasi (`agents/index.html`)

Uchta agent Gemini API orqali ishlaydi (Claude ishlatilmaydi):

- **Bosh agent** — mavzudan reja tuzadi, vazifa beradi, taqdimotga ruxsat beradi.
- **Taqdimot agenti** — slaydlar va nutq matnini yozadi, so'ng ovoz bilan taqdim etadi.
- **Nazorat agenti** — slaydlarni baholaydi (1–10); 8 dan past bo'lsa tuzatishga qaytaradi (2 martagacha), taqdimotni kuzatadi.

Faylni brauzerda oching, Gemini API kalitini kiriting (aistudio.google.com/apikey), mavzu yozing, «Boshlash»ni bosing.
Ofisda har bir agent o'z xonasidagi odamcha: bo'sh paytda yuradi, suv ichadi, sport qiladi yoki dam olish zonasiga chiqadi (divan va televizor, qahva, puflama kreslo, o'yin avtomati, stol tennisi). Ish kelganda kompyuterga o'tirib ishlaydi. Agentlar eshiklar orqali bir-birining xonasiga o'tib majlis qiladi (reja, tuzatishlar, hisobot). Nazorat agenti boshqalarning kompyuterini lupa bilan tekshirib yuradi. Taqdimotni Bosh va Nazorat agentlari Taqdimot agentining xonasida tomosha qiladi. Kalit faqat brauzerda qoladi («eslab qolish» belgilansa localStorage'da).
«Demo» tugmasi kalitsiz, tayyor javoblar bilan ishlaydi. «⬇ HTML» tayyor taqdimotni alohida fayl qilib yuklaydi.
