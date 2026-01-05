from typing import Dict, Any, List
from app.models.rule import Rule

class RuleEngine:
    def __init__(self):
        self.rules: List[Rule] = []

    def add_rule(self, rule: Rule):
        """Add a rule to the engine"""
        self.rules.append(rule)

    def evaluate_rules(self, diff_changes: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Evaluate rules against diff changes.
        Returns list of violations found.
        """
        violations = []

        for change in diff_changes:
            for rule in self.rules:
                violation = self._check_rule_against_change(change, rule)
                if violation:
                    violations.append(violation)

        return violations

    def _check_rule_against_change(self, change: Dict[str, Any], rule: Rule) -> Dict[str, Any]:
        """
        Check if a specific change violates a rule.
        Returns violation dict if violation found, None otherwise.
        """
        field = change["field"]
        change_type = change["change_type"]
        old_value = change["old_value"]
        new_value = change["new_value"]

        # Only check rules for the specific field
        if rule.conditions.get("field") != field:
            return None

        rule_type = rule.conditions.get("type")

        if rule_type == "NON_DECREASING":
            # Check if numeric value decreased
            if (isinstance(old_value, (int, float)) and
                isinstance(new_value, (int, float)) and
                new_value < old_value):
                return {
                    "rule_id": rule.id,
                    "field": field,
                    "violation_type": "logical_contradiction",
                    "description": f"Field '{field}' decreased from {old_value} to {new_value}, violating NON_DECREASING rule",
                    "severity": rule.severity,
                    "old_value": old_value,
                    "new_value": new_value
                }

        elif rule_type == "IMMUTABLE":
            # Check if field was changed or removed
            if change_type in ["changed", "removed"]:
                return {
                    "rule_id": rule.id,
                    "field": field,
                    "violation_type": "logical_contradiction",
                    "description": f"Immutable field '{field}' was modified, violating IMMUTABLE rule",
                    "severity": rule.severity,
                    "old_value": old_value,
                    "new_value": new_value
                }

        elif rule_type == "NON_NULL":
            # Check if field became null/None
            if new_value is None or (isinstance(new_value, str) and new_value.strip() == ""):
                return {
                    "rule_id": rule.id,
                    "field": field,
                    "violation_type": "missing_data",
                    "description": f"Field '{field}' became null/empty, violating NON_NULL rule",
                    "severity": rule.severity,
                    "old_value": old_value,
                    "new_value": new_value
                }

        return None

    def clear_rules(self):
        """Clear all rules"""
        self.rules = []