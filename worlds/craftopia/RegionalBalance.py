"""Provisional player-reviewed regional timing; frozen runtime tiers stay intact."""
import json
from pathlib import Path
from Options import OptionError

REGIONS = ('geezah', 'millewind', 'yarden_mountain', 'yarden_ruin', 'owatatsu', 'brigandine')
COMBAT_TIERS = dict(zip(REGIONS, (2, 3, 4, 5, 5, 6)))
WEAPONS = ('Sword', 'Bow', 'Lance', 'SwordTwoHand', 'Gun', 'Katana', 'MagicStaff')


def apply_balance(profile):
    entries = json.loads(__loader__.get_data(str(Path(__file__).with_name('regional_balance_20261024.json'))).decode("utf-8"))['entries']
    end = REGIONS.index(profile['region'])
    selected = [r for r in entries if r['deadline'] in REGIONS
                and REGIONS.index(r['deadline']) <= end]
    # Rebuild equipment deadlines from real tier steps. Multiple tiers can
    # arrive together, and equal consecutive caps add no duplicate copies.
    steps = profile['equipment_tier_steps']
    prefix = 'Progressive Equipment: '
    selected = [r for r in selected if not r['item'].startswith(prefix)]
    for category, tiers in steps.items():
        for tier in tiers:
            deadline = next((r for r in REGIONS[:end+1] if COMBAT_TIERS[r] >= tier), None)
            if deadline:
                selected.append(dict(item=prefix + category, deadline=deadline))
    profile['pool'] = [r['item'] for r in selected]
    profile['pool_deadlines'] = [r['deadline'] for r in selected]
    profile['starting_items'] = [r['item'] for r in entries if r['deadline'] == 'Starting inventory']
    profile['balance_revision'] = 'regional_balance_20261024_r1'
    profile['profile_id'] = 'regional_' + profile['region'] + '_20261024_r1'
    profile['equipment_catalog'] = 'equipment_reviewed_20261024_r1'
    profile['pool'].append('Progressive Equipment: AssistEquip')
    profile['pool_deadlines'].append('geezah')
    nodes = profile['nodes']
    steps['AssistEquip'] = [1]

    def routes(tier):
        result = []
        for category in WEAPONS:
            # A higher first tier also satisfies a lower combat threshold.
            count = next(i + 1 for i, value in enumerate(steps[category]) if value >= tier)
            route = [{'item': 'Progressive Equipment: ' + category, 'count': count}]
            if category == 'MagicStaff':
                route += [{'item': 'Skill Tree: Magic', 'count': 1}, {'item': 'Skill Point', 'count': 1}]
            result.append(route)
        return result

    # Material gathering combat supports weapon alternatives too; crafting an
    # actual sword remains its own capability. No tier gate is added to repairs.
    nodes['basic_weapon_combat'] = routes(2)
    if 'night_skeleton' in nodes:
        nodes['night_skeleton'] = [[{'node': 'basic_weapon_combat'}, {'node': 'field'}]]
    if 'yarden_combat_drops' in nodes:
        nodes['yarden_combat_drops'] = [[{'node': 'yarden_field'}, {'node': 'basic_weapon_combat'}]]
    for region in REGIONS[:end+1]:
        tier = COMBAT_TIERS[region]
        name = 'combat_' + region
        age = tier - 1
        nodes[name] = [[{'node': 'age_' + str(age)}, {'node': 'blacksmith'}] + r
                       for r in routes(tier)]
        nodes['dungeon_' + region] = [[{'node': name}]]
        for milestone in profile['milestones']:
            if milestone['region'] == region and milestone['family'] == 'dungeon':
                profile['milestone_rules'][str(milestone['ap_location_id'])] = 'dungeon_' + region
    # Historical internal aliases retained for existing recipe graph consumers.
    if end >= 2:
        nodes['dungeon_yarden'] = [[{'node': 'dungeon_yarden_ruin' if end >= 3 else 'dungeon_yarden_mountain'}]]
    if end >= 4:
        nodes['dungeon_valley'] = [[{'node': 'dungeon_brigandine' if end >= 5 else 'dungeon_owatatsu'}]]
    # Only advertise attainable steps. This also clamps starter bonuses.
    profile['equipment_tier_steps'] = {
        category: [t for t in tiers if t <= COMBAT_TIERS[profile['region']]]
        for category, tiers in steps.items() if tiers[0] <= COMBAT_TIERS[profile['region']]
    }
    profile['combat_tiers'] = {r: COMBAT_TIERS[r] for r in REGIONS[:end+1]}


def apply_exploration_pacing(world, locations, profile):
    """Conservative routing for fill and trackers only. Never delay live checks."""
    from worlds.generic.Rules import add_rule
    from .OrbAccess import load_access_catalog
    rows = {r['ap_location_id']: r for r in profile['milestones']}
    dungeons = {rows[l.address]['region']: l.access_rule for l in locations
                if l.address in rows and rows[l.address]['family'] == 'dungeon'}
    for loc in locations:
        if loc.check_category == 'soul_orb':
            region = loc.craftopia_region
            if region == 'geezah':
                # Horizontal distance from the playtest base, not a physical barrier.
                pos = load_access_catalog()[loc.orb_guid]['position']
                distance_sq = (pos['x'] + 2183)**2 + (pos['z'] + 984)**2
                if distance_sq > 300**2:
                    add_rule(loc, lambda state: state.has('Production: smelting', world.player))
                if distance_sq > 600**2:
                    add_rule(loc, lambda state: state.has('Production: cooking', world.player))
        elif hasattr(loc, 'challenge_id'):
            region = rows[loc.address]['region']
        else:
            continue
        rank = REGIONS.index(region)
        if rank:
            # Reuse readiness, never require an actual clear or location reward.
            add_rule(loc, dungeons[REGIONS[rank - 1]])


def apply_deadline_rules(world, locations, profile):
    """Each progressive copy has its own deadline, not the family's last tier."""
    if 'pool_deadlines' not in profile:
        return
    from worlds.generic.Rules import add_item_rule
    regions = {r['ap_location_id']: r['region'] for r in profile['milestones']}
    for loc in locations:
        # Missions are opening tutorial checks; orb regions come from the
        # native-field catalog, so later orbs cannot bypass local deadlines.
        region = getattr(loc, 'craftopia_region', regions.get(loc.address, 'geezah'))
        rank = REGIONS.index(region)
        add_item_rule(loc, lambda item, rank=rank:
            item.player != world.player or not getattr(item, 'craftopia_deadline', None) or
            (item.player == world.player and rank <= REGIONS.index(item.craftopia_deadline)))
    items = [i for i in world.multiworld.itempool if i.player == world.player
             and getattr(i, 'craftopia_deadline', None)
             and (world.multiworld.players == 1 or i.name in world.options.local_items.value)]
    choices = [(item, [loc for loc in locations if loc.name not in world.options.exclude_locations.value
                      and loc.item_rule(item)]) for item in items]
    choices.sort(key=lambda pair: len(pair[1]))
    matched = {}
    def place(index, seen):
        for loc in choices[index][1]:
            if loc.address in seen: continue
            seen.add(loc.address)
            if loc.address not in matched or place(matched[loc.address], seen):
                matched[loc.address] = index
                return True
        return False
    if any(not place(i, set()) for i in range(len(choices))):
        raise OptionError('Not enough eligible checks for regional unlock deadlines after exclusions')
