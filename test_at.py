import datetime

import pytest
import schedule


def test_minute_at_accepts_valid_seconds():
    scheduler = schedule.Scheduler()

    job = scheduler.every().minute.at(":15")

    assert job.at_time == datetime.time(0, 0, 15)


@pytest.mark.parametrize("invalid_time", [":60", "10:30", "abc"])
def test_minute_at_rejects_invalid_format(invalid_time):
    scheduler = schedule.Scheduler()

    with pytest.raises(schedule.ScheduleValueError):
        scheduler.every().minute.at(invalid_time)

def test_invalid_at_changes_timezone_before_raising():
    scheduler = schedule.Scheduler()
    job = scheduler.every().day.at("10:30", tz="UTC")
    original_time = job.at_time

    with pytest.raises(schedule.ScheduleValueError):
        job.at("neteisingas laikas", tz="Europe/Vilnius")

    assert job.at_time == original_time
    assert job.at_time_zone.zone == "Europe/Vilnius"