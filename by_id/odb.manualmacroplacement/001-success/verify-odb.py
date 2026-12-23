import odb
import json
import sys


db = odb.dbDatabase.create()
odb.read_db(db, sys.argv[-1])

with open("config.json", "r", encoding="utf8") as f:
    spm_macro = json.load(f)["MACROS"]["spm"]

block = db.getChip().getBlock()
dbu = block.getDefUnits()
insts = {inst.getName(): inst for inst in block.getInsts()}

orientation_as_r = {"N": "R0", "S": "R180"}

for instance, info in spm_macro["instances"].items():
    assert (
        insts[instance].getPlacementStatus() == "FIRM"
    ), f"{instance} not placed properly"
    assert tuple([v / dbu for v in insts[instance].getLocation()]) == tuple(
        info["location"]
    ), f"{instance} not placed at the correct location"
    assert (
        insts[instance].getOrient() == orientation_as_r[info["orientation"]]
    ), f"{instance} not placed with the correct orientation"
