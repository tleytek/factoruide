"""Local: spawns taken from Wowhead in Eastern Plaguelands, Stormwind and Mulgore moved onto Forever's maps.

Forever's maps of these zones have other bounds than Classic's. The Questie spawns (seen in the
Forever client) use Forever's coordinates; the rows from Wowhead kept Classic's. Fitting the NPCs
present in both (centroids of NPCs with 1-3 spawns per source) gives a clean affine map per zone
(median error after the fit 0.3 map units, 13-16 before in EPL/Stormwind). Example: the Gibbering
Ghouls of Corin's Crossing sat at 57-63, 64-74 (Classic) and the guide sent Mateus there for
Defenders of Darrowshire; mapped they land at 50-55, 54-63, where the game's own quest map
(foreverdb.net, players' quest-map captures: 52.7, 58.0) and outof.games put them.
Other zones showed no clean fit (noise from multi-spawn centroids) and are left as they are.
"""
import sqlite3, os, zstandard
packed = r"C:\dev\factoruide\data\forever.sqlite.zst"
# Forever = a*x + b*y + c (per axis), fitted from Wowhead -> Questie centroids.
FITS = {
    139: ((0.902, 0.0, -1.79), (0.002, 0.894, -3.47)),     # Eastern Plaguelands
    1519: ((0.776, 0.001, 19.57), (-0.0, 0.78, 24.18)),    # Stormwind City
    215: ((0.829, 0.001, 7.21), (0.003, 0.837, 12.97)),    # Mulgore
}
raw = os.path.join(os.environ["TEMP"], "fg_local_patch.sqlite")
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(raw, "wb"))
c = sqlite3.connect(raw)
for zone, ((ax, bx, cx), (ay, by, cy)) in FITS.items():
    n = c.execute("select count(*) from m_spawn where zone_id=? and sources='wowhead'", (zone,)).fetchone()[0]
    c.execute("update m_spawn set x = ?*x + ?*y + ?, y = ?*x + ?*y + ?, sources='wowhead,local-remap' where zone_id=? and sources='wowhead'",
              (ax, bx, cx, ay, by, cy, zone))
    print(zone, "moved", n)
print(c.execute("select round(x,1), round(y,1) from m_spawn where entity_type='npc' and entity_id=8531 and sources like '%remap%' limit 5").fetchall())
c.commit(); c.execute("VACUUM"); c.close()
with open(raw, "rb") as f, open(packed, "wb") as o:
    zstandard.ZstdCompressor(level=19, threads=-1).copy_stream(f, o)
os.remove(raw)
zstandard.ZstdDecompressor().copy_stream(open(packed, "rb"), open(os.path.join(os.environ["TEMP"], "fg_check.sqlite"), "wb"))
print("ok")
