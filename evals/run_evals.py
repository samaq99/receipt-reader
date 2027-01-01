import json
from app.llm import get_llm
from app.services.reader import read_receipt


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


def run_evals() -> None:
    llm = get_llm()
    for case in load_cases():
        receipt = read_receipt(llm, case["message"])
        actual = receipt.model_dump(mode="json")
        wrong = wrong_fields(case["expected"], actual)
        print(case["id"], wrong)


if __name__ == "__main__":
    run_evals()