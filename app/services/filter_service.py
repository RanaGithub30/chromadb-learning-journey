from app.config.chroma_config import collection

#Meta Data Filtering

def filter_vehicles_by_metadata(search_query, include=[]):
    res = collection.get(where=search_query, include=include)
    return res

