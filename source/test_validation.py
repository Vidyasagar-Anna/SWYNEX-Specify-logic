
import csv
from pathlib import Path

def check_controller(data):
    required = ["reset", "enable", "input_a", "input_b"]

    # Check for missing inputs
    for field in required:
        if field not in data or data[field] == "":
            return "REJECT_MISSING_INPUT"

    # Check for invalid binary values
    try:
        values = {field: int(data[field]) for field in required}
    except (ValueError, TypeError):
        return "REJECT_INVALID_INPUT"

    if any(value not in (0, 1) for value in values.values()):
        return "REJECT_INVALID_INPUT"

    # Calculate controller output
    output = int(
        values["reset"] == 0
        and values["enable"] == 1
        and values["input_a"] == 1
        and values["input_b"] == 1
    )

    return str(output)


def main():
    tests = [
        {
            "test_id": "T01",
            "test_case": "Normal valid input",
            "data": {
                "reset": "0", "enable": "1",
                "input_a": "1", "input_b": "1"
            },
            "expected": "1"
        },
        {
            "test_id": "T02",
            "test_case": "Missing input_a",
            "data": {
                "reset": "0", "enable": "1",
                "input_b": "1"
            },
            "expected": "REJECT_MISSING_INPUT"
        },
        {
            "test_id": "T03",
            "test_case": "Invalid reset value 2",
            "data": {
                "reset": "2", "enable": "1",
                "input_a": "1", "input_b": "1"
            },
            "expected": "REJECT_INVALID_INPUT"
        }
    ]

    results = []

    for test in tests:
        observed = check_controller(test["data"])
        status = "PASS" if observed == test["expected"] else "FAIL"

        results.append({
            "test_id": test["test_id"],
            "test_case": test["test_case"],
            "expected": test["expected"],
            "observed": observed,
            "pass_fail": status,
            "evidence": "Executed by test_validation.py"
        })

        print(
            test["test_id"], "|",
            test["test_case"], "|",
            "Expected:", test["expected"], "|",
            "Observed:", observed, "|",
            status
        )

    output_file = (
        Path(__file__).resolve().parent.parent
        / "validation" / "validation-results.csv"
    )

    with open(output_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print("\nValidation results saved to:", output_file)
    print("Passed:", sum(r["pass_fail"] == "PASS" for r in results))
    print("Failed:", sum(r["pass_fail"] == "FAIL" for r in results))


if __name__ == "__main__":
    main()
