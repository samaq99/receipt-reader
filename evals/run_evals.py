import json


def wrong_fields(expected: dict, actual: dict) ->list:
    mismatched = []
    for k,v in expected.items():
        compare_with = actual.get(k)
        if v != compare_with:
            mismatched.append(k)
    return mismatched


def load_cases() -> list:
    with open("evals/cases.json", "r") as f:
        expenses = json.load(f)
    return expenses

print(len(load_cases()))