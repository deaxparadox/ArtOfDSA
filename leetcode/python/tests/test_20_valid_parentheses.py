from importlib import import_module

import pytest

problem = import_module('20_valid_parentheses')

@pytest.mark.parametrize("solution", [
    problem.Solution
])
@pytest.mark.parametrize("s, expected", [
    ("()", True),
    ("((", False),
    ("))", False),
])
def test_valid_parentheses(solution, s, expected):
    sol = solution()
    result = sol.isValid(s)
    
    assert result == expected