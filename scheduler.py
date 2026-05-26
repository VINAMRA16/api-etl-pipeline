import schedule
import time

from main import run_pipeline

run_pipeline()

schedule.every(12).hours.do(run_pipeline)

print("Scheduler started")

while True:
    schedule.run_pending()
    time.sleep(60)