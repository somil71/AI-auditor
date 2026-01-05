from fastapi import APIRouter, HTTPException
from typing import List

from app.models.rule import Rule
from app.schemas.rule_schema import RuleSchema
from app.db.repositories.rule_repo import RuleRepository

router = APIRouter()
rule_repo = RuleRepository()

@router.post("/")
async def create_rule(rule_data: RuleSchema):
    """
    Create a new rule
    """
    try:
        # Generate rule ID (simple increment for demo)
        rules = await rule_repo.get_all()
        rule_id = len(rules) + 1

        # For demo purposes, parse the rule name to extract field and type
        # Expected format: "field_name RULE_TYPE"
        name_parts = rule_data.name.split()
        if len(name_parts) >= 2:
            field_name = name_parts[0]
            rule_type = name_parts[-1].upper()
        else:
            field_name = rule_data.name
            rule_type = "NON_NULL"  # default

        # Validate rule type
        valid_types = ["NON_DECREASING", "IMMUTABLE", "NON_NULL"]
        if rule_type not in valid_types:
            rule_type = "NON_NULL"  # fallback

        # Create rule object
        rule = Rule(
            id=rule_id,
            name=rule_data.name,
            description=rule_data.description,
            conditions={
                "field": field_name,
                "type": rule_type
            },
            severity=rule_data.severity.upper()
        )

        # Save rule
        await rule_repo.save(rule)

        return {
            "rule_id": rule_id,
            "status": "created",
            "message": "Rule created successfully"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create rule: {str(e)}")

@router.get("/")
async def get_rules():
    """
    Get all rules
    """
    try:
        rules = await rule_repo.get_all()
        return {"rules": [rule.dict() for rule in rules], "count": len(rules)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve rules: {str(e)}")

@router.put("/{rule_id}")
async def update_rule(rule_id: int, rule_data: RuleSchema):
    """
    Update an existing rule
    """
    try:
        existing_rule = await rule_repo.get_by_id(rule_id)
        if not existing_rule:
            raise HTTPException(status_code=404, detail="Rule not found")

        # Create updated rule
        updated_rule = Rule(
            id=rule_id,
            name=rule_data.name,
            description=rule_data.description,
            conditions={
                "field": rule_data.name.split()[0],
                "type": rule_data.name.split()[-1].upper()
            },
            severity=rule_data.severity.upper()
        )

        await rule_repo.update(rule_id, updated_rule)

        return {
            "rule_id": rule_id,
            "status": "updated",
            "message": "Rule updated successfully"
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update rule: {str(e)}")

@router.delete("/{rule_id}")
async def delete_rule(rule_id: int):
    """
    Delete a rule
    """
    try:
        existing_rule = await rule_repo.get_by_id(rule_id)
        if not existing_rule:
            raise HTTPException(status_code=404, detail="Rule not found")

        await rule_repo.delete(rule_id)

        return {
            "rule_id": rule_id,
            "status": "deleted",
            "message": "Rule deleted successfully"
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete rule: {str(e)}")