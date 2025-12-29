from pydantic import BaseModel
from datetime import datetime


class AvailabilityCreate(BaseModel):
    start_time: datetime
    end_time: datetime