"""Local: Show Me the Money! (83934) needs a Tarnished Undermine Real, a dungeon boss drop.

The DB had the quest with no objective and no item, so the planner took it for a free 8300 XP
talk to Pix Xizzix in Booty Bay. In game it asks for one Tarnished Undermine Real (item 226404,
wowhead.com/forever/item=226404), and Reals drop only from the level 55+ bosses of Blackrock Depths,
Blackrock Spire, Dire Maul, Scholomance and Stratholme, once per boss per day
(conquestcapped.com and willocompanion.com Tarnished Undermine Real guides; Wowhead's currency
guide says dungeon bosses). Players report Reals looted before the accept do not count.
The objective gets the item with no source, so the planner skips the quest ("objective item source
unknown") rather than inventing a farm for a dungeon-only drop.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
c.execute("delete from m_item where id=226404")
c.execute("insert into m_item (id, name, item_level, required_level, class, subclass, sources) values (226404, 'Tarnished Undermine Real', 60, NULL, 12, 0, 'local')")
c.execute("delete from m_quest_objective where quest_id=83934")
c.execute("insert into m_quest_objective (quest_id, idx, type, target_id, amount, text, extra, source) values (83934, 1, 'item', 226404, 1, NULL, NULL, 'local')")
c.commit()
print(c.execute("select * from m_quest_objective where quest_id=83934").fetchall(), c.execute("select * from m_item where id=226404").fetchall())
c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
