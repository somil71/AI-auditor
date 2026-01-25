from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime
import logging

from app.models.audit_log import AuditLog
from app.models.violation import Violation
from app.db.repositories.audit_repo import AuditRepository
from app.db.repositories.data_repo import DataRepository
from app.db.repositories.rule_repo import RuleRepository
from app.db.repositories.violation_repo import ViolationRepository
from app.services.diff_engine import DiffEngine
from app.services.rule_engine import RuleEngine
from app.services.violation_classifier import ViolationClassifier
from app.services.explanation_service import ExplanationService

router = APIRouter()
audit_repo = AuditRepository()
data_repo = DataRepository()
rule_repo = RuleRepository()
violation_repo = ViolationRepository()

# Initialize services
diff_engine = DiffEngine()
rule_engine = RuleEngine()
violation_classifier = ViolationClassifier()
explanation_service = ExplanationService()

# Initialize logger
logger = logging.getLogger(__name__)

@router.post("/")
async def run_audit(old_data_id: str, new_data_id: str):
    """
    Run an audit comparing two data states
    """
    logger.info(f"Audit started: old_data_id={old_data_id}, new_data_id={new_data_id}")
    
    try:
        # Get data states
        old_data_state = await data_repo.get(old_data_id)
        new_data_state = await data_repo.get(new_data_id)

        if not old_data_state or not new_data_state:
            logger.warning(f"Data state not found: old={bool(old_data_state)}, new={bool(new_data_state)}")
            raise HTTPException(status_code=404, detail="One or both data states not found")

        # Load rules into rule engine
        rules = await rule_repo.get_all()
        rule_engine.clear_rules()
        for rule in rules:
            rule_engine.add_rule(rule)

        # Compute diff
        diff_changes = diff_engine.compute_diff(old_data_state["data"], new_data_state["data"])

        # Evaluate rules against diff
        violations = rule_engine.evaluate_rules(diff_changes)

        # Classify violations
        classified_violations = violation_classifier.classify_violations(violations)

        # Generate explanations for violations
        violations_with_explanations = []
        for severity_level in ["HIGH", "MEDIUM", "LOW"]:
            for violation in classified_violations[severity_level]:
                explanation = explanation_service.generate_explanation(violation)
                violation_with_exp = violation.copy()
                violation_with_exp["explanation"] = explanation
                violations_with_explanations.append(violation_with_exp)

        # Create audit ID first (before saving violations) - use UUID to avoid race conditions
        import uuid
        audit_id = str(uuid.uuid4())

        # Save violations with proper Violation model
        violation_id = 1
        for v in violations_with_explanations:
            violation = Violation(
                id=violation_id,
                rule_id=v.get("rule_id", 0),
                data_id=new_data_id,
                audit_id=audit_id,
                description=v.get("description", ""),
                severity=v.get("severity", "LOW"),
                details={
                    "field": v.get("field", ""),
                    "old_value": v.get("old_value"),
                    "new_value": v.get("new_value"),
                    "violation_type": v.get("violation_type", ""),
                    "explanation": v.get("explanation", "")
                }
            )
            await violation_repo.save(violation)
            violation_id += 1
        audit_log = AuditLog(
            id=audit_id,
            timestamp=datetime.utcnow(),
            status="completed",
            violations_found=len(violations_with_explanations),
            violations=[v.get("rule_id", 0) for v in violations_with_explanations]
        )

        # Save audit
        await audit_repo.save(audit_log)

        return {
            "audit_id": audit_id,
            "status": "completed",
            "violations_found": len(violations_with_explanations),
            "violations": violations_with_explanations,
            "summary": violation_classifier.get_violation_summary(violations_with_explanations)
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"Audit failed unexpectedly: old_data_id={old_data_id}, new_data_id={new_data_id}")
        raise HTTPException(status_code=500, detail=f"Audit failed: {str(e)}")

@router.get("/{audit_id}")
async def get_audit_status(audit_id: int):
    """
    Get audit results by ID
    """
    try:
        audit = await audit_repo.get_by_id(audit_id)
        if not audit:
            raise HTTPException(status_code=404, detail="Audit not found")

        violations = await violation_repo.get_by_audit_id(audit_id)

        return {
            "audit_id": audit.id,
            "timestamp": audit.timestamp,
            "status": audit.status,
            "violations_found": audit.violations_found,
            "violations": violations
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get audit: {str(e)}")

@router.get("/")
async def get_audit_history():
    """
    Get all audit history
    """
    try:
        audits = await audit_repo.get_all()
        return {
            "audits": [
                {
                    "id": audit.id,
                    "timestamp": audit.timestamp,
                    "status": audit.status,
                    "violations_found": audit.violations_found
                } for audit in audits
            ],
            "count": len(audits)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get audit history: {str(e)}")