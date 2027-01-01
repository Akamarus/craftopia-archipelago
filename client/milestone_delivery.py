"""Durable, allowlisted milestone checks. Native completion is observed by the mod."""
import importlib.util
from pathlib import Path
from delivery_state import candidate

_spec=importlib.util.spec_from_file_location('craftopia_milestone_catalog',Path(__file__).resolve().parents[1]/'worlds/craftopia/Milestones.py')
catalog=importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(catalog)

def fingerprint(value):
    return isinstance(value,str) and len(value)==64 and all(c in '0123456789ABCDEF' for c in value)

class MilestoneDeliveryMixin:
    async def register_milestone_character(self,msg,token):
        # Legacy command remains milestone-only; generic registration also
        # supports currency sessions without a milestone catalog.
        await self.register_verified_character(msg,token,require_milestones=True)

    async def register_verified_character(self,msg,token,require_milestones=False):
        actual_token = token if token is not None else self.connection_token
        if (self.recovery_hold or self.multiplayer_mode!=0 or not self._conn_validated(token) or
            not self._valid_conn_token(msg.get('connection_token')) or
            msg.get('connection_token')!=actual_token or
            msg.get('local_enrollment_verified') is not True or
            type(msg.get('epoch')) is not int or msg['epoch']!=self.ledger['epoch'] or
            msg.get('slot')!=self.args.slot or msg.get('seed_name')!=self.ledger.get('seed_name')): return
        if require_milestones or any(key in self.slot_data for key in
                ('milestone_catalog','milestone_schema','milestone_locations')):
            try: catalog.validate_slot(self.slot_data)
            except (ValueError,KeyError,TypeError): return
        elif not self.currency_ready():
            # currency_ready requires explicit protocol 1, negotiated client
            # capabilities, a valid seed identity, and single-player mode.
            return
        guid=self.normalize_guid(self._token_guid(token))
        if guid is None or msg.get('character_guid')!=guid: return
        if any(e['character_guid']!=guid or e['slot']!=self.args.slot for e in self.ledger.get('enrollments',[])): return
        if self.enroll_character(guid): await self.send_session(token=token)

    def milestone_location(self,family,source_id,stage):
        if self.recovery_hold or self.multiplayer_mode!=0: return None
        try:
            catalog.validate_slot(self.slot_data)
            return catalog.resolve_milestone(self.slot_data,family,source_id,stage)
        except (ValueError,KeyError,TypeError): return None

    async def report_milestone(self,msg,token):
        family,source,stage=msg.get('family'),msg.get('source_id'),msg.get('stage')
        loc=self.milestone_location(family,source,stage)
        guid=self.normalize_guid(self._token_guid(token))
        world=msg.get('world_fingerprint')
        if (loc is None or guid is None or msg.get('character_guid')!=guid or
            type(msg.get('epoch')) is not int or msg['epoch']!=self.ledger['epoch'] or
            msg.get('slot')!=self.args.slot or msg.get('seed_name')!=self.ledger.get('seed_name') or
            not fingerprint(world) or msg.get('observation_id')!=catalog.key(family,source,stage) or
            not any(e['character_guid']==guid and e['slot']==self.args.slot for e in self.ledger.get('enrollments',[]))): return False
        existing=self.ledger.get('milestone_checks',[])
        if any(r['world_fingerprint']!=world or r['character_guid']!=guid for r in existing): return False
        k=msg['observation_id']
        if not any(r['key']==k for r in existing):
            proposed=candidate(self.ledger)
            proposed.setdefault('milestone_checks',[]).append(dict(key=k,family=family,source_id=source,stage=stage,
                location_id=loc,character_guid=guid,world_fingerprint=world))
            if not self.commit(proposed): return False
        await self.reconcile_milestone_checks()
        return True

    async def reconcile_milestone_checks(self):
        if not self.ap_connected or self.recovery_hold: return
        history=self.ledger.get('milestone_checks',[])
        if any(self.milestone_location(r['family'],r['source_id'],r['stage'])!=r['location_id'] for r in history):
            self.recovery_hold=True
            print('[hold] Milestone history does not match the selected catalog; preserve the ledger for review.',flush=True)
            return
        locations=[r['location_id'] for r in history if r['location_id'] not in self.checked_locations]
        if locations: await self.send_ap({'cmd':'LocationChecks','locations':locations})

    def era_contract_ready(self):
        if not any(k in self.slot_data for k in ('era_protocol','era_target')) and self.slot_data.get('milestone_schema') != 2:
            return not self.ledger.get('era_receipts')
        try:
            catalog.validate_slot(self.slot_data)
        except (ValueError, KeyError, TypeError):
            return False
        tokens = self._all_conn_tokens()
        return (self.multiplayer_mode == 0 and bool(tokens)
                and len(self.ledger.get('era_receipts', [])) <= self.slot_data['era_target']
                and all(getattr(self,'era_capabilities',{}).get(t) is True for t in tokens))

    async def receive_era(self, index, packet):
        # AP replays ReceivedItems from zero. Persist indices, never a delta.
        if self.slot_data.get('era_protocol') != 1:
            return
        try:
            catalog.validate_slot(self.slot_data)
        except (ValueError, KeyError, TypeError):
            return
        previous = self.ledger.get('era_receipts', [])
        if index in previous:
            return
        if self.multiplayer_mode != 0 or len(previous) >= self.slot_data.get('era_target', 0):
            print('[AP] Ignoring unexpected Progressive Era', flush=True)
            return
        proposed = candidate(self.ledger)
        proposed.setdefault('era_receipts', []).append(index)
        if not self.commit(proposed):
            if packet not in self.retry_item_messages:
                self.retry_item_messages.append(packet)
            return
        await self.send_session()

    async def confirm_era(self, msg, token):
        guid = self.normalize_guid(self._token_guid(token))
        target = self.slot_data.get('era_target')
        if (not target or not self.can_deliver_unlocks() or not self._conn_validated(token)
                or msg.get('connection_token') != (token or self.connection_token)
                or type(msg.get('epoch')) is not int or msg['epoch'] != self.ledger['epoch']
                or msg.get('seed_name') != self.ledger.get('seed_name') or msg.get('slot') != self.args.slot
                or not guid or msg.get('character_guid') != guid
                or not any(e['character_guid']==guid and e['slot']==self.args.slot for e in self.ledger['enrollments'])
                or type(msg.get('era_level')) is not int or msg['era_level'] != target
                or len(self.ledger.get('era_receipts', [])) != target):
            return
        self.era_confirmed = True
        await self.check_goal_completion()
        await self.send_activity(token=token)

    def milestone_goal_complete(self):
        try:
            catalog.validate_slot(self.slot_data)
            if self.slot_data.get('era_protocol') and not getattr(self, 'era_confirmed', False):
                return False
            return not self.recovery_hold and set(self.slot_data['goal_location_ids'])<=self.checked_locations
        except (ValueError,KeyError,TypeError): return False
