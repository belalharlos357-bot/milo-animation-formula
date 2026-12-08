# Scene-Locked: The Milo Animation Formula

[![make.fun · Scene-Locked: The Milo Animation Formula](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/belalharlos357-bot/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/belalharlos357-bot/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Competition: https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d
Repository: https://github.com/belalharlos357-bot/milo-animation-formula

An entry for the make.fun **Scene-Locked: The Milo Animation Formula**
bounty: a formula a studio could hand to a model — prompt template,
workflow, tool chain with settings, and a scene-by-scene application
to Milo the Orange Cat and the Rain Lantern, from the first rainy
street to the lantern's glow.

## The formula

The entry is a 996-character scene-locked formula built for the
competition's 1000-character gate:

- **LOCK** — one verbatim character string pasted into every prompt
  (small orange tabby, cream chest/paws, amber stripes, torn left
  ear, green eyes, red collar+brass bell, 2D watercolor), backed by a
  4-view reference sheet attached as the character reference.
- **SCENES** — five paste-ready scene lines (rainy alley dusk →
  awning flicker → gust shield → amber bloom → dawn walk home), each
  with shot size and camera move.
- **SOUND** — one unbroken rain bed at -18dB, a 220Hz lantern hum
  mapped per scene, a piano E-G-B motif, one reused meow sample,
  thunder and voice rules.
- **TOOLS** — ComfyUI SDXL + IP-Adapter 0.8 + ControlNet depth 0.6
  stills (1344x768, CFG 6.5, seed 4242), Runway Gen-4
  References/Kling image-to-video from first/last frames at 24fps,
  one teal/amber LUT.
- **CHECK** — a per-clip acceptance list; any drift regenerates at
  seed+1.

## How it runs

`main.py` (Python standard library only) writes the formula to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, default
`/output`), creating the directory if needed and setting mode 0644.
Before writing it self-checks the competition gate — UTF-8 text of
1 to 1000 characters, not only white space — and still writes the
file before exiting non-zero if that check ever fails.

```sh
python3 main.py
```

## Verification

Gate measurements, sandbox simulation runs, adversarial comparison
against control formulas, fact checks, and file hashes are recorded
in [VERIFICATION.md](VERIFICATION.md).

## License

MIT — see [LICENSE](LICENSE).
