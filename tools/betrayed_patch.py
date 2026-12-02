"""Local: Betrayed (3504), Belgrom Rockmaul's breadcrumb to Ag'tor Bloodfist, is not offered.

Research: Blizzard pulled it from Classic Era in 2021 (r/classicwow "Betrayed Quest. Seems to be
missing", Blizzard forum "Quest Betrayed not available in the game anymore"); on WoW Forever a
bug report says Belgrom (4485) has nothing to give above level 44 while the follow-ups exist
(us.forums.blizzard.com/en/wow/t/betrayed-quest-level-44/2410667), OpenXP issue #130 says the
same and that Wowhead has the chain start at Ag'tor Bloodfist in Azshara. Mateus found Belgrom
with nothing for it at level 54.
So 3504 is removed and Ag'tor's Betrayed (3505) needs nothing before it.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
c.execute("update m_quest set status='removed', status_reason=? where id=3504",
          ("local: not offered by Belgrom Rockmaul (pulled in 2021; Forever bug report)",))
c.execute("delete from m_quest_link where quest_id=3505 and other_id=3504")
c.commit()
print(c.execute("select id, status from m_quest where id=3504").fetchone(), c.execute("select * from m_quest_link where quest_id=3505").fetchall())
c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
