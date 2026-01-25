# Enhanced Audit Implementation Guide

## Problem Summary

**Current Issue**: Audits always pass with 0 violations because:
1. Rule engine only supports NON_DECREASING, IMMUTABLE, NON_NULL
2. Diff engine only compares top-level fields (no nested support)
3. No status-based or threshold-based validation
4. No custom rule-to-field mapping

## Solution Overview

### New Rule Types Supported

1. **STATUS_PASS** - Checks if status field is 'pass' (fails if 'fail')
2. **THRESHOLD_MAX** - Numeric value must be ≤ threshold
3. **THRESHOLD_MIN** - Numeric value must be ≥ threshold
4. **Nested Fields** - Supports dot notation (e.g., `consistency_metrics.pitch_consistency.status`)

---

## Implementation Steps

### Step 1: Update Backend Routes

Edit `backend/app/api/routes/rules.py`:

```python
# REPLACE the create_rule function with this enhanced version:

@router.post("/")
async def create_rule(rule_data: RuleSchema):
    """
    Create a new rule with enhanced format support
    
    Rule name formats:
    - "pitch_consistency STATUS_PASS" - Status must be 'pass'
    - "pitch_variance THRESHOLD_MAX 15" - Value must be ≤ 15
    - "speed_score THRESHOLD_MIN 80" - Value must be ≥ 80
    """
    try:
        rules = await rule_repo.get_all()
        rule_id = len(rules) + 1
        
        # Parse rule name to extract field, type, and threshold
        name_parts = rule_data.name.split()
        
        if len(name_parts) < 2:
            raise HTTPException(
                status_code=400,
                detail="Rule name must be in format: 'field_name RULE_TYPE [threshold]'"
            )
        
        field_name = name_parts[0]
        rule_type = name_parts[1].upper()
        
        # Initialize conditions
        conditions = {
            "field": field_name,
            "type": rule_type
        }
        
        # Add threshold if present
        if len(name_parts) >= 3:
            try:
                threshold = float(name_parts[2])
                conditions["threshold"] = threshold
            except ValueError:
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid threshold value: {name_parts[2]}"
                )
        
        # Validate rule type
        valid_types = ["STATUS_PASS", "THRESHOLD_MAX", "THRESHOLD_MIN", 
                       "NON_DECREASING", "IMMUTABLE", "NON_NULL"]
        if rule_type not in valid_types:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid rule type. Must be one of: {', '.join(valid_types)}"
            )
        
        # Create rule
        rule = Rule(
            id=rule_id,
            name=rule_data.name,
            description=rule_data.description,
            conditions=conditions,
            severity=rule_data.severity.upper()
        )
        
        await rule_repo.save(rule)
        
        return {
            "rule_id": rule_id,
            "status": "created",
            "message": "Rule created successfully",
            "conditions": conditions
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create rule: {str(e)}")
```

### Step 2: Update Audit Route

Edit `backend/app/api/routes/audit.py`:

```python
# REPLACE the import at the top:
from app.services.enhanced_rule_engine import EnhancedRuleEngine

# REPLACE the rule_engine initialization:
rule_engine = EnhancedRuleEngine()  # Use enhanced version

# REPLACE the audit execution logic in run_audit():

@router.post("/")
async def run_audit(old_data_id: str, new_data_id: str):
    """Run an audit comparing two data states"""
    try:
        # Get data states
        old_data_state = await data_repo.get(old_data_id)
        new_data_state = await data_repo.get(new_data_id)
        
        if not old_data_state or not new_data_state:
            raise HTTPException(status_code=404, detail="One or both data states not found")
        
        # Load rules
        rules = await rule_repo.get_all()
        rule_engine.clear_rules()
        for rule in rules:
            rule_engine.add_rule(rule)
        
        # Evaluate rules (pass both old and new data)
        violations = rule_engine.evaluate_rules(
            new_data=new_data_state["data"],
            old_data=old_data_state["data"]
        )
        
        # Rest of the function remains the same...
```

---

## Example JSON Structures

### Example 1: Baseline Data (Should Pass)
```json
{
  "test_id": "test_001",
  "timestamp": "2024-01-20T10:00:00Z",
  "consistency_metrics": {
    "pitch_consistency": {
      "status": "pass",
      "variance": 8.5,
      "score": 92
    },
    "speed_consistency": {
      "status": "pass",
      "variance": 5.2,
      "avg_wpm": 145
    },
    "pronunciation": {
      "status": "pass",
      "accuracy": 95.5
    }
  }
}
```

### Example 2: Current Data (Should Fail)
```json
{
  "test_id": "test_002",
  "timestamp": "2024-01-25T10:00:00Z",
  "consistency_metrics": {
    "pitch_consistency": {
      "status": "fail",          // ← VIOLATION
      "variance": 18.5,           // ← VIOLATION (> 15)
      "score": 65                 // ← VIOLATION (< 80)
    },
    "speed_consistency": {
      "status": "pass",
      "variance": 8.2,
      "avg_wpm": 142
    },
    "pronunciation": {
      "status": "pass",
      "accuracy": 94.2
    }
  }
}
```

