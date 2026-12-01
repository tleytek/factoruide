"""Local Felwood salve fixes in the packed Forever DB.

Research (classicdb.ch quest pages, warcraft.wiki.gg Cenarion Beacon, Polestar issue #4551,
LightsHope issue #388, Factoruide DB XP values):
- Corrupted plant quests (Songflower, Windblossom: 2 salves; Whipper Root: 3; Night Dragon: 4)
  start and end on the plant object; you hand the salves in at the plant (550 XP + buff each).
- Cenarion Plant Salve only comes from the Salve via ... turn-ins, 2 per turn-in. The first ones
  (5882-5891, 4200 XP) need Cleansing Felwood (4101/4102, 15 Blood Amber); the repeatables
  (4103-4112, 0 XP) need the first.
- Corrupted Soul Shards drop only while the player carries a Cenarion Beacon, which Maybess
  Riverbreeze / Arathandris Silversky give by gossip ("I need a Cenarion Beacon") once Cleansing
  Felwood is done.

The planner cannot count salves (any salve turn-in counted for every plant), so:
- a 2-salve plant can be handed in only once a first salve quest is turned in (its prerequisite;
  the salve objective itself is dropped, the prerequisite stands for it);
- the 3- and 4-salve plants (two salve turn-ins) are left out;
- the plants are exclusive with each other: one per guide, with the salves it was given;
- the shard objectives tell to fetch the beacon first.
The hand-in with no accept is the planner's `direct` quests (repeatable, offered and taken back by
one object).
"""
import sqlite3, os, zstandard, json
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)

plants = [r[0] for r in c.execute("select id from m_quest where name like 'Corrupted %' and requirements like '%Plant Salve%'")]
assert len(plants) == 30, plants
first = list(range(5882, 5892))
repeat = list(range(4103, 4113))
amount = {q: c.execute("select amount from m_quest_objective where quest_id=? and type='item' and target_id=11516", (q,)).fetchone()[0] for q in plants}
SRC = "local-felwood"
c.execute("delete from m_quest_link where sources=?", (SRC,))
for q in plants:
    # Remove any old prerequisite of the plant, then gate it on the salve turn-ins.
    c.execute("delete from m_quest_link where quest_id=? and kind in ('pre_any','pre_all')", (q,))
    for p in first:
        c.execute("insert into m_quest_link values (?, 'pre_any', ?, ?)", (q, p, SRC))
    if amount[q] > 2:
        # Three or four salves: two salve turn-ins, which the planner cannot count (and the
        # repeatable one gives no XP). Left out of the guides.
        c.execute("delete from m_quest_link where quest_id=? and kind='pre_any' and sources=?", (q, SRC))
        c.execute("update m_quest set status='removed', status_reason=? where id=?",
                  ("local: needs two salve turn-ins (3-4 Cenarion Plant Salves), not counted by the planner", q))
    for o in plants:
        if o != q:
            c.execute("insert into m_quest_link values (?, 'exclusive', ?, ?)", (q, o, SRC))
    c.execute("delete from m_quest_objective where quest_id=? and target_id=11516", (q,))
    c.execute("update m_quest set requirements='[]' where id=?", (q,))

beacon = {5887: "Maybess Riverbreeze", 4108: "Maybess Riverbreeze", 5882: "Arathandris Silversky", 4103: "Arathandris Silversky"}
for q, npc in beacon.items():
    c.execute("update m_quest_objective set text=? where quest_id=? and target_id=11515",
              (f"Corrupted Soul Shard x6: they drop only while you carry a Cenarion Beacon (ask {npc}: \"I need a Cenarion Beacon\")", q))
c.commit()
print("plants", len(plants), "gated; amounts", sorted(set(amount.values())))
print(c.execute("select kind, count(*) from m_quest_link where sources=? group by kind", (SRC,)).fetchall())
print(c.execute("select quest_id, text from m_quest_objective where quest_id in (5887, 2523, 4119)").fetchall())
c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
