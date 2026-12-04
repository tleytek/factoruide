"""Local: Chemist Fuely's slime quests ask for as many slime samples as testing takes.

A Sample of Slime... 4293 and ... and a Batch of Ooze 4294: slimes in Felwood / Un'Goro drop a
Felwood / Un'Goro Slime Sample (100%); the Testing Equipment next to Chemist Fuely (Undercity)
turns each into a tested sample holding a Corrupted Felwood Sample 26.3% / Pure Un'Goro Sample 30%
of the time (classicdb.ch items 15103 / 15102). Five are asked: about 19 Felwood and 17 Un'Goro
slime samples. The DB listed one slime sample, so the guide had one slime to kill and put the
testing step (in Undercity) before it. Counts go in `required_source_items` as [item, count];
the planner orders an item made from the parts after them (model/objectives.rs).
"""
import sqlite3, os, json, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
for q, item, n in ((4293, 12230, 19), (4294, 12235, 17)):
    extra = json.loads(c.execute("select extra from m_quest where id=?", (q,)).fetchone()[0])
    extra["required_source_items"] = [[item, n]]
    c.execute("update m_quest set extra=? where id=?", (json.dumps(extra), q))
    print(q, extra)
c.commit(); c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
