import os
import subprocess
import requests
import json
import socket

def check_internet_connection():
    """Check if there is an active internet connection."""
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        return True
    except OSError:
        return False

def run_program():
    """Run the student's program using subprocess and return the output."""
    try:
        result = subprocess.run(
            ['python3', 'app.py'],
            text=True,
            capture_output=True,
        )
    except Exception as e:
        print(f"Error running the program: {e}")
        return ""

    return result.stdout.strip()

def logic_output_non_empty():
    """Logic to test if the program output is non-empty."""
    output = run_program()
    return output

def pre_test_setup(test_name=None):
    test_outputs = {}
    test_points_awarded = {}
    test_response_data = None

    if test_name:
        if test_name == "output_non_empty":
            test_outputs["output_non_empty"] = logic_output_non_empty()
    else:
        test_outputs = {
            "output_non_empty": logic_output_non_empty(),
        }

    if check_internet_connection():
        try:
            with open('app.py', 'r') as f:
                student_code = f.read()
            with open('test_app.py', 'r') as f:
                pytest_code = f.read()
            with open('.github/classroom/autograding.json', 'r') as f:
                autograding_config = json.load(f)

            if test_name:
                print(f"Running test: {test_name}")
                relevant_tests = [test for test in autograding_config["tests"] if test["run"].endswith(f"/{test_name}.py")]
                autograding_config["tests"] = relevant_tests

            data = {
                "studentCode": student_code,
                "pytestCode": pytest_code,
                "autogradingConfig": json.dumps(autograding_config),
                "terminalOutputs": list(test_outputs.values()),
                "slug": "4-8-raspberry-pi-python-execution"
            }

            # Retrieve GitHub token from environment variable
            github_token = os.getenv("GITHUB_TOKEN")
            headers = {"Authorization": f"token {github_token}"} if github_token else {}

            # Send the POST request with headers
            response = requests.post(
                'https://autograding-api-next.vercel.app/api/autograde',
                json=data,
                headers=headers
            )
            response.raise_for_status()
            test_response_data = response.json()
            test_points_awarded.update({test['name']: test['pointsAwarded'] for test in test_response_data["tests"]})

        except (requests.exceptions.RequestException, json.JSONDecodeError) as e:
            print(f"API call failed: {e}")
            print("Proceeding without API response. Run the test again with a working API to receive more user-friendly feedback.")

    if check_internet_connection() and test_response_data:
        test_feedback = (
            "\nTest Results:\n"
            + "\n".join(
                [
                    f"Test Name: {test['name']}\nPoints Awarded: {test['pointsAwarded']}\nFeedback: {test['feedback']}\n"
                    for test in test_response_data["tests"]
                ]
            )
            + f"\nTotal Points Awarded: {test_response_data['totalPointsAwarded']}\n"
            + f"Total Points Possible: {test_response_data['totalPointsPossible']}\n"
            + "\nSpecific Code Feedback:\n"
            + "\n".join(
                [
                    f"{feedback['feedback']}\nRecommendation: {feedback['recommendation']}\n"
                    for feedback in test_response_data["specificCodeFeedback"]["code"]
                ]
            )
            + "\nGeneral Feedback:\n"
            + test_response_data["specificCodeFeedback"]["general"]
        )
    else:
        print("No active internet connection or API response. Run the test again with an active internet connection and a working API to receive more user-friendly feedback.")

    return test_outputs, test_points_awarded, test_feedback, test_response_data
