# Soul Orb barrier audit — 2026-11-07

Installed game build: 20260825.1206. Scope: 239 native-field Soul Orbs in the supported regions through Brigandine. Stable AP addresses and coordinates are preserved.

| Region | Uncaged | Water cage | Stone cage | Ice cage |
| --- | ---: | ---: | ---: | ---: |
| Geezah | 41 | 3 | 7 | 0 |
| Millewind | 34 | 1 | 2 | 0 |
| Yarden | 41 | 6 | 2 | 0 |
| Owatatsu | 45 | 3 | 3 | 0 |
| Brigandine | 41 | 5 | 1 | 4 |
| Total | 202 | 18 | 15 | 4 |

## Evidence and rules

Scene level11 Soul Orb spawner GUIDs were joined to their ancestor map-gimmick spawner prefab references. Those references identify fire, stone and ice cage prefabs. Object names alone are unreliable. Source hashes and per-orb scene paths are retained in the access catalog; no game assets or decompiled source are distributed.

Native fire-cage handling requires Water_Normal damage. The existing water-bucket capability (mission105) models an empty bucket plus a water surface, available without AP unlocks. It does not require Cooking or Farming. Native stone cages ignore direct player damage; the user confirms luring an enemy attack clears them. They therefore require traversal but no special AP item. Individual enemy lure paths have not been playtested.

Native ice cages require fire damage. Their four IDs are -1606415265, -344326076, -88875197 and 1707725832, all in Brigandine. They remain randomized with non-progression rewards until a dependable fire route is modeled.

235 orbs can hold progression. Local placement deadlines use each orb's actual region, preventing later orbs from being treated as Geezah destinations. Existing opening-production placement constraints are unchanged.

## Limitations

This is a complete cage classification for the supported catalog, not a complete live traversal audit. All orb rules retain the existing campfire-updraft capability and assume climbing, building and gliding suffice for regional terrain. Unresolved ice checks remain logically reachable for non-progression rewards, not proven clearable. The external map's generic orb markers did not distinguish cages.

Changes affect newly generated seeds; existing seeds keep their placements. This is a local candidate, not a published release.

## Files and validation

[orb-barriers.csv](orb-barriers.csv) lists every GUID, AP address, position, region, barrier, eligibility and clearing requirement.

AP 0.6.8: five focused orb regression tests and 25 regional tests pass. Packaged candidate generation passes 72 cases across six endings, three starting combat choices and solo/mixed-game/two-Craftopia/Craftopia-as-second-player arrangements. These automated checks do not establish individual terrain accessibility.