---

## Rule Creation Examples

### In the UI, create these rules:

1. **Status Check Rule**
   - Name: `consistency_metrics.pitch_consistency STATUS_PASS`
   - Description: `Pitch consistency must have passing status`
   - Severity: `HIGH`

2. **Variance Threshold Rule**
   - Name: `consistency_metrics.pitch_consistency THRESHOLD_MAX 15`
   - Description: `Pitch variance must not exceed 15`
   - Severity: `HIGH`

3. **Score Minimum Rule**
   - Name: `consistency_metrics.pitch_consistency THRESHOLD_MIN 80`
   - Description: `Pitch score must be at least 80`
   - Severity: `MEDIUM`

4. **Pronunciation Accuracy Rule**
   - Name: `consistency_metrics.pronunciation THRESHOLD_MIN 90`
   - Description: `Pronunciation accuracy must be at least 90%`
   - Severity: `MEDIUM`

---

## Expected Results

After implementing these changes and creating the rules above:

### Dashboard Should Show:
```
High Severity: 2
  - Status: fail detected in pitch_consistency
  - Variance 18.5 exceeds threshold 15

Medium Severity: 1
  - Score 65 below minimum threshold 80

Low Severity: 0

Total Violations: 3
```

### Audit Details Page Should Display:
```
Violation 1 (HIGH)
Field: consistency_metrics.pitch_consistency.status
Type: status_failure
Description: Field 'consistency_metrics.pitch_consistency' has status 'fail', violating STATUS_PASS rule
Value: fail
Explanation: The pitch consistency check failed, indicating potential quality issues...

Violation 2 (HIGH)
Field: consistency_metrics.pitch_consistency.variance
Type: threshold_exceeded
Description: Field 'consistency_metrics.pitch_consistency.variance' value 18.5 exceeds maximum threshold 15
Value: 18.5 (threshold: 15)
Explanation: Variance levels are too high, suggesting inconsistent performance...

Violation 3 (MEDIUM)
Field: consistency_metrics.pitch_consistency.score
Type: threshold_not_met
Description: Field 'consistency_metrics.pitch_consistency.score' value 65 is below minimum threshold 80
Value: 65 (threshold: 80)
Explanation: Performance score is below acceptable levels...
```

---

## Testing the Fix

### Step 1: Apply Code Changes
1. Add `enhanced_rule_engine.py` to `backend/app/services/`
2. Update `backend/app/api/routes/rules.py` (create_rule function)
3. Update `backend/app/api/routes/audit.py` (import and usage)

### Step 2: Restart Backend
```powershell
cd backend
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

### Step 3: Test in UI
1. Upload baseline JSON (all status: "pass")
2. Upload current JSON (with status: "fail" and threshold violations)
3. Create rules using new format
4. Run audit
5. Verify violations are detected

### Step 4: Verify Dashboard
- High/Medium/Low counts should be non-zero
- Violation cards should show detailed information
- Explanations should be clear and actionable

---

## Alternative: Simplified Single-File Approach

If you want to avoid multiple file changes, here's a minimal fix for `audit.py`:

```python
# Add this helper function in audit.py before run_audit:

def check_nested_status_failures(data: dict, path: str = "") -> list:
    """Recursively check for status='fail' in nested data"""
    violations = []
    
    if isinstance(data, dict):
        for key, value in data.items():
            current_path = f"{path}.{key}" if path else key
            
            # Check if this is a status field
            if key == "status" and isinstance(value, str):
                if value.lower() in ["fail", "failed"]:
                    violations.append({
                        "field": path,
                        "violation_type": "status_failure",
                        "description": f"Status check failed for {path}",
                        "severity": "HIGH",
                        "new_value": value
                    })
            
            # Recursively check nested dicts
            elif isinstance(value, dict):
                violations.extend(check_nested_status_failures(value, current_path))
    
    return violations

# In run_audit(), after getting diff_changes, add:
status_violations = check_nested_status_failures(new_data_state["data"])
violations.extend(status_violations)
```

This quick fix will detect all `status: "fail"` fields without changing rule format.

---

## Troubleshooting

### Still seeing 0 violations?
1. Check rule names match field paths exactly
2. Verify JSON structure matches expected format
3. Check backend console for errors
4. Test rules individually

### Rules not saving?
1. Check rule format: `field_name RULE_TYPE [threshold]`
2. Verify threshold is numeric for THRESHOLD_* rules
3. Check backend logs for validation errors

### Frontend not showing violations?
1. Verify backend is returning violations in response
2. Check browser console for API errors
3. Ensure violation severity matches HIGH/MEDIUM/LOW

---

## Summary

**Root Cause**: Current implementation only supports basic field comparison, not status checks or thresholds.

**Solution**: Enhanced rule engine with:
- ✅ Status-based validation
- ✅ Threshold-based validation  
- ✅ Nested field support
- ✅ Backward compatibility

**Impact**: Audits will now correctly detect:
- Status failures (`status: "fail"`)
- Threshold violations (too high/low values)
- Nested metric issues
- Multiple violation types per audit
