"""Local: quests not on WoW Forever are removed.

Mateus found the Kaldorei Tome of Summoning in Azshara offers no Betrayed (3506) at level 54. On
Forever the Tome became the Sin'dorei Tome of Summoning (NPC 247449): after Betrayed (3505) the
chain is Seals of the Sin'dorei (91497) -> An Explosive Gambit (91500, Rimtori's head to Ag'tor)
-> Revenge Exacted (91531), so 3506 and its follow-up 3507 (Speak to Belgrom Rockmaul) are gone.
Scan: of the 188 plannable quests never seen in the Forever client (no eg_link, client_cache or
player_cache source), these are the ones neither Forever database (outof.games/realms/forever,
forever-tool.com) knows; the rest are raid and later-phase quests both sites list.
Desolace: Khan Jehn 1374, Khan Shaka 1375, Khan Hratha 1380 and 1381.
Blasted Lands: To Serve Kum'isha 2521 and its repeatable Kum'isha's Endeavors 2522.
Azshara: Betrayed 3506 and 3507.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
GONE = (1374, 1375, 1380, 1381, 2521, 2522, 3506, 3507)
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
