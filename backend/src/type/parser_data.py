from typing import TypedDict, Optional

from pydantic import BaseModel


class ParserData(BaseModel):
    brand_id: str
    brand_name: str
    model_id: str
    model_name: str
    start_page: int
    end_page: int
    duration: int


class Content(BaseModel):
    message: str


ParserParams = TypedDict("ParserParams", {
    "marka_id[0]": Optional[str],
    "model_id[0]": Optional[str],
    "page": Optional[int],
}, total=False)
