import schedule

scheduler = schedule.Scheduler()
scheduler.every(1).seconds.do(print, "Schedule veikia!")
scheduler.run_all()
print("Suplanuotu uzduociu:", len(scheduler.jobs))
