from prefect import task,flow
from weather import api_call
from api_data_cleaning import api_clean

@flow
def daily_flow():
    api_call()
    api_clean()

if __name__ ==  "__main__":
    daily_flow.serve(
        name="daily-weather-flow",
        cron="0 6 * * *"  # Runs daily at 6:00 AM
    )