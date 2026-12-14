
# SWYNEX VLSI Internship
## Task 01 – Logic Specification

### 1. Project Overview
This project defines the logic of a fictional digital controller using the supplied practice dataset.

### 2. Input Signals
- reset
- enable
- input_a
- input_b

### 3. Output Signal
- expected_output

### 4. Inferred Boolean Expression
Y = ~reset & enable & input_a & input_b

### 5. Dataset Observations
- Total test cases: 16
- Output 1 occurs only in case T08.
- Output 0 occurs in the other 15 cases.

### 6. Clock and Reset Assumptions
- Reset appears active-high based on the dataset.
- Reset timing (synchronous/asynchronous) is unspecified.
- No clock signal is provided in the dataset.
- Sequential or combinational behavior is not confirmed.

### 7. Validation Plan
- Normal input test
- Missing input test
- Invalid input test

Observed results will be recorded after actual testing.
