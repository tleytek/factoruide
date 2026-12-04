"""Felwood corrupted plants left out of the guides (local).

The plants (Corrupted Songflower / Windblossom, 550 XP each, handed in at the plant with no
accept) need Cenarion Plant Salves in the bags. The planner cannot count items in the bags: it
gated the plants on a first salve turn-in ever done, so a character who had done one in an
earlier guide (and used the salves) got plant steps with nothing to hand in, and since the click
costs no work the 550 XP passed the minimum-reward rule. 550 XP for a detour to a plant is not
worth a step at level 48-55 anyway (Mateus), and each plant spawn is its own quest id, so the
addon could not tell which plant was used. The salve quests themselves (4200 XP) stay.
Run after felwood_salves_patch.py (the 3-4 salve plants are already removed there).
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
plants = [r[0] for r in c.execute(
    "select id from m_quest where name like 'Corrupted %' and id in "
    "(select quest_id from m_quest_relation where entity_type='object' and role='start' and entity_id in "
    "(select entity_id from m_quest_relation r2 join m_quest q2 on q2.id=r2.quest_id where q2.name like 'Corrupted %' and r2.role='end'))"
    " and (name like '%Songflower' or name like '%Windblossom' or name like '%Whipper Root' or name like '%Night Dragon')")]
assert len(plants) == 30, plants
c.execute("update m_quest set status='removed', status_reason=? where id in (%s) and status<>'removed'" % ",".join("?" * len(plants)),
          ["local: needs Cenarion Plant Salves in the bags (not tracked by the planner); 550 XP not worth a step"] + plants)
print("removed now:", c.total_changes)
print(c.execute("select status, count(*) from m_quest where id in (%s) group by status" % ",".join(map(str, plants))).fetchall())
c.commit(); c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
