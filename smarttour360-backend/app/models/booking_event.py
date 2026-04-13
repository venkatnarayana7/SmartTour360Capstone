"""
Booking Event model.
"""
from pydantic import BaseModel
from typing import Optional


class BookingEvent(BaseModel):
    booking_id: str
    user_pseudonym: str         # HMAC-SHA256 pseudonymized — never PII
    location_id: str
    booking_hash: Optional[str] = None     # Blockchain tx hash
    safety_flag: str                        # GREEN | YELLOW | RED at time of booking
    price_offered: float
    acknowledged: bool = False             # Did user acknowledge the risk flag?
    blockchain_ack_ref: Optional[str] = None
