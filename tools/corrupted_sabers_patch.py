"""Local: Corrupted Sabers (4506) goes to the corrupted moonwell before coming back to Winna.

In game Winna Hazzard (Bloodvenom Post) gives Winna's Kitten Carrier: release the kitten next to
the Jadefire Satyrs' moonwell in the Ruins of Constellas, where it becomes corrupted, then walk it
back and click it beside Winna (quest text on classicdb.ch, warcraft.wiki.gg and
outof.games/realms/forever). The DB's only objective was the log's "Return the corrupted cat to
Winna Hazzard", placed at Winna, so the guide said to return the cat right after the accept and
never sent Mateus to the moonwell. The moonwell step was only in the quest's extra objectives,
which the planner does not turn into steps.
The objective is now the moonwell (Corrupted Moonwell Spell Focus 148501, Felwood 32.32, 66.56);
returning the cat is the turn-in. Notes in notes/felwood.toml say how each part is done.
A scan of quests whose only objectives are triggers at their turn-in NPC, with extra objectives
elsewhere, found only this one besides an event at the NPC (Death From Below) and an escort.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
c.execute("delete from m_quest_objective where quest_id=4506")
c.execute("""insert into m_quest_objective (quest_id, idx, type, target_id, amount, text, extra, source)
             values (4506, 1, 'trigger', NULL, NULL, 'Release the kitten at the corrupted moonwell', '{"361":[[32.32,66.56]]}', 'local')""")
c.commit()
print(c.execute("select * from m_quest_objective where quest_id=4506").fetchall())
c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
