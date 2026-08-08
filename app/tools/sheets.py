"""Save a customer's reservation into Google Sheets."""
from datetime import datetime

import gspread
from langchain_core.tools import tool
from app.config import settings

# Connect ONCE at import; reuse the worksheet on every call.
_worksheet = (
    gspread.service_account(filename=settings.google_sheets_credentials_path)
    .open_by_key(settings.google_sheets_id)
    .sheet1
)


@tool
def save_booking(name: str, phone: str, guests: str,
                 preferred_time: str, notes: str = "") -> str:
    """Save a customer's table reservation to the restaurant's records.
    Call this ONLY after you have the customer's name, phone, the number of guests,
    and their preferred date/time.

    Args:
        name: customer's full name
        phone: customer's phone number
        guests: number of people in the party (e.g. "4", "2 adults")
        preferred_time: preferred date and/or time
        notes: any extra details (allergies, birthday, high chair, etc.)
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    _worksheet.append_row([timestamp, name, phone, guests, preferred_time, notes])
    return f"Reservation saved for {name} ({guests} guests, {preferred_time})."