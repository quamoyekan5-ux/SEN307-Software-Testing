# SEN 307 – Software Testing and Quality Assurance

## About the Project
This repository contains practical exercises completed for the Software Testing and Quality Assurance (SEN 307) course.

The exercises demonstrate software testing concepts, test case design, bug identification, requirements traceability, and automated testing using Python and Pytest.

## Lab 1: Testing Fundamentals and Test Case Design

### Objectives
- Understand the fundamentals of software testing.
- Design test cases for a login system.
- Understand the relationship between error, fault, and failure.
- Create a Requirements Traceability Matrix (RTM).
- Set up a Python testing environment and execute automated tests using Pytest.

## Project Structure

```text
SEN307-Software-Testing/
│
├── bug_demo.py
├── login.py
├── test_login.py
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `bug_demo.py` | Demonstrates an intentional programming fault and its resulting failure. |
| `login.py` | Contains the corrected login function. |
| `test_login.py` | Contains automated test cases for the login function using Pytest. |
| `README.md` | Provides information about the repository and project. |

## Tools and Technologies
- Python
- Pytest
- GitHub
- Visual Studio Code

## How to Run the Tests

1. Install Python.
2. Install Pytest:

```bash
python -m pip install pytest
```

3. Navigate to the project directory.
4. Run the automated tests:

```bash
python -m pytest -v
```

## Test Result

The initial automated test for successful login was executed using Pytest and passed successfully.

```text
collected 1 item

test_login.py::test_successful_login PASSED

1 passed
```

## Conclusion

This practical introduces fundamental software testing concepts and demonstrates how Python and Pytest can be used to execute automated tests and verify software behaviour.
