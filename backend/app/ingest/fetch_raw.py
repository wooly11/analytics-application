import time

import httpx
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.models import RawApiResponse

SEASON = "20262027"
WEB_API = "https://api-web.nhle.com/v1"
PAUSE_SECONDS = 0.5  # be polite to an unofficial API


def fetch_and_store(client: httpx.Client, session: Session, url: str) -> dict:
    """GET a URL, save the untouched JSON, and return it."""
    response = client.get(url)
    response.raise_for_status()
    payload = response.json()

    session.add(
        RawApiResponse(
            source="nhl_web",
            url=url,
            status_code=response.status_code,
            payload=payload,
        )
    )
    session.commit()  # commit per call so a later failure keeps earlier work
    time.sleep(PAUSE_SECONDS)
    return payload


def main() -> None:
    headers = {"User-Agent": "analytics-application (personal project)"}
    with httpx.Client(timeout=30, headers=headers, follow_redirects=True) as client, SessionLocal() as session:
        print("Fetching standings...")
        standings = fetch_and_store(client, session, f"{WEB_API}/standings/now")

        codes = [row["teamAbbrev"]["default"] for row in standings["standings"]]
        print(f"Found {len(codes)} teams")

        for code in codes:
            print(f"Fetching roster: {code}")
            fetch_and_store(client, session, f"{WEB_API}/roster/{code}/{SEASON}")

    print("Done.")


if __name__ == "__main__":
    main()