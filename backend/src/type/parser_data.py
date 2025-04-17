from pydantic import BaseModel


class ParserData(BaseModel):
    brand_id: int
    model_id: int
    start_page: int
    end_page: int
