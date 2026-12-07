import schedule


def test_get_jobs_with_empty_scheduler():
    scheduler = schedule.Scheduler()

    assert scheduler.get_jobs() == []


def test_get_jobs_returns_all_jobs():
    scheduler = schedule.Scheduler()
    first = scheduler.every().hour.do(lambda: None)
    second = scheduler.every().day.do(lambda: None)

    assert scheduler.get_jobs() == [first, second]


def test_get_jobs_returns_matching_tag():
    scheduler = schedule.Scheduler()
    first = scheduler.every().hour.do(lambda: None).tag("work")
    scheduler.every().day.do(lambda: None).tag("home")
    third = scheduler.every().minute.do(lambda: None).tag("work")

    assert scheduler.get_jobs("work") == [first, third]


def test_get_jobs_with_unknown_tag():
    scheduler = schedule.Scheduler()
    scheduler.every().hour.do(lambda: None).tag("work")

    assert scheduler.get_jobs("missing") == []


def test_get_jobs_returns_independent_list():
    scheduler = schedule.Scheduler()
    job = scheduler.every().hour.do(lambda: None)

    returned_jobs = scheduler.get_jobs()
    returned_jobs.clear()

    assert scheduler.jobs == [job]