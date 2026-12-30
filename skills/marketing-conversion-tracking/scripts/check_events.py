"""Local synthetic Meta event fixture. No identifiers are sent to a provider."""
from collections import Counter


def check(events):
    seen = {}
    counts = Counter(unique=0, duplicates=0, blocked=0)
    for event in events:
        if event["consent"] is not True or not event["confirmed"]:
            counts["blocked"] += 1
            continue
        key = (event["dataset"], event["name"], event["id"])
        if not all(isinstance(v, str) and v.strip() for v in key):
            raise ValueError("missing event identity")
        payload = (event["currency"], event["minor_units"])
        if key in seen and seen[key] != payload:
            raise ValueError("inconsistent values for one event")
        counts["duplicates" if key in seen else "unique"] += 1
        seen[key] = payload
    return dict(counts)


if __name__ == "__main__":
    sample = dict(dataset="demo", name="Purchase", id="test-1", currency="BRL",
                  minor_units=12000, consent=True, confirmed=True)
    print(check([dict(sample, source="browser"), dict(sample, source="server"),
                 dict(sample, id="test-2", consent=False)]))
