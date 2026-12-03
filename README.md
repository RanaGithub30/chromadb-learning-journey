# ChromaDB Learning Journey

A Python learning project for exploring **ChromaDB vector storage**, semantic
search, metadata filtering, FastAPI, and CRUD operations. The project includes
both standalone ChromaDB examples and a FastAPI vehicle-management application
backed by persistent local storage.

## Features

- Create and reuse a persistent ChromaDB collection
- Store vehicle documents with IDs and metadata
- Perform semantic similarity searches
- Filter records by metadata
- Combine metadata filters with logical `AND` and `OR` operations
- Add, read, update, bulk-update, and delete vehicle records
- Expose vehicle operations through a FastAPI REST API
- Run the vehicle and filter workflows from the command line

## Technology Stack

- Python 3.13
- ChromaDB
- FastAPI
- Uvicorn
- Pydantic
- Hugging Face embeddings through ChromaDB

## Project Structure

```text
chromaDb/
|-- app/
|   |-- config/
|   |   `-- chroma_config.py       # Persistent ChromaDB client and collection
|   |-- data/
|   |   `-- vehicles_cli.py        # Sample vehicle documents and metadata
|   |-- routers/
|   |   |-- vehicle_router.py      # Vehicle REST endpoints
|   |   `-- filter_router.py       # Metadata filter endpoints
|   |-- schemas/
|   |   `-- vehicle_schema.py      # Pydantic request models
|   |-- services/
|   |   |-- vehicle_service.py     # Vehicle CRUD and search operations
|   |   `-- filter_service.py      # Metadata and logical filters
|   |-- cli.py                     # Vehicle and filter CLI workflows
|   `-- main.py                    # FastAPI application
|-- chroma_db/                     # Persistent local ChromaDB data
|-- createCollection.py            # Persistent collection example
|-- query.py                       # In-memory ChromaDB query example
|-- main.py                        # Application entry-point reminder
|-- requirements.txt               # Python dependencies
|-- Commands.md                    # Command reference
`-- Notes.md                       # ChromaDB concepts and examples
```

`chroma_db/` and both virtual-environment directories are ignored by Git.

## Setup

The project is currently tested with Python 3.13 on Windows.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Activate the environment before running each session.

## Run the FastAPI Application

```powershell
uvicorn app.main:app --reload
```

Open:

- API root: <http://127.0.0.1:8000/>
- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>
- OpenAPI JSON: <http://127.0.0.1:8000/openapi.json>

The API uses a persistent collection named `vehicles` stored in `./chroma_db`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Check that the API is running |
| `POST` | `/vehicles/` | Add a vehicle |
| `GET` | `/vehicles/` | Get all vehicles |
| `PUT` | `/vehicles/bulk-update` | Update multiple vehicles |
| `PUT` | `/vehicles/{vehicle_id}` | Update one vehicle |
| `DELETE` | `/vehicles/{vehicle_id}` | Delete a vehicle |
| `POST` | `/vehicles/search` | Search vehicles semantically |
| `GET` | `/vehicles/metadata` | View documents and metadata |
| `POST` | `/vehicles/filter/` | Filter by metadata |
| `POST` | `/vehicles/filter/logical` | Apply `AND` or `OR` metadata filtering |

### Create a Vehicle

```json
{
  "id": "truck",
  "document": "truck carries goods on the highway",
  "metadata": {
    "type": "commercial",
    "capacity": 20,
    "fuel": "diesel"
  }
}
```

```powershell
Invoke-RestMethod -Method Post `
  -Uri "http://127.0.0.1:8000/vehicles/" `
  -ContentType "application/json" `
  -Body '{"id":"truck","document":"truck carries goods on the highway","metadata":{"type":"commercial","capacity":20,"fuel":"diesel"}}'
```

### Search Vehicles

```json
{
  "query": "Which vehicle travels on water?"
}
```

### Filter by Metadata

```json
{
  "filters": {
    "type": "personal"
  },
  "include": ["documents", "metadatas"]
}
```

### Logical Metadata Filter

```json
{
  "search_query": [
    {
      "type": "personal"
    },
    {
      "type": "public_transportation"
    }
  ],
  "logical_operator": "or",
  "include": ["documents", "metadatas"]
}
```

## Command-Line Scripts

### Vehicle service workflow

```powershell
python app\cli.py --service vehicle
```

This workflow creates or reuses the vehicle collection, loads sample vehicles,
reads them, updates a vehicle, searches, deletes a record, updates all records,
and views metadata.

### Filter service workflow

```powershell
python app\cli.py --service filter
```

This workflow demonstrates metadata filtering and logical `AND` / `OR` filters.

### Standalone ChromaDB examples

```powershell
python createCollection.py
python query.py
```

- `createCollection.py` uses `PersistentClient` and stores data in `chroma_db`.
- `query.py` uses an in-memory `Client` and demonstrates a semantic query.

## Sample Data

The CLI workflow includes five vehicles:

| ID | Description | Type | Capacity | Fuel |
|---|---|---|---:|---|
| `car` | Runs on road | `public_transportation` | 5 | diesel |
| `bike` | Runs on road | `personal` | 2 | petrol |
| `boat` | Runs on water | `water_transportation` | 10 | diesel |
| `plane` | Flies in the sky | `air_transportation` | 100 | gasoline |
| `bus` | Runs on road | `public_transportation` | 50 | diesel |

## ChromaDB Concepts Covered

- `Client` for in-memory storage
- `PersistentClient` for local disk storage
- Collections with `get_or_create_collection`
- Adding and updating documents
- Semantic search with `query`
- Direct record retrieval with `get`
- Document and metadata deletion
- Metadata filtering with `where`
- Logical filters with `$and` and `$or`

See [Notes.md](Notes.md) for concise explanations and examples.

## Data Persistence and Privacy

Vehicle data is persisted locally under `chroma_db/`. The directory is ignored
by Git because it contains generated database data.

Do not commit virtual environments, `.env` files, API keys, or database data.

## Additional Documentation

- [Commands.md](Commands.md) - virtual environment, package, FastAPI, testing,
  and Git command reference
- [Notes.md](Notes.md) - ChromaDB concepts, embedding behavior, collections,
  CRUD operations, querying, filtering, and sample workflows
