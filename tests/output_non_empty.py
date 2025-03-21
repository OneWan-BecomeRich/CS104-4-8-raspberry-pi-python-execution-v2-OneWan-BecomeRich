import pytest
from common_setup import run_test

def test_output_non_empty():

    run_test("output_non_empty",
             "Program prints \"Hello [Student Name]\"",
             "Error: Please print `Hello [Your Name]` to the console when the program runs.")

if __name__ == '__main__':
    pytest.main()