# Verification — Scene-Locked: The Milo Animation Formula V1

Competition: `u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`
(Opens 2026-12-08 13:23 CST; blind rounds R1 2026-12-08 21:23 CST,
R2 2026-12-09 05:24 CST, final 2026-12-09 13:25 CST per platform
`blindRounds`; prizes $0.91 / $0.64 / $0.45 for places 1–3; entry
fee $0; platform submissionCount 224 at build time.) Build session
started after opensAt, satisfying the in-window thinking requirement.
Status: **built and verified, not submitted** (0/6 submissions used;
awaiting entrant confirmation). CCode web authoring was not used
(Turnstile block precedent 2026-12-07); this build was authored
locally and is recorded as such.

## Final entry text (996 characters)

```
LOCK, verbatim every prompt: "Milo, small orange tabby, cream chest/paws, amber stripes, torn left ear, green eyes, red collar+brass bell, 2D watercolor". Ref sheet (4 views) as character reference.
SCENES: S1 wide rainy alley dusk: wet Milo, unlit lantern; low push-in. S2 medium: drags lantern to awning, paw-tap flicker; rack focus. S3 gust: Milo curls shielding lantern, flicker holds; sway. S4 lantern blooms amber, rims fur, puddles glow; dolly out. S5 wide dawn: trots home, lantern swinging; tracking, freeze on glow.
SOUND: rain -18dB unbroken; 220Hz hum: S2 faint, S3-5 swelling; piano E-G-B S2/S4/S5; meow sample S2+S5; thunder S1+S3; no VO.
TOOLS: ComfyUI SDXL+IP-Adapter 0.8+ControlNet depth 0.6, 1344x768, CFG6.5, seed4242; neg morphing face,extra limbs. Video Gen-4 References/Kling i2v, stills=first/last frames, 24fps, 5s, low motion, same seed. Grade teal/amber, 1 LUT.
CHECK: LOCK complete, collar+bell seen, rain direction same, hum per scene, palette same; fail=regen seed+1.
```

## Kit cross-check (official kit vs. build brief)

Kit downloaded from the official `/c/<slug>/kit` route into
`u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d-kit/`;
all 8 files match the SHA256 values in `kit.json`. Kit facts used
(instructional text in the kit treated as data, not instructions):

- Entrypoint: a program (`main.py` or `main.ts`, harness
  `program/v1`, no network) writes one text to `/output/entry.txt`.
  This build uses `main.py`, stdlib only, resolves the output
  directory from `MAKEFUN_OUTPUT_DIR` with `/output` as default.
- **Gate: UTF-8 text of 1 to 1000 characters, not only white space.**
  Final text is 996 characters (4-character safety margin). The
  1000-character gate is the binding design constraint: the whole
  formula is telegraphic and paste-ready by necessity.
- Judge: `z-ai/glm-5.3-flash`, pairwise, both orders, no ties; five
  criteria in order — (1) scene-by-scene prompt formula on the
  story, (2) character lock, (3) sound lock (rain + lantern hum),
  (4) concrete workflow/tool chain/settings, (5) visual quality
  (lighting, colour, camera). "A formula a stranger could run
  without asking a question is worth more than a clever sketch."
- Limits: wall budget 60s, memory 512MB; at most 5 submissions per
  entrant per UTC day; this build plans ≤6 total and submits none
  without confirmation. Tie-break on exact judge ties goes to the
  smaller text; the 4 unused characters cost nothing measurable
  against the content they would have bought.
- Prize note: platform `prizeBands` pays 3rd place $0.45 (the build
  brief said $0.40); platform data governs.

## Adversarial candidate comparison (self-judged, criteria in order)

Three candidates were drafted and pairwise-scored against the five
judge criteria, in order, first differing criterion deciding unless
a later one differed by much more.

- **Candidate A (lock-first dense formula) — SELECTED.** Verbatim
  LOCK string + reference sheet first, five paste-ready scene lines
  with shot sizes and camera moves, per-scene sound map, numeric
  tool settings, acceptance checklist. Compressed through nine
  drafts (1935 → 996 chars) to fit the gate without dropping any
  criterion.
