import unittest
from ap_runtime import load_world

World = load_world()
from test.general import setup_multiworld
from Fill import distribute_items_restrictive
from worlds.craftopia.Milestones import validate_slot


class EraRuns(unittest.TestCase):
    def test_all_endings(self):
        for i, target in enumerate((1, 2, 3, 4, 4, 5)):
            for extras in (0, 1):
                with self.subTest(region=i, extras=extras):
                    mw = setup_multiworld(World, seed=42, options=dict(ending_region=i, randomize_eras=1,
                        enable_challenge_checks=extras, enable_soul_orb_checks=extras))
                    w = mw.worlds[1]
                    data = w.fill_slot_data()
                    locations = validate_slot(data)
                    self.assertEqual(data['goal_location_ids'], [4100+i])
                    self.assertEqual(data['era_target'], target)
                    self.assertFalse(any(k.startswith('milestone:age:') for k in locations))
                    self.assertEqual(sum(k.startswith('milestone:tower:') for k in locations), 3*(i+1))
                    items = [t for t in mw.itempool if t.name == 'Progressive Era']
                    self.assertEqual(len(items), target)
                    state = mw.get_all_state(False)
                    self.assertTrue(mw.has_beaten_game(state))
                    state.remove(items[-1])
                    self.assertFalse(mw.has_beaten_game(state))
                    distribute_items_restrictive(mw)
                    self.assertTrue(mw.can_beat_game())
