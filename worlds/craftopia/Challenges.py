"""Player-approved challenge rules; the four unresolved courses are not registered."""
from .Milestones import load_catalog, validate_catalog, CHALLENGE_CATALOG_ID


def extend_profile(profile):
    rows=[r for r in validate_catalog(load_catalog(CHALLENGE_CATALOG_ID))
          if r['family']=='challenge' and r['region'] in profile['included_regions']]
    profile['milestone_catalog']=CHALLENGE_CATALOG_ID
    profile['milestones'].extend(rows)
    nodes=profile['nodes']
    nodes['challenge_balloon']=[[{'node':'branch_bow'},{'node':'branch_arrow'}]]
    if 'age_2' in nodes:
        from .AuditedProgression import material_nodes
        # Captured Carbine104: blacksmith/raw age2/iron20. Bullet188:
        # blacksmith/raw age2/iron1+blackpowder1 (batch10).
        sources={int(k[9:]): [[{'node':k}]] for k in nodes if k.startswith('material_') and k[9:].isdigit()}
        sources.update({763:[[{'node':'field'},{'node':'stone_tools'}]],2048:[[{'node':'field'}]]})
        supply=material_nodes({764},sources=sources,ages={0:'field',1:'age_1',2:'age_2'},
            stations={20011:'workbench',20018:'furnace',20206:'aging_facility'})
        for key,value in supply.items():
            if key not in nodes: nodes[key]=value
        nodes['challenge_firearm_supply']=[[{'node':'age_2'},{'node':'blacksmith'},
            {'node':'material_712'},{'node':'material_764'}]]
        gun_count=next(i+1 for i,tier in enumerate(profile['equipment_tier_steps']['Gun']) if tier>=3)
        nodes['challenge_balloon'].append([{'item':'Progressive Equipment: Gun','count':gun_count},
            {'node':'challenge_firearm_supply'}])
    mapping={'BurstAllBalloons':'challenge_balloon','Glider':'glider',
             'CollectAllCrystals':'field','DefeatEnemy':'basic_weapon_combat','GraveBreak':'stone_tools'}
    for row in rows:
        profile['milestone_rules'][str(row['ap_location_id'])]=mapping[row['kind']]
    return rows