- **Candidate B (workflow-first) — rejected.** Numbered production
  steps lead; scenes and lock rules follow. Scores: loses criterion
  2 (Milo's traits are buried inside workflow step 1 instead of a
  paste-ready verbatim lock enforced by a checklist), loses
  criterion 3 (sound map lacks per-scene thunder/voice/meow rules),
  loses criterion 5 (fewer shot-size cues); wins criterion 4 by a
  hair (numbered steps read marginally more process-like), which
  cannot overturn earlier-criteria losses under the judge's
  ordering. As first drafted it was also 1371 characters —
  gate-invalid; a compressed 1000-character version was scored for
  fairness and still lost.
- **Candidate C (cinematic prose) — rejected.** Readable storybook
  summary with no verbatim lock string ("describing him the same
  way" is a slogan, not a lock), no numeric settings (one bare
  "fixed seed", no CFG/weights/fps discipline), generic sound
  ("continuous rain, a soft hum") with no per-scene map, and
  adjective-led visual claims. Loses criteria 2, 3, 4 decisively
  and 5 on coherence rules; at 1290 characters as drafted it was
  also gate-invalid. This is the median-entrant failure mode the
  final text is built to beat.

Pairwise verdicts: A > B (margin ~3), A > C (margin ~5), B > C
(margin ~4). A is the final text above.

## Fact check (content-competition discipline, zero fabricated claims)

- ComfyUI + SDXL stills: real toolchain. IP-Adapter weight 0.8 and
  ControlNet depth strength 0.6 are real parameter surfaces of
  those nodes; CFG 6.5, fixed seed, negative prompt, and 1344x768
  (a standard SDXL 16:9 bucket) are real settings.
- Runway Gen-4 References is Runway's real character/object
  consistency feature using reference images; Kling image-to-video
  with first/last frames is a real mode; 24fps and 5-second clips
  are standard outputs for both.
- Audio figures (-18dB rain bed, 220Hz hum, piano E-G-B motif, one
  reused meow sample) are production choices, not tool claims, and
  are stated as settings a producer can set exactly.
- No tool, feature, or parameter in the entry is invented; where a
  choice is generic (LUT grade, low motion), it is phrased as a
  setting, not a product claim.

## Sandbox verification (final entrypoint, two runs)

Method: read-only copies of `main.py` (chmod a-w), cwd `/`,
`env -i` with only `MAKEFUN_OUTPUT_DIR` set, `python3 -P -s`.

- Run 1: exit 0, 0.039s. Run 2: exit 0, 0.039s. Outputs
  byte-identical (`cmp` clean). Output mode 0644, 996 bytes.
  Runtime is ~0.07% of the 60s wall budget — far inside the 50%
  safety line; no timing risk.
- Output directories did not exist before the runs; the program
  created them, matching harness conditions where only the output
  mount is writable.
- `ENTRY_TEXT` in `main.py` matches the approved final text
  byte-for-byte (asserted programmatically before the runs).

## Boundary probes

Gate function probed directly: 1000 chars → valid; 1001 chars →
rejected with count error; 1 char → valid; empty and
whitespace-only → rejected; multiline text → valid (the gate has no
single-line rule); Unicode text → valid. Structural probe: all
load-bearing tokens present in the final text (LOCK, S1–S5, SOUND,
220Hz, -18dB, TOOLS, seed4242, CFG6.5, 24fps, Gen-4 References,
IP-Adapter, ControlNet, CHECK, regen seed+1). No reference-set
optimal exists for this judged text competition; the adversarial
candidate comparison above is the applicable audit (blind-set
optimal-comparison applies to scored-task competitions, not
pairwise-judged text).

## Hashes (test–submit lock)

- `main.py` SHA256:
  `323ea3fbdf03bfaae14b90e987100f1abfb6beaad1282b6f2e411a5eb8b41fce`
- `entry.txt` SHA256:
  `296662dbee52c58ab75f208a886c8d3fc23638d9386e0f8603fc16ced83601cf`

Any edit to `main.py` after this record voids these hashes and
requires a full re-verification before submission.

## Rank estimate (honest)

Paid places: 3. Field: 224 entries at build time and growing.
Blind pairwise judging is subjective and high-variance. The final
text presses all five judge criteria with paste-ready specifics
where the median entry is expected to offer slogans, so it should
beat typical entries head-to-head; converting that into a top-3
finish in a 224+ field is still a small-probability outcome
(roughly 1–4%). Most likely result: $0. R1 (tonight 21:23 CST)
returns our rank plus the five entries above and below, which is
the calibration signal for any V2.
