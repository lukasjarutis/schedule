import datetime

import pytest
import schedule


@pytest.mark.parametrize(
    "unit, time_text, expected",
    [
        ("days", "00:00", datetime.time(0, 0)),
        ("days", "10:30", datetime.time(10, 30)),
        ("days", "23:59:59", datetime.time(23, 59, 59)),
        ("hours", ":00", datetime.time(0, 0)),
        ("hours", ":59", datetime.time(0, 59)),
        ("hours", "15:30", datetime.time(0, 15, 30)),
        ("minutes", ":00", datetime.time(0, 0)),
        ("minutes", ":59", datetime.time(0, 0, 59)),
    ],
)
def test_at_accepts_supported_formats(unit, time_text, expected):
    job = schedule.Job(1)
    job.unit = unit

    result = job.at(time_text)

    assert job.at_time == expected
    assert result is job


def test_at_accepts_time_for_weekday():
    job = schedule.Job(1).monday

    result = job.at("10:30")

    assert job.at_time == datetime.time(10, 30)
    assert job.start_day == "monday"
    assert result is job

@pytest.mark.parametrize(
    "unit, time_text",
    [
        ("days", "25:00"),
        ("days", "10:60"),
        ("hours", "60:00"),
        ("minutes", ":60"),
    ],
)
def test_at_rejects_invalid_time(unit, time_text):
    job = schedule.Job(1)
    job.unit = unit

    with pytest.raises(schedule.ScheduleValueError):
        job.at(time_text)


def test_at_rejects_seconds_unit():
    job = schedule.Job(1).seconds

    with pytest.raises(schedule.ScheduleValueError):
        job.at("10:30")


def test_at_rejects_non_string_time():
    job = schedule.Job(1).days

    with pytest.raises(TypeError):
        job.at(1030)