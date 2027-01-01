import unittest
from unittest.mock import patch
from test_milestone_delivery import MilestoneDelivery
from test_delivery_repair import run


class EraDelivery(unittest.TestCase):
    setUp = MilestoneDelivery.setUp
    tearDown = MilestoneDelivery.tearDown
    new = MilestoneDelivery.new
    connect = MilestoneDelivery.connect

    def start(self):
        from test_soul_orb_delivery import SoulOrbDelivery
        SoulOrbDelivery.start(self)
        b = self.b
        b.slot_data.update(era_protocol=1, era_target=2, ending_region='millewind',
            goal_policy='regional_era_and_dungeon', milestone_catalog='milestones_20261017_r2',
            milestone_schema=2, goal_location_ids=[4101], milestone_locations={'milestone:dungeon:2:0':4101})
        b.item_id_to_name[40] = 'Progressive Era'
        self.assertFalse(b.can_deliver_unlocks())
        b.era_capabilities[b.connection_token] = True
        self.assertTrue(b.can_deliver_unlocks())
        self.ack = dict(cmd='era_ack', epoch=b.ledger['epoch'], character_guid='-123',
            slot='TestPlayer', seed_name='currency-seed', era_level=2, connection_token=b.connection_token)

    def receive(self, index):
        run(self.b.process_received_items(dict(index=index, items=[dict(item=40)])))

    def test_brigandine_fifth_era_survives_reload(self):
        self.start()
        b = self.b
        b.slot_data.update(era_target=5, ending_region='brigandine',
            milestone_catalog='milestones_20261022_r4', goal_location_ids=[4105],
            milestone_locations={'milestone:dungeon:6:0':4105})
        b.checked_locations.add(4105)
        for index in range(5):
            self.receive(index)
        self.receive(4)
        self.receive(5)
        self.assertEqual(self.new().ledger['era_receipts'], list(range(5)))
        self.assertFalse(b.check_goal_complete())
        run(b.on_mod_message(dict(self.ack, era_level=5)))
        self.assertTrue(b.check_goal_complete())

    def test_replay_and_dungeon_first(self):
        self.start()
        b = self.b
        b.checked_locations.add(4101)
        self.receive(0)
        self.receive(0)
        run(b.on_mod_message(self.ack))
        self.assertFalse(b.check_goal_complete())
        self.receive(9)
        self.receive(10)
        self.assertEqual(self.new().ledger['era_receipts'], [0,9])
        sessions = [m for m in b.mod_ws.sent if m['cmd']=='session']
        self.assertEqual(sessions[-1]['era_level'], 2)
        for k,v in [('era_level',1),('epoch',0),('character_guid','1'),('seed_name','bad'),('connection_token','bad')]:
            run(b.on_mod_message(dict(self.ack, **{k:v})))
            self.assertFalse(b.check_goal_complete())
        run(b.on_mod_message(self.ack))
        run(b.on_mod_message(self.ack))
        self.assertTrue(b.check_goal_complete())
        self.assertEqual(sum(m['cmd']=='StatusUpdate' for m in b.sent),1)

    def test_era_first_and_failed_write(self):
        self.start()
        with patch.object(self.b, 'commit', return_value=False):
            self.receive(1)
        self.assertFalse(self.b.ledger.get('era_receipts'))
        self.assertTrue(self.b.retry_item_messages)
        self.receive(1)
        self.receive(2)
        run(self.b.on_mod_message(self.ack))
        self.assertFalse(self.b.check_goal_complete())
        self.b.checked_locations.add(4101)
        self.assertTrue(self.b.check_goal_complete())
