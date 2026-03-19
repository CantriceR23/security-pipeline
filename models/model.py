from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional # marks field that are optioan;
import uuid # uuid for automatic logging


class SecurityLog(BaseModel):
    event_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory= datetime.utcnow)
    source_ip: str 
    destination_ip :str 
    event_type : str
    severity: str
    message: str
    user_id: Optional [str] = None