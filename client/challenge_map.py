"""Read-only selected challenge map snapshots; never submit checks."""
from milestone_delivery import catalog

def challenge_map_payload(slot_data, checked, observations):
    selected={}
    try:
        allowed=catalog.validate_slot(slot_data)
        selected={r['source_id']:r['ap_location_id'] for r in catalog.validate_catalog(catalog.load_catalog(slot_data['milestone_catalog']))
                  if r['family']=='challenge' and allowed.get(catalog.key('challenge',r['source_id'],0))==r['ap_location_id']}
    except (ValueError,KeyError,TypeError):pass
    return {'challenge_map_protocol':1,
            'checked':sorted(set(selected.values()).intersection(v for v in checked if type(v) is int)),
            'completed':sorted({r['source_id'] for r in observations if isinstance(r,dict) and r.get('family')=='challenge'
                and type(r.get('source_id')) is int and r['source_id'] in selected and type(r.get('stage')) is int and r['stage']==0
                and type(r.get('location_id')) is int and selected[r['source_id']]==r['location_id']})}
