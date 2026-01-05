from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime

from app.models.audit_log import AuditLog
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

@router.post("/")
async def run_audit(old_data_id: str, new_data_id: str):
    """
    Run an audit comparing two data states
    """
    try:
        # Get data states
        old_data_state = await data_repo.get(old_data_id)
        new_data_state = await data_repo.get(new_data_id)

        if not old_data_state or not new_data_state:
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

        # Save violations
        for v in violations_with_explanations:
            v["audit_id"] = audit_id
            await violation_repo.save(Violation(**v))

        # Create audit log
        audits = await audit_repo.get_all()
        audit_id = len(audits) + 1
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

@router.get("/history")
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