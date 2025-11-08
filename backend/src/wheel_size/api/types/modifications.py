from typing import Optional

from pydantic import BaseModel

class AutoData(BaseModel):
    slug: str
    name: Optional[str] = None


class Modifications(BaseModel):
    data: list[AutoData]
