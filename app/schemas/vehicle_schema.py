from pydantic import BaseModel, Field

# Pydantic used for data validation and serialization of vehicle data

from typing import Optional, Dict, Any

class VehicleCreate(BaseModel):
    id: str
    document: str
    metadata: Dict[str, Any]

class VehicleUpdate(BaseModel):
    document: str
    metadata: Optional[Dict[str, Any]] = None

class VehicleSearch(BaseModel):
    query: str

class VehicleFilter(BaseModel):
    filters: Dict[str, Any]
    include: list[str] = ["documents", "metadatas"]

class LogicalFilter(BaseModel):
    search_query: list[Dict[str, Any]]
    logical_operator: str
    include: list[str] = ["documents", "metadatas"]