import schedule, time
from tracker import main # import the function we made

# Run every 6 hours
schedule.every(6).hours.do(main)

while True:
    schedule.run_pending()
    time.sleep(1)