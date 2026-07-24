# Protocol

## Authentication

The API first logs into the Urja Meter Ops portal using the provided credentials.

The session cookie returned after login is stored and reused for all subsequent requests.

## Data Flow

1. Login to Urja Portal.
2. Retrieve meter list.
3. Retrieve meter location.
4. Retrieve meter energy data.
5. Combine all information into a single FastAPI response.

## Technologies Used

- FastAPI
- httpx
- Python