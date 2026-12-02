"""Local: the Magma or Lava? book (object 463206) is inside Blackrock Mountain, not out in the open.

The DB put the book at Burning Steppes 26.4, 24.45 (Questie), where there is nothing: Mateus found
no book there in game. Forever book guides put it inside Blackrock Mountain, on the bottom level
past Lothos Riftwaker, before the Blackrock Depths entrance and outside the instance; their
waypoint is the mountain's entrance at Burning Steppes 31.1, 30.1 (classicwowforever.com,
method.gg; warcrafttavern.com 31.0, 30.0). The other seven library books in the DB match those
guides within half a map unit. The step note naming the way in is in notes/burning-steppes.toml.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
c.execute("update m_spawn set x=31.1, y=30.1, sources='local' where entity_type='object' and entity_id=463206 and zone_id=46")
c.commit()
print(c.execute("select * from m_spawn where entity_type='object' and entity_id=463206").fetchall())
c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
