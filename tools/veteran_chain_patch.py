"""Local: the Veteran of the Third War chain (Mount Hyjal, Forever-only) is offered in order.

Anywhere But Here 92100 -> Battle Recall 96550 -> Lifted by Legacy 92101 (Carving on the Great
Lift, Thousand Needles) or Wake Memories 93510 (Weathered Anchor, Lake Everstill, Redridge) ->
Praise -> Ends Meet 93567 -> Soldier's Solace 96558.
The DB had no link into Praise, so a guide sent Mateus to the Great Lift for Praise before the
chain had started, and the Veteran was not there. Each Praise is given by a Veteran standing at
the end object of one middle quest (92102: 31.9,24.5 next to the Carving at 31.9,24.1; 93551:
30.5,57.0 next to the Anchor at 30.4,57.0), all use the Embroidered Scabbard (item 274795, the
middle quests' start item) and outof.games lists Praise as leading to Ends Meet: Praise 92102
needs Lifted by Legacy, Praise 93551 needs Wake Memories, the two Praise are the same quest
(exclusive), and either one opens Ends Meet.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
SRC = "local-veteran"
c.execute("delete from m_quest_link where sources=?", (SRC,))
rows = [(92102, "pre_any", 92101), (93551, "pre_any", 93510), (93567, "pre_any", 93551),
        (92102, "exclusive", 93551), (93551, "exclusive", 92102)]
for r in rows:
    c.execute("insert into m_quest_link values (?, ?, ?, ?)", (*r, SRC))
c.commit()
print(c.execute("select * from m_quest_link where quest_id in (92102, 93551, 93567)").fetchall())
c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
