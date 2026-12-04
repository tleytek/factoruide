"""Local: the Eastern Plaguelands tower quests are left out.

Bolstering Our Defenses 9665 (Horde, Emmisary Gormok) and Establishing New Outposts 9664
(Alliance, Emmisary Whitebeard), Light's Hope Chapel: capture the four plague towers, a world-PvP
objective (quest type PvP on outof.games and warcraft.wiki.gg). Mateus found no Emmisary Gormok
at Light's Hope on Forever. The planner counted them as plain kill quests worth 6600 XP (the game
data says 725). Both removed.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
c.execute("update m_quest set status='removed', status_reason='local: world-PvP tower quest, its Emmisary is not at Light''s Hope on Forever (Mateus)' where id in (9664, 9665)")
print(c.execute("select id, name, status from m_quest where id in (9664, 9665)").fetchall())
c.commit(); c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
