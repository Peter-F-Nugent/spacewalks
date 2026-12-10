import pytest
from spacewalks/eva_data_analysis.py import text_to_duration
from spacewalks/eva_data_analysis import calculate_crew_size


def test_text_to_duration_float():
    """
    Test that text_to_duration returns expected ground truth values
    for typical durations with a non-zero minute component
    """
    actual_result = text_to_duration("10:20")
    expected_result = 10.33333333
    assert actual_result == pytest.approx(expected_result)


def test_text_to_duration_integer():
    """
    Test that text_to_duration returns expected ground truth values
    for typical whole hour durations
    """
    actual_result = text_to_duration("10:00")
    expected_result = 10
    assert actual_result == expected_result


# def test_calculate_crew_size():  # FIXME
#     """
#     Test that ...   #FIXME
#     """
#     input1 = "Ed White;"
#
#     # Typical value 1
#     actual_result = calculate_crew_size(input1)  # FIXME
#     expected_result = 1  # FIXME
#     assert actual_result == expected_result
#     input2 = "Neil Armstrong;Buzz Aldrin;"
#     # Typical value 2
#     actual_result = calculate_crew_size(input2)  # FIXME
#     expected_result = 2  # FIXME
#     assert actual_result == expected_result
#     # Typical value 2
#     input3= ""
#     actual_result = calculate_crew_size(input3)  # FIXME
#     expected_result = None  # FIXME
#     assert actual_result == expected_result

    @pytest.mark.parametrize(
        "input_value, expected_result",
        [
            ("Valentina Tereshkova;", 1),
            ("Judith Resnik; Sally Ride;", 2),
        ],
    )
    def test_calculate_crew_size(input_value, expected_result):
        """
        Test that calculate_crew_size returns expected ground truth values
        for typical crew values
        """
        actual_result = calculate_crew_size(input_value)
        assert actual_result == expected_result
