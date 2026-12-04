"""Local: quests with no XP figure give no XP (they were planned with a guessed XP).

The DB had no XP for 208 available quests, and the planner gives such a quest the usual XP of
its level (`Quest::xp`, `default_xp`): Making Amends (0 XP, a 40 Runecloth reputation turn-in)
was planned as a 6600 XP quest. Every one was looked up (tools/unknown_xp_audit.jsonl):
outof.games/realms/forever says "no experience" for all 207 it lists, and forever-tool.com's
reward line names only items, money or reputation for the 70 it lists. A Sealed Crate 91903 is on
neither, like its sibling crates that both list with no XP. They are set to 0 XP, observed, so
the planner takes the 0 as the game's figure.
"""
import sqlite3, os, json, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
audit = [json.loads(l) for l in open(r"C:\dev\factoruide\tools\unknown_xp_audit.jsonl", encoding="utf-8")]
ids = [r["id"] for r in audit if r["og"] == 0 or r["id"] == 91903]
assert len(ids) == 208, len(ids)
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
q = ",".join(map(str, ids))
c.execute(f"update m_quest set xp=0, xp_observed=1 where id in ({q}) and coalesce(xp,0)=0")
print("updated", c.total_changes)
print("left unknown:", c.execute("select count(*) from m_quest where status='available' and coalesce(xp,0)=0 and coalesce(xp_observed,0)=0").fetchone())
c.commit(); c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
