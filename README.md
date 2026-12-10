# ATM Transaction Workflow with PIN Lockout

## Group 2 — Project Members
- Abigail Yun
- Ayla Santos
- Orobosa Aghahowa

## Project Overview
This project implements an ATM transaction workflow using a Deterministic Finite Automaton (DFA) in Python. The system simulates ATM operations while incorporating PIN verification, transaction processing, and security measures.

## Features
- Card insertion and ejection
- PIN verification
- Card lockout after three incorrect PIN attempts
- PIN attempt reset
- Cash withdrawals
- Deposits
- Balance inquiries
- Invalid input and insufficient funds handling

## How to Run
Ensure Python 3 is installed on your computer.

Run the following command in your terminal:

```bash
python atm.py
```

## Simulation Settings
- Default PIN: 1234
- Initial balance: $500.00
- Maximum PIN attempts: 3

## Project Files
- `atm.py` — Python implementation of the ATM workflow.
- `README.md` — Project overview and execution instructions.

## Technologies Used
- Python 3
- Deterministic Finite Automaton (DFA)
- Command-Line Interface (CLI)
