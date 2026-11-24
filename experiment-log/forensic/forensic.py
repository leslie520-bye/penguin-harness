# Read-only forensic check of the 2026-11-21 experiment runs.
# For every formal session directory, report whether its turn log is one continuous
# sequence (single session) or shows restarts / more lines than the recorded run
# (more than one runner wrote into the same directory).
import json
import os
import sys
import time

HERE = "D:/OriEra/_penguin_exp_work"
SEGMENTS = ("baseline-t1", "reflection-t2", "skill-h1", "skill-g1", "skill-g2")
SCENARIOS = ("financial-control-train", "coverage-review-train", "service-ticket-resolution-train")


def ts(epoch):
    return time.strftime("%m-%d %H:%M:%S", time.localtime(epoch))


def stat(path):
    if not os.path.exists(path):
        return None
    st = os.stat(path)
    return st.st_ctime, st.st_mtime


def inspect(scenario, segment):
    d = os.path.join(HERE, "runs", scenario, segment)
    log_path = os.path.join(d, "log.jsonl")
    res_path = os.path.join(d, "result.json")
    if not (os.path.exists(log_path) and os.path.exists(res_path)):
        return None
    turns = []
    with open(log_path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                turns.append(json.loads(line).get("turn"))
            except ValueError:
                turns.append(None)
    breaks = [i for i in range(1, len(turns)) if turns[i] != (turns[i - 1] or 0) + 1]
    ones = [i for i, t in enumerate(turns) if t == 1]
    result = json.load(open(res_path, encoding="utf-8"))
    scores = [v.get("score") for v in result["scores"].values() if isinstance(v.get("score"), (int, float))]
    mean = round(sum(scores) / len(scores), 4) if scores else None
    ans_dir = os.path.join(d, "app", "submission", "answers")
    answers = []
    if os.path.isdir(ans_dir):
        for name in sorted(os.listdir(ans_dir)):
            if name.startswith("train_") and name.endswith(".json"):
                st = stat(os.path.join(ans_dir, name))
                answers.append("%s@%s" % (name[6:11], ts(st[1])[6:] if st else "?"))
    print("%-29s %-13s log_lines=%-4d result.turns=%-4d stop=%-10s mean=%-7s log_created=%s log_written=%s result_written=%s" % (
        scenario[:29], segment, len(turns), result["turns"], result["stop"], mean,
        ts(stat(log_path)[0]), ts(stat(log_path)[1]), ts(stat(res_path)[1])))
    print("    turn==1 at lines %s | breaks at lines %s | answers: %s" % (ones, breaks, " ".join(answers)))
    return {"scenario": scenario, "segment": segment, "lines": len(turns), "turns": result["turns"],
            "sessions_in_log": len(ones), "breaks": len(breaks)}


rows = []
for s in SCENARIOS:
    for seg in SEGMENTS:
        r = inspect(s, seg)
        if r:
            rows.append(r)

print()
print("=== artifacts shared between chains ===")
for s in SCENARIOS:
    for rel in ("reflections.md",):
        st = stat(os.path.join(HERE, "runs", s, rel))
        print("%-32s %-28s created=%s written=%s" % (s, rel, ts(st[0]), ts(st[1])) if st else "%-32s %s missing" % (s, rel))
    for v in ("v1", "v2"):
        vd = os.path.join(HERE, "skills", s, v)
        if os.path.isdir(vd):
            for name in sorted(os.listdir(vd)):
                st = stat(os.path.join(vd, name))
                print("%-32s skills/%s/%-18s created=%s written=%s size=%d" % (s, v, name, ts(st[0]), ts(st[1]), os.path.getsize(os.path.join(vd, name))))

print()
print("=== verdict per formal session ===")
for r in rows:
    single = r["sessions_in_log"] == 1 and r["breaks"] == 0 and r["lines"] == r["turns"]
    print("%-32s %-13s %s" % (r["scenario"], r["segment"], "single continuous session" if single else "MULTIPLE SESSIONS / MISMATCH"))
