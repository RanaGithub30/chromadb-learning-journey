import argparse

def run_vehicle_service():
    from app.services.vehicle_service import (
        add_vehicle,
        get_vehicles,
        update_vehicle,
        delete_vehicle,
        search_vehicle,
        view_metadatas,
        update_all_vehicles
    )

    from app.data.vehicles_cli import (
        documents, 
        ids, 
        metadatas
    )

    # CREATE
    add_vehicle(
        documents = documents,
        ids = ids,
        metadatas = metadatas
    )

    # READ
    data = get_vehicles()
    print("All Vehicles:", data)

    # UPDATE
    update_vehicle(
        vehicle_id="car",
        document="car runs on highway"
    )

    # SEARCH
    results = search_vehicle("vehicles that travel on water")
    print("Search Results:", results)

    # DELETE
    delete_vehicle("boat")

    # UPDATE ALL
    update_all_vehicles(
        documents = documents,
        ids = ids,
        metadatas = metadatas
    )   

    # VIEW METADATAS
    metadatas = view_metadatas()
    print("Metadatas:", metadatas)

def run_filter_service():
    from app.services.filter_service import (
        filter_vehicles_by_metadata,
        filter_vehicles_by_logical_operations
    )

    # Execute filtering code here
    filter_res = filter_vehicles_by_metadata({"type": "personal"}, ["documents", "metadatas"])
    print("Filtered Vehicles:", filter_res)

    # Execute logical filtering code here
    logical_and_filter_res = filter_vehicles_by_logical_operations(
        search_query=[{"type": "personal"}, {"type": "public_transportation"}],
        logical_operator="and",
        include=["documents", "metadatas"]
    )

    print("Logically Filtered Vehicles:", logical_and_filter_res)

    # Execute OR logical filtering code here
    logical_or_filter_res = filter_vehicles_by_logical_operations(
        search_query=[{"type": "personal"}, {"type": "public_transportation"}],
        logical_operator="or",
        include=["documents", "metadatas"]
    )

    print("OR Logically Filtered Vehicles:", logical_or_filter_res)

if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--service",
        choices=["vehicle", "filter"],
        required=True,
        help="Choose which service to execute"
    )

    args = parser.parse_args()

    if args.service == "vehicle":
        run_vehicle_service()

    elif args.service == "filter":
        run_filter_service()