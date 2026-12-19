from pydantic import Field, BaseModel
from typing import Literal

class AnimalFeatures(BaseModel):
    furry: Literal["yes", "no"]
    has_claws: Literal["yes", "no"]
    can_meowing: Literal["yes", "no"]
    n_legs: int = Field(..., ge=0, le=100, title="N legs (0-100)")