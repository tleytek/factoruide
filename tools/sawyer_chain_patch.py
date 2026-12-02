"""Local: the Sawyer chain in Mount Hyjal / Undercity is offered one quest at a time.

Abigail Sawyer (War Quarter) gives Grain of Memory (97000), ended at a ledger object in Hyjal's
burned Alliance camps; the same object starts Sawyer's Legacy (97001), back to Abigail; she gives
Notarized Claim (97006), the ledger to Royal Overseer Bauhaus; he gives Wood Remains (97007), the
stamped ledger back to Abigail. Forever Tool's quest texts give that order (Notarized Claim:
"Take it to Royal Overseer Bauhaus"; Wood Remains: "I've stamped the pertinent pages for
Abigail's records") and foreverquestlog.com lists the Sawyer Family Ledger (276099) under
Sawyer's Legacy, Notarized Claim and Wood Remains. The DB had no link between them, so the planner
sent Mateus to Bauhaus for Wood Remains with none of the earlier steps done, and Bauhaus had
nothing for him.
A scan of every Forever quest with no prerequisite whose giver is where another quest ends, with
the same start item or at the same object, found only this chain (plus the class variants of
Anthion's Parting Words, which share an item but are not a chain).
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
for quest, before in ((97001, 97000), (97006, 97001), (97007, 97006)):
    c.execute("delete from m_quest_link where quest_id=? and kind='pre_any' and other_id=?", (quest, before))
    c.execute("insert into m_quest_link (quest_id, kind, other_id, sources) values (?, 'pre_any', ?, 'local')", (quest, before))
c.commit()
print(c.execute("select * from m_quest_link where quest_id in (97000, 97001, 97006, 97007)").fetchall())
c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
