from pydantic import BaseModel


class ParserData(BaseModel):
    brand_id: int
    brand_name: str
    model_id: int
    model_name: str
    start_page: int
    end_page: int
