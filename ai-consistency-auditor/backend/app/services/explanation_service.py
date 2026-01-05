from typing import Dict, Any

class ExplanationService:
    def __init__(self):
        pass

    def generate_explanation(self, violation: Dict[str, Any]) -> str:
        """
        Generate a plain-English explanation for a violation.
        Uses deterministic templates based on violation type.
        """
        try:
            violation_type = violation.get("violation_type", "unknown")
            field = violation.get("field", "unknown field")
            rule_id = violation.get("rule_id", "unknown rule")

            if violation_type == "logical_contradiction":
                rule_type = violation.get("description", "").split(", violating ")[-1].split(" rule")[0]

                if "NON_DECREASING" in violation.get("description", ""):
                    old_val = violation.get("old_value", "unknown")
                    new_val = violation.get("new_value", "unknown")
                    return f"The field '{field}' was expected to never decrease in value according to rule #{rule_id}, but it changed from {old_val} to {new_val}. This violates the non-decreasing constraint."

                elif "IMMUTABLE" in violation.get("description", ""):
                    return f"The field '{field}' is defined as immutable according to rule #{rule_id}, meaning it should never change. However, this field was modified, which breaks the immutability requirement."

            elif violation_type == "missing_data":
                return f"The field '{field}' is required to be non-null according to rule #{rule_id}, but it was found to be empty or null. This violates the non-null constraint and may indicate missing data."

            elif violation_type == "format_change":
                return f"The format or type of field '{field}' changed in a way that may affect data consistency. This is flagged as a potential issue according to rule #{rule_id}."

            # Fallback explanation
            return f"A consistency violation was detected for field '{field}' related to rule #{rule_id}. The specific details indicate a potential issue with data integrity that should be reviewed."

        except Exception as e:
            # Safe fallback if anything goes wrong
            return f"A violation was detected that requires attention. Please review the data consistency rules and current values."