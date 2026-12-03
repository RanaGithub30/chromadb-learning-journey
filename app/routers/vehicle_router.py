from fastapi import APIRouter

from app.services.vehicle_service import (
    add_vehicle,
    get_vehicles,
    update_vehicle,
    delete_vehicle,
    search_vehicle,
    view_metadatas,
    update_all_vehicles
)

from app.schemas.vehicle_schema import (
    VehicleCreate,
    VehicleUpdate,
    VehicleSearch
)

router = APIRouter(
    prefix="/vehicles",
    tags=["Vehicles"]
)

# CREATE VEHICLE
@router.post("/")
def create_vehicle(vehicle: VehicleCreate):

    add_vehicle(
        documents=[vehicle.document],
        ids=[vehicle.id],
        metadatas=[vehicle.metadata]
    )

    return {
        "message": "Vehicle added successfully",
        "vehicle_id": vehicle.id
    }


# GET ALL VEHICLES
@router.get("/")
def get_all_vehicles():

    return get_vehicles()


# UPDATE ALL VEHICLES
@router.put("/bulk-update")
def bulk_update_vehicles(vehicles: list[VehicleCreate]):

    update_all_vehicles(
        documents=[vehicle.document for vehicle in vehicles],
        ids=[vehicle.id for vehicle in vehicles],
        metadatas=[vehicle.metadata for vehicle in vehicles]
    )

    return {
        "message": "Vehicles updated successfully",
        "vehicle_ids": [vehicle.id for vehicle in vehicles]
    }


# UPDATE VEHICLE
@router.put("/{vehicle_id}")
def update_existing_vehicle(
    vehicle_id: str,
    vehicle: VehicleUpdate
):

    update_vehicle(
        vehicle_id=vehicle_id,
        document=vehicle.document,
        metadata=vehicle.metadata
    )

    return {
        "message": "Vehicle updated successfully",
        "vehicle_id": vehicle_id
    }


# DELETE VEHICLE
@router.delete("/{vehicle_id}")
def remove_vehicle(vehicle_id: str):

    delete_vehicle(vehicle_id)

    return {
        "message": "Vehicle deleted successfully",
        "vehicle_id": vehicle_id
    }


# SEARCH VEHICLES
@router.post("/search")
def search_vehicles(search: VehicleSearch):

    results = search_vehicle(search.query)

    return {
        "query": search.query,
        "results": results
    }


# VIEW METADATA
@router.get("/metadata")
def get_vehicle_metadata():

    return view_metadatas()