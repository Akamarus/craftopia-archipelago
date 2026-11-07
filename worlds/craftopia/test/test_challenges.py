import unittest
from ap_runtime import load_world
World=load_world()
from test.general import setup_multiworld
from BaseClasses import CollectionState

class Challenges(unittest.TestCase):
 def make(self,ending=5,enabled=1):
  return setup_multiworld(World,seed=19,options=dict(logic_mode=5,mission_catalog_version=1,ending_region=ending,enable_challenge_checks=enabled))
 def test_counts_and_slate_pool(self):
  for ending,count in enumerate((10,20,42,42,49,59)):
   mw=self.make(ending);rows=[l for l in mw.get_locations() if getattr(l,'challenge_id',None)]
   self.assertEqual(len(rows),count)
   self.assertEqual(sum(i.name=='Slate of Growth' for i in mw.itempool),count)
   self.assertFalse({32,44,45,46}&{l.challenge_id for l in rows})
 def test_disabled_unchanged(self):
  mw=self.make(enabled=0)
  self.assertFalse(any(i.name=='Slate of Growth' for i in mw.itempool))
 def test_balloon_requires_ranged_not_magic(self):
  mw=self.make(0);w=mw.worlds[1];s=CollectionState(mw)
  loc=next(l for l in mw.get_locations() if getattr(l,'challenge_id',0)==1)
  self.assertFalse(loc.can_reach(s))
  s.collect(w.create_item('Skill Tree: Magic'));self.assertFalse(loc.can_reach(s))
  s.collect(w.create_item('Progressive Equipment: Bow'));self.assertTrue(loc.can_reach(s))
 def test_grave_uses_pickaxe_node(self):
  mw=self.make();w=mw.worlds[1]
  self.assertEqual(w.regional_profile['milestone_rules']['5054'],'stone_tools')
 def test_combat_uses_tier_two(self):
  mw=self.make(0);w=mw.worlds[1];s=CollectionState(mw)
  loc=next(l for l in mw.get_locations() if getattr(l,'challenge_id',0)==9)
  s.collect(w.create_item('Progressive Equipment: Bow'));self.assertFalse(loc.can_reach(s))
  s.collect(w.create_item('Progressive Equipment: Bow'));self.assertTrue(loc.can_reach(s))

 def test_gun_supply_and_slot_contract(self):
  from worlds.craftopia.Progression import ProgressionModel
  for ending in range(6):
   mw=self.make(ending);w=mw.worlds[1]
   self.assertEqual(w.fill_slot_data()['slate_protocol'],1)
   p=dict(w.regional_profile);p['missions']={'0':'challenge_balloon'}
   model=ProgressionModel(p,w.item_table,allow_experimental=True)
   count=lambda n: 0 if n=='Progressive Equipment: Bow' else 99
   self.assertEqual(model.can_complete(0,count),ending>0)
   if ending>0:
    self.assertFalse(model.can_complete(0,lambda n:0 if n in ('Progressive Equipment: Bow','Production: equipment_care') else 99))
  self.assertNotIn('slate_protocol',self.make(enabled=0).worlds[1].fill_slot_data())
