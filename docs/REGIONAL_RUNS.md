# Regional runs through Brigandine Valley

| Ending | Dungeon readiness age | Maximum weapon, shield, head and body tier | Progressive Era copies if enabled |
|---|---:|---:|---:|
| Geezah | 2 | 2 | 1 |
| Millewind | 3 | 3 | 2 |
| Yarden Mountain | 4 | 4 | 3 |
| Yarden Ruin | 5 | 5 | 4 |
| Owatatsu | 5 | 5 | 4 |
| Brigandine | 6 | 6 | 5 |

The tier is a ceiling on AP permissions. Recipes, materials, blueprints and drops still determine what can be obtained. A starter cannot exceed the ceiling. Guns start at Tier 3 and auxiliary equipment stays at Tier 1. Armor is optional. Yarden Ruin and Owatatsu share the gold tier. Brigandine adds platinum. Tier 7 is reserved for future expansion.

Standard runs retain native evolution costs, the existing age checks and tower plus dungeon victory. Age targets in standard runs describe generation logic. They do not cap manual evolution. Randomized runs use the receipt count and dungeon victory instead. Use a fresh seed with matching components.

Yarden Mountain and Ruin endpoints are implemented for targeted testing. See
[Yarden runs](YARDEN_RUNS.md) for check boundaries, material assumptions and required
game settings. Existing Geezah/Millewind contracts described below remain unchanged.

Use `logic_mode: regional`, `ending_region: geezah` or `millewind`, and the instance mission catalog. These are experimental capability models for new seeds. The historical `geezah_pilot` remains separate with its original dungeon-only goal and original milestone catalog.

Current profiles are `regional_geezah_20261017_r6` and `regional_millewind_20261017_r1`, using `milestones_20261017_r2`. Geezah selects 52 missions and 16 milestones (68 checks), optionally adding its 51 native-field soul orbs. Millewind includes every Geezah mission/milestone plus tower stages3010–3012, age4001 and dungeon4101 (73 checks before optional orbs). Millewind optionally includes88 native-field orbs across both regions, for161 total checks. Categories28 (members529/530) and141 (512/513) are included in both. Category141 is excluded as a source for mission513, preventing its own reward tutorial from proving itself. No additional unverified missions are selected.

With `randomize_eras: true`, milestone schema 2 removes age checks and uses the regional receipt target. The bridge stores AP indices, sends the cumulative count on login and receipt, and waits for the bound world to confirm the target before declaring victory alongside server confirmation of the dungeon. Manual evolution is blocked before payment on bound worlds. Never switch back to a vanilla save to test delivery. The toggle defaults off. The following tower goals apply to the default mode.

Geezah victory requires tower stage3 (3002) and Ruin of Beginning (4100). Millewind victory requires Millewind tower stage3 (3012) and Old Garden of Undead (4101, native dungeon source2). Geezah completion alone never grants Millewind victory. The bridge requires actual server-confirmed goal locations. Legacy objective/age/boss goal switches add no extra requirements in regional mode.

## Identity and region evidence

The installed native dungeon name term `800_DungeonName/2`, dungeon asset40808 (Story/Reaper20), establish its Story dungeon identity; the user-completed workbook sheet1 Q025 row31 identifies it Old Garden of Undead as Millewind's main dungeon (remembered region binding; native entrance coordinates were not established). See [Millewind evidence](research/millewind-20261017/README.md). The earlier guessed dungeon source1 is not reused for new sessions; historical catalog mappings remain frozen.

For new regional seeds, the generator models exploration in stages. Within Geezah it counts 11 orbs within 300 horizontal units of the playtest base (X −2183, Z −984) immediately, 19 more through 600 units with Smelting, and the remaining 21 with Smelting and Cooking. These distances are pacing assumptions. Later regions' orbs and challenges use the previous region's dungeon readiness in addition to their existing rules. No dungeon clear, new AP item, or in-game restriction is added. Early checks send immediately. A tracker may show these locations out of logic until the modeled requirements are met.

