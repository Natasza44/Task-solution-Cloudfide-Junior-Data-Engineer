from test_virtual_column import *

def run_tests():
    test_sum_of_two_columns()
    test_multiplication_of_two_columns()
    test_subtraction_of_two_columns()
    test_empty_result_when_invalid_labels()
    test_empty_result_when_invalid_rules()
    test_when_extra_spaces_in_rules()
    print('Tests passed')

run_tests()