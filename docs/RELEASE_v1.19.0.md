# Craftopia Archipelago 1.19.0 — Challenges Alpha

Windows build for Craftopia Seamless World and Archipelago **0.6.8**. This is an experimental prerelease for testing the new challenge checks and map tracking.

## Downloads

- **Players:** extract `Craftopia-Archipelago-1.19.0-Windows.zip`, close Craftopia, and run **Install Bundled Build.cmd**. The mod and Python bridge runtime are included.
- **Hosts:** install `craftopia.apworld` in AP 0.6.8's `custom_worlds` folder, restart the generator, and use `Craftopia.yaml`. Keep `Craftopia` capitalized exactly. The template defaults to Brigandine; choose `geezah` for a short run.
- **New checks require a new seed and fresh character/world enrollment.** Installing this update does not add locations to an existing seed. Preserve saves and AP records when upgrading.

## Changes

- Add **59 confirmed map challenges**, selected cumulatively by ending region: 10 Geezah, 20 Millewind, 42 Yarden Mountain/Ruin, 49 Owatatsu, 59 Brigandine.
- Replace each selected challenge's native Slate of Growth with an AP check; add one Slate of Growth per challenge to the randomized item pool. Money and experience remain vanilla.
- Balloons require Bow or Gun capability with ammunition; gliding uses a normal glider; crystals use ordinary movement; enemy challenges require tier2 in a weapon family; graves require a pickaxe. Surfing and the empty crystal challenge remain excluded.
- Add **cyan challenge markers** immediately throughout selected regions, gray after completion, with named tooltips and a separate hide-completed toggle. Soul Orb styling remains unchanged.
- Allow progression items on uncaged, water-caged and stone-caged Soul Orbs. Water cages use water-bucket logic; stone cages allow enemy attacks. Four ice-caged orbs remain non-progression pending fire-access logic.
- Use separate persisted Slate delivery records and save verification, replay journaled wins on reconnect, and reject older clients for challenge-enabled seeds.
- Add the challenge toggle to the example YAML. With both orbs and challenges enabled, regional totals are **129 / 181 / 257 / 261 / 324 / 389**.

## Validation and limits

- 102 APworld tests and 72 packaged generation cases passed across six endings, three starting modes and four room arrangements. Exact challenge/slate counts were checked.
- Focused delivery, map and connection tests passed, including 97 bridge/host tests after marker integration, native map state/view tests, 97 currency/save assertions and five replacement-decision cases. These suites overlap; their counts are not additive.
- Packaged and installed bridge tests passed runtime isolation, seed discovery, authentication refusal, credential privacy and process exit. The earlier test hang was Windows socket initialization under the restricted test runner.
- **Live challenge reward replacement, save/reload, disconnect/retry and marker appearance remain unverified in gameplay.** Generation proves the modeled logic, not every physical course or combat requirement. The prior release's Ionium and 50-game results are not new validation of this build.
- Selected challenges require a verified connected session. If unavailable at completion, the course resets for retry after reconnection. Journaled wins replay; this is not native offline-clear reconciliation.
- Native Craftopia shared-world multiplayer remains in development. Single-player Craftopia connected to a cross-game AP room is supported.

Workshop distribution remains retired. Use the bundled installer; no building from source is required.
