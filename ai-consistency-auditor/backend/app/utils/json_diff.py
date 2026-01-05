import json
from typing import Dict, Any, List

def json_diff(old_json: Dict[str, Any], new_json: Dict[str, Any]) -> Dict[str, Any]:
    """
    Compute the difference between two JSON objects.
    Returns a dict with 'added', 'removed', 'modified' keys.
    """
    diff = {
        "added": {},
        "removed": {},
        "modified": {}
    }

    # Find added and modified keys
    for key, value in new_json.items():
        if key not in old_json:
            diff["added"][key] = value
        elif old_json[key] != value:
            diff["modified"][key] = {"old": old_json[key], "new": value}

    # Find removed keys
    for key in old_json:
        if key not in new_json:
            diff["removed"][key] = old_json[key]

    return diff