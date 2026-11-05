from pydantic import BaseModel, Field, field_validator


def _check_url(value: str | None) -> str | None:
    if value is None:
        return None
    value = value.strip()
    if value == "":
        return None
    if not value.lower().startswith(("http://", "https://", "/static/")):
        raise ValueError("photoUrl debe iniciar con http://, https:// o /static/")
    return value


class RestaurantBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    category: str = Field(min_length=1, max_length=50)
    city: str = Field(min_length=1, max_length=50)
    price: int = Field(ge=1, le=3)
    photoUrl: str | None = None

    _validate_url = field_validator("photoUrl")(_check_url)


class RestaurantCreate(RestaurantBase):
    avgRating: float = Field(default=0, ge=0, le=5)
    numRatings: int = Field(default=0, ge=0)


class RestaurantUpdate(BaseModel):
    """Solo campos editables; los enviados se actualizan, los demás no."""

    name: str | None = Field(default=None, min_length=1, max_length=100)
    category: str | None = Field(default=None, min_length=1, max_length=50)
    city: str | None = Field(default=None, min_length=1, max_length=50)
    price: int | None = Field(default=None, ge=1, le=3)
    photoUrl: str | None = None
    avgRating: float | None = Field(default=None, ge=0, le=5)
    numRatings: int | None = Field(default=None, ge=0)

    _validate_url = field_validator("photoUrl")(_check_url)


class RestaurantResponse(RestaurantBase):
    id: str
    avgRating: float = 0
    numRatings: int = 0