# STRATEGY — Best AI Video Formula for Animation ($2)

## Bounty
- Slug: `u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`
- Title: "Best AI Video Formula for Animation — Lock Character, Sound & Quality"
- Prize: $2 total (1st $0.91 / 2nd $0.64 / 3rd $0.45). Deadline 7 Dec 2026 23:30 WIB (16:30 UTC).
- Judging: pairwise AI-judge (z-ai/glm-5.3-flash), blind rounds; 3 rounds, last at deadline.
  Criteria in order: (1) full formula (template + workflow + tool chain + settings +
  per-scene prompts), (2) character lock, (3) sound lock, (4) quality lock,
  (5) clarity/repeatability with scene-by-scene application.
- Gate: `/output/entry.txt` UTF-8, 1–1000 chars, not whitespace-only.

## Why this entry can win
- **Concrete, not generic.** Real tools (Midjourney v6.1, Kling 2.1, ElevenLabs,
  CapCut) and real numbers (seed 42, 5s clips, motion 4/10, 1080x1920, 24fps,
  rain -18dB, piano 60 BPM, mix -14 LUFS, --cref --cw 100).
- **One WOW trick:** the verbatim LOCK-BLOCK + character sheet as `--cref --cw 100`
  in every scene, with "regenerate at seed 42, don't tweak the words" as the
  drift-fix rule — a specific, testable lock, not "use a good AI".
- **Covers all 5 judge criteria in order:** template (§2), workflow (§3),
  character (§1), sound (§4), quality (§5), Milo applied scene-by-scene,
  carry-over rule at the end.
- **Density:** 998 chars — every sentence earns a criterion point; no filler.

## Risks
- Pairwise judge rewards completeness; entries with longer scene prompts could
  outscore on criterion 1. Mitigated by keeping per-scene prompts (MILO S1–S3)
  plus the carry-over rule inside the 1000-char cap.
- Blind rounds: no live rank until results; nothing to do about it.
