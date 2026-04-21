from pydantic import BaseModel, Field
from typing import List, Optional

class TableSchema(BaseModel):
    table_name: str = Field(..., description="Name of the table")
    columns: List[str] = Field(..., description="List of column names")

class SchemaResponse(BaseModel):
    tables: List[TableSchema]
    version: Optional[str] = None
