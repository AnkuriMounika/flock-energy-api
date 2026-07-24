# Flock Energy API

REST API wrapper for Urja Meter Ops.

## Features

- List all meters
- Get all meter details
- Get a specific meter
- Fetch meter location
- Fetch meter energy consumption
- Swagger API documentation

## Requirements

- Python 3.10+
- FastAPI
- httpx

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```