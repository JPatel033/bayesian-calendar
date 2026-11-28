
import os.path
from datetime import datetime, timedelta, timezone

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# Permission to read and create calendar events.
SCOPES = ["https://www.googleapis.com/auth/calendar.events"]

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CREDENTIALS_FILE = os.path.join(BASE_DIR, "credentials.json")
TOKEN_FILE = os.path.join(BASE_DIR, "token.json")


def authenticate_google_calendar():
    """Authenticate the application with Google Calendar."""

    credentials = None

    # Reuse an existing authorized session if available.
    if os.path.exists(TOKEN_FILE):
        credentials = Credentials.from_authorized_user_file(
            TOKEN_FILE, SCOPES
        )

    # Refresh expired credentials or request authorization.
    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            if not os.path.exists(CREDENTIALS_FILE):
                raise FileNotFoundError(
                    "credentials.json was not found in the project root."
                )

            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES
            )
            credentials = flow.run_local_server(port=0)

        # Save the authorized session locally.
        with open(TOKEN_FILE, "w") as token:
            token.write(credentials.to_json())

    service = build("calendar", "v3", credentials=credentials)

    print("Google Calendar authentication successful.")

    return service


def list_upcoming_events(service, max_results=10):
    """Retrieve upcoming events from the primary calendar."""

    now = datetime.now(timezone.utc).isoformat()

    events_result = (
        service.events()
        .list(
            calendarId="primary",
            timeMin=now,
            maxResults=max_results,
            singleEvents=True,
            orderBy="startTime",
        )
        .execute()
    )

    events = events_result.get("items", [])

    print("\nUpcoming calendar events:")

    if not events:
        print("No upcoming events found.")
        return []

    for event in events:
        start = event["start"].get(
            "dateTime", event["start"].get("date")
        )
        print(f"- {start}: {event.get('summary', 'Untitled event')}")

    return events


def create_study_event(
    service,
    summary,
    start_time,
    end_time,
    description="Study session recommended by Bayesian Study Planner.",
):
    """
    Create a study event.

    start_time and end_time must be timezone-aware datetime objects.
    """

    if start_time.tzinfo is None or end_time.tzinfo is None:
        raise ValueError("Start and end times must include a timezone.")

    if end_time <= start_time:
        raise ValueError("End time must be after start time.")

    event = {
        "summary": summary,
        "description": description,
        "start": {
            "dateTime": start_time.isoformat(),
        },
        "end": {
            "dateTime": end_time.isoformat(),
        },
    }

    created_event = (
        service.events()
        .insert(calendarId="primary", body=event)
        .execute()
    )

    print("\nStudy event created successfully.")
    print("Event:", created_event.get("summary"))
    print("Link:", created_event.get("htmlLink"))

    return created_event


if __name__ == "__main__":
    calendar_service = authenticate_google_calendar()
    list_upcoming_events(calendar_service)
