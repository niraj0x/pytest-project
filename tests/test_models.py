

import pytest
from models import TestRun, filter_slow, parse_runs


def test_pass_run_is_not_failed(single_pass_run):
    assert single_pass_run.is_failed() is not True

def test_fail_run_is_failed(single_fail_run):
    assert single_fail_run.is_failed() is True 

def test_slow_run_is_slow(sample_runs):
    for run in sample_runs:
        if run.duration_ms > 300:
            assert run.is_slow() == True

def test_fast_run_is_not_slow(sample_runs):
    for run in sample_runs:
        if run.duration_ms < 300:
            assert run.is_slow() == False

@pytest.mark.parametrize("duration, expected", [
    (301, True),
    (300, False), 
    (299, False),
    (0,   False),
]) 
def test_is_slow_boundary(duration, expected):
    run = TestRun(test_name="test_fast", status="pass", duration_ms=duration, error_message="")
    assert run.is_slow() == expected

def test_invalid_status_raises():
    with pytest.raises(ValueError, match=f"Invalid status '{status}' — must be pass or fail"):
        TestRun(test_name="test_fast", status="passasas", duration_ms=1, error_message="")
