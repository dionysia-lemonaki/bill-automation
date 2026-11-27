from bill_automation.bills import is_valid_amount


def test_is_valid_amount():
    assert is_valid_amount(150.00) is True
    assert is_valid_amount(0.00) is False
    assert is_valid_amount(-25.00) is False
