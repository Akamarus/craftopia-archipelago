import unittest
from challenge_map import challenge_map_payload
class ChallengeMapTests(unittest.TestCase):
 def slot(self):return dict(milestone_catalog='milestones_20261107_r5',milestone_schema=1,slate_protocol=1,milestone_locations={'milestone:challenge:1:0':5001,'milestone:challenge:2:0':5002,'milestone:dungeon:1:0':4100},goal_location_ids=[4100])
 def test_selected_only_and_strict_observation(self):
  p=challenge_map_payload(self.slot(),{5001,5032,4100},[dict(family='challenge',source_id=2,stage=0,location_id=5002),dict(family='challenge',source_id=44,stage=0,location_id=5044),dict(family='challenge',source_id=True,stage=0,location_id=5001)])
  self.assertEqual(p,{'challenge_map_protocol':1,'checked':[5001],'completed':[2]})
 def test_old_seed_and_bad_mapping_empty(self):
  self.assertEqual(challenge_map_payload({},set(),[])['checked'],[])
  s=self.slot();s['milestone_locations']['milestone:challenge:1:0']=5002
  self.assertEqual(challenge_map_payload(s,{5002},[])['checked'],[])
