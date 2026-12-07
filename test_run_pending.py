from unittest.mock import patch, call

import schedule
import datetime


def test_run_pending_with_no_jobs():
    scheduler = schedule.Scheduler()

    with patch.object(scheduler, "_run_job") as run_job:
        scheduler.run_pending()

    run_job.assert_not_called()

def test_run_pending_with_future_job():
    scheduler = schedule.Scheduler()
    job = scheduler.every().hour.do(lambda: None)
    job.next_run = datetime.datetime.now() + datetime.timedelta(hours=1)

    with patch.object(scheduler, "_run_job") as run_job:
        scheduler.run_pending()

    run_job.assert_not_called()

def test_run_pending_runs_only_due_job():
    scheduler = schedule.Scheduler()
    due_job = scheduler.every().hour.do(lambda: None)
    future_job = scheduler.every().hour.do(lambda: None)

    now = datetime.datetime.now()
    due_job.next_run = now - datetime.timedelta(minutes=1)
    future_job.next_run = now + datetime.timedelta(hours=1)

    with patch.object(scheduler, "_run_job") as run_job:
        scheduler.run_pending()

    run_job.assert_called_once_with(due_job)

def test_run_pending_runs_jobs_in_time_order():
    scheduler = schedule.Scheduler()

    later_job = scheduler.every().hour.do(lambda: None)
    earlier_job = scheduler.every().hour.do(lambda: None)

    now = datetime.datetime.now()
    later_job.next_run = now - datetime.timedelta(minutes=1)
    earlier_job.next_run = now - datetime.timedelta(minutes=5)

    with patch.object(scheduler, "_run_job") as run_job:
        scheduler.run_pending()

    assert run_job.call_args_list == [
        call(earlier_job),
        call(later_job),
    ]