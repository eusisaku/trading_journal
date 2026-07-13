import pandas as pd
import os

def export_to_csv(data, filepath):
    if not data:
        return False, "No data to export"
    try:
        df = pd.DataFrame(data)
        df.to_csv(filepath, index=False)
        return True, "Export successful"
    except Exception as e:
        return False, str(e)

def export_to_excel(data, filepath):
    if not data:
        return False, "No data to export"
    try:
        df = pd.DataFrame(data)
        df.to_excel(filepath, index=False)
        return True, "Export successful"
    except Exception as e:
        return False, str(e)

def import_from_csv(filepath):
    try:
        df = pd.read_csv(filepath)
        # Convert dataframe to list of dicts
        # Return the list of dicts to be inserted by the caller
        data = df.to_dict('records')
        return True, data
    except Exception as e:
        return False, str(e)
