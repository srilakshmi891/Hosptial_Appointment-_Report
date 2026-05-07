# Hospital Appointment No-Show Analysis API

FastAPI backend to track appointments and calculate no-show rates.

## Endpoints
- `POST /add/` - Add new appointment
- `GET /appointments/` - Get all appointments
- `GET /no_show/` - Get no-show records
- `GET /no_show_rate/` - Calculate no-show percentage

## Run Locally
```bash
pip install -r requirements.txt
uvicorn main:app --reload