Millewind membership uses native field `GrassField01`, not distance to a tower. Its environmental type does not require heat protection. Region membership limits selected checks, not physical travel. Orb access revision `soul_orb_access_20261107_r1` allows progression on 202 uncaged, 18 water-caged and 15 stone-caged orbs. Water cages require the modeled water-bucket capability; stone cages use enemy attacks without an AP unlock. Four ice cages remain non-progression pending a modeled fire source. Regional item deadlines apply to orbs. Terrain traversal still assumes climbing, building, gliding and campfire updrafts; cage classification does not verify every approach. See [the barrier audit](research/orbs-20261107/README.md).

## Opening progression

Smelting and Cooking are randomized into 18 selected opening missions accessible without AP permissions. Exclusions must leave enough distinct eligible destinations. They are not starting grants. Four Skill Points are progression: three support the optional Geezah Tamer route and one supports healing magic. Surplus copies are filler.

Tower3806 uses local Stone698, Sand752, Log746, Old Rag3400 from Straw2454, Sheep Wool758, Leather683, Copper Ore699 and Small Placeable Torch5123. Its recipes and source-age0 evolution costs come from `progression_audit_20261016_r2`. Stone/log gathering, wildlife, local sand and local age-material availability remain explicit repeatable-resource assumptions.

Regional copper swords (one- and two-handed), bow, spear, katana, magic staff and shield require Tier 1 in their respective categories. Native age and ingredient requirements still apply. Combat checks retain their separate regional thresholds.

Skilled and Master versions of manual stations follow their base station permissions. Chemistry Lab Table uses Alchemy and Top Grade Cooking Pot uses Cooking. Landscaping Workbench and the Well use native requirements. Automatic machines require Automation plus the corresponding Smelting, Cooking or Equipment Care permission where applicable. Assembly and furniture machines require Automation alone.

Furnace construction requires raw age1, a workbench and materials; operating it requires Smelting. Copper ingots support the blacksmith and cooking pot. Farm use requires Farming, the wheat field and crafted buckets filled at water. Buckets are replenishable from stone/log recipes; cooking water consumes filled bucket839 and yields Water811, with no assumed guaranteed bucket return.

Live observations corrected two earlier rules: mission67's campfire updraft does not require Cooking, and the Geezah dungeon Bow route can succeed at raw age0. Metal gear routes retain their actual station/age requirements. The model offers Sword, Bow and Tamer alternatives for Geezah. These combat estimates remain experimental.

## Millewind materials and age

The native tower UI enables age evolution on a completed world heritage tower without requiring a particular tower ID. A completed Geezah tower therefore supports raw age1→2; requiring completed Millewind tower3807 would incorrectly create a cycle with its raw-age2 recipes. This transition costs500 gold plus the audited local materials6575–6578. The model explicitly assumes renewable local-material sales through the constructed market can supply500 gold; this remains an experimental acquisition assumption, not a starting currency grant.

| Capability | Requirements |
| --- | --- |
| Iron712 | Furnace, raw age2, Smelting, Iron Ore700; local ore harvesting remains an assumption. |
| Aging Facility416 | Workbench, raw age2, iron, stone and Bone695; night skeleton combat uses the opening Sword route. |
| Grease2458 | Aging facility, raw age2, Equipment Care, Raw Flesh2050 from wildlife. |
| Bioethanol2452 | Aging facility, raw age2, Equipment Care, Wheat2055 from Farming. |
| Paper2457 | Workbench, raw age2, straw and Cooking-produced Water811. |
| Small Generator2000 | Workbench, raw age2, iron, Cogwheel2451 and logs. Player operation produces Battery2100; no Tamer or perpetual captured-enemy assumption. |
| Cogwheel2451, Bolt3468, Spring3469 | Workbench, raw age2, audited iron/copper recipes. |
| Ceramic3470 | Furnace, raw age2, Smelting, Clay3450 (sand/water) and Charcoal749 (logs). |

Tower3807 stage1 costs Paper2457×20 and Grease2458×20; stage2 costs Battery2100×20 and Bioethanol2452×20; stage3 costs Cogwheel2451×20, Bolt3468×20, Spring3469×20 and Ceramic3470×20. Each stage requires its predecessor. The graph models renewable capabilities, while these quantities remain charged by vanilla gameplay.

