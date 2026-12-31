import unittest
from ap_runtime import load_world
World = load_world()
from test.general import setup_multiworld
from BaseClasses import CollectionState

class OrbAccessTests(unittest.TestCase):
    def make(self, ending=0):
        return setup_multiworld(World, seed=9, options=dict(logic_mode=5, mission_catalog_version=1,
            enable_soul_orb_checks=1, ending_region=ending))

    def test_opening_route_and_later_region_pacing(self):
        mw = self.make(1)
        w = mw.worlds[1]
        state = CollectionState(mw)
        orbs = [l for l in mw.get_locations(1) if getattr(l, 'check_category', None) == 'soul_orb']
        def counts():
            return [sum(l.craftopia_region == region and l.can_reach(state) for l in orbs)
                    for region in ('geezah', 'millewind')]
        self.assertEqual(counts(), [11, 0])
        state.collect(w.create_item('Production: smelting'))
        self.assertEqual(counts(), [30, 0])
        state.collect(w.create_item('Production: cooking'))
        self.assertEqual(counts(), [51, 0])
        for _ in range(2):
            state.collect(w.create_item('Progressive Equipment: Sword'))
        self.assertEqual(counts(), [51, 37])

    def test_open_and_water_orbs_accept_progression(self):
        mw=self.make(); w=mw.worlds[1]
        for guid in (-1595765594, -1320616895):
            loc=mw.get_location('Soul Orb '+str(guid),1)
            self.assertTrue(loc.item_rule(w.create_item('Skill Tree: Magic')))

    def test_fire_requires_bucket_capability(self):
        mw=self.make(); w=mw.worlds[1]; state=CollectionState(mw)
        loc=mw.get_location('Soul Orb -1320616895',1)
        state.collect(w.create_item('Production: smelting'))  # Mid-distance route.
        self.assertTrue(loc.can_reach(state))
        original=w.progression_model.can_complete
        w.progression_model.can_complete=lambda mid,count: False if mid==105 else original(mid,count)
        self.assertFalse(loc.can_reach(state))
        self.assertTrue(mw.get_location('Soul Orb -1595765594',1).can_reach(state))

    def test_stone_accepts_progression_without_item_gate(self):
        mw=self.make(); w=mw.worlds[1]
        loc=mw.get_location('Soul Orb 142911533',1)
        self.assertTrue(loc.item_rule(w.create_item('Skill Tree: Magic')))
        state = CollectionState(mw)
        state.collect(w.create_item('Production: smelting'))
        self.assertTrue(loc.can_reach(state))

    def test_ice_remains_non_progression(self):
        mw=self.make(5); w=mw.worlds[1]
        loc=mw.get_location('Soul Orb -1606415265',1)
        self.assertFalse(loc.item_rule(w.create_item('Skill Tree: Magic')))
        self.assertTrue(loc.item_rule(w.create_item('Soul Orb Currency')))

    def test_late_orb_does_not_bypass_local_deadline(self):
        mw=self.make(5); w=mw.worlds[1]
        from worlds.craftopia.OrbAccess import load_access_catalog
        rows=load_access_catalog()
        late=next(r for r in rows.values() if r['region']=='brigandine' and r['barrier']=='none')
        item=w.create_item('Skill Tree: Magic');item.craftopia_deadline='geezah'
        loc=mw.get_location('Soul Orb '+str(late['guid']),1)
        self.assertFalse(loc.item_rule(item))
        item.craftopia_deadline='brigandine'
        self.assertTrue(loc.item_rule(item))

if __name__=='__main__': unittest.main()
