import unittest
from ap_runtime import load_world
World = load_world()
from test.general import setup_multiworld
from BaseClasses import CollectionState

class OrbAccessTests(unittest.TestCase):
    def make(self, ending=0):
        return setup_multiworld(World, seed=9, options=dict(logic_mode=5, mission_catalog_version=1,
            enable_soul_orb_checks=1, ending_region=ending))

    def test_open_and_water_orbs_accept_progression(self):
        mw=self.make(); w=mw.worlds[1]
        for guid in (-1595765594, -1320616895):
            loc=mw.get_location('Soul Orb '+str(guid),1)
            self.assertTrue(loc.item_rule(w.create_item('Skill Tree: Magic')))

    def test_fire_requires_bucket_capability(self):
        mw=self.make(); w=mw.worlds[1]; state=CollectionState(mw)
        loc=mw.get_location('Soul Orb -1320616895',1)
        self.assertTrue(loc.can_reach(state))  # Empty bucket + water is an opening recipe.
        original=w.progression_model.can_complete
        w.progression_model.can_complete=lambda mid,count: False if mid==105 else original(mid,count)
        self.assertFalse(loc.can_reach(state))
        self.assertTrue(mw.get_location('Soul Orb -1595765594',1).can_reach(state))

    def test_stone_accepts_progression_without_item_gate(self):
        mw=self.make(); w=mw.worlds[1]
        loc=mw.get_location('Soul Orb 142911533',1)
        self.assertTrue(loc.item_rule(w.create_item('Skill Tree: Magic')))
        self.assertTrue(loc.can_reach(CollectionState(mw)))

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
