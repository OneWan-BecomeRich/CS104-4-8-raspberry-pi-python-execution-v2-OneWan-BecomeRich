import subprocess
import requests
import json
import socket
import os
import platform
import sys
sys.path.append('..')
from central_setup.central_setup import (
    execute_logic,
    check_internet_connection,
    run_program,
    run_single_test,  # this function is called by the test files that import it from this file: common_setup.py
)

program_name = 'app.py'

def run_test(test_name, test_description, error_message):
    run_single_test(test_name, test_description, error_message, pre_test_setup)

def logic_output_non_empty():
    """Test if the program produces non-empty output."""
    return run_program([], program_name)

def pre_test_setup(test_name=None):
    test_outputs = {}
    test_points_awarded = {}
    test_feedback = ""
    test_response_data = None

    if test_name:
        if test_name == "output_non_empty":
            test_outputs["output_non_empty"] = logic_output_non_empty()
    else:
        test_outputs = {
            "output_non_empty": logic_output_non_empty()
        }

    if check_internet_connection():
        try:
            # Read the contents of the files
            try:
                with open('app.py', 'r') as f:
                    student_code = f.read()
            except FileNotFoundError:
                student_code="File 'app.py' not found. Please ensure the file exists in the correct directory."
                print("File 'app.py' not found. Please ensure the file exists in the correct directory.")
            with open('tests/test_app.py', 'r') as f:
                pytest_code = f.read()
            with open('.github/classroom/autograding.json', 'r') as f:
                autograding_config = json.load(f)

            # Pass the logic to the central_setup module
            test_outputs, test_points_awarded, test_feedback, test_response_data = execute_logic(
                test_name, test_outputs, student_code, pytest_code, autograding_config
            )

        except (requests.exceptions.RequestException, json.JSONDecodeError) as e:
            print(f"API call failed: {e}")
            print("Proceeding without API response. Run the test again with a working API to receive more user-friendly feedback.")

    return test_outputs, test_points_awarded, test_feedback, test_response_data