def normalize_catalog_number(val):
    if val is None or (isinstance(val, float)):
        return None
    return str(val).strip().upper()
