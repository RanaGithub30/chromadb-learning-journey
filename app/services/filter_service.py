from app.config.chroma_config import collection

#Meta Data Filtering

def filter_vehicles_by_metadata(search_query, include=[]):
    res = collection.get(where=search_query, include=include)
    return res

# Logical Filtering (and & or operations)

def filter_vehicles_by_logical_operations(search_query=[], logical_operator="and", include=[]):
    search_length = len(search_query)

    if search_length == 0 and search_length < 2 and logical_operator not in ["and", "or"]:
        return print("Invalid search query or logical operator. Please provide a valid search query and logical operator ('and' or 'or').")

    else:
       result = collection.get(
            where = {
                "$" + logical_operator: search_query
            },
            include = include
        )
    return result
