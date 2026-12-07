import pytest
import pytz
import schedule


@pytest.mark.parametrize("zone_name", ["UTC", "Europe/Vilnius"])
def test_at_accepts_timezone_name(zone_name):
    job = schedule.Job(1).days

    job.at("10:30", tz=zone_name)

    assert job.at_time_zone.zone == zone_name


def test_at_accepts_timezone_object():
    job = schedule.Job(1).days
    timezone = pytz.timezone("Europe/Vilnius")

    job.at("10:30", tz=timezone)

    assert job.at_time_zone is timezone


def test_at_rejects_invalid_timezone_type():
    job = schedule.Job(1).days

    with pytest.raises(schedule.ScheduleValueError):
        job.at("10:30", tz=123)


def test_at_rejects_unknown_timezone_name():
    job = schedule.Job(1).days

    with pytest.raises(pytz.UnknownTimeZoneError):
        job.at("10:30", tz="Invalid/Timezone")


def test_at_without_timezone_preserves_previous_timezone():
    job = schedule.Job(1).days.at("10:30", tz="UTC")

    job.at("11:45")

    assert job.at_time_zone.zone == "UTC"