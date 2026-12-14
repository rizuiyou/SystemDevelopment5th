"""
Test suite for the Calculator class.
"""

import pytest
import calculator
from calculator.calculator import Calculator, InvalidInputException


@pytest.fixture
def calc():
    """Fixture to create a Calculator instance for tests."""
    return Calculator()


def test_package_version():
    """Test package version string."""
    # Arrange
    expected = "1.0.0"

    # Act
    actual = calculator.__version__

    # Assert
    assert actual == expected


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self, calc):
        """Test adding two positive numbers."""
        # Arrange
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self, calc):
        """Test adding two negative numbers."""
        # Arrange
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self, calc):
        """Test adding positive and negative numbers."""
        # Arrange
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self, calc):
        """Test adding negative and positive numbers."""
        # Arrange
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self, calc):
        """Test adding positive number with zero."""
        # Arrange
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self, calc):
        """Test adding zero with positive number."""
        # Arrange
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self, calc):
        """Test adding floating point numbers."""
        # Arrange
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_add_upper_boundary(self, calc):
        """Test adding at upper valid boundary."""
        # Arrange
        a = 1000000
        b = 1000000
        expected = 2000000

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_lower_boundary(self, calc):
        """Test adding at lower valid boundary."""
        # Arrange
        a = -1000000
        b = -1000000
        expected = -2000000

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "a, b, invalid_val",
        [
            (1000001, 1, 1000001),
            (-1000001, 1, -1000001),
            (1, 1000001, 1000001),
            (1, -1000001, -1000001),
        ],
    )
    def test_add_out_of_range_raises(self, calc, a, b, invalid_val):
        """Test adding values outside [-1000000, 1000000] raises InvalidInputException."""
        # Arrange
        expected_msg = (
            f"Input value {invalid_val} is outside the valid range [-1000000, 1000000]"
        )

        # Act & Assert
        with pytest.raises(InvalidInputException) as exc_info:
            calc.add(a, b)
        assert str(exc_info.value) == expected_msg


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self, calc):
        """Test subtracting positive numbers."""
        # Arrange
        a = 5
        b = 3
        expected = 2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_negative_numbers(self, calc):
        """Test subtracting negative numbers."""
        # Arrange
        a = -5
        b = -3
        expected = -2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_boundary_values(self, calc):
        """Test subtracting boundary values."""
        # Arrange
        a = 1000000
        b = -1000000
        expected = 2000000

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "a, b",
        [
            (1000001, 1),
            (-1000001, 1),
            (1, 1000001),
            (1, -1000001),
        ],
    )
    def test_subtract_out_of_range_raises(self, calc, a, b):
        """Test subtracting out-of-range values raises InvalidInputException."""
        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.subtract(a, b)


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self, calc):
        """Test multiplying positive numbers."""
        # Arrange
        a = 5
        b = 3
        expected = 15

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_with_zero(self, calc):
        """Test multiplying with zero."""
        # Arrange
        a = 5
        b = 0
        expected = 0

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_boundary_values(self, calc):
        """Test multiplying boundary values."""
        # Arrange
        a = 1000000
        b = -1000000
        expected = -1000000000000

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "a, b",
        [
            (1000001, 1),
            (-1000001, 1),
            (1, 1000001),
            (1, -1000001),
        ],
    )
    def test_multiply_out_of_range_raises(self, calc, a, b):
        """Test multiplying out-of-range values raises InvalidInputException."""
        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.multiply(a, b)


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self, calc):
        """Test dividing positive numbers."""
        # Arrange
        a = 6
        b = 3
        expected = 2.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_divide_non_integer_quotient(self, calc):
        """Test dividing numbers producing non-integer quotient."""
        # Arrange
        a = 5
        b = 2
        expected = 2.5

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_divide_boundary_values(self, calc):
        """Test dividing boundary values."""
        # Arrange
        a = 1000000
        b = -1000000
        expected = -1.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_divide_by_zero_raises(self, calc):
        """Test dividing by zero raises ValueError."""
        # Act & Assert
        with pytest.raises(ValueError) as exc_info:
            calc.divide(5, 0)
        assert str(exc_info.value) == "Cannot divide by zero"

    @pytest.mark.parametrize(
        "a, b",
        [
            (1000001, 1),
            (-1000001, 1),
            (1, 1000001),
            (1, -1000001),
        ],
    )
    def test_divide_out_of_range_raises(self, calc, a, b):
        """Test dividing out-of-range values raises InvalidInputException."""
        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.divide(a, b)
