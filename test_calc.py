from calc import SimpleCalculator

def test_add_two_numbers():
    calculator = SimpleCalculator()
    result = calculator.add(2, 3)
    assert result == 5

def test_add_three_numbers():
    calculator = SimpleCalculator()
    result = calculator.add(10, 15,5)
    assert result == 30

def test_subtract_numbers():
    calculator = SimpleCalculator()
    result = calculator.substract(20, 5)
    assert result == 15

def test_multiply_numbers():
    calculator = SimpleCalculator()
    result = calculator.multiply(4, 5)
    assert result == 20