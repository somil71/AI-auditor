from fastapi import APIRouter, HTTPException
from datetime import datetime

from app.db.repositories.audit_repo import AuditRepository
from app.db.repositories.violation_repo import ViolationRepository
from app.db.repositories.data_repo import DataRepository

router = APIRouter()
audit_repo = AuditRepository()
violation_repo = ViolationRepository()
data_repo = DataRepository()

@router.get("/{audit_id}")
async def get_audit_report(audit_id: int):
    """
    Generate comprehensive audit report
    """
    try:
        # Get audit details
        audit = await audit_repo.get_by_id(audit_id)
        if not audit:
            raise HTTPException(status_code=404, detail="Audit not found")
        
        # Get violations for this audit
        violations = await violation_repo.get_by_audit_id(audit_id)
        
        # Organize violations by severity
        violations_by_severity = {
            "HIGH": [],
            "MEDIUM": [],
            "LOW": []
        }
        
        for v in violations:
            severity = v.severity if hasattr(v, 'severity') else v.get('severity', 'LOW')
            if severity in violations_by_severity:
                violation_dict = v.dict() if hasattr(v, 'dict') else v
                violations_by_severity[severity].append(violation_dict)
        
        # Calculate summary statistics
        summary = {
            "total_violations": len(violations),
            "high_severity": len(violations_by_severity["HIGH"]),
            "medium_severity": len(violations_by_severity["MEDIUM"]),
            "low_severity": len(violations_by_severity["LOW"])
        }
        
        # Create report
        report = {
            "audit_id": audit_id,
            "timestamp": audit.timestamp,
            "status": audit.status,
            "summary": summary,
            "violations_by_severity": violations_by_severity,
            "generated_at": datetime.utcnow()
        }
        
        return report
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate report: {str(e)}")
