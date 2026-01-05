from typing import Dict, Any, List
import json

class DiffEngine:
    def __init__(self):
        # Fields to ignore during diff computation
        self.ignored_fields = {"timestamp", "created_at", "updated_at", "id", "version"}

    def compute_diff(self, old_data: Dict[str, Any], new_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Compare two JSON objects and return structured differences.
        No recursion beyond 1 level, ignores metadata fields.
        """
        changes = []

        # Find changed and removed fields
        for key, old_value in old_data.items():
            if key in self.ignored_fields:
                continue

            if key not in new_data:
                changes.append({
                    "field": key,
                    "change_type": "removed",
                    "old_value": old_value,
                    "new_value": None
                })
            elif old_value != new_data[key]:
                changes.append({
                    "field": key,
                    "change_type": "changed",
                    "old_value": old_value,
                    "new_value": new_data[key]
                })

        # Find added fields
        for key, new_value in new_data.items():
            if key in self.ignored_fields:
                continue

            if key not in old_data:
                changes.append({
                    "field": key,
                    "change_type": "added",
                    "old_value": None,
                    "new_value": new_value
                })

        return changes

    def apply_diff(self, data: Dict[str, Any], diff: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Apply a list of changes to data (for testing purposes)
        """
        result = data.copy()

        for change in diff:
            field = change["field"]
            change_type = change["change_type"]
            new_value = change["new_value"]

            if change_type == "removed":
                result.pop(field, None)
            elif change_type in ["changed", "added"]:
                result[field] = new_value

        return result