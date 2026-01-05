from typing import Dict, Any, List

class ViolationClassifier:
    def __init__(self):
        # Mapping of violation types to severity levels
        self.severity_mapping = {
            "logical_contradiction": "HIGH",
            "missing_data": "MEDIUM",
            "format_change": "LOW"
        }

    def classify_violations(self, violations: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
        """
        Classify violations by severity level.
        Returns dict with keys: HIGH, MEDIUM, LOW
        """
        classified = {
            "HIGH": [],
            "MEDIUM": [],
            "LOW": []
        }

        for violation in violations:
            violation_type = violation.get("violation_type", "format_change")
            severity = self.severity_mapping.get(violation_type, "LOW")

            # Override with rule severity if specified
            if "severity" in violation:
                severity = violation["severity"]

            # Add severity to violation
            violation_with_severity = violation.copy()
            violation_with_severity["severity"] = severity

            classified[severity].append(violation_with_severity)

        return classified

    def get_violation_summary(self, violations: List[Dict[str, Any]]) -> Dict[str, int]:
        """
        Get summary count of violations by severity
        """
        classified = self.classify_violations(violations)
        return {
            "HIGH": len(classified["HIGH"]),
            "MEDIUM": len(classified["MEDIUM"]),
            "LOW": len(classified["LOW"]),
            "total": len(violations)
        }