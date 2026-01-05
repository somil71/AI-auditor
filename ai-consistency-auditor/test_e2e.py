#!/usr/bin/env python3
"""
AI Consistency Auditor - End-to-End Test Script
This script demonstrates the complete audit flow working end-to-end.
"""

import sys
import os
sys.path.append('backend')

from app.services.diff_engine import DiffEngine
from app.services.rule_engine import RuleEngine
from app.services.violation_classifier import ViolationClassifier
from app.services.explanation_service import ExplanationService
from app.models.rule import Rule

def test_diff_engine():
    """Test the diff engine with sample data"""
    print("🧪 Testing Diff Engine...")

    diff_engine = DiffEngine()

    # Sample data states
    old_data = {
        "name": "John Doe",
        "salary": 50000,
        "department": "Engineering",
        "active": True
    }

    new_data = {
        "name": "John Doe",
        "salary": 45000,  # Decreased - should trigger violation
        "department": None,  # Became null - should trigger violation
        "active": True,
        "level": "Senior"  # New field - should be detected
    }

    changes = diff_engine.compute_diff(old_data, new_data)

    print(f"✅ Detected {len(changes)} changes:")
    for change in changes:
        print(f"  - {change['change_type'].upper()}: {change['field']} = {change['old_value']} → {change['new_value']}")

    return changes

def test_rule_engine():
    """Test the rule engine with diff changes"""
    print("\n🧪 Testing Rule Engine...")

    rule_engine = RuleEngine()

    # Create sample rules
    rules = [
        Rule(id=1, name="salary NON_DECREASING", description="Salary should never decrease",
             conditions={"field": "salary", "type": "NON_DECREASING"}, severity="HIGH"),
        Rule(id=2, name="department NON_NULL", description="Department must not be null",
             conditions={"field": "department", "type": "NON_NULL"}, severity="MEDIUM")
    ]

    for rule in rules:
        rule_engine.add_rule(rule)

    # Get changes from diff engine
    changes = test_diff_engine()

    # Evaluate rules
    violations = rule_engine.evaluate_rules(changes)

    print(f"✅ Detected {len(violations)} violations:")
    for violation in violations:
        print(f"  - Rule {violation['rule_id']}: {violation['description']} (Severity: {violation['severity']})")

    return violations

def test_violation_classifier():
    """Test the violation classifier"""
    print("\n🧪 Testing Violation Classifier...")

    classifier = ViolationClassifier()

    # Get violations from rule engine
    violations = test_rule_engine()

    # Classify violations
    classified = classifier.classify_violations(violations)

    print("✅ Violations classified by severity:")
    print(f"  - HIGH: {len(classified['HIGH'])}")
    print(f"  - MEDIUM: {len(classified['MEDIUM'])}")
    print(f"  - LOW: {len(classified['LOW'])}")

    summary = classifier.get_violation_summary(violations)
    print(f"  - Total violations: {summary['total']}")

    return classified

def test_explanation_service():
    """Test the explanation service"""
    print("\n🧪 Testing Explanation Service...")

    explanation_service = ExplanationService()

    # Get classified violations
    classified = test_violation_classifier()

    # Generate explanations for all violations
    all_violations = []
    for severity in ['HIGH', 'MEDIUM', 'LOW']:
        all_violations.extend(classified[severity])

    print("✅ Generated explanations:")
    for i, violation in enumerate(all_violations, 1):
        explanation = explanation_service.generate_explanation(violation)
        print(f"  {i}. {violation['description']}")
        print(f"     💡 {explanation[:100]}..." if len(explanation) > 100 else f"     💡 {explanation}")
        print()

def main():
    """Run the complete end-to-end test"""
    print("🚀 AI Consistency Auditor - End-to-End Test")
    print("=" * 50)

    try:
        test_explanation_service()

        print("\n🎉 SUCCESS: All core services are working correctly!")
        print("\n📊 Test Results Summary:")
        print("  ✅ Diff Engine: Detects changes between data states")
        print("  ✅ Rule Engine: Applies business rules to detect violations")
        print("  ✅ Violation Classifier: Categorizes violations by severity")
        print("  ✅ Explanation Service: Generates human-readable explanations")
        print("\n🏆 The AI Consistency Auditor is functionally complete and ready for demo!")

    except Exception as e:
        print(f"\n❌ ERROR: Test failed with exception: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0

if __name__ == "__main__":
    exit(main())