from typing import Dict, Any, List
from app.models.rule import Rule

class EnhancedRuleEngine:
    """
    Enhanced rule engine supporting:
    1. Status-based rules (e.g., status must be 'pass')
    2. Threshold-based rules (e.g., variance < 15)
    3. Nested field access (e.g., consistency_metrics.pitch_consistency.status)
    """
    
    def __init__(self):
        self.rules: List[Rule] = []
    
    def add_rule(self, rule: Rule):
        """Add a rule to the engine"""
        self.rules.append(rule)
    
    def clear_rules(self):
        """Clear all rules"""
        self.rules = []
    
    def evaluate_rules(self, new_data: Dict[str, Any], old_data: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """
        Evaluate rules against new data (and optionally compare with old data).
        
        Supports rule formats:
        - "pitch_consistency STATUS_PASS" - Check if status field is 'pass'
        - "pitch_variance THRESHOLD_MAX 15" - Check if value <= 15
        - "speed_score THRESHOLD_MIN 80" - Check if value >= 80
        - "salary NON_DECREASING" - Old behavior (requires old_data)
        """
        violations = []
        
        for rule in self.rules:
            # Parse rule conditions
            rule_type = rule.conditions.get("type", "")
            field_path = rule.conditions.get("field", "")
            
            # Get field value using dot notation (supports nested fields)
            new_value = self._get_nested_value(new_data, field_path)
            
            if rule_type == "STATUS_PASS":
                # Check if status field is 'pass'
                violation = self._check_status_rule(field_path, new_value, rule)
                if violation:
                    violations.append(violation)
            
            elif rule_type.startswith("THRESHOLD_MAX"):
                # Check if value is below maximum threshold
                threshold = rule.conditions.get("threshold", 0)
                violation = self._check_max_threshold(field_path, new_value, threshold, rule)
                if violation:
                    violations.append(violation)
            
            elif rule_type.startswith("THRESHOLD_MIN"):
                # Check if value is above minimum threshold
                threshold = rule.conditions.get("threshold", 0)
                violation = self._check_min_threshold(field_path, new_value, threshold, rule)
                if violation:
                    violations.append(violation)
            
            elif old_data and rule_type in ["NON_DECREASING", "IMMUTABLE", "NON_NULL"]:
                # Old behavior for comparison-based rules
                old_value = self._get_nested_value(old_data, field_path)
                violation = self._check_comparison_rule(field_path, old_value, new_value, rule_type, rule)
                if violation:
                    violations.append(violation)
        
        return violations
    
    def _get_nested_value(self, data: Dict[str, Any], field_path: str) -> Any:
        """
        Get value from nested dictionary using dot notation.
        Example: 'consistency_metrics.pitch_consistency.status'
        """
        keys = field_path.split('.')
        value = data
        
        try:
            for key in keys:
                if isinstance(value, dict):
                    value = value.get(key)
                else:
                    return None
            return value
        except (KeyError, TypeError):
            return None
    
    def _check_status_rule(self, field: str, value: Any, rule: Rule) -> Dict[str, Any]:
        """Check if status field is 'pass' (or expected value)"""
        if value is None:
            return None
        
        # Check if it's a status object with 'status' field
        if isinstance(value, dict) and 'status' in value:
            status = value.get('status', '').lower()
            if status == 'fail' or status == 'failed':
                return {
                    "rule_id": rule.id,
                    "field": field,
                    "violation_type": "status_failure",
                    "description": f"Field '{field}' has status 'fail', violating STATUS_PASS rule",
                    "severity": rule.severity,
                    "old_value": None,
                    "new_value": status,
                    "details": value
                }
        
        # Check if value itself is a status string
        elif isinstance(value, str):
            if value.lower() in ['fail', 'failed']:
                return {
                    "rule_id": rule.id,
                    "field": field,
                    "violation_type": "status_failure",
                    "description": f"Field '{field}' has status '{value}', violating STATUS_PASS rule",
                    "severity": rule.severity,
                    "old_value": None,
                    "new_value": value
                }
        
        return None
    
    def _check_max_threshold(self, field: str, value: Any, threshold: float, rule: Rule) -> Dict[str, Any]:
        """Check if numeric value exceeds maximum threshold"""
        if value is None:
            return None
        
        # Handle nested objects with 'variance' or similar numeric fields
        if isinstance(value, dict):
            # Try common metric field names
            for metric_key in ['variance', 'value', 'score', 'count']:
                if metric_key in value:
                    numeric_value = value.get(metric_key)
                    if isinstance(numeric_value, (int, float)) and numeric_value > threshold:
                        return {
                            "rule_id": rule.id,
                            "field": f"{field}.{metric_key}",
                            "violation_type": "threshold_exceeded",
                            "description": f"Field '{field}.{metric_key}' value {numeric_value} exceeds maximum threshold {threshold}",
                            "severity": rule.severity,
                            "old_value": None,
                            "new_value": numeric_value,
                            "threshold": threshold
                        }
        
        # Handle direct numeric values
        elif isinstance(value, (int, float)) and value > threshold:
            return {
                "rule_id": rule.id,
                "field": field,
                "violation_type": "threshold_exceeded",
                "description": f"Field '{field}' value {value} exceeds maximum threshold {threshold}",
                "severity": rule.severity,
                "old_value": None,
                "new_value": value,
                "threshold": threshold
            }
        
        return None
    
    def _check_min_threshold(self, field: str, value: Any, threshold: float, rule: Rule) -> Dict[str, Any]:
        """Check if numeric value is below minimum threshold"""
        if value is None:
            return None
        
        # Handle nested objects
        if isinstance(value, dict):
            for metric_key in ['score', 'value', 'percentage', 'accuracy']:
                if metric_key in value:
                    numeric_value = value.get(metric_key)
                    if isinstance(numeric_value, (int, float)) and numeric_value < threshold:
                        return {
                            "rule_id": rule.id,
                            "field": f"{field}.{metric_key}",
                            "violation_type": "threshold_not_met",
                            "description": f"Field '{field}.{metric_key}' value {numeric_value} is below minimum threshold {threshold}",
                            "severity": rule.severity,
                            "old_value": None,
                            "new_value": numeric_value,
                            "threshold": threshold
                        }
        
        # Handle direct numeric values
        elif isinstance(value, (int, float)) and value < threshold:
            return {
                "rule_id": rule.id,
                "field": field,
                "violation_type": "threshold_not_met",
                "description": f"Field '{field}' value {value} is below minimum threshold {threshold}",
                "severity": rule.severity,
                "old_value": None,
                "new_value": value,
                "threshold": threshold
            }
        
        return None
    
    def _check_comparison_rule(self, field: str, old_value: Any, new_value: Any, 
                               rule_type: str, rule: Rule) -> Dict[str, Any]:
        """Check comparison-based rules (NON_DECREASING, IMMUTABLE, NON_NULL)"""
        if rule_type == "NON_DECREASING":
            if (isinstance(old_value, (int, float)) and 
                isinstance(new_value, (int, float)) and 
                new_value < old_value):
                return {
                    "rule_id": rule.id,
                    "field": field,
                    "violation_type": "logical_contradiction",
                    "description": f"Field '{field}' decreased from {old_value} to {new_value}",
                    "severity": rule.severity,
                    "old_value": old_value,
                    "new_value": new_value
                }
        
        elif rule_type == "IMMUTABLE":
            if old_value != new_value:
                return {
                    "rule_id": rule.id,
                    "field": field,
                    "violation_type": "logical_contradiction",
                    "description": f"Immutable field '{field}' was modified",
                    "severity": rule.severity,
                    "old_value": old_value,
                    "new_value": new_value
                }
        
        elif rule_type == "NON_NULL":
            if new_value is None or (isinstance(new_value, str) and new_value.strip() == ""):
                return {
                    "rule_id": rule.id,
                    "field": field,
                    "violation_type": "missing_data",
                    "description": f"Field '{field}' is null/empty",
                    "severity": rule.severity,
                    "old_value": old_value,
                    "new_value": new_value
                }
        
        return None
