from typing import TypedDict, Optional

from pydantic import BaseModel, model_validator, ValidationError


class ParserData(BaseModel):
    brand_id: str
    brand_name: str
    model_id: str
    model_name: str
    start_page: Optional[int] = None
    end_page: Optional[int] = None
    duration: Optional[int] = None

    @model_validator(mode='after')
    def check_pagination_strategy(self):
        has_pages = self.start_page is not None and self.end_page is not None
        has_duration = self.duration is not None
        if has_pages is has_duration:  # if we have either pages and duration, or neither pages and duration
            raise ValidationError("Необхідно вказати або початкову та кінцеву сторінки, або тривалість збору даних")
        if self.start_page > self.end_page:
            raise ValidationError("Початкова сторінка має бути не більше, ніж кінцева")
        return self


class Content(BaseModel):
    message: str


ParserParams = TypedDict("ParserParams", {
    "marka_id[0]": Optional[str],
    "model_id[0]": Optional[str],
    "page": Optional[int],
}, total=False)
