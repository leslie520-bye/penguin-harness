# Read-only: for each formal session, which answer files did the session that produced
# result.json actually write, and which answer files on disk are older than that session?
import json
import os
import re
import time

HERE = "D:/OriEra/_penguin_exp_work"
SEGMENTS = ("baseline-t1", "reflection-t2", "skill-h1", "skill-g1", "skill-g2")
SCENARIOS = ("financial-control-train", "coverage-review-train", "service-ticket-resolution-train")
ANS = re.compile(r"submission/answers/(train_00\d)\.json")


def hm(epoch):
    return time.strftime("%H:%M:%S", time.localtime(epoch))


for s in SCENARIOS:
    for seg in SEGMENTS:
        d = os.path.join(HERE, "runs", s, seg)
        if not os.path.exists(os.path.join(d, "result.json")):
            continue
        rows = []
        with open(os.path.join(d, "log.jsonl"), encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
        result = json.load(open(os.path.join(d, "result.json"), encoding="utf-8"))
        starts = [i for i, r in enumerate(rows) if r.get("turn") == 1]
        last_start = starts[-1] if starts else 0
        tail = rows[last_start:]
        writes = {}
        for i, r in enumerate(rows):
            for tc in r.get("tool_calls", []) or []:
                if tc.startswith("write_file"):
                    m = ANS.search(tc)
                    if m:
                        writes.setdefault(m.group(1), []).append((i, r.get("turn"), i >= last_start))
        print("=" * 100)
        print("%s / %s : log rows=%d  sessions that start in this log=%d (at rows %s)  result.turns=%d  result written %s" % (
            s, seg, len(rows), len(starts), starts, result["turns"], hm(os.path.getmtime(os.path.join(d, "result.json")))))
        print("   log written %s .. %s" % (hm(os.path.getctime(os.path.join(d, "log.jsonl"))), hm(os.path.getmtime(os.path.join(d, "log.jsonl")))))
        ans_dir = os.path.join(d, "app", "submission", "answers")
        on_disk = sorted(n for n in os.listdir(ans_dir) if n.startswith("train_") and n.endswith(".json"))
        for name in on_disk:
            tid = name[:-5]
            w = writes.get(tid, [])
            in_tail = [x for x in w if x[2]]
            print("   %s on disk, written %s | write calls in whole log: %s | by the last session: %s" % (
                tid, hm(os.path.getmtime(os.path.join(ans_dir, name))),
                [(x[0], x[1]) for x in w], [(x[0], x[1]) for x in in_tail]))
