from dataclasses import dataclass


@dataclass
class TestRun:
    test_name: str
    status: str
    duration_ms: int
    error_message: str = ""

    def __post_init__(self):
        valid_statuses = {"pass", "fail"}
        if self.status not in valid_statuses:
            raise ValueError(f"Invalid status '{self.status}' — must be pass or fail")
        if self.duration_ms < 0:
            raise ValueError(f"duration_ms must be positive, got {self.duration_ms}")

    def is_failed(self) -> bool:
        return self.status == "fail"

    def is_slow(self) -> bool:
        return self.duration_ms > 300


def parse_runs(raw_data):
    for r in raw_data:
        yield TestRun(*r)


def filter_failed(runs):
    for run in runs:
        if run.is_failed():
            yield run


def filter_slow(runs):
    for run in runs:
        if run.is_slow():
            yield run