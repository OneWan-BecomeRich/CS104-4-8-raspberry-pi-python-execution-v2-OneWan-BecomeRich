import pytest
from common_setup import pre_test_setup, check_internet_connection

def test_output_non_empty():
    test_outputs, test_points_awarded, test_feedback, test_response_data = pre_test_setup("output_non_empty")
    if check_internet_connection():
        assert test_response_data['totalPointsAwarded'] == test_response_data['totalPointsPossible'], test_feedback
    else:
        output = test_outputs["output_non_empty"]
        assert "Hello" in output, "Output test failed. Expected 'Hello' in the output, but it was not found."

def test_all():
    test_outputs, test_points_awarded, test_feedback, test_response_data = pre_test_setup()
    if check_internet_connection():
        assert test_response_data['totalPointsAwarded'] == test_response_data['totalPointsPossible'], test_feedback
    else:
        output = test_outputs["output_non_empty"]
        assert "Hello" in output, "Output test failed. Expected 'Hello' in the output, but it was not found."

if __name__ == '__main__':
    pytest.main()