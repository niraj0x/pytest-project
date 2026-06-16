
from typing import List

from pytest import fixture

from models import TestRun


@fixture
def single_pass_run() -> TestRun:
    return TestRun(test_name="login_test", status="pass", duration_ms=120, error_message="")

@fixture
def single_fail_run() -> TestRun:
    return TestRun(test_name="add_to_cart_test", status="fail", duration_ms=450, error_message="500 error")

@fixture
def sample_runs() -> List[TestRun]:
    return [
        TestRun(test_name="test_fast", status="pass", duration_ms=50, error_message=""),
        TestRun(test_name="test_slow", status="pass", duration_ms=300, error_message=""),
        TestRun(test_name="test_failed", status="fail", duration_ms=10, error_message="500 error"),
        TestRun(test_name="add_to_cart_test", status="fail", duration_ms=450, error_message="timeout error"),
        TestRun(test_name="login_test", status="pass", duration_ms=450, error_message="")
    ]

@fixture
def failed_runs(sample_runs) -> List[TestRun]:
    return [run for run in sample_runs if run.status == "fail"]