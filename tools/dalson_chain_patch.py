"""Local: the Dalson's Tears chain (Western Plaguelands) is offered in order and says who drops the keys.

Mrs. Dalson's Diary 5058 (read the diary in the farmhouse) -> Locked Away 5059 (the Dalson
Outhouse Key, dropped by the Wandering Skeleton only once the diary is read; handed in at the
outhouse) -> Locked Away 5060 (Farmer Dalson jumps out of the outhouse and drops the Dalson
Cabinet Key; opened at the Locked Cabinet). warcraft.wiki.gg (Locked Away: "Previous: Mrs.
Dalson's Diary", "The Dalson Outhouse Key drops from a Wandering Skeleton after reading Mrs.
Dalson's Diary") and classicdb.ch give the chain. The DB had no link from the diary, so the guide
skipped it (and the 0-XP rule dropped it as leading nowhere) and the key never dropped.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
SRC = "local-dalson"
c.execute("delete from m_quest_link where sources=?", (SRC,))
c.execute("insert into m_quest_link values (5059, 'pre_all', 5058, ?)", (SRC,))
c.execute("update m_quest_objective set text=? where quest_id=5059 and target_id=12738",
          ("Dalson Outhouse Key x1: loot it from the Wandering Skeleton in the barn (it drops only after you read Mrs. Dalson's Diary)",))
c.execute("update m_quest_objective set text=? where quest_id=5060 and target_id=12739",
          ("Dalson Cabinet Key x1: kill Farmer Dalson, who jumps out of the outhouse once you unlock it",))
c.commit()
print(c.execute("select * from m_quest_link where quest_id in (5059, 5060)").fetchall())
print(c.execute("select quest_id, text from m_quest_objective where quest_id in (5059, 5060)").fetchall())
c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
