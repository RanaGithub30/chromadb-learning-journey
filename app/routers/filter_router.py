from fastapi import APIRouter, HTTPException

from app.services.filter_service import (
    filter_vehicles_by_metadata,
    filter_vehicles_by_logical_operations
)

from app.schemas.vehicle_schema import (
    VehicleFilter,
    LogicalFilter
)

router = APIRouter(
    prefix="/vehicles/filter",
    tags=["Vehicle Filters"]
)

# FILTER BY METADATA
@router.post("/")
def filter_vehicles(filter_data: VehicleFilter):

    return filter_vehicles_by_metadata(
        filter_data.filters,
        filter_data.include
    )

# LOGICAL FILTER (AND / OR)
@router.post("/logical")
def logical_filter_vehicles(filter_data: LogicalFilter):

    if filter_data.logical_operator not in ["and", "or"]:
        raise HTTPException(
            status_code=400,
            detail="Logical operator must be 'and' or 'or'"
        )

    return filter_vehicles_by_logical_operations(
        search_query=filter_data.search_query,
        logical_operator=filter_data.logical_operator,
        include=filter_data.include
    )