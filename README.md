
# SWYNEX Technologies – VLSI Design Internship

## Project Title
Digital Controller – Logic Specification and Validation

## Task
Task 01 – Specify Logic

## Project Overview
This project analyzes a fictional digital controller using the practice dataset supplied for the internship.

The objective is to identify the input-output relationship, prepare a truth table, document assumptions, and validate the inferred logic.

## Input Signals
- reset
- enable
- input_a
- input_b

## Output Signal
- expected_output

## Inferred Boolean Expression

Y = ~reset & enable & input_a & input_b

This expression is inferred from the supplied 16 records and is subject to confirmation.

## Project Structure
- original_data – Original internship CSV files.
- documentation – Logic specification, truth table and assumptions.
- validation – Validation results.
- source – Python validation programs.
- simulation – Future Verilog simulation files.
- evidence – Screenshots and execution evidence.

## Validation Plan
1. Normal valid input.
2. Missing input.
3. Invalid binary input.

## Clock and Reset
The supplied dataset does not specify clock behavior or reset timing. These remain assumptions requiring mentor confirmation.

## Tools
- Visual Studio Code
- Python
- Icarus Verilog (for upcoming RTL simulation)
- GTKWave (for waveform viewing)

## Current Status
Logic analysis and dataset validation preparation are in progress.

Verilog RTL and hardware simulation will be completed in the next stage.
