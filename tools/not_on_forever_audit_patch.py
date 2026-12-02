"""Local: second pass of quests not on WoW Forever, from a full audit.

Every plannable quest (5603) was looked up on outof.games/realms/forever and forever-tool.com.
forever-tool.com lists fewer quests (617 more are only on outof.games: raids, class tests), and no
quest was on forever-tool.com but not on outof.games. 30 are on neither. Quests on neither that
the Forever client has shown (eg_link, client_cache or player_cache source: Fight for Warsong
Gulch, the Sealed Crate quests, An Unfortunate End...) are kept: the sites miss hidden and PvP
quests. Removed here are the ones on neither site and never seen in the client, except A Sealed
Crate 91903, whose eight sibling quests the client has shown:
Apprentice Angler 8194, and the Argent Dawn Naxxramas-patch turn-ins (gloves, sharpening stones,
wizard oil, major mana and healing potions) 9094, 9317, 9318, 9320, 9321, 9333-9337.
The first pass is tools/not_on_forever_patch.py.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
GONE = (8194, 9094, 9317, 9318, 9320, 9321, 9333, 9334, 9335, 9336, 9337)
q = ",".join(map(str, GONE))
c.execute(f"update m_quest set status='removed', status_reason='local: not on WoW Forever (absent from outof.games and forever-tool.com, never seen in the client)' where id in ({q})")
c.execute(f"update m_quest set next_in_chain=NULL where next_in_chain in ({q})")
c.execute(f"delete from m_quest_link where other_id in ({q}) or quest_id in ({q})")
c.commit()
print(c.execute(f"select id,name,status from m_quest where id in ({q})").fetchall())
c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
