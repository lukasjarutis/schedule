import datetime

import pytest
import schedule


def example_task():
    pass


@pytest.mark.parametrize(
    "formatter, expected",
    [
        (
            str,
            "Job(interval=1, unit=hours, do=example_task, args=(), kwargs={})",
        ),
        (
            repr,
            "Every 1 hour do example_task() "
            "(last run: [never], next run: 2030-01-01 12:00:00)",
        ),
    ],
)
def test_display_with_named_function(formatter, expected):
    scheduler = schedule.Scheduler()
    job = scheduler.every().hour.do(example_task)
    job.next_run = datetime.datetime(2030, 1, 1, 12, 0)

    assert formatter(job) == expected


@pytest.mark.parametrize(
    "formatter, expected",
    [
        (
            str,
            "Job(interval=1, unit=hours, do=None, args=(), kwargs={})",
        ),
        (
            repr,
            "Every 1 hour do [None] "
            "(last run: [never], next run: [never])",
        ),
    ],
)
def test_display_without_function(formatter, expected):
    job = schedule.Job(interval=1).hours

    assert formatter(job) == expected

def test_repr_with_specific_time():
    scheduler = schedule.Scheduler()
    job = scheduler.every().day.at("10:30").do(example_task)
    job.next_run = datetime.datetime(2030, 1, 1, 10, 30)

    assert repr(job) == (
        "Every 1 day at 10:30:00 do example_task() "
        "(last run: [never], next run: 2030-01-01 10:30:00)"
    )