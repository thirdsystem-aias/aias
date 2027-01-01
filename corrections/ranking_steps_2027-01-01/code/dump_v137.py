"""Named sets of v1.37 (corrected coding) through the study's own pinned reader; the statistics are done in w464_v137_v069.py.
Usage: python dump_v137.py V137_WORKTREE OUT.json"""
import json
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1] + '/osf/methodology/v1_37/scripts')
import archive_inputs as I
d = I.naming('corrected')
products = I.product_registry()
nm = {f'{c}|{u}': x['name'] for c, us in products.items() for u, x in us.items()}
nm.update({f"{c}|{x['unit_id']}": x['brand'] for c, us in I.service_coder()[1].items() for x in us})
json.dump({'data': {c: [dict(a, named=sorted(a['named'])) for a in v] for c, v in d.items()}, 'name': nm}, open(sys.argv[2], 'w'))
print({c: len(v) for c, v in d.items()})
