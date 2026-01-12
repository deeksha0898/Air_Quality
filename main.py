# main.py
from db.database import init_db, SessionLocal
from api.client import OpenAQClient
from processor.loader import AirQualityLoader

def main():
    # Step 1: Initialize DB
    init_db()

    # Step 2: Start session
    session = SessionLocal()

    # Step 3: Get data
    client = OpenAQClient()
    data = client.fetch_all_data()

    # Step 4: Save data
    loader = AirQualityLoader(session)
    loader.save_data(data)

    # Step 5: Cleanup
    session.close()

if __name__ == "__main__":
    main()
