"""ASSISTments first-attempt baseline. Outputs stay in the local outputs directory."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score


def load_events(path):
    columns = ("studentId action_num skill problemId startTime endTime "
               "correct original hint scaffold attemptCount").split()
    events = pd.read_csv(path, usecols=columns, encoding="latin1")
    first = (events.loc[events.original == 1]
             .sort_values(["studentId", "startTime", "action_num"])
             .drop_duplicates(["studentId", "problemId"]))
    return first.loc[(first.skill != "noskill") & (first.hint == 0)
                     & (first.attemptCount == 1) & (first.scaffold == 0)
                     & (first.endTime > first.startTime)]


def fit_priors(train):
    stats = train.groupby("skill").correct.agg(["sum", "size"])
    prior = (stats["sum"] + 20 * train.correct.mean()) / (stats["size"] + 20)
    items = train.groupby(["skill", "problemId"]).correct.agg(["sum", "size"])
    item_p = (items["sum"] + 10 * prior.reindex(items.index, level=0)) / (items["size"] + 10)
    return prior, item_p


def replay(events, prior, item_p):
    rows = []
    for student, history in events.groupby("studentId"):
        counts = {}
        total = successes = 0
        last_end = -1
        for event in history.itertuples():
            skill = event.skill
            if event.startTime <= last_end or skill not in prior:
                continue
            last_end = event.endTime
            n, hits = counts.get(skill, (0, 0))
            p = item_p.get((skill, event.problemId), prior[skill])
            # Score the candidate before incorporating its label.
            rows.append((student, skill, event.problemId, event.startTime, event.endTime,
                         event.correct, n, hits, total, successes, prior[skill], p))
            counts[skill] = (n + 1, hits + event.correct)
            total += 1
            successes += event.correct
    frame = pd.DataFrame(rows, columns="student skill item start end y n hits all_n all_hits prior item_p".split())
    frame["before"] = (frame.hits + 5 * frame.prior) / (frame.n + 5)
    frame["after"] = (frame.hits + frame.y + 5 * frame.prior) / (frame.n + 6)
    return frame


def report(name, frame):
    predictions = {
        "item": frame.item_p,
        "global": (frame.all_hits + 10 * frame.item_p) / (frame.all_n + 10),
        "skill": (frame.hits + 5 * frame.item_p) / (frame.n + 5),
    }
    for model, probability in predictions.items():
        auc = roc_auc_score(frame.y, probability) if frame.y.nunique() == 2 else np.nan
        brier = ((probability - frame.y) ** 2).mean()
        print(name, model, len(frame), frame.student.nunique(), round(auc, 4), round(brier, 4))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    events = load_events(args.csv)
    ids = np.random.default_rng(42).permutation(sorted(events.studentId.unique()))
    train, valid, test = np.split(ids, [int(.7 * len(ids)), int(.8 * len(ids))])
    prior, item_p = fit_priors(events[events.studentId.isin(train)])
    print("split model events students AUC Brier")
    report("validation", replay(events[events.studentId.isin(valid)], prior, item_p))
    result = replay(events[events.studentId.isin(test)], prior, item_p)
    report("test", result)
    report("repeat_skill", result[result.n > 0])
    output = Path(__file__).resolve().parent / "outputs"
    output.mkdir(exist_ok=True)
    result.to_csv(output / "test_trajectory.csv", index=False, float_format="%.6f")


if __name__ == "__main__":
    main()
