# EFS — "Hackers Are Stealing Your Data They Can't Read. Yet."
Status: topic APPROVED by owner (Dec 14). Script drafted; clips + render not done. Upload only after owner approves the preview and gives a date.
Format: 16:9, ~6 min. Voice: af_bella, speed 1.0 (lighter, modern tech tone; chosen by Claude). Music: light electronic. Thumbnail made by Claude. No hype: no promise of a date for a quantum computer. Release: owner decides.
Competition (YouTube Dec 14): only the topic search done; explainers exist but few narrate it for general US viewers.

## Sources (description)
- NIST news, Oct 27 2026: https://www.nist.gov/news-events/news/2026/10/nist-report-provides-guidelines-transition-post-quantum-cryptography
- Help Net Security, Oct 28 2026: https://www.helpnetsecurity.com/2026/10/28/nist-post-quantum-cryptography-migration-roadmap/
- NIST FIPS 203 (check: https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.203.pdf)
Graphics: own diagrams (padlock, timeline). Footage: Pixabay/Wikimedia.

## HOOK (0:00-0:25)
Right now, somebody may be copying encrypted messages they cannot read, and storing them in a warehouse. They are not in a hurry. They are waiting for a machine that does not exist yet.

## PART 1 — The idea (0:25-1:40)
Government agencies have a name for it: "harvest now, decrypt later." NIST describes it as adversaries collecting sensitive data now with the intention of decrypting it when quantum technology matures.
Why is that worth doing? Because some secrets last a long time. A credit card number is useless in five years. Medical records, or government secrets, can matter for decades. Help Net Security says the risk matters most for information that must remain confidential for many years.

## PART 2 — What a quantum computer would break (1:40-3:00)
Today's internet security leans on a math trick: multiplying two huge numbers is easy, splitting the result back is brutally hard. Public-key systems like RSA rely on that. In 1994 mathematician Peter Shor described an algorithm that would let a large enough quantum computer do the splitting quickly.
Important: nobody has built that machine. NIST calls it a "cryptanalytically relevant quantum computer," and says only that it is "still in development." Neither NIST nor I can give you a date. Anyone who gives one is guessing.
It would not break everything. It threatens public-key methods. Encryption that uses a shared key, like AES-256, mostly needs longer keys.

## PART 3 — The fix is already written (3:00-4:20)
In August 2024 NIST released its first post-quantum standards, built to resist such a machine. One of them, FIPS 203, covers how two computers agree on a secret key. NIST says organizations might move this one first for data that must stay secret for a long time.
Some systems use a hybrid. NIST compares it to using two padlocks on a door instead of one: the old lock plus the new one.

## PART 4 — The deadlines (4:20-5:20)
In October 2026 NIST published a report on the transition. It says a 2022 national memo set 2035 as the target for finishing the move across federal systems. A newer executive order, EO 14412, tightens that: high-value federal systems must switch key exchange by 2030 and digital signatures by 2031.
These are rules for federal systems, not for your phone. Help Net Security notes they matter most to technology providers and anyone working with the government. And past switches took 10 to 20 years.

## ENDING (5:20-6:00)
So no, your messages are not being read today. The honest risk is later. What you can do: keep your apps and phone updated, because the switch will arrive as an update.
Subscribe: every week we explain one thing the news only mentions.

## Check before lock
- Do NOT say RSA is "deprecated in 2030 / disallowed in 2035" (only a news paraphrase; not read in the NIST report). Read NIST IR 8547 before locking.
- The Dec 2026 coalition / NSA warning item is NOT confirmed; leave out.
- "10 to 20 years" is attributed to Help Net Security only.
- Verify: Shor 1994, AES-256 statement against a NIST/IEEE source.