The generator output is tied to the inspected item2000 prefab, not Battery's inactive recipe metadata. See [utilities evidence](research/2026-10-16-remaining/utilities.md). Equipment Care is added to the Millewind permission pool. The modeled dungeon route uses Iron One-Handed Sword46: raw age2, blacksmith family20017, Iron712×3, Log746×2, Leather683×1 and three progressive Sword copies. The exact recipe is recorded in installed capture `craftopia_diag_20261016_181842_9364a392874f467b9334b501b2962ae0.json`; combat sufficiency remains an explicit conservative playtest assumption. Mandatory armor is not invented.

## Compatibility and validation

New contracts require newly generated seeds and fresh-character/world enrollment. Existing played slots, ledgers, frozen IDs and pilot sessions must not be rewritten. Protocol2 equipment behavior remains required. The new milestone catalog preserves historical catalog validation for old sessions while correcting only new-session dungeon identity.

Tests cover exact cumulative selection, category-cycle prevention, all graph nodes under full permissions, production gates, both goal conditions and100 actual AP0.6.8 fills with full reachability spheres. Model reachability is not proof of physical-game combat or harvesting sufficiency. Geezah and Millewind have reached victory in owner playtests; future expansion uses [targeted live validation](TARGETED_REGIONAL_VALIDATION.md) for new assumptions, with occasional representative full runs rather than a mandatory playthrough per region.

## v1.19.0 map challenges (2026-11-07)

Catalog `milestones_20261107_r5` appends 59 IDs5001–5063 (excluding32,44,45,46) and preserves the older catalogs. `enable_challenge_checks` defaults on in new regional seeds; disable it to retain the prior location counts. Each added check adds exactly one useful Slate of Growth (AP item39, game item2402), which can be placed across games. Victory remains the regional tower and dungeon pair.

| Ending | Added challenges | Total with Soul Orbs |
| --- | ---: | ---: |
| Geezah | 10 | 129 |
| Millewind | 20 | 181 |
| Yarden Mountain | 42 | 257 |
| Yarden Ruin | 42 | 261 |
| Owatatsu | 49 | 324 |
| Brigandine | 59 | 389 |

Balloons require a usable Bow or Gun and ammunition. The gun route uses Flintlock Carbine104 (blacksmith/raw age2/iron20) and Old-model Gun Bullet188 (blacksmith/raw age2/iron1 + black powder1, output10), verified in the Yarden20261022 diagnostic. Gun permissions must reach tier3. Black powder recursively requires sulfur, saltpeter and charcoal; saltpeter uses the verified renewable feces/Equipment Care route. Geezah has no modeled gun crafting route, so its balloon route uses the Branch Bow and arrows.

Gliding uses the ordinary glider; crystal collection uses normal movement; enemy challenges require tier2 in a weapon family (staff also needs usable Magic). Graves require the ordinary stone-tools/pickaxe capability. Surfing44–46 and empty crystal32 are not checks and keep their native rewards.

The mod validates both definition ID and physical starter position. A successful selected clear is journaled before suppressing only its native slate; money, XP and completion animation remain vanilla. The bridge deduplicates observations; received slates use separate character-bound receipts and save verification. New capability negotiation prevents old clients from accepting challenge seeds.

Selected challenges require a verified connected session. If unavailable at success, the native failure/reset path leaves the course retryable; reconnect and retry it. This is not native offline-clear reconciliation. Already journaled wins replay after reconnect. Excluded/unselected courses remain vanilla, including while disconnected. Existing seed definitions are not rewritten by installing the new mod.

Automated coverage is not a live-game acceptance test. Before release, test one actual clear, unchanged XP/money, one slate delivery, full inventory, save/reload, duplicate completion, mid-course disconnect/retry and excluded-course behavior. See the implementation plan and challenge research for evidence.

Challenge map tracking uses cyan markers immediately across the selected seed regions, gray after local completion or an AP-confirmed check, named tooltips, and a separate hide-completed toggle. Yellow Soul Orb markers retain their existing behavior. Only selected challenge checks are marked; excluded surfing and empty crystal courses are omitted. Marker completion is display-only and cannot submit checks.
