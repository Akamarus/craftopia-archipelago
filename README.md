# Craftopia Archipelago

**Turn an open-world crafting adventure into a connected multiworld run.**

An unofficial integration for **Craftopia — Seamless World** and [Archipelago](https://archipelago.gg/). Complete activities in Craftopia to send rewards across a shared game session, then use incoming equipment, crafting and skill unlocks to progress toward a regional goal.

[**Download v1.20.0**](https://github.com/Akamarus/craftopia-archipelago/releases/tag/v1.20.0) · [Installation](docs/INSTALLATION.md) · [Project documentation](docs/README.md) · [Report an issue](https://github.com/Akamarus/craftopia-archipelago/issues)

**Windows PC · Archipelago 0.6.8 · Experimental regional alpha**

## The experience

Craftopia combines exploration, crafting, combat and automation in an open world. This integration turns those overlapping systems into a configurable progression network: a mission in one game can unlock a production system or equipment tier in another.

- **Choose a run length.** Six cumulative regional endings span Geezah through Brigandine Valley. By default, complete the final region's tower and main dungeon. With randomized eras, reach the target era and clear that dungeon.
- **Turn exploration into checks.** Selected missions, mission-category rewards, one-time Soul Orbs, map challenges, tower repair stages, age evolutions and main dungeon clears send rewards. Respawning chests are excluded.
- **Build around incoming unlocks.** Progressive equipment permissions, production systems, skill trees, Skill Points, Slates of Growth and Soul Orb Currency shape the run. Equipment is still crafted or found; new regional seeds also grant a starting weapon kit.
- **Stay in the game.** The F8 Field Guide provides connection controls, enrollment, progression totals, unlock information and received-item history. Notifications explain incoming rewards and blocked actions.
- **Return to the same adventure.** Character enrollment and reward delivery are persisted, with reconnect recovery and safeguards against duplicate starter rewards.

## Get started

1. **Install the release.** Download and extract `Craftopia-Archipelago-1.20.0-Windows.zip`. Close Craftopia and run **Install Bundled Build.cmd**. The package includes its runtime; no compiler or separate Python installation is needed.
2. **Generate a room.** Give the host the included `craftopia.apworld` and your edited `Craftopia.yaml`. Use **Archipelago 0.6.8**. Choose `geezah` for a short first run; the template defaults to `brigandine`. Keep `game: Craftopia` and the `Craftopia:` section capitalized exactly.
3. **Connect and enroll.** Start a fresh character/world, open **F8 → Connection**, enter the room details and select **Start this seed with this character**. Return with the same character when resuming the seed.

Back up saves and AP records before playing. **Code → Download ZIP** is the source repository, not the playable package. The [setup guide](docs/INSTALLATION.md) covers updates, returning to a run, removal and troubleshooting.

> **Former Workshop users:** Workshop distribution is retired. Use **Install Bundled Build.cmd** to select the downloaded release. The legacy `Setup.cmd` can select an older Workshop copy.

## Regional progression

| Ending region | Checks with orbs + challenges | Victory requirements |
| --- | ---: | --- |
| Geezah | 129 | Geezah tower + Ruin of Beginning |
| Millewind | 181 | Millewind tower + Old Garden of Undead |
| Yarden Mountain | 257 | Mountain tower + Ruin of Hunters |
| Yarden Ruin | 261 | Ruin tower + Old Garden of Storms |
| Owatatsu | 324 | Owatatsu tower + Labyrinth of Torrent |
| Brigandine | 389 | Brigandine tower + Old Garden of Massacre |

**Optional material filler.** Set `material_filler: true` for three-unit ore and crafting rewards in place of surplus skill points. Ore ranges from copper through the ending's metal tier. This experimental setting defaults off. Use a fresh character and world, and leave inventory space for delivery.

**Optional Progressive Era mode.** Set `randomize_eras: true` before generation. Use the matching APworld, bridge and mod with a fresh single-player world. Each item advances one age automatically. Tower stages still send checks and can contain progression. The six endings require 1, 2, 3, 4, 4 or 5 upgrades respectively. Age checks are removed, reducing the table's counts by 1, 2, 3, 3, 4 or 4 respectively. Equipment tiers and target ages follow the [regional caps](docs/REGIONAL_RUNS.md).

Each ending includes earlier regions. Totals reflect the supplied configuration with Soul Orb and challenge checks enabled; checks beyond the ending region are excluded. In v1.20.0, uncaged, water-caged and stone-caged Soul Orbs can hold progression; four ice-caged orbs remain non-progression pending fire-access logic. Individual terrain routes remain under review. See [regional rules](docs/REGIONAL_RUNS.md) for dependencies and assumptions.

**Exploration pacing.** With Soul Orbs enabled and challenges off, Millewind starts with 58 of 161 checks in logic. You can still explore and send checks early. The update also adds advanced station support and moves copper weapons and shields to Tier 1.

**The 59 map challenges are optional**, selected by ending region: 10 / 20 / 42 / 42 / 49 / 59. Each replaces its native Slate of Growth with an AP check and adds one slate to the randomized item pool. Cyan map markers show selected challenges immediately and turn gray after completion. Surfing and the empty crystal course remain excluded. These checks require a newly generated seed and the matching mod/bridge. Native challenge completion and marker appearance still need controlled gameplay validation.

## How it works

Three components connect seed generation to the running game:

```mermaid
flowchart LR
    W["APWorld · Python"] -->|"Options, locations and rules"| G["Archipelago generation"]
    G -->|"Generated room"| S["Archipelago server"]
    S <-->|"Checks and received items"| B["Local bridge · Python"]
    B <-->|"Local WebSocket"| M["Craftopia mod · C# / BepInEx"]
    M <-->|"Game events and unlock enforcement"| C["Craftopia · Seamless World"]
```

| Component | Responsibility | Source |
| --- | --- | --- |
| APWorld | Defines items, locations, options, regional access rules and victory conditions used during generation. | [worlds/craftopia](worlds/craftopia/) |
| Bridge | Connects the game to the AP server, exchanges checks and rewards, and manages delivery state. | [client](client/) |
| Game mod | Observes in-game accomplishments, enforces unlocks, applies rewards and presents the Field Guide. | [mod/CraftopiaArchipelago](mod/CraftopiaArchipelago/) |
| Distribution tools | Package the mod, bridge runtime and APWorld; install the build and validate release contents. | [tools](tools/) |

The central engineering challenge is keeping generated reachability consistent with actual game requirements while preserving progress across disconnects and reloads. The project uses versioned catalogs, explicit character enrollment and persisted delivery records to support that boundary. Build instructions and state-compatibility rules are in the [developer guide](docs/DEVELOPMENT.md).

## Status and scope

**v1.20.0 is an experimental regional alpha**, targeting Windows, BepInEx 5 x64 Mono and Craftopia's Seamless World version. The observed game baseline is **20260825.1206**. New placement rules require a new seed. The updated mod applies station fixes and revised copper tiers to existing regional sessions too.

- **Supported play model:** single-player Craftopia connected to an Archipelago multiworld. Other players can be playing different games.
- **In development:** native Craftopia co-op, including a shared AP slot and separate slots in one world. This is distinct from cross-game multiworld support.
- **Still under validation:** individual orb routes, later-region combat and crafting coverage, and native visual/input acceptance for Soul Orb map markers and Field Guide pause behavior.

Regional logic uses vanilla Tamer capabilities; a separate Tamer mod is optional. The 48 presumed legacy equipment items remain outside active progression review.

Recorded validation includes completed Geezah and Millewind playtests, a 50-player generation with 50 different games, a Craftopia item-placement audit, and AP 0.6.8 Ionium tests. These establish specific tested behavior, not every possible seed or gameplay route. See the [generation audit](docs/GENERATION_AUDIT_20261027.md), [release notes](docs/RELEASE_v1.20.0.md) and [testing guide](docs/TESTING.md).

## Explore the project

| For players | For developers |
| --- | --- |
| [Installation and troubleshooting](docs/INSTALLATION.md) | [Build and validation guide](docs/DEVELOPMENT.md) |
| [Regional runs and goals](docs/REGIONAL_RUNS.md) | [Progression evidence](docs/VERIFIED_PROGRESSION_v1123.md) |
| [Latest release notes](docs/RELEASE_v1.20.0.md) | [Generation audit](docs/GENERATION_AUDIT_20261027.md) |
| [Testing and bug reports](docs/TESTING.md) | [Roadmap](docs/ROADMAP.md) |

Maintained by [Jack Burke / Akamarus](https://github.com/Akamarus) · [Portfolio](https://jackburke.dev)

This is an independent project, not an official Craftopia or Archipelago release. Game assemblies, saves, credentials and local delivery records are not distributed in source. Third-party runtime license information is included by the release packager; the repository does not currently specify a project-wide source license.
