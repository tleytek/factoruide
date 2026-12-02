"""Local: Oasis (97540) is offered by Tooga during Tooga's Quest (1560), the escort.

Research: Forever databases (outof.games, wow4ever.quest from QuestieDB Forever data) put Tooga's
own spot at 31.8,74.2 (Tooga's Quest's start) and Oasis's start along his escort path (29.5,60.5,
30,65, 30,70): "Oh, this fresh water smells so good... I'm going to stop for a moment and have a
quick swim and a drink" / "Show the newly quenched Tooga the way back to his wife, Torta." Tooga
only walks there while escorted, so Oasis is a child of Tooga's Quest: offered while it is in the
log, gone with it when escorts are left out.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
SRC = "local-oasis"
c.execute("delete from m_quest_link where sources=?", (SRC,))
c.execute("insert into m_quest_link values (1560, 'child', 97540, ?)", (SRC,))
# Tooga stands at 31.8,74.2 (in-game sighting, Forever sites); the other points are along his
# escort path, where he is only while escorted: the guide averaged them to an empty spot.
c.execute("delete from m_spawn where entity_type='npc' and entity_id=5955 and not (abs(x-31.8)<0.1 and abs(y-74.15)<0.1)")
c.commit()
print(c.execute("select * from m_quest_link where sources=?", (SRC,)).fetchall())
print(c.execute("select x, y from m_spawn where entity_type='npc' and entity_id=5955").fetchall())
c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
