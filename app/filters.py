from sqlalchemy import Select, text

from typing import Any, Literal

from pydantic import BaseModel, Field


def apply_filters(stmt: Select, filters: str | None) -> Select:
  for f in filters:

   if len(filters) > 7:
      raise HTTPException(400)

  if f.operator == "in":
      if not isinstance(f.value, list):
          raise HTTPException(400)

  if f.operator == "is null":
      if f.value is not None:
          raise HTTPException(400)

  if f.operator == "like":
      if not isinstance(f.value, str):
          raise HTTPException(400)
    
      column = ALLOWED_FIELDS.get(f.field)
      if column is None:
          raise HTTPException(400, "Invalid field")

      operator = OPERATORS.get(f.operator)
      if operator is None:
          raise HTTPException(400, "Invalid operator")

      query = query.where(operator(column, f.value))


class Filter(BaseModel):
    field: str
    operator: Literal[
        "=",
        "!=",
        ">",
        "<",
        "like",
        "in",
        "is null",
    ]
    value: Any | None = None


class SearchRequest(BaseModel):
    filters: list[Filter] = Field(default_factory=list, max_length=10)
    limit: int = Field(default=50, ge=1, le=100)
    offset: int = Field(default=0, ge=0)
