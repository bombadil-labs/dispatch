"""Advisory ranking of already eligible choices. Never reads or writes a queue."""
from datetime import date
import json
from pathlib import Path
from bootstrap import unique

LABS = {x + "-lab" for x in ("research", "engineering", "history", "groovy",
                             "epistemics", "narrative", "mechinterp")}
WEIGHT = {"high": 3, "medium": 2, "low": 1}


def validate(cfg):
    def check(ok):
        if not ok:
            raise ValueError("invalid priority policy")
    check(set(cfg) == {"version", "mix", "tasks", "interests"})
    check(type(cfg["version"]) is int and cfg["version"] == 1)
    mix = cfg["mix"]
    check(set(mix) == {"directed", "explore", "revisit"})
    check(all(type(n) is int and 0 < n <= 100 for n in mix.values()) and sum(mix.values()) == 100)
    for name in ("tasks", "interests"):
        seen = set()
        check(isinstance(cfg[name], list))
        for row in cfg[name]:
            check(all(isinstance(v, str) and v.strip() == v and v for v in row.values()))
            check(date.fromisoformat(row["expires"]).isoformat() == row["expires"])
            if name == "tasks":
                check(set(row) == {"lab", "id", "priority", "expires", "why"})
                check(row["lab"] in LABS and row["priority"] in {"P0","P1","P2","P3","P4"})
                key = row["lab"], row["id"]
            else:
                check(set(row) == {"topic", "weight", "expires"} and row["weight"] in WEIGHT)
                key = row["topic"].casefold()
            check(key not in seen)
            seen.add(key)


def rank(cfg, eligible, today):
    """One local choice set within the selected mix, oldest first. Caller supplies topic matches."""
    validate(cfg)
    tasks = {(r["lab"], r["id"]): r["priority"] for r in cfg["tasks"]
             if date.fromisoformat(r["expires"]) >= today}
    interests = {r["topic"]: WEIGHT[r["weight"]] for r in cfg["interests"]
                 if date.fromisoformat(r["expires"]) >= today}
    def key(item):
        priority = tasks.get((item["lab"], item["id"]), "P2")
        weight = max((interests.get(t, 0) for t in item.get("topics", [])), default=0)
        return priority, -weight
    return sorted((x for x in eligible if key(x)[0] != "P4"), key=key)


if __name__ == "__main__":
    validate(json.loads(Path(__file__).with_name("priorities.json").read_text(), object_pairs_hook=unique))
    print("Valid priority policy")
