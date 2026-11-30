"""Writes crates/fg-route/src/model/elite_tags.rs from the Factoruide Quest Tags SavedVariables."""
import glob, lupa
L = lupa.LuaRuntime(encoding=None)
p = glob.glob(r"D:\WOWFOREVER\World of Warcraft\_forever_\WTF\Account\*\SavedVariables\FactoruideQuestTags.lua")[0]
L.execute(open(p, "rb").read())
db = L.globals().FactoruideQuestTagsDB
tags = db[b"tags"]
read = 0; elite = []
for k, v in tags.items():
    read += 1
    if v[1] == 1 or (v[2] and b"elite" in v[2].lower()):
        elite.append(int(k))
elite.sort()
total = len(L.execute(open(r"C:\dev\FactoruideQuestTags\QuestIDs.lua", "rb").read() + b"\nreturn FactoruideQuestTags_IDS"))
rows = ["    " + ", ".join(map(str, elite[i:i + 12])) + "," for i in range(0, len(elite), 12)]
src = (
    "//! Quests the WoW Forever server tags Elite (the \"(Elite)\" of the quest log), read in game by\r\n"
    "//! the Factoruide Quest Tags addon (`C:\\dev\\FactoruideQuestTags`). Generated: do not edit.\r\n"
    f"//! {read} of {total} quests read.\r\n\r\n"
    "/// Sorted quest ids.\r\n"
    "pub(super) const ELITE: &[i64] = &[\r\n" + "\r\n".join(rows) + "\r\n];\r\n"
)
open(r"C:\dev\factoruide\crates\fg-route\src\model\elite_tags.rs", "w", encoding="utf-8", newline="").write(src)
print(f"{read} of {total} read, {len(elite)} Elite")
