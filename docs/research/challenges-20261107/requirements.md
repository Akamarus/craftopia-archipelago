# Challenge requirements — installed build audit

These are source and asset findings, not playtested minimum equipment tiers.

| Family | Count | Timer range | Requirement or outstanding issue |
| --- | ---: | --- | --- |
| Balloon targets | 15 | 20–90 seconds | Destroy every spawned target. A bow and arrows provide a logical ranged route; alternate attacks and minimum range/damage still need validation. No bow-exclusive test was found in the objective counter. |
| Glider courses | 12 | 40–100 seconds | Collect course tokens. Glider access is the intended modeled route; code counts tokens rather than requiring a particular equipped glider. Spawned air rings are course features. No proven higher glider tier requirement. |
| Crystal collection | 13 | 25–90 seconds | Collect course tokens within the timer. Minimum movement/stamina capabilities require route verification. Definition32 has one empty wave and zero configured tokens; do not treat it as an established playable check without investigating. |
| Combat | 17 | 30–120 seconds | Clear all configured waves within the timer. User-selected logic minimum: Tier 2 in any combat weapon type, including the harder encounters below. This is a design rule, not a verified minimum for every timed fight. |
| Surfing | 3 | 60/90/75 seconds | Owatatsu IDs44/45/46 are token races over water, with spinning obstacles and whirlpools. No explicit surfboard equipment predicate exists in the race completion path. Whether baseline swimming meets their travel/time constraints is unresolved. Do not assert a mandatory skill or vehicle yet. |
| Grave breaking | 3 | 180/180/90 seconds | Brigandine IDs54/55/56 require collecting 5/2/2 tokens from 15/18/8 graves respectively. Unrewarding graves spawn axe-and-shield skeletons at levels40/37/40. Grave destruction is health-based; minimum usable damage/tool thresholds require prefab verification. Killing every spawned skeleton is not the success condition. |

## Combat exceptions

Geezah ID9 has three level30 sword goblins followed by a level40 axe gremlin and four level35 archer goblins, in90seconds. Other Geezah combat challenges have enemies at levels5–10. This is a difficulty outlier; the user nevertheless selected the same Tier 2 weapon minimum for all combat challenges.

Yarden ID39 requires defeating a level30 bear in30seconds. Other selected Yarden combat encounters are mostly levels15–20. Owatatsu encounters use levels40–45; Brigandine uses roughly38–45, with one serialized level0 entry that should not be assumed harmless without checking spawn behavior.

## Evidence

SoChallengeTokenRace counts picked-up tokens and spawns each wave's authored gimmicks. SoChallengeExterminate counts defeated spawned enemies. SpawnPosition stores position, Euler-use flag and rotation; its serialized fields were decoded with the derived challenge definitions. SoChallengeBreakGrave selects which graves award objective tokens and spawns enemies for the others; completion waits on remaining objective tokens. OcTrap_GraveStone breaks when its health is dead. No exact AP equipment tier is certified by these facts alone.

See requirements-data.json for individual time limits, waves, enemy type IDs and levels, token positions and grave counts. No implementation changes made.

## User-selected rules — 2026-11-07

- Balloons: Bow OR Gun. Do not substitute magic or another ranged attack in AP logic. A usable weapon and its ammunition must be obtainable; an unlock alone does not prove that a gun can be crafted.
- Gliding: ordinary glider access; no additional upgrade requirement selected.
- Crystal collection: normal movement; no additional movement skill or stamina upgrade requirement selected. Definition32 remains an unresolved empty-course identity, separate from this access-rule decision.
- Defeat enemies: at least Tier2 in one combat weapon type. Apply to every combat challenge, including IDs9 and39; do not silently raise the tier based on enemy level. Retain ordinary weapon usability prerequisites.
- Surfing and grave breaking: requirements unresolved. The user has not selected a capability gate for either.

These decisions update the proposed design only. Overall implementation approval remains pending after the user's earlier “not yet.”

## Follow-up investigation — 2026-11-07

### Grave-breaking

sharedassets0 prefab oc_pf_Gravestone (GameObject31176) has OcPoolObj_GraveStone.maxHealth300, and damage component101149 accepts ToolPickle (pickaxe attribute8). Its health has no static-object reference; OcHealth's static-object rank defaults to -1, and the pool restart sets max health without assigning a mining rarity. Matching pickaxe attacks receive the normal tool multiplier; mismatched attacks take penalties and can bounce. Therefore use pickaxe availability as the intended tool route, not a special ore-rank requirement. The time needed with a stone pickaxe is not yet live verified. Existing timed grave token goals and skeleton hazards still apply. A weapon-only requirement would miss the tool interaction.

### Empty crystal challenge32

The serialized definition contains one wave with zero token positions and zero gimmick references. SoChallengeTokenRace initializes RemainingTokenCount to0, spawns only the listed tokens, and waits for that count to reach0. RepeatEventPart with a nonpositive repeat count succeeds without spawning; WaitExterminateEmEventPart succeeds on count<=0. No secondary population path exists within that event factory. This supports automatic success after starting/countdown, not a missing-skill gate. Live confirmation is still pending; recommend temporarily excluding this empty-content challenge rather than inventing requirements or treating it as a normal course.

### Surfing

The three courses use ordinary token pickup objectives; no board/equipment check appears in the race factory. Basic sprint swimming requires not being fatigued and sprint input, without a special skill check. SoPl's configured sprint-swim speed is5 and stamina use10/sec. Dolphin Swim (skill1015, Basic tier2, maximum level6) multiplies swim speed by1.5/2/2.2/2.4/2.5/2.6. Efficient Swim (skill1029) reduces stamina use to80/75/70/65/60/55 percent. Basic skills are not a separate randomized tree unlock in the current mod; AP skill-point availability still matters.

An exact shortest route through the configured token centers, allowing any order and no return to the start, is approximately281.6m/60sec for44,1072.8m/90sec for45,652.1m/75sec for46. These are center-to-center geometric estimates, not certified minimum playable paths: pickup radii, jumps, obstacles, currents, additional movement contributions and alternate transport are omitted. They show why a free-access rule cannot be justified from the course label or baseline swim input alone. They do not prove a specific minimum Dolphin Swim level.

Remaining narrow acceptance test: course45 with a documented swim skill/stamina setup, then the same available route for44/46. Verify whether native water transport or gliding is a practical alternative before declaring a skill mandatory. Do not make up a surfboard item or a specific skill-level requirement. Surfing's minimum sufficient capability remains unresolved by static inspection.
