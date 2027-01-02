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

def total_score(results: list, fields_per_case: int) -> float:
    wrong = 0
    for result in results:
        wrong = wrong + len(result)
    total = len(results) * fields_per_case
    return (total - wrong) / total


def load_cases() -> list:
    with open("evals/cases.json", "r") as f:
        expenses = json.load(f)
    return expenses


def run_evals() -> None:
    llm = get_llm()
    results = []
    for case in load_cases():
        receipt = read_receipt(llm, case["message"])
        actual = receipt.model_dump(mode="json")
        wrong = wrong_fields(case["expected"], actual)
        results.append(wrong)
        print(case["id"], wrong)
    print("score:", total_score(results, 4))


if __name__ == "__main__":
    run_evals()