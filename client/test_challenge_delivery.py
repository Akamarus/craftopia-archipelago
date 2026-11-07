import unittest
from test_slate_delivery import SlateDelivery
from test_delivery_repair import run
class ChallengeDelivery(SlateDelivery):
 def start(self):
  super().start()
  self.b.slot_data.update(milestone_catalog='milestones_20261107_r5',milestone_schema=1,
   milestone_locations={'milestone:challenge:1:0':5001,'milestone:dungeon:1:0':4100},goal_location_ids=[4100])
 def message(self):
  return dict(cmd='check',check_category='milestone',family='challenge',source_id=1,stage=0,
   observation_id='milestone:challenge:1:0',epoch=self.b.ledger['epoch'],slot='TestPlayer',
   seed_name='slate-seed',character_guid='-123',world_fingerprint='A'*64)
 def test_challenge_journal_replay_and_exclusions(self):
  self.start();run(self.b.on_mod_message(self.message()))
  run(self.b.on_mod_message(self.message()))
  self.assertEqual(len(self.b.ledger['milestone_checks']),1)
  self.assertEqual(self.new().ledger['milestone_checks'],self.b.ledger['milestone_checks'])
  self.assertTrue(any(m.get('cmd')=='LocationChecks' and 5001 in m['locations'] for m in self.b.sent))
  for id in (32,44,45,46):
   run(self.b.on_mod_message(dict(self.message(),source_id=id,observation_id=f'milestone:challenge:{id}:0')))
  self.assertEqual(len(self.b.ledger['milestone_checks']),1)
 def test_missing_slate_protocol_rejects_challenges(self):
  self.start();self.b.slot_data.pop('slate_protocol')
  run(self.b.on_mod_message(self.message()))
  self.assertFalse(self.b.ledger.get('milestone_checks'))
