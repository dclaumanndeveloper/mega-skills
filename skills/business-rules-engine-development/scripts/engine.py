"""Small reference evaluator for flat JSON rules. No I/O or dynamic execution."""
import operator
from dataclasses import dataclass

OPS = {"eq": operator.eq, "gt": operator.gt, "gte": operator.ge,
       "lt": operator.lt, "lte": operator.le}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def label(value):
    return type(value) is str and 0 < len(value.strip()) <= 128


@dataclass(frozen=True)
class Engine:
    version: str
    fields: tuple
    rules: tuple
    default: str

    def decide(self, facts):
        require(type(facts) is dict, "expected facts object")
        for name, kind in self.fields:
            require(name in facts and type(facts[name]) is kind,
                    f"missing or invalid field: {name}")
        for _, identifier, conditions, outcome in self.rules:
            if all(OPS[op](facts[field], value) for field, op, value in conditions):
                return dict(version=self.version, rule=identifier, outcome=outcome)
        return dict(version=self.version, rule=None, outcome=self.default)


def compile_rules(document, schema):
    """Validate an entire revision before use. Higher unique priorities win."""
    require(type(document) is dict and set(document) == {"version", "rules", "default"},
            "invalid document")
    require(label(document["version"]) and label(document["default"]), "invalid metadata")
    rows = document["rules"]
    require(type(rows) is list and 1 <= len(rows) <= 256, "invalid rule count")
    fields, rules, ids, priorities = {}, [], set(), set()
    for row in rows:
        require(type(row) is dict and set(row) == {"id", "priority", "all", "outcome"},
                "invalid rule")
        key, rank, tests = row["id"], row["priority"], row["all"]
        require(label(key) and key not in ids and label(row["outcome"]), "invalid id or outcome")
        require(type(rank) is int and rank not in priorities, "invalid or tied priority")
        require(type(tests) is list and 1 <= len(tests) <= 32, "invalid condition count")
        conditions = []
        for test in tests:
            require(type(test) is list and len(test) == 3, "expected [field, operator, value]")
            field, op, value = test
            require(label(field) and field in schema and label(op) and op in OPS,
                    "unknown field or operator")
            kind = schema[field]
            require(kind in (int, str, bool) and type(value) is kind, "invalid value type")
            require(op == "eq" or kind is int, "ordering requires integers")
            fields[field] = kind
            conditions.append((field, op, value))
        rules.append((rank, key, tuple(conditions), row["outcome"]))
        ids.add(key)
        priorities.add(rank)
    return Engine(document["version"], tuple(fields.items()),
                  tuple(sorted(rules, reverse=True)), document["default"])
