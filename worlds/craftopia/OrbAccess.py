"""Regional orb cage evidence and access rules, independent of mutable saves."""
import json
from functools import lru_cache
from pathlib import Path

REVISION = 'soul_orb_access_20261107_r1'


@lru_cache(maxsize=1)
def load_access_catalog():
    from .SoulOrbs import load_catalog, validate_catalog
    data = json.loads(__loader__.get_data(str(Path(__file__).with_name(REVISION + '.json'))).decode('utf-8'))
    if data.get('schema') != 1 or data.get('revision') != REVISION:
        raise ValueError('Unsupported Soul Orb access catalog')
    frozen = {r['guid']: r for r in validate_catalog(load_catalog())}
    result = {}
    for row in data['orbs']:
        guid = row['guid']
        if guid in result or guid not in frozen:
            raise ValueError('Duplicate or unknown Soul Orb access identity')
        if any(row[key] != frozen[guid][key] for key in ('ap_location_id', 'position')):
            raise ValueError('Soul Orb access identity differs from frozen catalog')
        if row['barrier'] not in ('none', 'water', 'stone', 'ice') or row['region'] not in (
                'geezah', 'millewind', 'yarden_mountain', 'owatatsu', 'brigandine'):
            raise ValueError('Unknown Soul Orb barrier or region')
        result[guid] = row
    return result


def apply_orb_rules(world, locations):
    from worlds.generic.Rules import add_item_rule
    by_address = {r['ap_location_id']: r for r in load_access_catalog().values()}
    model = world.progression_model
    for loc in locations:
        if loc.check_category != 'soul_orb':
            continue
        row = by_address[loc.address]  # Missing evidence is an error, never free access.
        loc.craftopia_region = row['region']
        loc.orb_barrier = row['barrier']
        if row['barrier'] == 'ice':
            # These checks still exist, but cannot hide required progression.
            add_item_rule(loc, lambda item: not item.advancement)
        # Stone cages can be broken by luring an enemy attack (user verified).
        # This requires no AP unlock; terrain access still uses the traversal rule.
        requirements = (67, 105) if row['barrier'] == 'water' else (67,)
        loc.access_rule = lambda state, required=requirements: all(
            model.can_complete(mid, lambda name: state.count(name, world.player))
            for mid in required)
