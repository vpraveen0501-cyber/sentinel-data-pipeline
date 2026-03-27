from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional

class SalesRecord(BaseModel):
    transaction_id: str
    amount: float = Field(gt=0)
    timestamp: datetime
    customer_id: Optional[str] = None

    @field_validator('timestamp', mode='before')
    @classmethod
    def parse_timestamp(cls, v):
        if isinstance(v, str):
            try:
                return datetime.strptime(v, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                return datetime.fromisoformat(v)
        return v
