# Challenge reward audit — 2026-11-07

Game build: 20260825.1206. Read-only extraction from installed level11 and its referenced challenge definition assets. No game assets or decompiled source are distributed.

The supported five geographic regions contain 63 challenge starters with unique definition IDs 1–63. Their reward lists each contain exactly one item2402 (Slate of Growth). Money and experience are separate fields and must remain unchanged. See challenge-placements.csv for type, time limit, rewards and coordinates. Region membership comes from scene hierarchy, not proximity to towers. Yarden is one geographic region with two supported ending milestones.

The complete scene has 106 starter components: three have no definition; 103 reference definitions with 93 distinct IDs. Reused definitions occur outside the supported five regions; they must not be blindly registered as separate checks using definition ID alone.

## Native boundaries

OcBldg_ChallengeStarter.OnClearChallenge(int guid) resolves the actual starter, plays its completed animation, invokes ChallengeData.GetReward(), then records ChallengeData.ID in the host world. SoChallengeData.GetReward grants configured item rewards, money and experience separately. OnFailChallenge does not award rewards.

Oc.Maps.OcWorldManager.IsChallengeClear consults InGameData.challengeClearId by definition ID, and migrates the older GUID-based list when necessary. OnClearChallenge stores a positive definition ID once. The ID list also has a client synchronization path. Saved completion is suitable for reconnect reconciliation only after binding to the correct seed and world and recording a baseline; preexisting clears must not be mistaken for new wins.

The reward is read from the definition's serialized base fields and managed-reference getters: the item getter resolves to OcItemID2402; the quantity getter is IntConstGetter1. Static identity and rewards have been inspected; the replacement hook and received-slate delivery are implemented in v1.19.0; neither has been live-tested yet.

## Remaining implementation evidence

Trace the challenge-specific requirements, especially balloon targeting and surfing. Do not equate a race's geographic position with having the movement capability needed to finish it within its timer. Check reward suppression, duplicate success callbacks, save/reload, full inventory, disconnect/reconnect and failed attempts using automated tests and controlled gameplay.
