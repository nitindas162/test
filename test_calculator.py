"""
Unit tests for the Calculator module
Run with: python -m pytest test_calculator.py
"""

import pytest
from calculator import Calculator


class TestCalculator:
    """Test suite for Calculator class."""
    
    def test_add(self):
        """Test addition operation."""
        assert Calculator.add(2, 3) == 5
        assert Calculator.add(-1, 1) == 0
        assert Calculator.add(0, 0) == 0
    
    def test_subtract(self):
        """Test subtraction operation."""
        assert Calculator.subtract(5, 3) == 2
        assert Calculator.subtract(0, 5) == -5
        assert Calculator.subtract(10, 10) == 0
    
    def test_multiply(self):
        """Test multiplication operation."""
        assert Calculator.multiply(3, 4) == 12
        assert Calculator.multiply(0, 100) == 0
        assert Calculator.multiply(-2, 3) == -6
    
    def test_divide(self):
        """Test division operation."""
        assert Calculator.divide(10, 2) == 5
        assert Calculator.divide(7, 2) == 3.5
        assert Calculator.divide(-10, 2) == -5
    
    def test_divide_by_zero(self):
        """Test division by zero raises error."""
        with pytest.raises(ValueError):
            Calculator.divide(10, 0)
    
    def test_power(self):
        """Test power operation."""
        assert Calculator.power(2, 3) == 8
        assert Calculator.power(5, 0) == 1
        assert Calculator.power(2, -1) == 0.5
    
    def test_modulo(self):
        """Test modulo operation."""
        assert Calculator.modulo(10, 3) == 1
        assert Calculator.modulo(7, 2) == 1
        assert Calculator.modulo(10, 5) == 0
    
    def test_modulo_by_zero(self):
        """Test modulo by zero raises error."""
        with pytest.raises(ValueError):
            Calculator.modulo(10, 0)
