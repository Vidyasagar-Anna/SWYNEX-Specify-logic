
import csv
from pathlib import Path

# Locate the original CSV file
project_folder = Path(__file__).resolve().parent.parent
input_file = project_folder / "original_data" / "practice-data.csv"

def expected_logic(reset, enable, input_a, input_b):
    return int(
        reset == 0
        and enable == 1
        and input_a == 1
        and input_b == 1
    )

def main():
    total = 0
    passed = 0
    failed = 0

    required_columns = {
        "case_id", "reset", "enable",
        "input_a", "input_b", "expected_output"
    }

    print("SWYNEX VLSI - Dataset Validation")
    print("--------------------------------")

    with open(input_file, "r", newline="") as file:
        reader = csv.DictReader(file)

        if not required_columns.issubset(reader.fieldnames or []):
            print("ERROR: Required CSV columns are missing.")
            return

        for row in reader:
            total += 1

            try:
                reset = int(row["reset"])
                enable = int(row["enable"])
                input_a = int(row["input_a"])
                input_b = int(row["input_b"])
                actual = int(row["expected_output"])

                values = [reset, enable, input_a, input_b, actual]

                if any(value not in (0, 1) for value in values):
                    raise ValueError("Non-binary value detected")

                calculated = expected_logic(
                    reset, enable, input_a, input_b
                )

                if calculated == actual:
                    status = "PASS"
                    passed += 1
                else:
                    status = "FAIL"
                    failed += 1

                print(
                    f'{row["case_id"]}: '
                    f'Expected={actual}, '
                    f'Calculated={calculated}, {status}'
                )

            except (ValueError, TypeError):
                failed += 1
                print(f'{row["case_id"]}: INVALID DATA - FAIL')

    print("\n---------- SUMMARY ----------")
    print("Total cases :", total)
    print("Passed      :", passed)
    print("Failed      :", failed)

if __name__ == "__main__":
    main()
